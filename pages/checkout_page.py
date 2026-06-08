"""Page object for the SauceDemo checkout flow (information + overview + done)."""
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = '[data-test="firstName"]'
    LAST_NAME = '[data-test="lastName"]'
    POSTAL_CODE = '[data-test="postalCode"]'
    CONTINUE = '[data-test="continue"]'
    FINISH = '[data-test="finish"]'
    COMPLETE_HEADER = '[data-test="complete-header"]'

    def fill_information(self, first_name, last_name, postal_code):
        self.page.fill(self.FIRST_NAME, first_name)
        self.page.fill(self.LAST_NAME, last_name)
        self.page.fill(self.POSTAL_CODE, postal_code)
        self.page.click(self.CONTINUE)
        return self

    def finish(self):
        self.page.click(self.FINISH)
        return self

    def complete_message(self):
        return self.page.text_content(self.COMPLETE_HEADER)
