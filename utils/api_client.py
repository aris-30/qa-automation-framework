"""A thin REST client for the restful-booker API.

Wrapping the raw HTTP calls in one class keeps the tests readable (they talk in
terms of `create_booking`, `delete_booking`, ...) and means a change to the API
contract only has to be fixed in one place. This is the API-side equivalent of
the Page Object Model used for the UI.
"""
import requests

from utils import config


class BookerClient:
    def __init__(self, base_url=None, timeout=30):
        self.base_url = base_url or config.API_BASE_URL
        self.timeout = timeout
        self.session = requests.Session()
        self.token = None

    def _url(self, path):
        return f"{self.base_url}{path}"

    # --- read-only endpoints ---------------------------------------------
    def health(self):
        """GET /ping -> 201 when the service is up."""
        return self.session.get(self._url("/ping"), timeout=self.timeout)

    def get_booking_ids(self):
        return self.session.get(self._url("/booking"), timeout=self.timeout)

    def get_booking(self, booking_id):
        return self.session.get(
            self._url(f"/booking/{booking_id}"),
            headers={"Accept": "application/json"},
            timeout=self.timeout,
        )

    # --- auth -------------------------------------------------------------
    def auth(self, username=None, password=None):
        """POST /auth. On success caches the token for write operations."""
        payload = {
            "username": username or config.API_USERNAME,
            "password": password or config.API_PASSWORD,
        }
        resp = self.session.post(self._url("/auth"), json=payload, timeout=self.timeout)
        if resp.ok and "token" in resp.json():
            self.token = resp.json()["token"]
        return resp

    def _auth_headers(self):
        if not self.token:
            self.auth()
        return {"Cookie": f"token={self.token}"}

    # --- write endpoints --------------------------------------------------
    def create_booking(self, booking):
        return self.session.post(
            self._url("/booking"),
            json=booking,
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            timeout=self.timeout,
        )

    def update_booking(self, booking_id, booking):
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        headers.update(self._auth_headers())
        return self.session.put(
            self._url(f"/booking/{booking_id}"),
            json=booking,
            headers=headers,
            timeout=self.timeout,
        )

    def partial_update_booking(self, booking_id, partial):
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        headers.update(self._auth_headers())
        return self.session.patch(
            self._url(f"/booking/{booking_id}"),
            json=partial,
            headers=headers,
            timeout=self.timeout,
        )

    def delete_booking(self, booking_id):
        # Note: restful-booker returns 201 (not 204) on a successful delete.
        return self.session.delete(
            self._url(f"/booking/{booking_id}"),
            headers=self._auth_headers(),
            timeout=self.timeout,
        )
