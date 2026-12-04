"""Fixture Manager: керування драйвером і прикріплення скриншотів до Allure."""
import os

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import PASSWORD, STANDARD_USER


def _build_options():
    options = Options()
    if os.getenv("HEADLESS", "1") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    for extra in filter(None, os.getenv("CHROME_EXTRA_ARGS", "").split(";")):
        options.add_argument(extra)
    if os.getenv("CHROME_BIN"):
        options.binary_location = os.environ["CHROME_BIN"]
    return options


@pytest.fixture
def driver():
    """Створює браузер перед тестом і гарантовано закриває його після."""
    driver_path = os.getenv("CHROMEDRIVER")
    service = Service(driver_path) if driver_path else Service()
    browser = webdriver.Chrome(service=service, options=_build_options())
    yield browser
    browser.quit()


@pytest.fixture
def inventory_page(driver):
    """Виконує вхід стандартним користувачем і повертає сторінку каталогу."""
    LoginPage(driver).open().login(STANDARD_USER, PASSWORD)
    page = InventoryPage(driver)
    page.wait_for_url_contains("inventory.html")
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Після невдалого тесту додає скриншот сторінки до звіту Allure."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            allure.attach(browser.get_screenshot_as_png(), name="Скриншот при помилці",
                          attachment_type=allure.attachment_type.PNG)
