from pathlib import Path

from config.config_reader import ConfigReader


class BaseConfig:
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Output folders
    REPORTS_DIR = BASE_DIR / "reports" / "all_reports"
    SCREENSHOT_DIR = BASE_DIR / "reports" / "screenshots"
    RECORD_VIDEOS_DIR = BASE_DIR / "reports" / "videos"
    LOGS_DIR = BASE_DIR / "logs"

    # Folder name matches your project (spelled "environment")
    ENVIRONMENT_DIR = BASE_DIR / "config" / "environment"

    # Settings from .env
    ENVIRONMENT = ConfigReader.env().lower()  # "sit" | "uat" | "prod", matches the yaml file name
    HEADLESS = ConfigReader.get_bool("HEADLESS", True)
    BROWSER = ConfigReader.get_env_value("BROWSER", "chromium").lower()