# SauceDemo E-Commerce Web Application Automation Testing

## 1. Project Overview

This project focuses on automating the functional testing of the SauceDemo E-Commerce Web Application using Selenium WebDriver with Python and PyTest.

The automation framework is designed using the Page Object Model (POM) design pattern to improve code reusability, readability, scalability and maintainability.

The project covers end-to-end testing of the application, including login, logout, product selection, shopping cart management, checkout, product sorting and Reset App State functionality.

All 10 test case scenarios have been successfully automated, executed and passed.

**Application URL:** https://www.saucedemo.com/

## 2. Project Objectives

- Automate the functional testing of the SauceDemo application.
- Validate positive and negative login scenarios.
- Verify product selection and shopping cart functionality.
- Validate the complete checkout process.
- Verify product names, prices and order subtotal.
- Validate product sorting functionality.
- Verify Reset App State functionality.
- Implement a reusable automation framework using POM.
- Generate detailed HTML test execution reports.
- Capture screenshots for test execution evidence and failure analysis.

## 3. Tools and Technologies Used

| Tool / Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Web application automation |
| PyTest | Test execution framework |
| PyTest HTML | HTML report generation |
| Page Object Model | Framework design pattern |
| PyTest Parametrization | Data-driven testing |
| Google Chrome | Browser for test execution |
| PyCharm | Integrated Development Environment |
| Git and GitHub | Version control and source code management |

## 4. Automation Framework Features

- Page Object Model design pattern.
- Object-oriented programming concepts.
- Reusable page classes and methods.
- Data-driven testing using PyTest parametrization.
- Explicit waits for dynamic web elements.
- Positive and negative test scenarios.
- Random product selection.
- Assertion-based validations.
- Exception handling.
- Screenshot capture.
- Browser setup and teardown using PyTest fixtures.
- Detailed HTML test execution reports.
- Decimal-based monetary value validation.
- End-to-end functional testing.

## 5. Project Structure

```text
ECommerceWebApplication/
│
├── Pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── TestCases/
│   ├── __init__.py
│   ├── test_login.py
│   ├── test_products.py
│   └── test_checkout.py
│
├── TestData/
│   └── login_data.py
│
├── Reports/
│   └── report.html
│
├── Screenshots/
│
├── pytest.ini
└── README.md
```

### Folder Description

| Folder / File | Description |
|---|---|
| Pages | Contains page locators and reusable page methods |
| TestCases | Contains automated test scripts |
| TestData | Contains test data used for data-driven testing |
| Reports | Contains HTML test execution reports |
| Screenshots | Contains execution and failure screenshots |
| pytest.ini | Contains PyTest configuration settings |
| README.md | Contains project documentation and execution instructions |

## 6. Test Scenarios and Execution Results

| Test Case ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC01 | Login with predefined user credentials | Valid users should log in successfully and locked-out users should receive an appropriate error message | PASS |
| TC02 | Login with invalid credentials | Appropriate error messages should be displayed for invalid or empty credentials | PASS |
| TC03 | Validate logout functionality | User should be logged out and redirected to the login page | PASS |
| TC04 | Verify shopping cart icon | Shopping cart icon should be visible after successful login | PASS |
| TC05 | Select four random products | Four products should be selected and their names and prices retrieved | PASS |
| TC06 | Add selected products to cart | Selected products should be added and the cart badge should display four items | PASS |
| TC07 | Validate shopping cart products | Product names and prices in the cart should match the selected products | PASS |
| TC08 | Validate complete checkout process | Order summary, subtotal and order confirmation should be validated successfully | PASS |
| TC09 | Validate product sorting | Products should be sorted correctly by price and product name | PASS |
| TC10 | Validate Reset App State functionality | Cart items should be cleared and the application should return to its default state | PASS |

## 7. Detailed Test Coverage

### TC01 – Login with Predefined User Credentials

- Validate login using predefined SauceDemo users.
- Verify successful login for valid users.
- Verify the products page after successful login.
- Validate the error message for the locked-out user.
- Execute multiple user credentials using data-driven testing.

### TC02 – Login with Invalid Credentials

- Validate login using an invalid username.
- Validate login using an invalid password.
- Validate login with empty credentials.
- Verify appropriate error messages.

### TC03 – Logout Functionality

- Login using valid credentials.
- Open the sidebar menu.
- Click the Logout option.
- Verify that the user is redirected to the login page.

### TC04 – Shopping Cart Icon Visibility

- Login to the application.
- Verify that the shopping cart icon is displayed on the products page.

### TC05 – Random Product Selection

- Retrieve available products from the products page.
- Randomly select four products.
- Retrieve the selected product names and prices.
- Store the product details for further validation.

### TC06 – Add Products to Shopping Cart

- Select four random products.
- Add the selected products to the shopping cart.
- Verify that the cart badge displays the correct product count.

### TC07 – Shopping Cart Validation

- Navigate to the shopping cart page.
- Retrieve the products available in the cart.
- Compare the actual product names and prices with the selected product details.
- Verify that the correct products are available in the cart.

### TC08 – Complete Checkout Process

- Add selected products to the shopping cart.
- Navigate to the checkout page.
- Enter customer information.
- Continue to the checkout overview page.
- Validate the order summary.
- Compare expected and actual product details.
- Validate the subtotal using Decimal arithmetic.
- Capture the checkout screenshot.
- Complete the order by clicking the Finish button.
- Verify the order confirmation message.

**Expected confirmation message:** Thank you for your order!

### TC09 – Product Sorting Functionality

- Validate product price sorting from low to high.
- Validate product name sorting from Z to A.
- Retrieve the actual product order.
- Compare the actual order with the expected sorted order.

