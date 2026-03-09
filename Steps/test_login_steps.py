import time

import pytest
from pytest_bdd import scenarios, given, when, then

from Pages.DashbordPage import DashboardPage
from Pages.LoginPage import LoginPage

scenarios("../Features/login.feature")
@pytest.fixture
@given("user is on login page")
def open_login_page(driver):
    page = LoginPage(driver)
    page.open()

@then("username textbox should be visible")
def validate_username(driver):
    page = LoginPage(driver)
    assert page.is_username_displayed()

@then("password textbox should be visible")
def validate_password(driver):
    page = LoginPage(driver)
    assert page.is_password_displayed()

@then("submit button should be visible")
def validate_button(driver):
    page = LoginPage(driver)
    assert page.is_submit_button_enabled()


@when("user enters valid username and password")
def valid_credentials(driver):
    page = LoginPage(driver)
    page1 = DashboardPage(driver)
    page.enter_username("poojahepzy0@gmail.com")
    page.enter_password("Jesus4me#")
    page1.close_popup()

@when("user enters invalid username and password")
def invalid_credentials(driver):
    page = LoginPage(driver)
    page.enter_username("invalid@email.com")
    page.enter_password("wrongpassword")
@when("user clicks login button")
def click_login(driver):
    page = LoginPage(driver)
    page.click_submit()
@then("login should fail")
def login_fail(driver):
    assert "login" in driver.current_url.lower()

@given("user logged in with valid credentials")
def login(driver):
    page = LoginPage(driver)
    page1=DashboardPage(driver)
    page.open()
    page.login("poojahepzy0@gmail.com", "Jesus4me#")
    time.sleep(10)
    page1.close_popup()
@then("user should login successfully")
def login_success(driver):
    assert "dashboard" in driver.current_url.lower()

@when("user clicks logout")
def logout(driver):
    page1 = DashboardPage(driver)
    page1.logout()

@then("user should be redirected to login page")
def redirected(driver):
     assert "dashboard" in driver.current_url.lower()