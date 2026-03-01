from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self,driver):
       self.driver = driver
    def add_item(self,item_name):
        product_id = item_name.lower().replace(" ", "-")
        self.driver.find_element(By.ID, f"add-to-cart-{product_id}").click()
    def get_cart_count(self):
       badge_text = self.driver.find_element(By.XPATH, "//div[@id='shopping_cart_container']/a/span").text
       import re
       match = re.search(r"\d+", badge_text)
       return int(match.group()) if match else 0
    def is_removable_button_visible(self,item_name):
        product_id = item_name.lower().replace(" ", "-")
        try: self.driver.find_element(By.ID, f"remove-{product_id}")
        except: return False
        return True 