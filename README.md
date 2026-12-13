# QA Automation Portfolio: Python, Pytest, Playwright, REST API

[![tests](https://github.com/octserbanica/qa-automation-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/octserbanica/qa-automation-portfolio/actions/workflows/tests.yml)

A compact test automation framework showing how I structure UI and API test suites for real projects.
It runs against two public practice targets, so anyone can clone it and run it:

| Layer | Target | Tools |
|---|---|---|
| Web UI | [Sauce Demo](https://www.saucedemo.com) (e-commerce demo) | Playwright, Pytest, Page Object Model |
| REST API | [Restful Booker](https://restful-booker.herokuapp.com) (booking API) | requests, Pytest, JSON Schema |
| CI | GitHub Actions | API + UI on Chromium and Firefox, HTML reports, traces on failure |

## What it covers

**UI (Playwright)**
- Login: valid user, locked-out user, data-driven negative cases, protected-page access without a session
- Inventory: sorting by price and name, cart badge on add/remove, cart contents
- Checkout: full end-to-end purchase, total = subtotal + tax, subtotal matches selected item prices, form validation

**API (requests)**
- Authentication: token issue, bad credentials, write operations blocked without a token or with an invalid one
- Bookings: full CRUD, filtering, response contract checks with JSON Schema, 404 handling, response time
- Negative cases that expose real defects in the demo API, kept visible as `xfail` with the reason (see below)

## Design choices

- **Page Object Model** with `data-test` locators: tests read as user steps, and UI restyling does not break them.
- **Independent tests**: each API test creates its own booking through a fixture and deletes it afterwards. Tests can run in any order or in parallel.
- **Config through environment variables** (`config.py`): point the same suite at staging or production without code changes.
- **Markers** (`ui`, `api`, `smoke`) so CI can run a fast smoke subset on every commit and the full suite on schedule.
- **Debuggable failures**: Playwright traces and screenshots are kept only for failed tests and uploaded as CI artifacts.

## Defects found in the demo API

Kept as `xfail` so they stay documented and the suite turns green the day they are fixed:

| Check | Expected | Actual |
|---|---|---|
| Login with wrong password | 401 Unauthorized | 200 OK with `{"reason": "Bad credentials"}` |
| Create booking without `firstname` | 400 Bad Request | 500 Internal Server Error |
| Checkout date before check-in | 400 Bad Request | Booking accepted |

## Run it locally

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium

pytest                       # everything
pytest -m api                # API only
pytest -m "ui and smoke"     # quick UI checks
pytest -m ui --headed --slowmo 300   # watch the browser
pytest --html=report.html --self-contained-html
```

## Project layout

```
api/            API client and JSON schemas
pages/          Page objects for the UI
tests/api/      API tests
tests/ui/       UI tests
conftest.py     Shared fixtures (login, API client, token, test data setup/teardown)
config.py       Environment-driven settings
.github/        CI pipeline
```

---
Author: Octavian Șerbănică, QA Automation Engineer. Available for test automation work on Upwork.
