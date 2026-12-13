import pytest
from jsonschema import validate

import config
from api import schemas

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_create_booking_returns_contract_and_echoes_data(api, token, booking_payload):
    response = api.create_booking(booking_payload)

    assert response.status_code == 200
    body = response.json()
    validate(body, schemas.CREATED_BOOKING)
    assert body["booking"] == booking_payload

    api.delete_booking(body["bookingid"], token)


def test_get_booking_by_id(api, booking):
    response = api.get_booking(booking["bookingid"])

    assert response.status_code == 200
    validate(response.json(), schemas.BOOKING)
    assert response.json() == booking["booking"]


def test_list_bookings_contract(api, booking):
    response = api.list_bookings()

    assert response.status_code == 200
    validate(response.json(), schemas.BOOKING_ID_LIST)
    assert booking["bookingid"] in {item["bookingid"] for item in response.json()}


def test_filter_by_name_finds_booking(api, booking):
    response = api.list_bookings(firstname=booking["booking"]["firstname"], lastname=booking["booking"]["lastname"])

    assert booking["bookingid"] in {item["bookingid"] for item in response.json()}


def test_full_update(api, token, booking, booking_payload):
    updated = {**booking_payload, "firstname": "Ion", "totalprice": 400, "depositpaid": False}

    response = api.update_booking(booking["bookingid"], updated, token)

    assert response.status_code == 200
    assert response.json() == updated
    assert api.get_booking(booking["bookingid"]).json() == updated


def test_partial_update_changes_only_given_fields(api, token, booking):
    response = api.patch_booking(booking["bookingid"], {"additionalneeds": "Late checkout"}, token)

    assert response.status_code == 200
    expected = {**booking["booking"], "additionalneeds": "Late checkout"}
    assert api.get_booking(booking["bookingid"]).json() == expected


def test_delete_removes_booking(api, token, booking_payload):
    booking_id = api.create_booking(booking_payload).json()["bookingid"]

    response = api.delete_booking(booking_id, token)

    assert response.status_code in (200, 201, 204)
    assert api.get_booking(booking_id).status_code == 404


def test_unknown_booking_returns_404(api):
    assert api.get_booking(999_999_999).status_code == 404


def test_response_time_is_reasonable(api, booking):
    response = api.get_booking(booking["bookingid"])
    assert response.elapsed.total_seconds() < config.API_TIMEOUT_S / 3


# --- negative / validation: documented defects of the demo API ---

@pytest.mark.xfail(reason="Known defect: missing required field returns 500 instead of 400", strict=False)
def test_missing_required_field_returns_400(api, booking_payload):
    payload = {k: v for k, v in booking_payload.items() if k != "firstname"}
    assert api.create_booking(payload).status_code == 400


@pytest.mark.xfail(reason="Known defect: checkout before checkin is accepted", strict=False)
def test_checkout_before_checkin_is_rejected(api, booking_payload):
    payload = {**booking_payload, "bookingdates": {"checkin": "2027-03-05", "checkout": "2027-03-01"}}
    assert api.create_booking(payload).status_code == 400
