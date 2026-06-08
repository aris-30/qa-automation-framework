"""Page object for the SauceDemo product inventory screen."""
from pages.base_page import BasePage


class InventoryPage(BasePage):
    SORT_DROPDOWN = '[data-test="product-sort-container"]'
    ITEM_PRICE = '[data-test="inventory-item-price"]'
    ITEM_NAME = '[data-test="inventory-item-name"]'
    ADD_BUTTONS = 'button[data-test^="add-to-cart"]'
    CART_BADGE = '[data-test="shopping-cart-badge"]'
    CART_LINK = '[data-test="shopping-cart-link"]'

    def is_loaded(self):
        return "/inventory.html" in self.current_url

    def add_items(self, count):
        """Add the first `count` products to the cart.

        Clicking an "Add to cart" button swaps it for a "Remove" button, so the
        add-button locator set shrinks after each click and `.first` always
        points at the next un-added product.
        """
        for _ in range(count):
            self.page.locator(self.ADD_BUTTONS).first.click()
        return self

    def cart_count(self):
        badge = self.page.locator(self.CART_BADGE)
        return int(badge.text_content()) if badge.count() else 0

    def sort_by(self, value):
        """value is one of: az, za, lohi, hilo."""
        self.page.select_option(self.SORT_DROPDOWN, value)
        return self

    def prices(self):
        texts = self.page.locator(self.ITEM_PRICE).all_text_contents()
        return [float(t.replace("$", "")) for t in texts]

    def go_to_cart(self):
        self.page.click(self.CART_LINK)
