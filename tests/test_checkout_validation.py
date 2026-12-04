"""Негативний тест форми оформлення замовлення."""
import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.config import BACKPACK


@allure.feature("Оформлення замовлення")
@pytest.mark.checkout
def test_checkout_requires_first_name(driver, inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.open_cart()
    CartPage(driver).click_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_shipping_form("", "Ivanenko", "79000")
    checkout.click_continue()
    with allure.step("Перевірка повідомлення про обов'язкове ім'я"):
        assert "First Name is required" in checkout.get_error_text()
