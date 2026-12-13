import pytest

import config

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_service_is_up(api):
    response = api.ping()
    assert response.status_code == 201  # this API reports health with 201 Created


@pytest.mark.smoke
def test_valid_credentials_return_token(api):
    response = api.auth(config.API_USERNAME, config.API_PASSWORD)

    assert response.status_code == 200
    token = response.json().get("token")
    assert isinstance(token, str) and token, "Expected a non-empty token"


@pytest.mark.parametrize(
    "username, password",
    [("admin", "wrong"), ("nobody", "password123"), ("", "")],
    ids=["wrong-password", "unknown-user", "empty"],
)
def test_invalid_credentials_get_no_token(api, username, password):
    response = api.auth(username, password)
    body = response.json()

    assert "token" not in body
    assert body.get("reason") == "Bad credentials"


@pytest.mark.xfail(reason="Known defect: failed login returns 200 OK instead of 401 Unauthorized", strict=False)
def test_invalid_credentials_return_401(api):
    assert api.auth("admin", "wrong").status_code == 401


@pytest.mark.parametrize("method", ["update", "patch", "delete"])
def test_write_operations_require_token(api, booking, method):
    booking_id = booking["bookingid"]
    calls = {
        "update": lambda: api.update_booking(booking_id, booking["booking"]),
        "patch": lambda: api.patch_booking(booking_id, {"firstname": "Hacked"}),
        "delete": lambda: api.delete_booking(booking_id),
    }

    response = calls[method]()

    assert response.status_code == 403
    assert api.get_booking(booking_id).json()["firstname"] == booking["booking"]["firstname"], "Data changed without auth"


def test_invalid_token_is_rejected(api, booking):
    response = api.patch_booking(booking["bookingid"], {"firstname": "Hacked"}, token="not-a-real-token")
    assert response.status_code == 403
