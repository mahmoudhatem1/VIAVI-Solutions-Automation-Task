from pages.base_page import BasePage
from pages.locators import Locators
from utils.waits import until_visible

class ProductPage(BasePage):
    def assert_image_visible(self):
        img = None
        for by, sel in Locators.PRODUCT_IMG:
            try:
                el = until_visible(self.driver, (by, sel), timeout=20)
                if el and el.is_displayed():
                    img = el
                    break
            except Exception:
                continue
        assert img and img.is_displayed(), "Product image is not visible"

    def add_to_cart(self):
        assert self.click_first(Locators.ADD_TO_CART, timeout=20), "Add to cart button not found"
