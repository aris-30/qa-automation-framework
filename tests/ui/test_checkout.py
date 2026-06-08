"""Full end-to-end purchase flow: log in -> add items -> cart -> checkout -> done.

This is the headline UI test: it exercises four page objects in sequence and
asserts the user reaches the order-confirmation screen.
"""
import pytest


@pytest.mark.ui
@pytest.mark.smoke
def test_complete_purchase_flow(logged_in_inventory, cart_page, checkout_page):
    logged_in_inventory.add_items(2)
    logged_in_inventory.go_to_cart()

    assert cart_page.is_loaded()
    assert cart_page.item_count() == 2

    cart_page.checkout()
    checkout_page.fill_information("Aris", "Olson", "94103")
    checkout_page.finish()

    assert "Thank you for your order" in checkout_page.complete_message()
