"""Page object for the SauceDemo cart screen."""
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = ".cart_item"
    ITEM_NAME = '[data-test="inventory-item-name"]'
    CHECKOUT_BUTTON = '[data-test="checkout"]'

    def is_loaded(self):
        return "/cart.html" in self.current_url

    def item_count(self):
        return self.page.locator(self.CART_ITEM).count()

    def item_names(self):
        return self.page.locator(self.ITEM_NAME).all_text_contents()

    def checkout(self):
        self.page.click(self.CHECKOUT_BUTTON)
