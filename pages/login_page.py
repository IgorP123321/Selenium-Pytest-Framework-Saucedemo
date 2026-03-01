from selenium.webdriver.common.by import By
from pages.base_page import BasePage
class LoginPage(BasePage):
    Username = (By.ID, "user-name")
    Password = (By.ID, "password")
    Login_Button =(By.ID, 'login-button')
    def login(self,Username,Password):
        self.type(*self.Username, Username)
        self.type(*self.Password, Password)
        self.click(*self.Login_Button)
    def get_error_message(self):
        return self.driver.find_element(By.CSS_SELECTOR,"div.error-message-container h3").text