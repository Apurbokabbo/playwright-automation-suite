from config.setting import BASE_URL


class Urls:
    BASE_URL = BASE_URL
    LOGIN_URL = f"{BASE_URL}/login"
    SIGNUP_URL = f"{BASE_URL}/signup"
    ACCOUNT_CREATED_URL = f"{BASE_URL}/account_created"
    ACCOUNT_DELETED_URL = f"{BASE_URL}/delete_account"
    PRODUCT_URL = f"{BASE_URL}/products"
    CART_URL = f"{BASE_URL}/view_cart"
    CHECKOUT_URL = f"{BASE_URL}/checkout"
    PAYMENT_URL = f"{BASE_URL}/payment"
    TEST_CASES_URL = f"{BASE_URL}/test_cases"
    API_TESTING_URL = f"{BASE_URL}/api_list"
    CONTACT_US_URL = f"{BASE_URL}/contact_us"