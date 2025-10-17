from pages.base_page import BasePage
from pages.locators import Locators

class SearchResultsPage(BasePage):
    def open_first_product(self):
        assert self.click_first(Locators.FIRST_PRODUCT_FROM_RESULTS, timeout=20), \
            "Could not open first product from search results"
