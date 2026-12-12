from locators.common_locators import CommonLocators


class ProductsPageLocators(CommonLocators):
    ALL_PRODUCTS_TITLE = "//h2[contains(@class,'title')][normalize-space(.)='All Products']"
    SEARCHED_PRODUCTS_TITLE = "//h2[contains(@class,'title')][normalize-space(.)='Searched Products']"
    SEARCH_INPUT = "#search_product"
    SEARCH_BUTTON = "#submit_search"
    PRODUCT_CARDS = ".features_items .product-image-wrapper"
    PRODUCT_NAMES = ".features_items .productinfo p"

    # Cart popup after "Add to cart"
    CART_MODAL = "#cartModal"
    CONTINUE_SHOPPING_BUTTON = "#cartModal .close-modal"
    VIEW_CART_LINK = "#cartModal a[href='/view_cart']"

    # Product details page
    DETAIL_NAME = ".product-information h2"
    DETAIL_PRICE = ".product-information span span"
    DETAIL_QUANTITY_INPUT = "#quantity"
    DETAIL_ADD_TO_CART_BUTTON = "button.cart"
    REVIEW_NAME_INPUT = "#name"
    REVIEW_EMAIL_INPUT = "#email"
    REVIEW_TEXT_INPUT = "#review"
    REVIEW_SUBMIT_BUTTON = "#button-review"
    REVIEW_SUCCESS = "#review-section .alert-success"

    @staticmethod
    def view_product_link(product_id: int) -> str:
        return f"a[href='/product_details/{product_id}']"

    @staticmethod
    def add_to_cart_button(product_id: int) -> str:  # verify
        return f"a.add-to-cart[data-product-id='{product_id}']"