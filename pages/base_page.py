from playwright.sync_api import Page


class BasePage:
    """Shared behaviour for all page objects. Locators use data-test attributes,
    which are stable across UI restyling, instead of CSS classes or XPath."""

    path = "/"

    def __init__(self, page: Page):
        self.page = page

    def by_test_id(self, value: str):
        return self.page.locator(f"[data-test='{value}']")
