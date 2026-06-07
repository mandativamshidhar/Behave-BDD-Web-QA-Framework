from behave import given, when, then
from features.pages.login_page import LoginPage


def get_page(context):
    if not hasattr(context, "login_page"):
        context.login_page = LoginPage(context.driver, timeout=context.config_obj.explicit_wait)
    return context.login_page


@given("I am on the login page")
def step_navigate_to_login(context):
    get_page(context).navigate(context.config_obj.base_url)


@when('I enter username "{username}"')
def step_enter_username(context, username):
    get_page(context).enter_username(username)


@when('I enter password "{password}"')
def step_enter_password(context, password):
    get_page(context).enter_password(password)


@when("I click the Login button")
def step_click_login(context):
    get_page(context).click_login()


@when('I login with username "{username}" and password "{password}"')
def step_login(context, username, password):
    get_page(context).login(username, password)


@when("I click the Logout button")
def step_click_logout(context):
    get_page(context).click_logout()


@when("I submit the login form with empty credentials")
def step_submit_empty_credentials(context):
    page = get_page(context)
    page.enter_username("")
    page.enter_password("")
    page.click_login()


@then("I should be redirected to the secure area")
def step_verify_secure_area(context):
    page = get_page(context)
    assert page.is_on_secure_area(), \
        "Expected /secure but got: " + page.get_current_url()


@then("I should remain on the login page")
def step_verify_on_login_page(context):
    page = get_page(context)
    assert page.is_on_login_page(), \
        "Expected /login but got: " + page.get_current_url()


@then("I should be redirected to the login page")
def step_verify_redirected_to_login(context):
    page = get_page(context)
    assert page.is_on_login_page(), \
        "Expected /login but got: " + page.get_current_url()


@then("I should see a success flash message")
def step_verify_success_message(context):
    page = get_page(context)
    assert page.is_success_message_displayed(), \
        "Success message not visible. Flash: " + page.get_flash_message()


@then("I should see an error flash message")
def step_verify_error_message(context):
    page = get_page(context)
    assert page.is_error_message_displayed(), \
        "Error message not visible. Flash: " + page.get_flash_message()


@then("the logout button should be visible")
def step_verify_logout_visible(context):
    assert get_page(context).is_logout_button_visible(), \
        "Logout button is not visible"
