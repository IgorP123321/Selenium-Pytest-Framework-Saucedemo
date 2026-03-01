from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self,driver):
        self.driver = driver
    def open_url(self,url):
        self.driver.get(url)
    def find(self,by,locator):
       element = self.driver.find_element(by,locator)
       return element
    def click(self,by,locator):
       element = self.find(by,locator)
       element.click()
    def type(self, by, locator, text):
        element = self.find(by,locator)
        element.send_keys(text)

        
