import allure

from config.config_reader import ConfigReader
from config.setting import BASE_URL
from pages.base_page import BasePage
from utils.helper import take_screenshot
from locators import login_page_locators

class LoginPage(BasePage):

    LOGIN_EMAIL = ConfigReader.get_env_value("LOGIN_EMAIL", "")
    LOGIN_PASSWORD = ConfigReader.get_env_value("LOGIN_PASSWORD", "")

    # ---------- Helpers ----------
    def _attach_screenshot(self, file_name: str, allure_name: str) -> None:
        """Take a screenshot and attach it to Allure. Never raises."""
        try:
            path = take_screenshot(self.page, file_name)
            if path:
                allure.attach.file(
                    str(path),
                    name=allure_name,
                    attachment_type=allure.attachment_type.PNG,
                )
        except Exception:
            self.logger.exception("Could not attach screenshot '%s'", file_name)

    def _check_credentials(self) -> None:
        if not self.LOGIN_EMAIL or not self.LOGIN_PASSWORD:
            raise ValueError(
                "LOGIN_EMAIL or LOGIN_PASSWORD is missing. Set them in your .env file."
            )

    # ---------- Actions ----------
    @allure.step("Open URL")
    def open(self) -> None:
        self.logger.info("Opening %s", BASE_URL)
        self.page.goto(BASE_URL, wait_until="domcontentloaded")
        self._attach_screenshot("open_url", "Open URL")

    @allure.step("Login")
    def login(self) -> None:
        try:
            self._check_credentials()
            self.logger.info("Starting login")

            self.click(login_page_locators.TOP_NAV_LOGIN_BUTTON)
            self.enter_text(login_page_locators.EMAIL_INPUT, self.LOGIN_EMAIL)
            self.enter_text(login_page_locators.PASSWORD_INPUT, self.LOGIN_PASSWORD, mask=True)
            self.click(login_page_locators.LOGIN_BUTTON)

            self.assert_element_visible(login_page_locators.LOGGED_IN_AS)  # confirms login worked
            self.logger.info("Login successful")
            self._attach_screenshot("login", "Login successful")

        except Exception:
            self.logger.exception("Login failed")
            self._attach_screenshot("login_failed", "Login failed")
            raise