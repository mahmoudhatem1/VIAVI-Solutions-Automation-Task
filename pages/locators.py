from selenium.webdriver.common.by import By

class Locators:
    # Common
    IFRAME = (By.ID, "framelive")
    ACCEPT_COOKIES = [
        (By.CSS_SELECTOR, "button#psgdpr-consent-accept"),
        (By.CSS_SELECTOR, "button[data-accept-cookies]"),
        (By.XPATH, "//button[contains(., 'Accept all') or contains(., 'Accept')]"),
    ]

    # Header / Auth
    BTN_SIGNIN = [
        (By.CSS_SELECTOR, "div.user-info a"),
        (By.CSS_SELECTOR, "a[title='Log in to your customer account']"),
        (By.CSS_SELECTOR, "a[data-link-action='display-login']"),
        (By.LINK_TEXT, "Sign in"),
    ]
    LINK_SHOW_REGISTER = [
        (By.CSS_SELECTOR, "a[data-link-action='show-register-form']"),
        (By.LINK_TEXT, "No account? Create one here"),
        (By.XPATH, "//a[contains(., 'Create one')]"),
    ]

    # Register form
    GENDER = [
        (By.CSS_SELECTOR, "input[name='id_gender'][value='1']"),
        (By.CSS_SELECTOR, "input[name='id_gender']"),
    ]
    FIRSTNAME = [
        (By.CSS_SELECTOR, "form#customer-form input[name='firstname']"),
        (By.NAME, "firstname"),
    ]
    LASTNAME = [
        (By.CSS_SELECTOR, "form#customer-form input[name='lastname']"),
        (By.NAME, "lastname"),
    ]
    EMAIL = [
        (By.CSS_SELECTOR, "form#customer-form input[name='email']"),
        (By.NAME, "email"),
    ]
    PASSWORD = [
        (By.CSS_SELECTOR, "form#customer-form input[name='password']"),
        (By.NAME, "password"),
    ]
    BIRTHDAY = [
        (By.CSS_SELECTOR, "form#customer-form input[name='birthday']"),
        (By.NAME, "birthday"),
    ]
    SUBMIT_REGISTER = [
        (By.CSS_SELECTOR, "form#customer-form button[type='submit']"),
        (By.XPATH, "//form[@id='customer-form']//button"),
    ]

    # Search
    SEARCH_INPUT = [
        (By.NAME, "s"),
        (By.CSS_SELECTOR, "input[type='search']"),
        (By.CSS_SELECTOR, "form input[name='q']"),
    ]
    FIRST_PRODUCT_FROM_RESULTS = [
        (By.CSS_SELECTOR, ".products .product a.product-thumbnail"),
        (By.CSS_SELECTOR, ".product-miniature a.thumbnail"),
        (By.XPATH, "//article[contains(@class,'product')]//a[contains(@href,'/')]"),
    ]

    # Product Page
    PRODUCT_IMG = [
        (By.CSS_SELECTOR, ".product-cover img"),
        (By.CSS_SELECTOR, "img.js-qv-product-cover"),
        (By.CSS_SELECTOR, "figure img[src*='product']"),
        (By.XPATH, "//img[contains(@src,'product') and not(contains(@src,'placeholder'))]"),
    ]
    ADD_TO_CART = [
        (By.CSS_SELECTOR, "button.add-to-cart"),
        (By.CSS_SELECTOR, "button[data-button-action='add-to-cart']"),
        (By.CSS_SELECTOR, "form[action*='cart'] button[type='submit']"),
    ]

    # Cart / Checkout
    PROCEED_TO_CHECKOUT = [
        (By.CSS_SELECTOR, "div#blockcart-modal a.btn.btn-primary"),
        (By.CSS_SELECTOR, "a[data-link-action='proceed-to-checkout']"),
        (By.XPATH, "//a[contains(., 'Proceed to checkout')]"),
        (By.CSS_SELECTOR, "a[href*='order']"),
    ]
    CART_FALLBACK = [
        (By.CSS_SELECTOR, "a[href*='cart']"),
        (By.CSS_SELECTOR, "a[href*='order']"),
        (By.XPATH, "//a[contains(@href,'cart') or contains(@href,'order')]"),
    ]
    CART_CONTAINERS = (By.CSS_SELECTOR, ".cart-overview, .cart-items, #cart-subtotal-products")
    CART_ITEMS = (By.CSS_SELECTOR, ".cart-overview .cart-item, ul.cart-items li.cart-item, div.cart-items .cart-item")
