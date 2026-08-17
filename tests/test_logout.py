import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.mark.smoke
def test_logout(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    ProductsPage(driver).logout()

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "login-button"))
    )

    assert driver.find_element(
        By.ID,
        "login-button"
    ).is_displayed()