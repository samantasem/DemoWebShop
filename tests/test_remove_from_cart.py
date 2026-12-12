from pages.product_page import ProductPage
from pages.cart_page import CartPage
from selenium.webdriver.support import expected_conditions as EC

def test_remove_from_cart(driver):
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    # Добавляем товар в корзину
    driver.get(product_page.URL)
    product_page.add_to_cart()

    # Открываем корзину
    driver.get(cart_page.URL)

    # Проверяем, что товар есть в корзине
    assert cart_page.get_product_name() == "14.1-inch Laptop"

    # Удаляем товар
    cart_page.remove_product()
    assert cart_page.is_product_removed()