### TC10 – Reset App State Functionality

- Add four random products to the shopping cart.
- Verify the selected products in the cart.
- Navigate back to the products page.
- Open the sidebar menu.
- Click Reset App State.
- Verify that the shopping cart badge is cleared.
- Refresh the products page to verify the persisted reset state.
- Verify that all product buttons return to the Add to cart state.
- Navigate to the shopping cart and verify that no products remain.

**Result:** The shopping cart is cleared successfully, and the default product state is verified after refreshing the page.

## 8. Page Object Model Implementation

The automation framework follows the Page Object Model design pattern, where each application page is represented by a separate Python class.

### Login Page

- Enter username.
- Enter password.
- Click the Login button.
- Retrieve login error messages.
- Validate successful login.

### Products Page

- Retrieve product names and prices.
- Select random products.
- Add products to the shopping cart.
- Verify cart count.
- Perform product sorting.
- Perform logout.
- Perform Reset App State.

### Cart Page

- Retrieve shopping cart product details.
- Validate product names and prices.
- Verify the shopping cart contents.
- Validate the empty cart.

### Checkout Page

- Navigate to checkout.
- Enter customer information.
- Retrieve order summary.
- Retrieve subtotal, tax and total details.
- Capture screenshots.
- Complete the order.
- Verify the order confirmation message.

## 9. Prerequisites

Before executing the automation scripts, ensure the following software is installed:

- Python 3
- Google Chrome
- PyCharm or any Python-supported IDE
- Selenium WebDriver
- PyTest
- PyTest HTML plugin
- Git

## 10. Installation and Setup

### Step 1: Clone the Repository

Clone the GitHub repository or download the project source code.

### Step 2: Open the Project

Open the project in PyCharm and configure the Python interpreter.

### Step 3: Install Required Packages

Execute the following command in the PyCharm terminal:

```bash
python -m pip install selenium pytest pytest-html
```

### Step 4: Verify Package Installation

```bash
python -m pip show selenium
python -m pip show pytest
python -m pip show pytest-html
```

## 11. Test Data

The SauceDemo application provides predefined user credentials for testing.

| Username | Password |
|---|---|
| standard_user | secret_sauce |
| locked_out_user | secret_sauce |
| problem_user | secret_sauce |
| performance_glitch_user | secret_sauce |
| error_user | secret_sauce |
| visual_user | secret_sauce |

The framework uses predefined credentials, invalid credentials and empty credentials to validate different login scenarios.

Random product selection is implemented to improve test coverage and validate different combinations of products during execution.

## 12. Test Execution

### Execute All Test Cases

```bash
python -m pytest TestCases -v -s
```

### Execute Login Test Cases

```bash
python -m pytest TestCases/test_login.py -v -s
```

### Execute Product Test Cases

```bash
python -m pytest TestCases/test_products.py -v -s
```

### Execute Checkout Test Cases

```bash
python -m pytest TestCases/test_checkout.py -v -s
```

### Execute Reset App State Test Case

```bash
python -m pytest TestCases/test_checkout.py::test_reset_app_state -v -s
```

### Execute Previously Failed Test Cases

```bash
python -m pytest --lf -v -s
```

## 13. HTML Report Generation

The PyTest HTML plugin is used to generate detailed automation test execution reports.

Execute the following command to run all test cases and generate a self-contained HTML report:

```bash
python -m pytest TestCases -v --capture=tee-sys --tb=long --durations=0 --html=Reports/report.html --self-contained-html
```

The generated HTML report is available at:

```text
Reports/report.html
```

Open the HTML report using Google Chrome or any supported web browser.

### HTML Report Details

- Test case execution status.
- Total number of executed tests.
- Passed, failed and skipped test cases.
- Individual test execution duration.
- Overall execution duration.
- Captured test execution logs.
- Assertion error details, if any.
- Detailed failure tracebacks, if any.
- Execution environment information.

## 14. Screenshot Capture

Screenshot capture is implemented to provide visual evidence of test execution and support failure analysis.

Screenshots are stored in the following directory:

```text
Screenshots/
```

Screenshots help in identifying application issues, debugging automation failures and documenting test execution results.

## 15. Synchronization and Exception Handling

Explicit waits are implemented using Selenium WebDriverWait and Expected Conditions to handle dynamic web elements.

The framework uses appropriate synchronization techniques to ensure elements are available before performing actions.

Exception handling is implemented to capture meaningful error messages and screenshots whenever unexpected failures occur.

## 16. Challenges Faced and Solutions Implemented

| Challenge | Solution |
|---|---|
| Dynamic web element loading | Implemented explicit waits |
| Multiple login credentials | Implemented data-driven testing |
| Random product selection | Used the Python random module |
| Floating-point precision mismatch | Used Decimal and quantize for monetary comparisons |
| Empty cart validation timeout | Used find_elements to handle empty cart results |
| Product button state after Reset App State | Refreshed the page and verified the persisted default state |
| Chrome password warning | Identified browser-level password manager settings |
| Test failure debugging | Implemented exception handling and screenshot capture |
| Test execution reporting | Integrated PyTest HTML reporting |

## 17. Test Execution Summary

| Execution Metric | Result |
|---|---|
| Total Test Case Scenarios | 10 |
| Automated Scenarios | 10 |
| Passed Scenarios | 10 |
| Failed Scenarios | 0 |
| Skipped Scenarios | 0 |
| Scenario Automation Coverage | 100% |
| Scenario Pass Percentage | 100% |
| Overall Execution Status | SUCCESSFUL |

