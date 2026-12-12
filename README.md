# DemoWebShop – QA Automation

## Project Description

This project contains automated UI tests for the Demo Web Shop using Selenium WebDriver, Pytest and the Page Object Model (POM).

## Technologies

- Python
- Selenium WebDriver
- Pytest
- Faker
- pytest-order

## Project Structure

```text
DemoWebShop/
├── models/
│   └── user.py
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── registration_page.py
│   ├── product_page.py
│   └── cart_page.py
├── tests/
│   ├── test_login.py
│   ├── test_registration.py
│   ├── test_add_to_cart.py
│   └── test_remove_from_cart.py
├── conftest.py
├── requirements.txt
└── README.md
```

## Automated Tests

- User Registration
- User Login
- Add Product to Cart
- Remove Product from Cart

## Test Features

- Page Object Model (POM)
- Reusable methods in BasePage
- Explicit waits
- Independent cart tests

## Installation

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest -v
```

## Test Results

All four automated tests passed successfully.