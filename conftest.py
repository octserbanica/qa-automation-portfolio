import pytest

import config
from api.booker_client import BookerClient
from pages.login_page import LoginPage

# ---------- UI ----------

@pytest.fixture(scope="session")
def base_url():
    # Used by pytest-playwright so page.goto("/") resolves against the UI under test.
    return config.UI_BASE_URL


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page).open()


@pytest.fixture
def logged_in(login_page):
    """Inventory page for the standard user, ready to use."""
    return login_page.login("standard_user")


# ---------- API ----------

@pytest.fixture(scope="session")
def api() -> BookerClient:
    return BookerClient(config.API_BASE_URL)


@pytest.fixture(scope="session")
def token(api) -> str:
    return api.create_token(config.API_USERNAME, config.API_PASSWORD)


@pytest.fixture
def booking_payload() -> dict:
    return {
        "firstname": "Ana",
        "lastname": "Popescu",
        "totalprice": 250,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-03-01", "checkout": "2027-03-05"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking(api, token, booking_payload):
    """Creates a booking for the test and deletes it afterwards, so tests stay independent."""
    created = api.create_booking(booking_payload).json()
    yield created
    api.delete_booking(created["bookingid"], token)
