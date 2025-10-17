from pages.base_page import BasePage
from pages.locators import Locators
from utils.waits import until_present

class CartPage(BasePage):
    def go_to_cart_or_checkout(self):
        went = self.click_first(Locators.PROCEED_TO_CHECKOUT, timeout=20)
        if not went:
            went = self.click_first(Locators.CART_FALLBACK, timeout=10)
        assert went, "Could not navigate to cart/checkout"

    def assert_item_present(self):
        # wait for container, then check items
        from selenium.webdriver.common.by import By
        until_present(self.driver, Locators.CART_CONTAINERS, timeout=25)
        items = self.driver.find_elements(*Locators.CART_ITEMS)
        assert len(items) > 0, "No cart items found"
