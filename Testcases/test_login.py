
import pytest
from selenium import webdriver

from Pages.login_page import LoginPage
from TestData.login_data import VALID_LOGIN_DATA, INVALID_LOGIN_DATA


@pytest.fixture
def driver():

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    yield driver

    driver.quit()


# TEST CASE 1: Login with predefined users

@pytest.mark.parametrize("username, expected", VALID_LOGIN_DATA)
def test_login_with_predefined_users(driver, username, expected):

    login_page = LoginPage(driver)

    login_page.login(username, "secret_sauce")

    if expected == "success":

        assert login_page.get_products_title() == "Products"

    elif expected == "locked":

        error = login_page.get_error_message()

        assert "locked out" in error.lower()


# TEST CASE 2: Login with invalid credentials


@pytest.mark.parametrize("username, password, expected_error",INVALID_LOGIN_DATA)
def test_login_with_invalid_credentials(driver, username, password, expected_error):

    login_page = LoginPage(driver)

    login_page.login(username, password)

    actual_error = login_page.get_error_message()

    assert expected_error in actual_error



def test_login_using_keywords(driver):

    login_page = LoginPage(driver)

    test_steps = [
        ("ENTER_USERNAME", "standard_user"),
        ("ENTER_PASSWORD", "secret_sauce"),
        ("CLICK_LOGIN", None)
    ]

    for keyword, value in test_steps:
        login_page.execute_keyword(keyword, value)

    assert login_page.get_products_title() == "Products"
