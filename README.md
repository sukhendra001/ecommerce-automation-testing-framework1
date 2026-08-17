# E-Commerce Test Automation Framework


A UI test automation framework for an e-commerce web application built using Python, Selenium WebDriver, and Pytest.


## Tech Stack


- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- pytest-html
- Git/GitHub


## Application


SauceDemo


https://www.saucedemo.com/


## Features


- Login validation
- Invalid login validation
- Product verification
- Add product to cart
- Cart verification
- End-to-end checkout
- Logout validation
- Pytest fixtures
- Page Object Model
- Parametrized tests
- Smoke and regression markers
- Explicit waits
- HTML test reporting


## Project Structure


```text
Ecommerce-Test-Automation-Framework/
│
├── pages/
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_products.py
│   ├── test_checkout.py
│   └── test_logout.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
Installation

Clone the repository and create a virtual environment:

python -m venv .venv

Activate the virtual environment and install dependencies:

python -m pip install -r requirements.txt
Run Tests

Run all tests:

python -m pytest -v

Run smoke tests:

python -m pytest -m smoke -v

Run regression tests:

python -m pytest -m regression -v
HTML Report

Generate an HTML test report:

python -m pytest -v --html=report.html
Test Results

The framework currently contains 7 automated test cases covering login, products, cart, checkout, and logout.