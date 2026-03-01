import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()
@pytest.fixture
def login_add_cart(driver):
    login_Page = LoginPage(driver)
    login_Page.login("standard_user","secret_sauce")
    return driver
    
