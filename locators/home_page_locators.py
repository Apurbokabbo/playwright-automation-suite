from locators.common_locators import CommonLocators


class HomePageLocators(CommonLocators):
    SLIDER = "#slider"
    CATEGORY_SIDEBAR = ".left-sidebar .category-products"
    BRANDS_SIDEBAR = ".brands_products"
    FEATURED_ITEMS_TITLE = "//h2[normalize-space(.)='Features Items']"
    FEATURED_PRODUCT_CARDS = ".features_items .product-image-wrapper"