from selenium.webdriver.common.by import By


class LoginLocators:
    USERNAME_INPUT  = (By.ID, "username")
    PASSWORD_INPUT  = (By.ID, "password")
    LOGIN_BUTTON    = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "#flash.success")
    ERROR_MESSAGE   = (By.CSS_SELECTOR, "#flash.error")
    FLASH_MESSAGE   = (By.ID, "flash")
    LOGOUT_BUTTON   = (By.CSS_SELECTOR, "a[href='/logout']")
    SECURE_HEADER   = (By.TAG_NAME, "h2")
