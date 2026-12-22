import allure
import pytest

from config.config_reader import ConfigReader
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.data_factory import build_signup_data, random_email

EXISTING_EMAIL = ConfigReader.get_env_value("LOGIN_EMAIL", "")

requires_existing_account = pytest.mark.skipif(
    not EXISTING_EMAIL,
    reason="LOGIN_EMAIL missing in .env (needed as an already registered email)",
)


@pytest.fixture
def signup_page(page, request):
    """A fresh browser page on the signup form. Test accounts are deleted afterwards."""
    signup = SignupPage(page)
    signup.open_signup_form()
    yield signup

    # Take the failure evidence BEFORE cleanup changes the page
    rep = getattr(request.node, "rep_call", None)
    if rep is not None and rep.failed:
        signup.attach_screenshot("State before cleanup")
    signup.delete_account_if_logged_in()


@allure.epic("Authentication")
@allure.feature("Signup")
@pytest.mark.regression  # every test in this class belongs to regression
class TestSignup:

    # ==================================================================
    # Page appearance
    # ==================================================================
    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Signup form shows all expected elements")
    def test_signup_form_appears(self, signup_page):
        signup_page.signup_form_text_assertion()

    # ==================================================================
    # Successful signup
    # ==================================================================
    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Register a new user and delete the account")
    def test_register_new_user_full_flow(self, signup_page):
        data = build_signup_data()
        signup_page.register_user(data)
        signup_page.delete_registered_user()

    @pytest.mark.positive
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Account information page opens with name and email prefilled")
    def test_account_info_page_is_prefilled(self, signup_page):
        data = build_signup_data()
        signup_page.start_signup(data.name, data.email)
        signup_page.assert_account_info_page_opened()
        signup_page.assert_prefilled_details(data.name, data.email)

    @pytest.mark.positive
    @pytest.mark.parametrize(
        "title, newsletter, offers",
        [
            pytest.param("Mr", True, True, id="mr-with-newsletter"),
            pytest.param("Mrs", False, False, id="mrs-without-newsletter"),
        ],
    )
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Register with different title and subscription options")
    def test_register_with_title_and_subscription_options(self, signup_page, title, newsletter, offers):
        data = build_signup_data(title=title, newsletter=newsletter, offers=offers)
        signup_page.register_user(data)

    @pytest.mark.positive
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("A new user can log out and log in again")
    def test_new_user_can_login_again(self, signup_page):
        data = build_signup_data()
        signup_page.register_user(data)

        login = LoginPage(signup_page.page)
        login.logout()
        login.assert_logged_out()
        login.login(data.email, data.password)
        login.assert_logged_in_username(data.name)

        signup_page.delete_registered_user()

    # ==================================================================
    # Signup box: wrong input
    # ==================================================================
    @pytest.mark.smoke
    @pytest.mark.negative
    @requires_existing_account
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Signup is rejected for an already registered email")
    def test_signup_with_existing_email(self, signup_page):
        signup_page.start_signup("Any Name", EXISTING_EMAIL)
        signup_page.assert_signup_email_exists_error()
        signup_page.assert_still_on_signup_form()

    @pytest.mark.negative
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Signup is blocked when the name is empty")
    def test_signup_with_empty_name(self, signup_page):
        signup_page.start_signup("", random_email())
        signup_page.assert_signup_name_required()
        signup_page.assert_still_on_signup_form()

    @pytest.mark.negative
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Signup is blocked when the email is empty")
    def test_signup_with_empty_email(self, signup_page):
        signup_page.start_signup("Test User", "")
        signup_page.assert_signup_email_required()
        signup_page.assert_still_on_signup_form()

    @pytest.mark.negative
    @pytest.mark.parametrize(
        "bad_email",
        [
            pytest.param("not-an-email", id="no-at-sign"),
            pytest.param("user@", id="missing-domain"),
            pytest.param("@example.com", id="missing-name"),
        ],
    )
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Signup is blocked for a badly formatted email")
    def test_signup_with_bad_email_format(self, signup_page, bad_email):
        signup_page.start_signup("Test User", bad_email)
        signup_page.assert_signup_email_format_invalid()
        signup_page.assert_still_on_signup_form()

    @pytest.mark.negative
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("The same email cannot be registered twice")
    def test_signup_with_email_just_registered(self, signup_page):
        data = build_signup_data()
        signup_page.register_user(data)

        # Log out, then try to sign up again with the same email
        login = LoginPage(signup_page.page)
        login.logout()
        signup_page.open_signup_form()
        signup_page.start_signup("Another Name", data.email)
        signup_page.assert_signup_email_exists_error()

        # Clean up: log back in so the account can be deleted
        login.open_login_page_directly()
        login.login(data.email, data.password)
        signup_page.delete_registered_user()

    # ==================================================================
    # Account information form: wrong input
    # ==================================================================
    @pytest.mark.negative
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Required fields are marked and an empty form is blocked")
    def test_empty_account_form_is_blocked(self, signup_page):
        signup_page.start_signup("Test User", random_email())
        signup_page.assert_account_info_page_opened()
        signup_page.assert_required_fields_marked()
        signup_page.submit_account_form()
        signup_page.assert_still_on_account_info_page()

    @pytest.mark.negative
    @pytest.mark.parametrize(
        "missing_field",
        [
            "password", "first_name", "last_name", "address",
            "state", "city", "zipcode", "mobile",
        ],
    )
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Account is not created when one required field is empty")
    def test_account_form_with_one_empty_field(self, signup_page, missing_field):
        data = build_signup_data(**{missing_field: ""})
        signup_page.start_signup(data.name, data.email)
        signup_page.assert_account_info_page_opened()
        signup_page.create_account(data)
        signup_page.assert_still_on_account_info_page()