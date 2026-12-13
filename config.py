"""Central test configuration. Every value can be overridden with an environment variable,
so the same suite runs against another environment without code changes."""

import os

UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")
API_BASE_URL = os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")

# Public demo credentials published on the demo sites themselves.
UI_PASSWORD = os.getenv("UI_PASSWORD", "secret_sauce")
API_USERNAME = os.getenv("API_USERNAME", "admin")
API_PASSWORD = os.getenv("API_PASSWORD", "password123")

API_TIMEOUT_S = float(os.getenv("API_TIMEOUT_S", "15"))
