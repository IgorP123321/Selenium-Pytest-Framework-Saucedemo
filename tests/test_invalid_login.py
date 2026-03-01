from pages.login_page import LoginPage
import pytest
@pytest.mark.parametrize("username,password,expected_error", [
    ("standard_user", "wrong_password","Epic sadface: Username and password do not match any user in this service"),
    ("locked_out_user", "secret_sauce","Epic sadface: Sorry, this user has been locked out."),
    ("Mark","Lizak","Epic sadface: Username and password do not match any user in this service"),
    ("John","Derre","Epic sadface: Username and password do not match any user in this service"),
])
def test_get_error_message(driver,username,password,expected_error):
    login_page = LoginPage(driver)
    login_page.login(username,password)
    assert expected_error in login_page.get_error_message()