import pytest

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.regression
def test_complete_checkout(driver):

    # Login
    LoginPage(driver).login(
        "standard_user",
        "secret_sauce"
    )

    # Product
    products_page = ProductsPage(driver)
    products_page.add_backpack_to_cart()
    products_page.open_cart()

    # Cart
    cart_page = CartPage(driver)

    assert cart_page.get_item_name() == "Sauce Labs Backpack"

    cart_page.click_checkout()

    # Checkout
    checkout_page = CheckoutPage(driver)

    checkout_page.enter_customer_details(
        "Test",
        "User",
        "12345"
    )

    checkout_page.click_continue()
    checkout_page.finish_order()

    assert checkout_page.get_success_message() == "Thank you for your order!"