from locators.common_locators import CommonLocators


class CheckoutPageLocators(CommonLocators):
    # ---------- Checkout ----------
    DELIVERY_ADDRESS = "#address_delivery"
    BILLING_ADDRESS = "#address_invoice"
    ORDER_REVIEW_TABLE = "#cart_info"
    COMMENT_TEXTAREA = "textarea[name='message']"
    PLACE_ORDER_BUTTON = "a[href='/payment']"

    # ---------- Payment ----------
    NAME_ON_CARD_INPUT = "[data-qa='name-on-card']"
    CARD_NUMBER_INPUT = "[data-qa='card-number']"
    CVC_INPUT = "[data-qa='cvc']"
    EXPIRY_MONTH_INPUT = "[data-qa='expiry-month']"
    EXPIRY_YEAR_INPUT = "[data-qa='expiry-year']"
    PAY_BUTTON = "[data-qa='pay-button']"

    # ---------- Order placed ----------
    ORDER_PLACED_TITLE = "[data-qa='order-placed']"
    ORDER_PLACED_TEXT = "Order Placed!"
    DOWNLOAD_INVOICE_BUTTON = "a[href^='/download_invoice']"
    CONTINUE_BUTTON = "[data-qa='continue-button']"