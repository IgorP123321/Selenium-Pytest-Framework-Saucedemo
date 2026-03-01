import pytest  # do fixture i testów Pytest
import re      # do operacji na tekście i liczbach 
from selenium.webdriver.common.by import By  # do znajdowania elementów w InventoryPage
from pages.inventory_page import InventoryPage  # Twój framework POM do testów koszyka

def test_cart_count(login_add_cart):
    driver = login_add_cart
    inventory_page = InventoryPage(driver)
    inventory_page.add_item("Sauce Labs Backpack")
    assert inventory_page.get_cart_count() == 1
def test_remove_button_visibility(login_add_cart):
    driver = login_add_cart
    inventorypage = InventoryPage(driver)
    inventorypage.add_item("Sauce Labs Backpack")
    assert inventorypage.is_removable_button_visible("Sauce Labs Backpack")
 
