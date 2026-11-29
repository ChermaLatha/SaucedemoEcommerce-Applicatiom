
import pytest
from selenium import webdriver

from Pages.login_page import LoginPage
from Pages.products_page import ProductsPage
from Pages.cart_page import CartPage


@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    # Login
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    yield driver

    driver.quit()


# TEST CASE 3: Validate logout functionality

def test_logout_functionality(driver):

    products_page = ProductsPage(driver)

    products_page.logout()

    # Verify login screen is displayed
    assert driver.find_element(
        *LoginPage.username
    ).is_displayed()

    print("Logout successful")


# TEST CASE 4: Check cart icon visibility

def test_cart_icon_visibility(driver):

    products_page = ProductsPage(driver)

    assert products_page.is_cart_visible()

    print("Cart icon is visible")


# TEST CASE 5: Random selection of 4 products

def test_random_product_selection(driver):

    products_page = ProductsPage(driver)

    selected_products, product_data = (
        products_page.select_random_products(4)
    )

    print("Selected Products:")

    for product in product_data:

        print("Product Name:", product["name"])
        print("Product Price:", product["price"])

    assert len(product_data) == 4


# TEST CASE 6: Add selected products to cart

def test_add_products_to_cart(driver):

    products_page = ProductsPage(driver)

    selected_products, product_data = (
        products_page.select_random_products(4)
    )

    products_page.add_selected_products(selected_products)

    cart_count = products_page.get_cart_count()

    assert cart_count == 4

    print("Cart count:", cart_count)


# TEST CASE 7: Validate product details inside cart

def test_validate_cart_product_details(driver):

    products_page = ProductsPage(driver)
    cart_page = CartPage(driver)

    # Select 4 random products
    selected_products, expected_data = (
        products_page.select_random_products(4)
    )

    # Add selected products
    products_page.add_selected_products(selected_products)

    # Navigate to cart
    products_page.click_cart()

    # Fetch cart product details
    actual_data = cart_page.get_cart_products()

    print("Expected Product Details:", expected_data)
    print("Actual Cart Details:", actual_data)

    # Validate product count
    assert len(actual_data) == 4

    # Validate product names and prices
    expected_sorted = sorted(
        [(p["name"], p["price"]) for p in expected_data]
    )

    actual_sorted = sorted(
        [(p["name"], p["price"]) for p in actual_data]
    )

    assert actual_sorted == expected_sorted

    print("Cart product details validated successfully")
