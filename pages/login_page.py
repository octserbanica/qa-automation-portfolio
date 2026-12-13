import config
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    path = "/"

    @property
    def username(self):
        return self.by_test_id("username")

    @property
    def password(self):
        return self.by_test_id("password")

    @property
    def submit(self):
        return self.by_test_id("login-button")

    @property
    def error(self):
        return self.by_test_id("error")

    def open(self) -> "LoginPage":
        self.page.goto(self.path)
        return self

    def fill_credentials(self, username: str, password: str = config.UI_PASSWORD) -> "LoginPage":
        self.username.fill(username)
        self.password.fill(password)
        return self

    def login(self, username: str, password: str = config.UI_PASSWORD) -> InventoryPage:
        self.fill_credentials(username, password)
        self.submit.click()
        return InventoryPage(self.page)
