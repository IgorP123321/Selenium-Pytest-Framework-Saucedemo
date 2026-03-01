from pages.login_page import LoginPage
import pytest
@pytest.mark.parametrize("username,password", [
    ("standard_user","secret_sauce"),
    ("problem_user","secret_sauce"),
    ("performance_glitch_user","secret_sauce"),
    ("error_user","secret_sauce"),
    ("visual_user","secret_sauce"),   
])

def test_valid_login(driver,username,password):
    login_page = LoginPage(driver)
    login_page.login(username,password)
    assert "/inventory" in driver.current_url