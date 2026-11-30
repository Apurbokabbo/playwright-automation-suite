import shutil
from pathlib import Path

import allure
import pytest
from playwright.sync_api import sync_playwright

from config.base_config import BaseConfig
from utils.logger import setup_logger
from utils.helper import take_screenshot  # use your real file name here

log = setup_logger("conftest")


# ==========================================
# Utility
# ==========================================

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
    parser.addoption("--test-browser", action="store", default="chromium",
                     help="chromium | firefox | webkit")
    parser.addoption("--headless", action="store", default="false",
                     help="true | false")
    parser.addoption("--slow-mo", action="store", type=int, default=0,
                     help="Slow down actions in ms (e.g. 200)")
    parser.addoption("--shot-mode", action="store", default="failed",
                     help="failed | all | off")


def pytest_sessionstart(session):
    """Clean old results before the run."""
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
    browser_name = pytestconfig.getoption("--test-browser").lower()
    headless = pytestconfig.getoption("--headless").lower() == "true"
    slow_mo = pytestconfig.getoption("--slow-mo")

    launch_args = ["--start-maximized"] if browser_name == "chromium" else []

    browser = getattr(playwright_instance, browser_name).launch(
        headless=headless,
        slow_mo=slow_mo,
        args=launch_args,
    )
    yield browser
    browser.close()


@pytest.fixture
def page(browser, request, pytestconfig):
    """Fresh context + page for every test, with screenshot and video handling."""
    videos_dir = Path(BaseConfig.RECORD_VIDEOS_DIR)
    videos_dir.mkdir(parents=True, exist_ok=True)

    context = browser.new_context(
        no_viewport=True,
        record_video_dir=str(videos_dir),
        record_video_size={"width": 1280, "height": 720},
    )
    page = context.new_page()

    yield page

    # ---- teardown: runs after the test finished ----
    rep_call = getattr(request.node, "rep_call", None)
    failed = rep_call is not None and rep_call.failed
    mode = pytestconfig.getoption("--shot-mode")

    if mode == "all" or (mode == "failed" and failed):
        try:
            shot = take_screenshot(page, request.node.name)
            if shot:
                allure.attach.file(
                    str(shot),
                    name=request.node.name,
                    attachment_type=allure.attachment_type.PNG,
                )
        except Exception:
            log.exception("Could not attach screenshot")

    video = page.video
    context.close()  # the video file is finalized when the context closes

    if video:
        try:
            video_path = video.path()
            if failed:
                allure.attach.file(
                    video_path,
                    name=f"{request.node.name} video",
                    attachment_type=allure.attachment_type.WEBM,
                )
            else:
                Path(video_path).unlink(missing_ok=True)  # keep videos of failed tests only
        except Exception:
            log.exception("Could not process video")


# ==========================================
# Attach page to test class
# ==========================================

@pytest.fixture(autouse=True)
def setup_page(request, page):
    """Makes self.page available inside test classes."""
    if request.instance is not None:
        request.instance.page = page