from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    path = "/cart.html"

    @property
    def item_names(self):
        return self.by_test_id("inventory-item-name")

    def checkout(self) -> CheckoutPage:
        self.by_test_id("checkout").click()
        return CheckoutPage(self.page)
