import pytest

from pages.login_page import LoginPage
from pages.products_page import ProductsPage


@pytest.mark.smoke
def test_products_page(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products_page = ProductsPage(driver)

    assert products_page.get_title() == "Products"


def test_add_product_to_cart(driver):

    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    products_page = ProductsPage(driver)

    products_page.add_backpack_to_cart()
    products_page.open_cart()

    assert "cart.html" in driver.current_url