
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def login(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("standard_user")
    page.enter_password("secret_sauce")
    page.click_login()

    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )


def test_add_product_to_cart(driver):
    login(driver)

    products = ProductsPage(driver)
    products.add_backpack()

    cart_badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(products.CART_BADGE)
    )

    assert cart_badge.text == "1"


def test_remove_product_from_cart(driver):
    login(driver)

    products = ProductsPage(driver)
    products.add_backpack()
    products.remove_backpack()

    badges = driver.find_elements(*products.CART_BADGE)

    assert len(badges) == 0
