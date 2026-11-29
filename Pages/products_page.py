import random

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:

    # Locators
    menu_button = (By.ID, "react-burger-menu-btn")
    logout_button = (By.ID, "logout_sidebar_link")
    reset_button = (By.ID, "reset_sidebar_link")
    close_menu_button = (By.ID, "react-burger-cross-btn")

    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    cart_badge = (By.CLASS_NAME, "shopping_cart_badge")

    product_items = (By.CLASS_NAME, "inventory_item")
    product_names = (By.CLASS_NAME, "inventory_item_name")
    product_prices = (By.CLASS_NAME, "inventory_item_price")
    add_buttons = (By.CSS_SELECTOR, "button.btn_inventory")

    sort_dropdown = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # TC03 - Logout functionality
    def logout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.menu_button)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.logout_button)
        ).click()

    # TC04 - Verify cart icon visibility
    def is_cart_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.cart_icon)
        ).is_displayed()

    # TC05 - Select random products
    def select_random_products(self, count=4):

        products = self.wait.until(
            EC.presence_of_all_elements_located(
                self.product_items
            )
        )

        selected_products = random.sample(products, count)

        product_data = []

        for product in selected_products:

            name = product.find_element(
                *self.product_names
            ).text

            price = product.find_element(
                *self.product_prices
            ).text

            product_data.append({
                "name": name,
                "price": price
            })

        return selected_products, product_data

    # TC06 - Add selected products to cart
    def add_selected_products(self, selected_products):

        for product in selected_products:

            button = product.find_element(
                *self.add_buttons
            )

            if button.text.strip() == "Add to cart":
                button.click()

    # Get cart product count
    def get_cart_count(self):

        badges = self.driver.find_elements(*self.cart_badge)

        if badges:
            return int(badges[0].text)

        return 0

    # TC07 - Navigate to cart page
    def click_cart(self):

        self.wait.until(
            EC.element_to_be_clickable(self.cart_icon)
        ).click()

    # TC09 - Select sorting option
    def select_sort_option(self, option):

        dropdown = self.wait.until(
            EC.visibility_of_element_located(
                self.sort_dropdown
            )
        )

        Select(dropdown).select_by_value(option)

    # Retrieve all product names
    def get_product_names(self):

        names = self.wait.until(
            EC.presence_of_all_elements_located(
                self.product_names
            )
        )

        return [name.text for name in names]

    # Retrieve all product prices
    def get_product_prices(self):

        prices = self.wait.until(
            EC.presence_of_all_elements_located(
                self.product_prices
            )
        )

        return [
            float(price.text.replace("$", ""))
            for price in prices
        ]

    # TC10 - Reset App State functionality
    # TC10 - Reset application state
    def reset_app_state(self):

        try:
            # Open sidebar menu
            self.wait.until(
                EC.element_to_be_clickable(self.menu_button)
            ).click()

            print("Menu opened successfully")

            # Click Reset App State
            self.wait.until(
                EC.element_to_be_clickable(self.reset_button)
            ).click()

            print("Reset App State clicked successfully")

            # Close sidebar menu
            self.wait.until(
                EC.element_to_be_clickable(
                    self.close_menu_button
                )
            ).click()

            print("Menu closed successfully")

        except Exception as e:
            print("Error while resetting application:", str(e))
            raise

    # Verify cart is empty
    def is_cart_empty(self):

        self.wait.until(
            EC.invisibility_of_element_located(self.cart_badge)
        )

        return self.get_cart_count() == 0

    # Verify all product buttons are reset
    def verify_product_buttons_reset(self):

        buttons = self.wait.until(
            EC.presence_of_all_elements_located(
                self.add_buttons
            )
        )

        button_texts = [
            button.text.strip() for button in buttons
        ]

        print("Product button status:", button_texts)

        return len(button_texts) == 6 and all(
            text == "Add to cart" for text in button_texts
        )