from selenium.webdriver.common.by import By


class DropdownLocators:
    DROPDOWN_SELECT = (By.ID, "dropdown")


class CheckboxLocators:
    ALL_CHECKBOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")
