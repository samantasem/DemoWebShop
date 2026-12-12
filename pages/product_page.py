from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class ProductPage(BasePage):

    URL = "https://demowebshop.tricentis.com/141-inch-laptop"

    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-button-31")


    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

        self.wait.until(
            EC.visibility_of_element_located((By.ID, "bar-notification"))
        )