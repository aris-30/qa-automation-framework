# QA Automation Framework

[![CI](https://github.com/aris-30/qa-automation-framework/actions/workflows/ci.yml/badge.svg)](https://github.com/aris-30/qa-automation-framework/actions/workflows/ci.yml)

End-to-end tests for a web UI and a REST API, written in Python with Playwright
and pytest. The browser suite walks through a full e-commerce purchase on
[SauceDemo](https://www.saucedemo.com); the API suite exercises the
[restful-booker](https://restful-booker.herokuapp.com) booking service. Everything
runs headless in GitHub Actions on every push.

I built this as a compact, working reference for the automation patterns that hold
up in real suites: the Page Object Model, fixtures that own their test data,
data-driven cases, and schema validation on API responses.

**Stack:** Python, Playwright, pytest, requests, jsonschema, GitHub Actions

## Running it

```bash
git clone https://github.com/aris-30/qa-automation-framework.git
cd qa-automation-framework

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -r requirements.txt
python -m playwright install chromium

pytest
```

Handy variations:

```bash
pytest -m ui          # browser tests only
pytest -m api         # API tests only
pytest -m smoke       # critical-path checks
pytest --headed       # watch the browser instead of headless
```

Each run drops a self-contained HTML report at `reports/report.html`.

## How it's organized

```
pages/        Page objects, one class per screen (selectors live here, not in tests)
tests/ui/     Playwright tests: login, inventory sorting, full checkout flow
tests/api/    requests + pytest: auth, CRUD, JSON-schema validation
utils/        API client and config (base URLs, credentials)
test_data/    JSON inputs and the booking response schema
conftest.py   Shared fixtures
```

## A few decisions worth calling out

- **Playwright over Selenium.** Mainly for the auto-waiting, which removes the
  flaky `sleep()` calls that tend to pile up in Selenium suites. The patterns
  carry over either way.
- **`data-test` selectors.** UI locators use SauceDemo's `data-test` attributes
  instead of CSS tied to layout, so a styling tweak doesn't break a test.
- **Tests clean up after themselves.** The API fixture creates a booking, hands
  the id to the test, then deletes it, so runs don't depend on order or leave data
  behind.
- **Reruns on failure.** These are public demo apps and occasionally hiccup, so a
  failed test retries a couple of times before it's counted as a real failure.

## Known rough edges

- The suite leans on two third-party demo apps being online. If restful-booker is
  unreachable, the API tests skip themselves rather than fail the build (handled in
  `conftest.py`), so the run still reflects real defects.
- CI is pinned to Ubuntu 22.04 because Playwright's dependency install trips over
  the `libasound2` rename on 24.04. Worth revisiting when I bump Playwright.

## What I'd add next

Cross-browser runs (Firefox/WebKit), parallel execution with `pytest-xdist`,
Allure reporting, and a Dockerfile so the setup is reproducible without pinning the
runner OS.

## License

MIT. See [LICENSE](LICENSE).
