from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegistrationPage(BasePage):

    GENDER_FEMALE = (By.ID, "gender-female")
    FIRST_NAME = (By.ID, "FirstName")
    LAST_NAME = (By.ID, "LastName")
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    CONFIRM_PASSWORD = (By.ID, "ConfirmPassword")
    REGISTER_BUTTON = (By.ID, "register-button")

    def register(self, user):
        self.click(self.GENDER_FEMALE)
        self.fill(self.FIRST_NAME, user.first_name)
        self.fill(self.LAST_NAME, user.last_name)
        self.fill(self.EMAIL, user.email)
        self.fill(self.PASSWORD, user.password)
        self.fill(self.CONFIRM_PASSWORD, user.password)
        self.click(self.REGISTER_BUTTON)