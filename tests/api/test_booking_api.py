"""API tests for restful-booker: auth, CRUD, and schema validation.

The `created_booking` fixture makes a booking and deletes it afterward so tests
stay independent.
"""
import json
import pathlib

import jsonschema
import pytest

SCHEMA = json.loads(
    (pathlib.Path(__file__).parents[2] / "test_data" / "booking_schema.json").read_text()
)

SAMPLE_BOOKING = {
    "firstname": "Aris",
    "lastname": "Olson",
    "totalprice": 250,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-06-01", "checkout": "2026-06-10"},
    "additionalneeds": "Breakfast",
}


@pytest.fixture
def created_booking(booker):
    resp = booker.create_booking(SAMPLE_BOOKING)
    assert resp.status_code == 200, "setup: booking creation failed"
    booking_id = resp.json()["bookingid"]
    yield booking_id
    booker.delete_booking(booking_id)


@pytest.mark.api
@pytest.mark.smoke
def test_health_check(booker):
    assert booker.health().status_code == 201


@pytest.mark.api
@pytest.mark.smoke
def test_auth_returns_token(booker):
    resp = booker.auth()
    assert resp.status_code == 200
    assert "token" in resp.json()


@pytest.mark.api
def test_auth_rejects_bad_credentials(booker):
    resp = booker.auth("admin", "definitely-wrong")
    assert resp.status_code == 200
    assert resp.json() == {"reason": "Bad credentials"}


@pytest.mark.api
def test_create_booking_matches_schema(booker):
    resp = booker.create_booking(SAMPLE_BOOKING)
    assert resp.status_code == 200
    body = resp.json()
    jsonschema.validate(instance=body, schema=SCHEMA)
    assert body["booking"]["firstname"] == "Aris"
    booker.delete_booking(body["bookingid"])


@pytest.mark.api
def test_get_booking_returns_created_data(booker, created_booking):
    resp = booker.get_booking(created_booking)
    assert resp.status_code == 200
    assert resp.json()["firstname"] == "Aris"


@pytest.mark.api
def test_update_booking_replaces_record(booker, created_booking):
    updated = dict(SAMPLE_BOOKING, firstname="Updated")
    resp = booker.update_booking(created_booking, updated)
    assert resp.status_code == 200
    assert resp.json()["firstname"] == "Updated"


@pytest.mark.api
def test_partial_update_booking(booker, created_booking):
    resp = booker.partial_update_booking(created_booking, {"lastname": "Changed"})
    assert resp.status_code == 200
    assert resp.json()["lastname"] == "Changed"


@pytest.mark.api
def test_delete_booking_removes_record(booker):
    booking_id = booker.create_booking(SAMPLE_BOOKING).json()["bookingid"]
    delete_resp = booker.delete_booking(booking_id)
    assert delete_resp.status_code == 201  # restful-booker quirk: 201, not 204
    assert booker.get_booking(booking_id).status_code == 404
