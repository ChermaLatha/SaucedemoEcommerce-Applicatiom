
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    # Locators
    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_button = (By.ID, "login-button")
    error_message = (By.CSS_SELECTOR, "[data-test='error']")
    products_title = (By.CLASS_NAME, "title")

    # Keywords / reusable actions
    def enter_username(self, username):
        element = self.wait.until(
            EC.visibility_of_element_located(self.username)
        )
        element.clear()
        element.send_keys(username)

    def enter_password(self, password):
        element = self.wait.until(
            EC.visibility_of_element_located(self.password)
        )
        element.clear()
        element.send_keys(password)

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        ).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.error_message)
        ).text

    def get_products_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.products_title)
        ).text

    # Keyword-driven execution
    def execute_keyword(self, keyword, value=None):

        if keyword == "ENTER_USERNAME":
            self.enter_username(value)

        elif keyword == "ENTER_PASSWORD":
            self.enter_password(value)

        elif keyword == "CLICK_LOGIN":
            self.click_login()

        else:
            raise ValueError(f"Invalid keyword: {keyword}")
