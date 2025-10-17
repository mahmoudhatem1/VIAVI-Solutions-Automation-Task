from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.locators import Locators

class RegisterPage(BasePage):
    TERMS_TEXT = "I agree to the terms and conditions"
    PRIVACY_TEXT = "Customer data privacy"

    def _find_checkbox_by_label_text(self, text_snippet):
        # label contains text -> find input via for / inside label / same form
        from selenium.webdriver.common.by import By
        try:
            label = self.driver.find_element(By.XPATH, f"//label[contains(., '{text_snippet}')]")
        except Exception:
            return None
        # via 'for'
        try:
            for_id = label.get_attribute("for")
            if for_id:
                return self.driver.find_element(By.ID, for_id)
        except Exception:
            pass
        # input inside label
        try:
            return label.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
        except Exception:
            pass
        # any checkbox in same form
        try:
            form = label.find_element(By.XPATH, "ancestor::form[1]")
            cbs = form.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
            return cbs[0] if cbs else None
        except Exception:
            return None

    def _ensure_checked(self, cb):
        try:
            if not cb.is_selected():
                cb.click()
            return cb.is_selected()
        except Exception:
            return False

    def optional_gender(self):
        self.click_first(Locators.GENDER, timeout=5)

    def fill_names_email_password(self, first, last, email, password, birthday="1996-08-21"):
        self.fill_first(Locators.FIRSTNAME, first, timeout=30)
        self.fill_first(Locators.LASTNAME, last, timeout=30)
        self.fill_first(Locators.EMAIL, email, timeout=30)
        self.fill_first(Locators.PASSWORD, password, timeout=30)
        # birthday is optional field in demo
        self.fill_first(Locators.BIRTHDAY, birthday, timeout=5)

    def tick_two_required_checkboxes(self):
        selected = 0
        t = self._find_checkbox_by_label_text(self.TERMS_TEXT)
        if t and self._ensure_checked(t):
            selected += 1
        p = self._find_checkbox_by_label_text(self.PRIVACY_TEXT)
        if p and self._ensure_checked(p):
            selected += 1
        assert selected == 2, "Could not select exactly two required checkboxes"

    def submit(self):
        assert self.click_first(Locators.SUBMIT_REGISTER, timeout=20), "Could not submit registration form"
