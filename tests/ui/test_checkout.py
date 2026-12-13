import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage

pytestmark = pytest.mark.ui

PRODUCTS = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt"]


def _checkout_with(logged_in, products) -> CheckoutPage:
    for product in products:
        logged_in.add_to_cart(product)
    return logged_in.open_cart().checkout()


@pytest.mark.smoke
def test_end_to_end_purchase(logged_in):
    checkout = _checkout_with(logged_in, PRODUCTS).fill_details("Ana", "Popescu", "200100")

    subtotal = CheckoutPage.amount(checkout.subtotal.inner_text())
    tax = CheckoutPage.amount(checkout.tax.inner_text())
    total = CheckoutPage.amount(checkout.total.inner_text())
    assert total == pytest.approx(subtotal + tax), "Total must equal item subtotal plus tax"

    checkout.finish()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")


def test_subtotal_matches_selected_item_prices(logged_in):
    expected = 0.0
    for product in PRODUCTS:
        card = logged_in.items.filter(has_text=product)
        expected += float(card.locator("[data-test='inventory-item-price']").inner_text().replace("$", ""))
        logged_in.add_to_cart(product)

    checkout = logged_in.open_cart().checkout().fill_details("Ana", "Popescu", "200100")

    assert CheckoutPage.amount(checkout.subtotal.inner_text()) == pytest.approx(expected)


@pytest.mark.parametrize(
    "first, last, postal_code, expected_error",
    [
        ("", "Popescu", "200100", "First Name is required"),
        ("Ana", "", "200100", "Last Name is required"),
        ("Ana", "Popescu", "", "Postal Code is required"),
    ],
    ids=["no-first-name", "no-last-name", "no-postal-code"],
)
def test_checkout_form_validation(logged_in, first, last, postal_code, expected_error):
    checkout = _checkout_with(logged_in, PRODUCTS[:1]).fill_details(first, last, postal_code)

    expect(checkout.error).to_contain_text(expected_error)
