import allure
from playwright.sync_api import Page, expect

from config.urls import Urls
from locators.signup_page_locators import SignUpPageLocators as S
from locators.signup_page_locators import SignupAccountLocators as A
from pages.base_page import BasePage
from utils.data_factory import SignupData


class SignupPage(BasePage):
    def __init__(self, page: Page, default_timeout: int = 15000):
        super().__init__(page, default_timeout)

    # ==================================================================
    # Helpers
    # ==================================================================
    def _check(self, selector: str) -> None:
        """Tick a radio button or checkbox (safe to call twice)."""
        self._locator(selector).check()

    # ==================================================================
    # Step 1: "New User Signup!" form on the login page
    # ==================================================================
    @allure.step("Open signup form")
    def open_signup_form(self) -> None:
        self.logger.info("Opening %s", Urls.LOGIN_URL)
        self.page.goto(Urls.LOGIN_URL, wait_until="domcontentloaded")
        self.assert_element_visible(S.SIGNUP_TITTLE)

    @allure.step("Start signup")
    def start_signup(self, name: str, email: str) -> None:
        """Fill and submit the 'New User Signup!' form. It does NOT check the result."""
        self.logger.info("Starting signup with name '%s' and email '%s'", name, email)
        self.enter_text(S.NAME_INPUT, name)
        self.enter_text(S.EMAIL_INPUT, email)
        self.click(S.SIGNUP_BUTTON)

    @allure.step("Verify signup error for an existing email")
    def assert_signup_email_exists_error(self) -> None:
        self.assert_element_visible(S.SIGNUP_ERROR_MESSAGE)
        self.assert_text(S.SIGNUP_ERROR_MESSAGE, S.SIGNUP_ERROR_TEXT)

    @allure.step("Verify user is still on the signup form")
    def assert_still_on_signup_form(self) -> None:
        self.assert_url(Urls.LOGIN_URL)
        self.assert_element_visible(S.SIGNUP_BUTTON)

    @allure.step("Verify signup name is required")
    def assert_signup_name_required(self) -> None:
        assert self._validity(S.NAME_INPUT, "valueMissing"), "Signup name should be required"

    @allure.step("Verify signup email is required")
    def assert_signup_email_required(self) -> None:
        assert self._validity(S.EMAIL_INPUT, "valueMissing"), "Signup email should be required"

    @allure.step("Verify signup email format is rejected")
    def assert_signup_email_format_invalid(self) -> None:
        assert self._validity(S.EMAIL_INPUT, "typeMismatch"), "Signup email format should be invalid"

    # ==================================================================
    # Step 2: account information page
    # ==================================================================
    @allure.step("Verify account information page opened")
    def assert_account_info_page_opened(self) -> None:
        self.assert_url(Urls.SIGNUP_URL)
        self.assert_element_visible(A.ACCOUNT_INFO_TITLE)
        self.assert_text(A.ACCOUNT_INFO_TITLE, A.ACCOUNT_INFO_TITLE_TEXT)

    @allure.step("Verify name and email are prefilled")
    def assert_prefilled_details(self, name: str, email: str) -> None:
        expect(self._locator(A.NAME_INPUT)).to_have_value(name, timeout=self.default_timeout)
        expect(self._locator(A.EMAIL_INPUT)).to_have_value(email, timeout=self.default_timeout)
        expect(self._locator(A.EMAIL_INPUT)).to_be_disabled(timeout=self.default_timeout)

    @allure.step("Fill account information")
    def fill_account_information(self, data: SignupData) -> None:
        """Fill the whole form. It does NOT click Create Account."""
        self.logger.info("Filling account information for '%s'", data.email)

        self._check(A.TITLE_MRS if data.title.lower() == "mrs" else A.TITLE_MR)
        self.enter_text(A.PASSWORD_INPUT, data.password, mask=True)
        self.select_dropdown(A.DAY_SELECT, data.day)
        self.select_dropdown(A.MONTH_SELECT, data.month)
        self.select_dropdown(A.YEAR_SELECT, data.year)
        if data.newsletter:
            self._check(A.NEWSLETTER_CHECKBOX)
        if data.offers:
            self._check(A.OFFERS_CHECKBOX)

        self.enter_text(A.FIRST_NAME_INPUT, data.first_name)
        self.enter_text(A.LAST_NAME_INPUT, data.last_name)
        self.enter_text(A.COMPANY_INPUT, data.company)
        self.enter_text(A.ADDRESS_INPUT, data.address)
        self.enter_text(A.ADDRESS2_INPUT, data.address2)
        self.select_dropdown(A.COUNTRY_SELECT, data.country)
        self.enter_text(A.STATE_INPUT, data.state)
        self.enter_text(A.CITY_INPUT, data.city)
        self.enter_text(A.ZIPCODE_INPUT, data.zipcode)
        self.enter_text(A.MOBILE_INPUT, data.mobile)

    @allure.step("Submit account information")
    def submit_account_form(self) -> None:
        self.click(A.CREATE_ACCOUNT_BUTTON)

    @allure.step("Create account")
    def create_account(self, data: SignupData) -> None:
        """Fill and submit the account form. It does NOT check the result."""
        self.fill_account_information(data)
        self.submit_account_form()

    @allure.step("Verify required fields are marked")
    def assert_required_fields_marked(self) -> None:
        """On an empty form, every required field must report 'value missing'."""
        missing = [f for f in A.REQUIRED_FIELDS if not self._validity(f, "valueMissing")]
        assert not missing, f"These fields should be required but are not: {missing}"

    @allure.step("Verify user is still on the account information page")
    def assert_still_on_account_info_page(self) -> None:
        self.assert_url(Urls.SIGNUP_URL)
        self.assert_element_visible(A.CREATE_ACCOUNT_BUTTON)

    # ==================================================================
    # Step 3: account created
    # ==================================================================
    @allure.step("Verify account created")
    def assert_account_created(self) -> None:
        self.assert_url(Urls.ACCOUNT_CREATED_URL)
        self.assert_text(A.ACCOUNT_CREATED_TITLE, A.ACCOUNT_CREATED_TEXT)
        self.attach_screenshot("Account created")

    @allure.step("Continue after account created")
    def continue_after_account_created(self) -> None:
        self.click(A.CONTINUE_BUTTON)

    @allure.step("Verify logged in as the new user")
    def assert_logged_in_as(self, name: str) -> None:
        self.assert_element_visible(A.TOP_NAV_LOGGED_AS_LOCATOR)
        self.assert_text(A.TOP_NAV_LOGGED_AS_USERNAME, name)

    # ==================================================================
    # Step 4: delete account
    # ==================================================================
    @allure.step("Delete account")
    def delete_account(self) -> None:
        self.click(A.TOP_NAV_DELETE_ACCOUNT_BUTTON)

    @allure.step("Verify account deleted")
    def assert_account_deleted(self) -> None:
        self.assert_url(Urls.ACCOUNT_DELETED_URL)
        self.assert_text(A.ACCOUNT_DELETED_TITLE, A.ACCOUNT_DELETED_TEXT)
        self.attach_screenshot("Account deleted")

    @allure.step("Continue after account deleted")
    def continue_after_account_deleted(self) -> None:
        self.click(A.CONTINUE_BUTTON)

    # ==================================================================
    # Full flows (for tests and fixtures that need a user)
    # ==================================================================
    @allure.step("Register a new user")
    def register_user(self, data: SignupData) -> None:
        """Signup from start to a logged-in user, with a check at each step."""
        self.open_signup_form()
        self.start_signup(data.name, data.email)
        self.assert_account_info_page_opened()
        self.create_account(data)
        self.assert_account_created()
        self.continue_after_account_created()
        self.assert_logged_in_as(data.name)

    # ==================================================================
    # Full flows (for tests and fixtures that need a user)
    # ==================================================================
    @allure.step("Register a new user")
    def register_user(self, data: SignupData) -> None:
        ...  # existing code, unchanged

    @allure.step("Delete the logged-in user")
    def delete_registered_user(self) -> None:
        self.delete_account()
        self.assert_account_deleted()
        self.continue_after_account_deleted()

    # ==================================================================
    # Test cleanup
    # ==================================================================
    def delete_account_if_logged_in(self) -> None:
        """Test cleanup. Deletes the account when a user is logged in. Never raises."""
        try:
            if self._locator(A.TOP_NAV_DELETE_ACCOUNT_BUTTON).is_visible():
                self.delete_registered_user()
        except Exception:
            self.logger.exception("Cleanup could not delete the test account")


    @allure.step("Verify signup form content")
    def signup_form_text_assertion(self) -> None:
        self.assert_url(Urls.LOGIN_URL)
        self.assert_element_visible(S.SIGNUP_TITTLE)
        self.assert_text(S.SIGNUP_TITTLE, S.SIGNUP_TITTLE_TEXT)
        self.assert_placeholder(S.NAME_INPUT, S.NAME_PLACEHOLDER)
        self.assert_placeholder(S.EMAIL_INPUT, S.EMAIL_PLACEHOLDER)
        self.assert_element_visible(S.SIGNUP_BUTTON)

