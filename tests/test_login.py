from pages.login_page import LoginPage
import pytest

@pytest.mark.order(2)
def test_login(driver, user):
    login_page = LoginPage(driver)
    driver.get("https://demowebshop.tricentis.com/login")
    login_page.login(user.email, user.password)

    assert "Log out" in driver.page_source