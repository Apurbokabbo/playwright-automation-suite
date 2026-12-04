import shutil
from pathlib import Path

import allure
import pytest
from playwright.sync_api import sync_playwright

from config.base_config import BaseConfig
from utils.helper import take_screenshot
from utils.logger import setup_logger

log = setup_logger("conftest")

HEADED_VIDEO_SIZE = {"width": 1280, "height": 720}
HEADLESS_VIEWPORT = {"width": 1920, "height": 1080}


# ==========================================
# Utility
# ==========================================

def _as_bool(value: str) -> bool:
    return str(value).strip().lower() in {"1", "true", "yes", "y", "on"}


def clean_directory(directory) -> None:
    """Delete everything inside a directory but keep the directory itself.
    Files locked by another process (Windows) are skipped."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)

    for item in directory.iterdir():
        try:
            if item.is_dir():
                shutil.rmtree(item)
            else:
                item.unlink()
        except PermissionError:
            log.warning("Skipped locked file: %s", item)


# ==========================================
# Pytest Hooks
# ==========================================

def pytest_addoption(parser):
    # Defaults come from .env (via BaseConfig); command line values override them.
    parser.addoption("--test-browser", action="store",
                     default=str(BaseConfig.BROWSER).lower(),
                     choices=["chromium", "firefox", "webkit"],
                     help="chromium | firefox | webkit (default: BROWSER in .env)")
    parser.addoption("--headless", action="store",
                     default=str(BaseConfig.HEADLESS).lower(),
                     help="true | false (default: HEADLESS in .env)")
    parser.addoption("--slow-mo", action="store", type=int, default=0,
                     help="Slow down actions in ms (e.g. 200)")
    parser.addoption("--shot-mode", action="store", default="failed",
                     choices=["failed", "all", "off"],
                     help="failed | all | off")


def pytest_sessionstart(session):
    """Clean old results before the run (once, not in xdist workers)."""
    if hasattr(session.config, "workerinput"):
        return

    for directory in (
        BaseConfig.REPORTS_DIR,
        BaseConfig.SCREENSHOT_DIR,
        BaseConfig.RECORD_VIDEOS_DIR,
        BaseConfig.LOGS_DIR,
    ):
        clean_directory(directory)
    log.info("Cleaned reports, screenshots, videos and logs folders.")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store each phase result on the test item as rep_setup / rep_call / rep_teardown."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


# ==========================================
# Playwright Fixtures
# ==========================================

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance, pytestconfig):
    browser_name = pytestconfig.getoption("--test-browser")
    headless = _as_bool(pytestconfig.getoption("--headless"))
    slow_mo = pytestconfig.getoption("--slow-mo")

    launch_args = ["--start-maximized"] if browser_name == "chromium" and not headless else []

    browser = getattr(playwright_instance, browser_name).launch(
        headless=headless,
        slow_mo=slow_mo,
        args=launch_args,
    )
    log.info("Launched %s (headless=%s)", browser_name, headless)
    yield browser
    browser.close()


@pytest.fixture
def page(browser, request, pytestconfig):
    """Fresh context + page for every test, with screenshot and video handling."""
    headless = _as_bool(pytestconfig.getoption("--headless"))

    videos_dir = Path(BaseConfig.RECORD_VIDEOS_DIR)
    videos_dir.mkdir(parents=True, exist_ok=True)

    if headless:
        # No real window, so use a fixed size for consistent layout and video
        size_options = {
            "viewport": HEADLESS_VIEWPORT,
            "record_video_size": HEADLESS_VIEWPORT,
        }
    else:
        # Use the real (maximized) window size
        size_options = {
            "no_viewport": True,
            "record_video_size": HEADED_VIDEO_SIZE,
        }

    context = browser.new_context(record_video_dir=str(videos_dir), **size_options)
    page = context.new_page()
    video = page.video

    yield page

    # ---- teardown: runs after the test finished ----
    test_name = request.node.name
    failed = any(
        getattr(request.node, f"rep_{phase}", None) is not None
        and getattr(request.node, f"rep_{phase}").failed
        for phase in ("setup", "call")
    )
    mode = pytestconfig.getoption("--shot-mode")

    try:
        if mode == "all" or (mode == "failed" and failed):
            shot = take_screenshot(page, test_name)
            if shot:
                allure.attach.file(
                    str(shot),
                    name=test_name,
                    attachment_type=allure.attachment_type.PNG,
                )
    except Exception:
        log.exception("Could not attach screenshot")
    finally:
        context.close()  # the video file is finalized when the context closes

    if video:
        try:
            video_path = video.path()
            if failed:
                allure.attach.file(
                    video_path,
                    name=f"{test_name} video",
                    attachment_type=allure.attachment_type.WEBM,
                )
            else:
                Path(video_path).unlink(missing_ok=True)  # keep videos of failed tests only
        except Exception:
            log.exception("Could not process video")