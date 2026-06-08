"""Page object for the SauceDemo login screen."""
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = '[data-test="username"]'
    PASSWORD = '[data-test="password"]'
    LOGIN_BUTTON = '[data-test="login-button"]'
    ERROR = '[data-test="error"]'

    def load(self):
        self.goto("/")
        return self

    def login(self, username, password):
        self.page.fill(self.USERNAME, username)
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.LOGIN_BUTTON)
        return self

    def error_message(self):
        return self.page.text_content(self.ERROR)
