"""Тести каталогу товарів і кошика."""
import allure
import pytest

from pages.cart_page import CartPage
from utils.config import BACKPACK, BIKE_LIGHT


@allure.feature("Каталог товарів")
@pytest.mark.inventory
class TestInventory:

    @allure.title("Сортування за ціною від меншої до більшої")
    def test_sort_price_low_to_high(self, inventory_page):
        inventory_page.sort_by("Price (low to high)")
        prices = inventory_page.get_product_prices()
        with allure.step("Перевірка: ціни зростають"):
            assert prices == sorted(prices)

    @allure.title("Сортування за назвою від Z до A")
    def test_sort_name_z_to_a(self, inventory_page):
        inventory_page.sort_by("Name (Z to A)")
        names = inventory_page.get_product_names()
        with allure.step("Перевірка: назви в зворотному алфавітному порядку"):
            assert names == sorted(names, reverse=True)

    @allure.title("Лічильник кошика після додавання двох товарів")
    def test_cart_badge_counter(self, inventory_page):
        inventory_page.add_to_cart(BACKPACK)
        inventory_page.add_to_cart(BIKE_LIGHT)
        with allure.step("Перевірка: у лічильнику кошика число 2"):
            assert inventory_page.get_cart_count() == 2

    @allure.title("Видалення товару з кошика")
    def test_remove_item_from_cart(self, driver, inventory_page):
        inventory_page.add_to_cart(BACKPACK)
        inventory_page.open_cart()
        cart = CartPage(driver)
        cart.remove_item(BACKPACK)
        with allure.step("Перевірка: кошик порожній"):
            assert cart.get_item_names() == []
