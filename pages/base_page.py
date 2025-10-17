from selenium.webdriver.common.by import By
from pages.locators import Locators
from utils.waits import until_clickable, until_visible, until_present

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def click_first(self, selectors, timeout=30):
        for by, sel in selectors:
            try:
                el = until_clickable(self.driver, (by, sel), timeout=timeout)
                el.click()
                return el
            except Exception:
                continue
        return None

    def fill_first(self, selectors, value, timeout=30, clear=True):
        for by, sel in selectors:
            try:
                el = until_visible(self.driver, (by, sel), timeout=timeout)
                if clear:
                    try: el.clear()
                    except Exception: pass
                el.send_keys(value)
                return el
            except Exception:
                continue
        return None
