from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@given("I am on the dropdown page")
def step_navigate_to_dropdown(context):
    context.driver.get(context.config_obj.base_url + "/dropdown")


@when('I select "{option}" from the dropdown')
def step_select_dropdown_option(context, option):
    wait = WebDriverWait(context.driver, context.config_obj.explicit_wait)
    el = wait.until(EC.presence_of_element_located((By.ID, "dropdown")))
    Select(el).select_by_visible_text(option)
    context.selected_option = option


@then('the selected dropdown value should be "{expected}"')
def step_verify_dropdown_selection(context, expected):
    el = context.driver.find_element(By.ID, "dropdown")
    actual = Select(el).first_selected_option.text
    assert actual == expected, \
        "Expected '%s' but got '%s'" % (expected, actual)
