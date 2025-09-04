from pages.base_page import BasePage

class SignupPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        # Locators (semantic roles instead of CSS)
        self.home_link = page.get_by_role("link", name="Home")
        self.signup_login_btn = page.get_by_role("link", name="Signup / Login")
        self.new_user_heading = page.get_by_role("heading", name="New User Signup!")
        self.name_input = page.get_by_placeholder("Name")
        self.email_input = page.locator("form").filter(has_text="Signup").get_by_placeholder("Email Address")
        self.signup_btn = page.get_by_role("button", name="Signup")
        self.account_info_header = page.get_by_role("heading", name="Enter Account Information")

    def navigate(self, url: str = "http://automationexercise.com"):
        super().navigate(url)
    
    def assert_home_visible(self):
        self.assert_visible(self.home_link, "Home link should be visible")
    
    def click_signup_login(self):
        self.click(self.signup_login_btn)

    def assert_new_user_signup_visible(self):
        self.assert_visible(self.new_user_heading, "New User Signup! heading should be visible")

    def signup(self, name: str, email: str):
        self.fill(self.name_input, name)
        self.fill(self.email_input, email)
        
    def click_submit_signup(self):
        self.click(self.signup_btn)
        self.wait_for_element(self.account_info_header)
    
    def assert_account_information_header(self):
        self.assert_text(self.account_info_header, "Enter Account Information")
       
