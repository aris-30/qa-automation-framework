"""UI tests for the product inventory: cart updates and sorting."""
import pytest


@pytest.mark.ui
def test_adding_items_updates_cart_badge(logged_in_inventory):
    logged_in_inventory.add_items(2)
    assert logged_in_inventory.cart_count() == 2


@pytest.mark.ui
def test_sort_price_low_to_high(logged_in_inventory):
    logged_in_inventory.sort_by("lohi")
    prices = logged_in_inventory.prices()
    assert prices == sorted(prices), "prices should ascend"


@pytest.mark.ui
def test_sort_price_high_to_low(logged_in_inventory):
    logged_in_inventory.sort_by("hilo")
    prices = logged_in_inventory.prices()
    assert prices == sorted(prices, reverse=True), "prices should descend"
