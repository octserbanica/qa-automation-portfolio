import re

import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui

INVENTORY_URL = re.compile(r".*/inventory\.html$")


@pytest.mark.smoke
def test_standard_user_lands_on_inventory(login_page):
    inventory = login_page.login("standard_user")

    expect(inventory.page).to_have_url(INVENTORY_URL)
    expect(inventory.title).to_have_text("Products")
    expect(inventory.items).to_have_count(6)


def test_locked_out_user_sees_clear_error(login_page):
    login_page.login("locked_out_user")

    expect(login_page.error).to_contain_text("this user has been locked out")
    expect(login_page.page).not_to_have_url(INVENTORY_URL)


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("", "", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("standard_user", "wrong_password", "do not match any user"),
        ("unknown_user", "secret_sauce", "do not match any user"),
    ],
    ids=["empty-form", "missing-password", "wrong-password", "unknown-user"],
)
def test_invalid_login_is_rejected(login_page, username, password, expected_error):
    login_page.fill_credentials(username, password)
    login_page.submit.click()

    expect(login_page.error).to_contain_text(expected_error)


def test_inventory_is_protected_without_login(page):
    page.goto("/inventory.html")

    expect(page.locator("[data-test='error']")).to_contain_text("only access '/inventory.html' when you are logged in")
