"""Thin client for the Restful Booker API.

Methods return the raw `requests.Response` so tests can assert on status codes,
headers and timing, not just on the parsed body."""

import requests

import config


class BookerClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json", "Content-Type": "application/json"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        kwargs.setdefault("timeout", config.API_TIMEOUT_S)
        return self.session.request(method, self._url(path), **kwargs)

    @staticmethod
    def _auth(token: str) -> dict:
        return {"Cookie": f"token={token}"}

    # --- health / auth ---
    def ping(self) -> requests.Response:
        return self._request("GET", "/ping")

    def auth(self, username: str, password: str) -> requests.Response:
        return self._request("POST", "/auth", json={"username": username, "password": password})

    def create_token(self, username: str, password: str) -> str:
        response = self.auth(username, password)
        response.raise_for_status()
        token = response.json().get("token")
        if not token:
            raise RuntimeError(f"No token returned: {response.text}")
        return token

    # --- bookings ---
    def list_bookings(self, **filters) -> requests.Response:
        return self._request("GET", "/booking", params=filters)

    def get_booking(self, booking_id: int) -> requests.Response:
        return self._request("GET", f"/booking/{booking_id}")

    def create_booking(self, payload: dict) -> requests.Response:
        return self._request("POST", "/booking", json=payload)

    def update_booking(self, booking_id: int, payload: dict, token: str | None = None) -> requests.Response:
        headers = self._auth(token) if token else {}
        return self._request("PUT", f"/booking/{booking_id}", json=payload, headers=headers)

    def patch_booking(self, booking_id: int, payload: dict, token: str | None = None) -> requests.Response:
        headers = self._auth(token) if token else {}
        return self._request("PATCH", f"/booking/{booking_id}", json=payload, headers=headers)

    def delete_booking(self, booking_id: int, token: str | None = None) -> requests.Response:
        headers = self._auth(token) if token else {}
        return self._request("DELETE", f"/booking/{booking_id}", headers=headers)
