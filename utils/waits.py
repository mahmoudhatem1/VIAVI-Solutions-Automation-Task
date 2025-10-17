from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def w(driver, t=30):
    return WebDriverWait(driver, t)

def until_clickable(driver, locator, timeout=30):
    return w(driver, timeout).until(EC.element_to_be_clickable(locator))

def until_visible(driver, locator, timeout=30):
    return w(driver, timeout).until(EC.visibility_of_element_located(locator))

def until_present(driver, locator, timeout=30):
    return w(driver, timeout).until(EC.presence_of_element_located(locator))
