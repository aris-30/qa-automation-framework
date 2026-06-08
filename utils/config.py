"""Central configuration for the apps under test.

These are public demo applications built specifically for QA practice, so the
credentials below are intentionally public and safe to commit.
"""

import os

# --- UI app under test: SauceDemo -----------------------------------------
# Base URLs are overridable via env vars (handy for CI, staging, or local mocks).
UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")
STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
PASSWORD = "secret_sauce"

# --- API under test: restful-booker ---------------------------------------
API_BASE_URL = os.getenv("BOOKER_BASE_URL", "https://restful-booker.herokuapp.com")
API_USERNAME = "admin"
API_PASSWORD = "password123"
