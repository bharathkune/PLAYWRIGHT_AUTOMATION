import pytest
import json
from pages.signup_page import SignupPage
from pages.account_page import AccountPage

with open("data/config.json") as f:
    test_data = json.load(f)
    user_list = test_data["user_data"]

print("\n🔹 Loaded Test Data from JSON:")
for u in user_list:
    print(f"   ➡ Name: {u['name']}, Email: {u['email']}")


@pytest.mark.smoke
@pytest.mark.parametrize("user_data", user_list)
def test_Signup(browserInstance, user_data):
    signup = SignupPage(browserInstance)
    account = AccountPage(browserInstance)
    name = user_data["name"]
    email = user_data["email"]

    print(f"\n🚀 Running test with -> Name: {name}, Email: {email}")

    """ Test Case: Signup """
    """Verify Signup Flow"""
    signup = SignupPage(browserInstance)

    """Navigate to url"""
    signup.navigate()

    signup.assert_home_visible()

    """Click on 'Signup / Login' button"""
    signup.click_signup_login()

    """Verify "New User Signup!"""
    signup.assert_new_user_signup_visible()

    """Enter name and email address"""
    signup.signup(name, email)

    """ Click Signup"""
    signup.click_submit_signup()

    """Verify "ENTER ACCOUNT INFORMATION"""
    signup.assert_account_information_header()

    account.fill_account_form(user_data)
    account.submit_create_account()
    account.assert_account_created()
    account.click_continue()
    account.assert_logged_in(user_data["name"])
    account.delete_account()
    account.assert_account_deleted()
