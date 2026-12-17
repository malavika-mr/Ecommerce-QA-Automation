
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.checkout_page import CheckoutPage


def login_and_add_product(driver):
    login = LoginPage(driver)
    login.open()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )

    products = ProductsPage(driver)
    products.add_backpack()
    products.open_cart()

    checkout = CheckoutPage(driver)
    checkout.click_checkout()


def test_checkout_blank_fields(driver):
    login_and_add_product(driver)

    checkout = CheckoutPage(driver)
    checkout.click_continue()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(checkout.ERROR_MESSAGE)
    )

    assert "First Name is required" in error.text


def test_complete_demo_order(driver):
    login_and_add_product(driver)

    checkout = CheckoutPage(driver)
    checkout.enter_customer_details(
        "Test", "Customer", "680001"
    )
    checkout.click_continue()

    WebDriverWait(driver, 10).until(
        EC.url_contains("checkout-step-two.html")
    )

    checkout.click_finish()

    confirmation = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            checkout.CONFIRMATION_MESSAGE
        )
    )

    assert "Thank you for your order!" in confirmation.text
