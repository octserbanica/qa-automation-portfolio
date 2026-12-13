import re

from pages.base_page import BasePage


def slug(product_name: str) -> str:
    """'Sauce Labs Backpack' -> 'sauce-labs-backpack' (the demo site's data-test convention)."""
    return re.sub(r"[^a-z0-9]+", "-", product_name.lower()).strip("-")


class InventoryPage(BasePage):
    path = "/inventory.html"

    @property
    def title(self):
        return self.by_test_id("title")

    @property
    def items(self):
        return self.by_test_id("inventory-item")

    @property
    def item_names(self):
        return self.by_test_id("inventory-item-name")

    @property
    def item_prices(self):
        return self.by_test_id("inventory-item-price")

    @property
    def cart_badge(self):
        return self.by_test_id("shopping-cart-badge")

    def sort_by(self, option_value: str) -> "InventoryPage":
        """option_value: az, za, lohi, hilo"""
        self.by_test_id("product-sort-container").select_option(option_value)
        return self

    def prices(self) -> list[float]:
        return [float(text.replace("$", "")) for text in self.item_prices.all_inner_texts()]

    def add_to_cart(self, product_name: str) -> "InventoryPage":
        self.by_test_id(f"add-to-cart-{slug(product_name)}").click()
        return self

    def remove_from_cart(self, product_name: str) -> "InventoryPage":
        self.by_test_id(f"remove-{slug(product_name)}").click()
        return self

    def open_cart(self):
        from pages.cart_page import CartPage

        self.by_test_id("shopping-cart-link").click()
        return CartPage(self.page)
