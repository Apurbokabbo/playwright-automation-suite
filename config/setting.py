import yaml

from config.base_config import BaseConfig

ENVIRONMENT = BaseConfig.ENVIRONMENT
HEADLESS = BaseConfig.HEADLESS
BROWSER = BaseConfig.BROWSER


def _load_environment_config() -> dict:
    yaml_path = BaseConfig.ENVIRONMENT_DIR / f"{ENVIRONMENT}.yaml"

    if not yaml_path.is_file():
        raise FileNotFoundError(
            f"Config file not found: {yaml_path}\n"
            f"ENV is '{ENVIRONMENT}'. Expected a file named sit.yaml, uat.yaml or prod.yaml."
        )

    with open(yaml_path, "r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}

    base_url = str(data.get("base_url") or "").strip()
    if not base_url:
        raise ValueError(f"'base_url' is missing or empty in {yaml_path}")

    data["base_url"] = base_url.rstrip("/")
    return data


_config = _load_environment_config()

BASE_URL = _config["base_url"]