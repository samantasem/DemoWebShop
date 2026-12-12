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
│   └── registration_page.py
├── tests/
│   ├── test_login.py
│   └── test_registration.py
├── conftest.py
├── requirements.txt
└── README.md
```

## Automated Tests
- User Registration
- User Login
- Verification of successful registration
- Verification of successful login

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
Both registration and login tests passed successfully.