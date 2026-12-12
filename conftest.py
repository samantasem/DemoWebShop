import pytest
from selenium import webdriver
from models.user import User


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield driver

    driver.quit()

@pytest.fixture(scope="session")
def user():
    return User()