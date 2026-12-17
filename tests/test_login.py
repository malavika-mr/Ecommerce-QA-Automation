
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage


def test_login_page_visible(driver):
    login = LoginPage(driver)
    login.open()

    assert driver.find_element(*login.USERNAME).is_displayed()
    assert driver.find_element(*login.PASSWORD).is_displayed()
    assert driver.find_element(*login.LOGIN_BUTTON).is_displayed()


def test_valid_login(driver):
    login = LoginPage(driver)
    login.open()

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )

    assert "inventory.html" in driver.current_url


def test_invalid_login(driver):
    login = LoginPage(driver)
    login.open()

    login.enter_username("standard_user")
    login.enter_password("WrongPass123")
    login.click_login()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(login.ERROR_MESSAGE)
    )

    assert "Username and password do not match" in error.text


def test_empty_login(driver):
    login = LoginPage(driver)
    login.open()

    login.click_login()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(login.ERROR_MESSAGE)
    )

    assert "Username is required" in error.text


def test_locked_user(driver):
    login = LoginPage(driver)
    login.open()

    login.enter_username("locked_out_user")
    login.enter_password("secret_sauce")
    login.click_login()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(login.ERROR_MESSAGE)
    )

    assert "locked out" in error.text.lower()
