from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:

    add_backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
    cart = (By.CLASS_NAME, "shopping_cart_link")
    products_title = (By.CLASS_NAME, "title")
    menu_button = (By.ID, "react-burger-menu-btn")
    logout_link = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_backpack_to_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.add_backpack)
        ).click()

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.cart)
        ).click()

    def get_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.products_title)
        ).text

    def logout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.menu_button)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.logout_link)
        ).click()