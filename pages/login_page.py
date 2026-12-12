import allure

from config.config_reader import ConfigReader
from config.setting import BASE_URL
from config.urls import Urls
from locators.login_page_locators import LoginPageLocators as L
from locators.login_page_locators import SignUpPageLocators as S
from pages.base_page import BasePage
from utils.helper import take_screenshot


class LoginPage(BasePage):
    LOGIN_EMAIL = ConfigReader.get_env_value("LOGIN_EMAIL", "")
    LOGIN_PASSWORD = ConfigReader.get_env_value("LOGIN_PASSWORD", "")

    # ==================================================================
    # Helpers
    # ==================================================================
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

    def _validity(self, selector: str, flag: str) -> bool:
        """Read a browser validation flag (valueMissing, typeMismatch) of an input."""
        return bool(self.page.locator(selector).evaluate(f"el => el.validity.{flag}"))

    # ==================================================================
    # Navigation
    # ==================================================================
    @allure.step("Open home page")
    def open_home_page(self) -> None:
        self.logger.info("Opening %s", BASE_URL)
        self.page.goto(BASE_URL, wait_until="domcontentloaded")

    @allure.step("Open Login Page")
    def open_login_page(self) -> None:
        self.open_home_page()
        self.click(L.TOP_NAV_LOGIN_BUTTON)
        self.assert_url(Urls.LOGIN_URL)
        self.logger.info("Login page loaded properly")

    @allure.step("Open Login Page directly by URL")
    def open_login_page_directly(self) -> None:
        self.logger.info("Opening %s", Urls.LOGIN_URL)
        self.page.goto(Urls.LOGIN_URL, wait_until="domcontentloaded")

    # ==================================================================
    # Page content
    # ==================================================================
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

        self.logger.info("Login page text assertion passed")

    # ==================================================================
    # Login: actions
    # ==================================================================
    @allure.step("Submit login form")
    def submit_login(self, user_email: str, user_password: str) -> None:
        """Fill and submit the login form. Does NOT check the result,
        so the same method serves positive and negative tests."""
        self.logger.info(f"Submitting login form with email '{user_email}'")
        self.enter_text(L.EMAIL_INPUT, user_email)
        self.enter_text(L.PASSWORD_INPUT, user_password, mask=True)
        self.click(L.LOGIN_BUTTON)

    @allure.step("Login")
    def login(self, user_email: str, user_password: str) -> None:
        """Full successful login. Use it in fixtures and in positive tests."""
        try:
            self.logger.info("Starting login")
            self.assert_element_visible(L.LOGIN_TITTLE)
            self.submit_login(user_email, user_password)
            self.assert_login_success()
            self.logger.info("Login successful")
            self._attach_screenshot("login", "Login successful")
        except Exception:
            self.logger.exception("Login failed")
            self._attach_screenshot("login_failed", "Login failed")
            raise

    @allure.step("Login with the valid user from .env")
    def login_with_valid_user(self) -> None:
        self.login(self.LOGIN_EMAIL, self.LOGIN_PASSWORD)

    # ==================================================================
    # Login: assertions
    # ==================================================================
    @allure.step("Verify login success")
    def assert_login_success(self) -> None:
        self.assert_element_visible(L.LOGGED_IN_AS)
        self.assert_element_visible(L.TOP_NAV_LOG_OUT_BUTTON)

    @allure.step("Verify logged in username")
    def assert_logged_in_username(self, expected_name: str) -> None:
        self.assert_text(L.TOP_NAV_LOGGED_AS_USERNAME, expected_name)

    @allure.step("Verify login error message")
    def assert_login_error(self, expected: str = L.LOGIN_ERROR_TEXT) -> None:
        self.assert_element_visible(L.LOGIN_ERROR_MESSAGE)
        self.assert_text(L.LOGIN_ERROR_MESSAGE, expected)

    @allure.step("Verify user is still on the login page")
    def assert_still_on_login_page(self) -> None:
        self.assert_url(Urls.LOGIN_URL)
        self.assert_element_visible(L.LOGIN_BUTTON)
        self.assert_element_not_visible(L.TOP_NAV_LOG_OUT_BUTTON)

    # ==================================================================
    # Login: browser validation (empty or badly formatted fields)
    # ==================================================================
    @allure.step("Verify email field is required")
    def assert_email_required(self) -> None:
        assert self._validity(L.EMAIL_INPUT, "valueMissing"), "Email field should be required"

    @allure.step("Verify password field is required")
    def assert_password_required(self) -> None:
        assert self._validity(L.PASSWORD_INPUT, "valueMissing"), "Password field should be required"

    @allure.step("Verify email format is rejected")
    def assert_email_format_invalid(self) -> None:
        assert self._validity(L.EMAIL_INPUT, "typeMismatch"), "Email format should be invalid"

    # ==================================================================
    # Logout
    # ==================================================================
    @allure.step("Logout")
    def logout(self) -> None:
        self.click(L.TOP_NAV_LOG_OUT_BUTTON)
        self.logger.info("Logout clicked")

    @allure.step("Verify user is logged out")
    def assert_logged_out(self) -> None:
        self.assert_url(Urls.LOGIN_URL)
        self.assert_element_visible(L.TOP_NAV_LOGIN_BUTTON)
        self.assert_element_not_visible(L.TOP_NAV_LOG_OUT_BUTTON)

    # ==================================================================
    # Signup form (starts on the login page)
    # ==================================================================
    @allure.step("Start signup")
    def start_signup(self, name: str, email: str) -> None:
        """Fill and submit the 'New User Signup!' form. Does NOT check the result."""
        self.logger.info(f"Starting signup with name '{name}' and email '{email}'")
        self.enter_text(S.NAME_INPUT, name)
        self.enter_text(S.EMAIL_INPUT, email)
        self.click(S.SIGNUP_BUTTON)

    @allure.step("Verify signup form moved to account information")
    def assert_signup_account_info_opened(self) -> None:
        self.assert_url(Urls.SIGNUP_URL)
        self.assert_element_visible(S.ACCOUNT_INFO_TITLE)

    @allure.step("Verify signup error for an existing email")
    def assert_signup_email_exists_error(self) -> None:
        self.assert_element_visible(S.SIGNUP_ERROR_MESSAGE)
        self.assert_text(S.SIGNUP_ERROR_MESSAGE, S.SIGNUP_ERROR_TEXT)