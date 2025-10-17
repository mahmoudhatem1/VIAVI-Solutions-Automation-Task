import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from utils.data import DEMO_URL, IFRAME_ID, rand_email
from pages.home_page import HomePage
from pages.auth_page import AuthPage
from pages.register_page import RegisterPage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

from pytest_bdd import scenarios
scenarios('e2e_prestashop.feature')

@pytest.fixture
def world(driver):
    class Ctx:
        email = None
    return Ctx()

@given("I open the PrestaShop demo")
def open_demo(driver):
    driver.get(DEMO_URL)

@given("I switch to the live shop iframe")
def switch_iframe(driver):
    HomePage(driver).switch_to_live_iframe()

@given("I accept cookies if shown")
def accept_cookies(driver):
    HomePage(driver).accept_cookies_if_any()

@when("I go to Sign in and open the register form")
def open_register(driver):
    h = HomePage(driver)
    h.go_to_signin()
    AuthPage(driver).open_register()

@when("I register a new account with exactly two required checkboxes selected")
def register_account(driver, world):
    r = RegisterPage(driver)
    r.optional_gender()
    email = rand_email("qa")
    world.email = email
    r.fill_names_email_password("Mahmoud", "Hatem", email, "Q@12345678")
    r.tick_two_required_checkboxes()
    r.submit()

@when(parsers.parse('I search for "{term}" and open the first product'))
def search_and_open(driver, term, search_query):
    # override with CLI --search if provided
    query = search_query or term
    HomePage(driver).search(query)
    SearchResultsPage(driver).open_first_product()

@then("I should see the product image")
def assert_product_image(driver):
    ProductPage(driver).assert_image_visible()

@when("I add the product to cart and proceed to cart/checkout")
def add_and_go(driver):
    ProductPage(driver).add_to_cart()
    CartPage(driver).go_to_cart_or_checkout()

@then("the cart should contain at least one item")
def cart_has_item(driver):
    CartPage(driver).assert_item_present()
