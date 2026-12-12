from locators.common_locators import CommonLocators


class SignupAccountLocators(CommonLocators):
    """Account information page (/signup), account created and account deleted pages."""

    # ---------- Account information page ----------
    ACCOUNT_INFO_TITLE = "//b[normalize-space(.)='Enter Account Information']"
    ACCOUNT_INFO_TITLE_TEXT = "Enter Account Information"
    TITLE_MR = "#id_gender1"
    TITLE_MRS = "#id_gender2"
    NAME_INPUT = "[data-qa='name']"
    EMAIL_INPUT = "[data-qa='email']"          # prefilled and disabled
    PASSWORD_INPUT = "[data-qa='password']"
    DAY_SELECT = "[data-qa='days']"
    MONTH_SELECT = "[data-qa='months']"
    YEAR_SELECT = "[data-qa='years']"
    NEWSLETTER_CHECKBOX = "#newsletter"
    OFFERS_CHECKBOX = "#optin"

    ADDRESS_INFO_TITLE = "//b[normalize-space(.)='Address Information']"
    FIRST_NAME_INPUT = "[data-qa='first_name']"
    LAST_NAME_INPUT = "[data-qa='last_name']"
    COMPANY_INPUT = "[data-qa='company']"
    ADDRESS_INPUT = "[data-qa='address']"
    ADDRESS2_INPUT = "[data-qa='address2']"
    COUNTRY_SELECT = "[data-qa='country']"
    STATE_INPUT = "[data-qa='state']"
    CITY_INPUT = "[data-qa='city']"
    ZIPCODE_INPUT = "[data-qa='zipcode']"
    MOBILE_INPUT = "[data-qa='mobile_number']"
    CREATE_ACCOUNT_BUTTON = "[data-qa='create-account']"

    # Fields the browser should mark as required  # verify
    REQUIRED_FIELDS = [
        PASSWORD_INPUT, FIRST_NAME_INPUT, LAST_NAME_INPUT, ADDRESS_INPUT,
        STATE_INPUT, CITY_INPUT, ZIPCODE_INPUT, MOBILE_INPUT,
    ]

    # ---------- Account created ----------
    ACCOUNT_CREATED_TITLE = "[data-qa='account-created']"
    ACCOUNT_CREATED_TEXT = "Account Created!"
    CONTINUE_BUTTON = "[data-qa='continue-button']"

    # ---------- Account deleted ----------
    ACCOUNT_DELETED_TITLE = "[data-qa='account-deleted']"
    ACCOUNT_DELETED_TEXT = "Account Deleted!"