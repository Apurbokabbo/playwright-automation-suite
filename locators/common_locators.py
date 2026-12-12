class CommonLocators:
    # ---------- Top navigation (shown only when logged out) ----------
    TOP_NAV_LOGIN_BUTTON = "//header[@id='header']//a[normalize-space(.)='Signup / Login']"

    # ---------- Top navigation (shown only when logged in) ----------
    TOP_NAV_LOG_OUT_BUTTON = "//header[@id='header']//a[normalize-space(.)='Logout']"
    TOP_NAV_DELETE_ACCOUNT_BUTTON = "//header[@id='header']//a[normalize-space(.)='Delete Account']"
    TOP_NAV_LOGGED_AS_LOCATOR = "//header[@id='header']//a[contains(normalize-space(.), 'Logged in as')]"
    TOP_NAV_LOGGED_AS_USERNAME = "//header[@id='header']//a[contains(normalize-space(.), 'Logged in as')]/b"

    # ---------- Top navigation (always shown) ----------
    TOP_NAV_LOGO_LOCATOR = "//header[@id='header']//img"
    TOP_NAV_HOME_BUTTON = "//header[@id='header']//a[normalize-space(.)='Home']"
    TOP_NAV_PRODUCTS_BUTTON = "//header[@id='header']//a[normalize-space(.)='Products']"
    TOP_NAV_CART_BUTTON = "//header[@id='header']//a[normalize-space(.)='Cart']"
    TOP_NAV_TEST_CASES_BUTTON = "//header[@id='header']//a[normalize-space(.)='Test Cases']"
    TOP_NAV_API_TESTING_BUTTON = "//header[@id='header']//a[normalize-space(.)='API Testing']"
    TOP_NAV_VIDEO_TUTORIALS_BUTTON = "//header[@id='header']//a[normalize-space(.)='Video Tutorials']"
    TOP_NAV_CONTACT_US_BUTTON = "//header[@id='header']//a[normalize-space(.)='Contact us']"


    # ---------- Footer subscription ----------
    FOOTER_SUBSCRIPTION_TITLE = "//h2[normalize-space(.)='Subscription']"
    SUBSCRIBE_EMAIL_INPUT = "#susbscribe_email"     # the id really is spelled "susbscribe"
    SUBSCRIBE_BUTTON = "#subscribe"
    SUBSCRIBE_SUCCESS = "#success-subscribe"
    SCROLL_UP_BUTTON = "#scrollUp"