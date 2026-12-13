from pages.base_page import BasePage


class CheckoutPage(BasePage):
    @property
    def error(self):
        return self.by_test_id("error")

    @property
    def subtotal(self):
        return self.by_test_id("subtotal-label")

    @property
    def tax(self):
        return self.by_test_id("tax-label")

    @property
    def total(self):
        return self.by_test_id("total-label")

    @property
    def complete_header(self):
        return self.by_test_id("complete-header")

    def fill_details(self, first: str, last: str, postal_code: str) -> "CheckoutPage":
        self.by_test_id("firstName").fill(first)
        self.by_test_id("lastName").fill(last)
        self.by_test_id("postalCode").fill(postal_code)
        self.by_test_id("continue").click()
        return self

    def finish(self) -> "CheckoutPage":
        self.by_test_id("finish").click()
        return self

    @staticmethod
    def amount(label_text: str) -> float:
        """'Item total: $29.99' -> 29.99"""
        return float(label_text.split("$")[-1])
