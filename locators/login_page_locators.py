from locators.common_locators import CommonLocators


class LoginPageLocators(CommonLocators):
    # ---------- Text ----------
    EMAIL_PLACEHOLDER = "Email Address"
    PASSWORD_PLACEHOLDER = "Password"
    LOGIN_TITTLE_TEXT = "Login to your account"
    LOGIN_ERROR_TEXT = "Your email or password is incorrect!"

    # ---------- Selectors ----------
    LOGIN_TITTLE = "//section[@id='form']//h2[normalize-space(.)='Login to your account']"
    EMAIL_INPUT = "[data-qa='login-email']"
    PASSWORD_INPUT = "[data-qa='login-password']"
    LOGIN_BUTTON = "[data-qa='login-button']"

    # ---------- Result checks (verify these in DevTools) ----------
    LOGIN_ERROR_MESSAGE = "form[action='/login'] p"
    LOGGED_IN_AS = "//a[contains(normalize-space(.), 'Logged in as')]"


class SignUpPageLocators(CommonLocators):
    # ---------- Text ----------
    NAME_PLACEHOLDER = "Name"
    SIGNUP_TITTLE_TEXT = "New User Signup!"
    SIGNUP_ERROR_TEXT = "Email Address already exist!"

    # ---------- Selectors ----------
    SIGNUP_TITTLE = "//section[@id='form']//h2[normalize-space(.)='New User Signup!']"
    NAME_INPUT = "[data-qa='signup-name']"
    EMAIL_INPUT = "[data-qa='signup-email']"
    SIGNUP_BUTTON = "[data-qa='signup-button']"

    # ---------- Result checks (verify these in DevTools) ----------
    SIGNUP_ERROR_MESSAGE = "form[action='/signup'] p"
    ACCOUNT_INFO_TITLE = "//h2[normalize-space(.)='Enter Account Information']"