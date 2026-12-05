import allure
from config.config_reader import ConfigReader
from config.setting import BASE_URL
from locators.login_page_locators import LoginPageLocators as L
from locators.login_page_locators import SignUpPageLocators as S
from pages.base_page import BasePage
from utils.helper import take_screenshot
from config.urls import Urls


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


    # ---------- Actions ----------
    @allure.step("Open Login Page")
    def open_login_page(self) -> None:
        self.logger.info("Opening %s", BASE_URL)
        self.page.goto(BASE_URL, wait_until="domcontentloaded")
        self.click(L.TOP_NAV_LOGIN_BUTTON)
        self.logger.info("Login page loaded properly")

    @allure.step("Login Page Text Assertion")
    def login_page_text_assertion(self) -> None:
        self.logger.info("Login page text assertion")

        # URL
        self.assert_url(Urls.LOGIN_URL)

        # Login section
        self.assert_element_visible(L.LOGIN_TITTLE)
        self.assert_text(L.LOGIN_TITTLE, L.LOGIN_TITTLE_TEXT)
        self.assert_placeholder(L.EMAIL_INPUT, L.EMAIL_PLACEHOLDER)
        self.assert_placeholder(L.PASSWORD_INPUT, L.PASSWORD_PLACEHOLDER)
        self.assert_element_visible(L.LOGIN_BUTTON)

        # Signup section
        self.assert_element_visible(S.SIGNUP_TITTLE)
        self.assert_text(S.SIGNUP_TITTLE, S.SIGNUP_TITTLE_TEXT)
        self.assert_placeholder(S.NAME_INPUT, S.NAME_PLACEHOLDER)
        self.assert_placeholder(S.EMAIL_INPUT, L.EMAIL_PLACEHOLDER)  # signup email uses the same placeholder text
        self.assert_element_visible(S.SIGNUP_BUTTON)

        self.logger.info("Login page loaded properly")


    @allure.step("Login")
    def login(self , user_email , user_password) -> None:
        try:

            self.logger.info(f"Login with email {user_email}")
            self.logger.info("Starting login")

            self.is_visible(L.LOGIN_TITTLE)
            self.enter_text(L.EMAIL_INPUT, user_email)
            self.enter_text(L.PASSWORD_INPUT, user_password, mask=True)
            self.click(L.LOGIN_BUTTON)


            self.assert_element_visible(L.LOGGED_IN_AS)  # proves the login worked
            self.assert_element_visible(L.TOP_NAV_LOG_OUT_BUTTON)
            self.logger.info("Login successful")
            self._attach_screenshot("login", "Login successful")

        except Exception:
            self.logger.exception("Login failed")
            self._attach_screenshot("login_failed", "Login failed")
            raise