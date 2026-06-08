"""Login tests. Invalid-login cases are data-driven from test_data/users.json."""
import json
import pathlib

import pytest

DATA = json.loads(
    (pathlib.Path(__file__).parents[2] / "test_data" / "users.json").read_text()
)


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login_lands_on_inventory(login_page, inventory_page):
    creds = DATA["valid"]
    login_page.login(creds["username"], creds["password"])
    assert inventory_page.is_loaded(), "expected redirect to the inventory page"


@pytest.mark.ui
@pytest.mark.parametrize("case", ["locked_out", "invalid_password", "empty"])
def test_invalid_login_shows_error(login_page, case):
    data = DATA[case]
    login_page.login(data["username"], data["password"])
    assert data["error"] in login_page.error_message()
