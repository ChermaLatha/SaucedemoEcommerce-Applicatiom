
import pytest
from decimal import Decimal
from selenium import webdriver

from Pages.login_page import LoginPage
from Pages.products_page import ProductsPage
from Pages.cart_page import CartPage
from Pages.checkout_page import CheckoutPage

import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    try:
        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")

        yield driver

    finally:
        driver.quit()


def test_complete_checkout(driver):

    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    try:

        # Select four random products
        selected_products, expected_data = (
            products_page.select_random_products(4)
        )

        # Add products to cart
        products_page.add_selected_products(selected_products)

        assert products_page.get_cart_count() == 4

        # Navigate to cart
        products_page.click_cart()

        actual_cart = cart_page.get_cart_products()

        # Validate cart product details
        expected = sorted(
            [(p["name"], p["price"]) for p in expected_data]
        )

        actual = sorted(
            [(p["name"], p["price"]) for p in actual_cart]
        )

        assert actual == expected

        # Start checkout
        checkout_page.click_checkout()

        # Enter customer information
        checkout_page.enter_customer_details(
            "Cherma",
            "Latha",
            "600001"
        )

        checkout_page.click_continue()

        # Capture order summary
        summary_data = checkout_page.get_order_summary()

        # Validate order summary
        # Validate order summary
        expected_summary = sorted(
            [(p["name"], p["price"]) for p in expected_data]
        )

        actual_summary = sorted(
            [(p["name"], p["price"]) for p in summary_data]
        )

        assert actual_summary == expected_summary

        print("Order summary validated successfully")

        # Validate subtotal
        total_details = checkout_page.get_total_details()

        expected_subtotal = sum(
            Decimal(p["price"].replace("$", ""))
            for p in expected_data
        ).quantize(Decimal("0.01"))

        actual_subtotal = Decimal(
            total_details["subtotal"].split("$")[1]
        ).quantize(Decimal("0.01"))

        assert actual_subtotal == expected_subtotal, (
            f"Subtotal mismatch: Expected {expected_subtotal}, "
            f"Actual {actual_subtotal}"
        )

        print("Expected subtotal:", expected_subtotal)
        print("Actual subtotal:", actual_subtotal)
        print("Subtotal validated successfully")

        # Capture screenshot before finishing order
        screenshot_path = checkout_page.capture_screenshot()

        print("Order Summary:", summary_data)
        print("Price Details:", total_details)
        print("Screenshot saved:", screenshot_path)

        # Finish order
        checkout_page.finish_order()

        # Verify confirmation
        message = checkout_page.get_confirmation_message()

        assert message == "Thank you for your order!"

        print("Order placed successfully")

    except Exception:
        driver.save_screenshot(
            "Screenshots/checkout_failure.png"
        )
        raise

# TEST CASE 9: Validate product sorting

def test_product_sorting(driver):

    products_page = ProductsPage(driver)

    # Sort by price low to high
    products_page.select_sort_option("lohi")

    actual_prices = products_page.get_product_prices()

    assert actual_prices == sorted(actual_prices)

    print("Price low to high sorting validated")

    # Sort by name Z to A
    products_page.select_sort_option("za")

    actual_names = products_page.get_product_names()

    assert actual_names == sorted(
        actual_names, reverse=True
    )

    print("Name Z to A sorting validated")


# TC10: Validate Reset App State functionality

def test_reset_app_state(driver):

    try:
        products_page = ProductsPage(driver)
        cart_page = CartPage(driver)

        # Select four random products
        selected_products, product_data = (
            products_page.select_random_products(4)
        )

        # Add products to cart
        products_page.add_selected_products(
            selected_products
        )

        assert products_page.get_cart_count() == 4

        print("Four products added to cart")

        # Verify products in cart
        products_page.click_cart()

        assert len(cart_page.get_cart_products()) == 4

        print("Four products verified in cart")

        # Return to products page
        driver.back()

        WebDriverWait(driver, 20).until(
            EC.url_contains("inventory.html")
        )

        # Reset application state
        products_page.reset_app_state()

        # Verify cart badge is cleared
        assert products_page.is_cart_empty(), (
            "Cart is not empty"
        )

        print("Cart cleared successfully")

        # Check immediate button status
        if not products_page.verify_product_buttons_reset():
            print("Known issue: Product buttons require refresh")

        # Refresh the products page
        driver.refresh()

        print("Page refreshed successfully")

        # Verify all product buttons
        assert products_page.verify_product_buttons_reset(), (
            "Product buttons are not reset after refresh"
        )

        print("All product buttons reset successfully")

        # Verify empty cart
        products_page.click_cart()

        assert len(cart_page.get_cart_products()) == 0, (
            "Products are still available in cart"
        )

        print("Empty cart verified successfully")

        print("TC10 PASSED: Application reset successfully")

    except Exception as e:

        os.makedirs("Screenshots", exist_ok=True)

        driver.save_screenshot(
            "Screenshots/TC10_Reset_Failed.png"
        )

        print("TC10 FAILED:", str(e))

        raise