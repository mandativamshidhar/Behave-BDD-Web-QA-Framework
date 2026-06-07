from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

CHECKBOX_LOCATOR = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")


def get_checkbox(context, index):
    wait = WebDriverWait(context.driver, context.config_obj.explicit_wait)
    checkboxes = wait.until(EC.presence_of_all_elements_located(CHECKBOX_LOCATOR))
    return checkboxes[index - 1]


@given("I am on the checkboxes page")
def step_navigate_to_checkboxes(context):
    context.driver.get(context.config_obj.base_url + "/checkboxes")


@given("checkbox number {index:d} is already checked")
def step_ensure_checked(context, index):
    cb = get_checkbox(context, index)
    if not cb.is_selected():
        cb.click()


@when("I check checkbox number {index:d}")
def step_check_checkbox(context, index):
    cb = get_checkbox(context, index)
    if not cb.is_selected():
        cb.click()


@when("I uncheck checkbox number {index:d}")
def step_uncheck_checkbox(context, index):
    cb = get_checkbox(context, index)
    if cb.is_selected():
        cb.click()


@then("checkbox number {index:d} should be checked")
def step_verify_checked(context, index):
    cb = get_checkbox(context, index)
    assert cb.is_selected(), \
        "Expected checkbox %d to be checked but it was not" % index


@then("checkbox number {index:d} should not be checked")
def step_verify_unchecked(context, index):
    cb = get_checkbox(context, index)
    assert not cb.is_selected(), \
        "Expected checkbox %d to be unchecked but it was checked" % index
