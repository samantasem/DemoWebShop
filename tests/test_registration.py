from pages.registration_page import RegistrationPage
import pytest

@pytest.mark.order(1)
def test_registration(driver, user):
    registration_page = RegistrationPage(driver)

    driver.get("https://demowebshop.tricentis.com/register")

    registration_page.register(user)

    assert "Your registration completed" in driver.page_source