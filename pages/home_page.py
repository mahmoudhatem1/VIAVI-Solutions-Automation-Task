from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from pages.locators import Locators
from utils.waits import until_clickable, until_visible, until_present, w

class HomePage(BasePage):
    def switch_to_live_iframe(self, timeout=60):
        from selenium.webdriver.support import expected_conditions as EC
        w(self.driver, timeout).until(EC.frame_to_be_available_and_switch_to_it(Locators.IFRAME))

    def accept_cookies_if_any(self):
        self.click_first(Locators.ACCEPT_COOKIES, timeout=5)

    def go_to_signin(self):
        assert self.click_first(Locators.BTN_SIGNIN, timeout=25), "Could not open Sign in page"

    def search(self, query_text: str):
        search_input = None
        for by, sel in Locators.SEARCH_INPUT:
            try:
                el = until_visible(self.driver, (by, sel), timeout=20)
                if el:
                    search_input = el
                    break
            except Exception:
                continue
        assert search_input, "Search input not found"
        try: search_input.clear()
        except Exception: pass
        search_input.send_keys(query_text)
        search_input.send_keys(Keys.ENTER)
