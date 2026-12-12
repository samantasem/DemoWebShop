from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CartPage(BasePage):

    URL = "https://demowebshop.tricentis.com/cart"

    PRODUCT_NAME = (By.CLASS_NAME, "product-name")
    REMOVE_CHECKBOX = (By.NAME, "removefromcart")
    UPDATE_CART_BUTTON = (By.NAME, "updatecart")

    def get_product_name(self):
        return self.find(self.PRODUCT_NAME).text

    def remove_product(self):
        self.click(self.REMOVE_CHECKBOX)
        self.click(self.UPDATE_CART_BUTTON)

    def is_product_removed(self):
        return self.wait.until(
            EC.invisibility_of_element_located(self.PRODUCT_NAME)
        )