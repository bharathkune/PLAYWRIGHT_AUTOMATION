from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        print(f"🌍 Navigating to {url}")
        self.page.goto(url)

    def click(self, locator):
        print(f"🖱️ Clicking element -> {locator}")
        locator.click()

    def fill(self, locator, text: str):
        print(f"⌨️ Filling -> {locator} with {text}")
        locator.fill(text)

    def wait_for_element(self, locator, timeout: int = 5000):
        print(f"⏳ Waiting for element -> {locator}")
        locator.wait_for(state="visible", timeout=timeout)
    
    def assert_visible(self, locator, description: str = ""):
        """
        Assert that the element is visible.
        :param locator: Playwright locator
        :param description: Optional message for logging
        """
        print(f"🔎 Asserting element visible -> {description or locator}")
        expect(locator).to_be_visible()

    def assert_text(self, locator, expected: str, ignore_case: bool = True):
        """
        Assert that the locator's inner text matches expected.
        By default comparison is case-insensitive.
        """
        actual = locator.inner_text().strip()
        if ignore_case:
            assert actual.lower() == expected.lower(), (
                f"❌ Assertion failed!\nExpected (case-insensitive): {expected}\nGot: {actual}"
            )
        else:
            assert actual == expected, (
                f"❌ Assertion failed!\nExpected: {expected}\nGot: {actual}"
            )
        print(f"✅ Verified text -> {expected}")

    def take_screenshot(self, path: str):
        self.page.screenshot(path=path)
        print(f"📸 Screenshot saved at {path}")
