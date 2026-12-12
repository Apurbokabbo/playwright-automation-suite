from locators.common_locators import CommonLocators


class CartPageLocators(CommonLocators):
    CART_TABLE = "#cart_info_table"
    CART_ROWS = "#cart_info_table tbody tr"
    EMPTY_CART_MESSAGE = "#empty_cart"
    PROCEED_TO_CHECKOUT_BUTTON = "a.check_out"

    # Popup when a logged-out user presses "Proceed To Checkout"
    CHECKOUT_MODAL = "#checkoutModal"
    CHECKOUT_MODAL_LOGIN_LINK = "#checkoutModal a[href='/login']"

    @staticmethod
    def row(product_id: int) -> str:  # verify
        return f"#product-{product_id}"

    @staticmethod
    def row_name(product_id: int) -> str:
        return f"#product-{product_id} .cart_description h4 a"

    @staticmethod
    def row_price(product_id: int) -> str:
        return f"#product-{product_id} .cart_price p"

    @staticmethod
    def row_quantity(product_id: int) -> str:
        return f"#product-{product_id} .cart_quantity button"

    @staticmethod
    def row_total(product_id: int) -> str:
        return f"#product-{product_id} .cart_total_price"

    @staticmethod
    def row_delete(product_id: int) -> str:
        return f"#product-{product_id} a.cart_quantity_delete"