import allure
import pytest

from config.config_reader import ConfigReader
from pages.login_page import LoginPage

VALID_EMAIL = ConfigReader.get_env_value("LOGIN_EMAIL", "")
VALID_PASSWORD = ConfigReader.get_env_value("LOGIN_PASSWORD", "")

requires_credentials = pytest.mark.skipif(
    not (VALID_EMAIL and VALID_PASSWORD),
    reason="LOGIN_EMAIL / LOGIN_PASSWORD missing in .env",
)

# The "password is case sensitive" case only makes sense if upper-casing changes the password
password_has_letters = pytest.mark.skipif(
    VALID_PASSWORD.upper() == VALID_PASSWORD,
    reason="Password has no lower-case letters, so upper-casing it changes nothing",
)


@pytest.fixture
def login_page(page):
    """A fresh browser page, already on the login page. Every test starts here."""
    login = LoginPage(page)
    login.open_login_page()
    return login


@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.regression  # every test in this class belongs to regression
class TestLogin:

    # ==================================================================
    # Page appearance
    # ==================================================================
    @pytest.mark.smoke
    @pytest.mark.positive
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Login page shows all expected elements")
    def test_login_page_appears(self, login_page):
        login_page.login_page_text_assertion()

    @pytest.mark.positive
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Login page opens directly by URL")
    def test_login_page_opens_by_direct_url(self, page):
        login = LoginPage(page)
        login.open_login_page_directly()
        login.login_page_text_assertion()

    # ==================================================================
    # Valid login and logout
    # ==================================================================
    @pytest.mark.smoke
    @pytest.mark.positive
    @requires_credentials
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Login with valid credentials")
    def test_login_with_valid_credentials(self, login_page):
        login_page.login_with_valid_user()

    @pytest.mark.positive
    @requires_credentials
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("User stays logged in after page refresh")
    def test_login_persists_after_refresh(self, login_page):
        login_page.login_with_valid_user()
        login_page.reload_page()
        login_page.assert_login_success()

    @pytest.mark.smoke
    @pytest.mark.positive
    @requires_credentials
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Logout returns to the login page")
    def test_logout_returns_to_login_page(self, login_page):
        login_page.login_with_valid_user()
        login_page.logout()
        login_page.assert_logged_out()

    # ==================================================================
    # Wrong credentials
    # ==================================================================
    @pytest.mark.negative
    @requires_credentials
    @pytest.mark.parametrize(
        "email, password",
        [
            pytest.param(VALID_EMAIL, "wrong_password_1",
                         id="wrong-password", marks=pytest.mark.smoke),
            pytest.param("nobody_xyz_12345@example.com", "Test@1234",
                         id="unregistered-email"),
            pytest.param(VALID_EMAIL, VALID_PASSWORD.upper(),
                         id="password-is-case-sensitive", marks=password_has_letters),
        ],
    )
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Login fails with wrong credentials")
    def test_login_with_wrong_credentials(self, login_page, email, password):
        login_page.submit_login(email, password)
        login_page.assert_login_error()
        login_page.assert_still_on_login_page()

    # ==================================================================
    # Empty and badly formatted fields
    # ==================================================================
    @pytest.mark.negative
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Login is blocked when the email is empty")
    def test_login_with_empty_email(self, login_page):
        login_page.submit_login("", "Test@1234")
        login_page.assert_email_required()
        login_page.assert_still_on_login_page()

    @pytest.mark.negative
    @requires_credentials
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Login is blocked when the password is empty")
    def test_login_with_empty_password(self, login_page):
        login_page.submit_login(VALID_EMAIL, "")
        login_page.assert_password_required()
        login_page.assert_still_on_login_page()

    @pytest.mark.negative
    @pytest.mark.parametrize(
        "bad_email",
        [
            pytest.param("not-an-email", id="no-at-sign"),
            pytest.param("user@", id="missing-domain"),
            pytest.param("@example.com", id="missing-name"),
            pytest.param("' OR '1'='1", id="sql-injection-style"),
        ],
    )
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Login is blocked for a badly formatted email")
    def test_login_with_bad_email_format(self, login_page, bad_email):
        login_page.submit_login(bad_email, "Test@1234")
        login_page.assert_email_format_invalid()
        login_page.assert_still_on_login_page()