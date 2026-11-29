from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    cart_items = (By.CLASS_NAME, "cart_item")
    product_names = (By.CLASS_NAME, "inventory_item_name")
    product_prices = (By.CLASS_NAME, "inventory_item_price")
    quantity = (By.CLASS_NAME, "cart_quantity")
    cart_title = (By.CLASS_NAME, "title")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_cart_products(self):

        self.wait.until(
            EC.text_to_be_present_in_element(
                self.cart_title, "Your Cart"
            )
        )

        items = self.driver.find_elements(*self.cart_items)

        cart_data = []

        for item in items:

            name = item.find_element(
                *self.product_names
            ).text

            price = item.find_element(
                *self.product_prices
            ).text

            qty = item.find_element(
                *self.quantity
            ).text

            cart_data.append({
                "name": name,
                "price": price,
                "quantity": qty
            })

        return cart_data