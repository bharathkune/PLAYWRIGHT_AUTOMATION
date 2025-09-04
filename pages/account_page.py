from pages.base_page import BasePage

class AccountPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Locators
        self.title_mr_radio = page.get_by_label("Mr.")
        self.title_mrs_radio = page.get_by_label("Mrs.")
        # self.name_input = page.get_by_placeholder("Name")
        # self.email_input = page.get_by_placeholder("Email")
        self.password_input = page.get_by_placeholder("Password")
        self.dob_day = page.locator("#days")
        self.dob_month = page.locator("#months")
        self.dob_year = page.locator("#years")
        self.newsletter_checkbox = page.get_by_label("Sign up for our newsletter!")
        self.offers_checkbox = page.get_by_label("Receive special offers from our partners!")
        self.firstname_input = page.get_by_placeholder("First name")
        self.lastname_input = page.get_by_placeholder("Last name")
        self.company_input = page.get_by_placeholder("Company")
        self.address1_input = page.get_by_placeholder("Address 1")
        self.address2_input = page.get_by_placeholder("Address 2")
        self.country_dropdown = page.locator("#country")
        self.state_input = page.get_by_placeholder("State")
        self.city_input = page.get_by_placeholder("City")
        self.zipcode_input = page.get_by_placeholder("Zipcode")
        self.mobile_input = page.get_by_placeholder("Mobile Number")
        self.create_account_btn = page.get_by_role("button", name="Create Account")
        self.account_created_heading = page.get_by_role("heading", name="Account Created!")
        self.continue_btn = page.get_by_role("link", name="Continue")
        self.logged_in_text = page.get_by_text("Logged in as")
        self.delete_account_btn = page.get_by_role("link", name="Delete Account")
        self.account_deleted_heading = page.get_by_role("heading", name="Account Deleted!")
        self.continue_after_delete_btn = page.get_by_role("link", name="Continue")

    # Actions
    def fill_account_form(self, user_data: dict):
        self.click(self.title_mr_radio)
        # self.fill(self.name_input, user_data["name"])
        # self.fill(self.email_input, user_data["email"])
        self.fill(self.password_input, user_data["password"])

        # DOB
        self.dob_day.select_option(user_data["dob"]["day"])
        self.dob_month.select_option(user_data["dob"]["month"])
        self.dob_year.select_option(user_data["dob"]["year"])

        # Checkboxes
        self.click(self.newsletter_checkbox)
        self.click(self.offers_checkbox)

        # Address details
        self.fill(self.firstname_input, user_data["firstname"])
        self.fill(self.lastname_input, user_data["lastname"])
        self.fill(self.company_input, user_data["company"])
        self.fill(self.address1_input, user_data["address1"])
        self.fill(self.address2_input, user_data["address2"])
        self.country_dropdown.select_option(user_data["country"])
        self.fill(self.state_input, user_data["state"])
        self.fill(self.city_input, user_data["city"])
        self.fill(self.zipcode_input, user_data["zipcode"])
        self.fill(self.mobile_input, user_data["mobile"])

    def submit_create_account(self):
        self.click(self.create_account_btn)

    def assert_account_created(self):
        self.assert_visible(self.account_created_heading, "ACCOUNT CREATED! heading should be visible")

    def click_continue(self):
        self.click(self.continue_btn)

    def assert_logged_in(self, username):
        self.assert_text(self.logged_in_text, f"Logged in as {username}")

    def delete_account(self):
        self.click(self.delete_account_btn)

    def assert_account_deleted(self):
        self.assert_visible(self.account_deleted_heading, "ACCOUNT DELETED! heading should be visible")
        self.click(self.continue_after_delete_btn)
