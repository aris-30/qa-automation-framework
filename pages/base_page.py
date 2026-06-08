"""Shared base for the page objects."""


class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, path="/"):
        self.page.goto(path)
        return self

    @property
    def current_url(self):
        return self.page.url
