import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


@pytest.mark.parametrize(
    "option, key, reverse",
    [("lohi", "price", False), ("hilo", "price", True), ("az", "name", False), ("za", "name", True)],
    ids=["price-low-high", "price-high-low", "name-a-z", "name-z-a"],
)
def test_sorting(logged_in, option, key, reverse):
    logged_in.sort_by(option)

    values = logged_in.prices() if key == "price" else logged_in.item_names.all_inner_texts()
    assert values == sorted(values, reverse=reverse), f"Products not sorted by {key} ({option}): {values}"


@pytest.mark.smoke
def test_cart_badge_tracks_add_and_remove(logged_in):
    logged_in.add_to_cart("Sauce Labs Backpack").add_to_cart("Sauce Labs Bike Light")
    expect(logged_in.cart_badge).to_have_text("2")

    logged_in.remove_from_cart("Sauce Labs Backpack")
    expect(logged_in.cart_badge).to_have_text("1")

    logged_in.remove_from_cart("Sauce Labs Bike Light")
    expect(logged_in.cart_badge).to_have_count(0)


def test_cart_contains_selected_products(logged_in):
    selected = ["Sauce Labs Backpack", "Sauce Labs Onesie"]
    for product in selected:
        logged_in.add_to_cart(product)

    cart = logged_in.open_cart()

    assert sorted(cart.item_names.all_inner_texts()) == sorted(selected)
