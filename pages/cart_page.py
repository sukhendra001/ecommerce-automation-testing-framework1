from selenium.webdriver.common.by import By


class CartPage:

    checkout_button = (By.ID, "checkout")
    cart_item = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver

    def get_item_name(self):
        return self.driver.find_element(*self.cart_item).text

    def click_checkout(self):
        self.driver.find_element(*self.checkout_button).click()