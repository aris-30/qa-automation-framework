"""Shared fixtures. Root location puts pages/ and utils/ on the import path."""
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.api_client import BookerClient
from utils import config


# --- UI fixtures ----------------------------------------------------------
@pytest.fixture
def login_page(page):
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
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    return inventory_page


# --- API fixtures ---------------------------------------------------------
@pytest.fixture
def booker():
    return BookerClient()
