import logging

from utils.base_page import BasePage
from features.locators.login_locators import LoginLocators

logger = logging.getLogger(__name__)


class LoginPage(BasePage):

    def navigate(self, base_url):
        self.open(base_url + "/login")
        return self

    def enter_username(self, username):
        self.type_text(LoginLocators.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        self.type_text(LoginLocators.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        self.click(LoginLocators.LOGIN_BUTTON)
        return self

    def login(self, username, password):
        return self.enter_username(username).enter_password(password).click_login()

    def click_logout(self):
        self.click(LoginLocators.LOGOUT_BUTTON)
        return self

    def get_flash_message(self):
        return self.get_text(LoginLocators.FLASH_MESSAGE)

    def is_success_message_displayed(self):
        return self.is_element_visible(LoginLocators.SUCCESS_MESSAGE)

    def is_error_message_displayed(self):
        return self.is_element_visible(LoginLocators.ERROR_MESSAGE)

    def is_logout_button_visible(self):
        return self.is_element_visible(LoginLocators.LOGOUT_BUTTON)

    def is_on_login_page(self):
        return "/login" in self.get_current_url()

    def is_on_secure_area(self):
        return "/secure" in self.get_current_url()
