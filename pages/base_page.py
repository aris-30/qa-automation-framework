"""Base class shared by every page object.

The Page Object Model keeps selectors and page behaviour in one place per page,
so tests read like user actions ("log in", "add to cart") instead of CSS
selectors. Every page gets the Playwright `page` handle injected here.
"""


class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, path="/"):
        """Navigate relative to the configured base_url."""
        self.page.goto(path)
        return self

    @property
    def current_url(self):
        return self.page.url
