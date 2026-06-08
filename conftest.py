"""Shared pytest fixtures for the whole suite.

Living at the project root, this file puts the root directory on sys.path so the
`pages` and `utils` packages import cleanly from any test. UI fixtures build on
pytest-playwright's `page` fixture (a fresh, isolated browser context per test);
the API fixture hands tests a ready-to-use REST client.
"""
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.api_client import BookerClient
from utils import config


# --- UI fixtures -----------------------------------------------------------
@pytest.fixture
def login_page(page):
    """Open the login page and return its page object."""
    return LoginPage(page).load()


@pytest.fixture
def inventory_page(page):
    return InventoryPage(page)


@pytest.fixture
def cart_page(page):
    return CartPage(page)


@pytest.fixture
def checkout_page(page):
    return CheckoutPage(page)


@pytest.fixture
def logged_in_inventory(login_page, inventory_page):
    """Most UI tests start already authenticated on the inventory page."""
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    return inventory_page


# --- API fixtures ----------------------------------------------------------
@pytest.fixture
def booker():
    """A REST client pointed at the restful-booker demo API."""
    return BookerClient()
