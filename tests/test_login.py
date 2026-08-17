import pytest

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)

    login_page.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url


@pytest.mark.parametrize("username, password", [
    ("invalid_user", "secret_sauce"),
    ("standard_user", "wrong_password")
])
def test_invalid_login(driver, username, password):
    login_page = LoginPage(driver)

    login_page.login(username, password)

    assert login_page.get_error_message() != ""