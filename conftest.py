import os
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome")
    parser.addoption("--headless", action="store", default="false", help="true/false")
    parser.addoption("--search", action="store", default="notebook", help="Search query")

@pytest.fixture(scope="session")
def search_query(pytestconfig):
    return pytestconfig.getoption("--search")

def _to_bool(v: str) -> bool:
    return str(v).strip().lower() in {"1","true","yes","y","on"}

@pytest.fixture(scope="session")
def headless(pytestconfig):
    return _to_bool(pytestconfig.getoption("--headless"))

@pytest.fixture(scope="session")
def browser_name(pytestconfig):
    return pytestconfig.getoption("--browser").lower()

@pytest.fixture(scope="session")
def driver(headless, browser_name):
    # Only chrome implemented for brevity
    if browser_name != "chrome":
        raise RuntimeError("Only chrome is supported in this template")
    options = ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()

# Attach screenshot to Allure on test failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            try:
                png = driver.get_screenshot_as_png()
                allure.attach(png, name="failure", attachment_type=allure.attachment_type.PNG)
            except Exception:
                pass
