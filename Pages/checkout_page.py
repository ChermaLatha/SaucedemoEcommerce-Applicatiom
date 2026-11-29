
import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Locators

    checkout_button = (By.ID, "checkout")
    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_button = (By.ID, "continue")
    finish_button = (By.ID, "finish")
    confirmation_message = (By.CLASS_NAME, "complete-header")

    summary_items = (By.CLASS_NAME, "cart_item")
    summary_names = (By.CLASS_NAME, "inventory_item_name")
    summary_prices = (By.CLASS_NAME, "inventory_item_price")
    item_total = (By.CLASS_NAME, "summary_subtotal_label")
    tax = (By.CLASS_NAME, "summary_tax_label")
    total = (By.CLASS_NAME, "summary_total_label")

    # Checkout process

    def click_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.checkout_button)
        ).click()

    def enter_customer_details(self, first, last, postal):
        self.wait.until(
            EC.visibility_of_element_located(self.first_name)
        ).send_keys(first)

        self.driver.find_element(*self.last_name).send_keys(last)
        self.driver.find_element(*self.postal_code).send_keys(postal)

    def click_continue(self):
        self.wait.until(
            EC.element_to_be_clickable(self.continue_button)
        ).click()

    # Capture order summary

    def get_order_summary(self):

        self.wait.until(
            EC.visibility_of_element_located(self.item_total)
        )

        items = self.driver.find_elements(*self.summary_items)

        summary_data = []

        for item in items:

            name = item.find_element(*self.summary_names).text
            price = item.find_element(*self.summary_prices).text

            summary_data.append({
                "name": name,
                "price": price
            })

        return summary_data

    def get_total_details(self):

        return {
            "subtotal": self.driver.find_element(*self.item_total).text,
            "tax": self.driver.find_element(*self.tax).text,
            "total": self.driver.find_element(*self.total).text
        }

    def capture_screenshot(self):

        os.makedirs("Screenshots", exist_ok=True)

        path = os.path.abspath(
            "Screenshots/order_summary.png"
        )

        self.driver.save_screenshot(path)

        return path

    def finish_order(self):

        self.wait.until(
            EC.element_to_be_clickable(self.finish_button)
        ).click()

    def get_confirmation_message(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.confirmation_message
            )
        ).text
