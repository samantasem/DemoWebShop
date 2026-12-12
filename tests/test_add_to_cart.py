from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_add_to_cart(driver):
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    driver.get(product_page.URL)
    product_page.add_to_cart()

    driver.get(cart_page.URL)

    assert cart_page.get_product_name() == "14.1-inch Laptop"