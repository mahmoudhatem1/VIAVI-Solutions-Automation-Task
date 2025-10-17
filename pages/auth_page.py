from pages.base_page import BasePage
from pages.locators import Locators

class AuthPage(BasePage):
    def open_register(self):
        self.click_first(Locators.LINK_SHOW_REGISTER, timeout=10)
