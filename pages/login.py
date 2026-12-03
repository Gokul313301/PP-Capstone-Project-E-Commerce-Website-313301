from pages.basePage import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):
    loginAccounts=[]
    def __init__(self,page):
        self.page=page
        self.NAME_FIELD = "input[data-qa='signup-name']"
        self.EMAIL_FIELD = "input[data-qa='signup-email']"
        self.SIGNUP_BUTTON = "button[data-qa='signup-button']"
        self.LOGIN_EMAIL = "input[data-qa='login-email']"
        self.LOGIN_PASSWORD = "input[data-qa='login-password']"
        self.LOGIN_BUTTON = "button[data-qa='login-button']"
        self.LOGIN_TEXT = "Login to your account"
        self.LOGIN_ERROR_TEXT = "Your email or password is incorrect!"

    def navigate(self):
        self.page.goto("https://automationexercise.com/login")

    def signup(self, name, email):
        self.fill(self.NAME_FIELD, name)
        self.fill(self.EMAIL_FIELD, email)
        self.click(self.SIGNUP_BUTTON)
        self.loginAccounts.append(email)

    def verify_login_page(self):

        expect(
            self.page.get_by_text(
                self.LOGIN_TEXT
            )
        ).to_be_visible()

    def login(self, email, password):

        self.fill(
            self.LOGIN_EMAIL,
            email
        )

        self.fill(
            self.LOGIN_PASSWORD,
            password
        )

        self.click(
            self.LOGIN_BUTTON
        )

    def verify_invalid_login_error(self):
        expect(
            self.page.get_by_text(
                self.LOGIN_ERROR_TEXT
            )
        ).to_be_visible()