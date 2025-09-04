import os
import pytest
from datetime import datetime
import allure


# --------------------------
# CLI Options
# --------------------------
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="Browser to run tests against: chrome or firefox"
    )
    parser.addoption(
        "--url_name",
        action="store",
        default="https://automationexercise.com",
        help="Base application URL"
    )


# --------------------------
# Browser Fixture
# --------------------------
@pytest.fixture
def browserInstance(playwright, request):
    browser_name = request.config.getoption("--browser_name")
    url_name = request.config.getoption("--url_name")

    # Ensure reports/screenshots folder exists
    reports_dir = os.path.join(os.getcwd(), "reports", "screenshots")
    os.makedirs(reports_dir, exist_ok=True)

    # Launch browser
    if browser_name == "chrome":
        browser = playwright.chromium.launch(
            headless=False,
            channel="chrome",
            args=["--start-maximized"]
        )
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    context = browser.new_context(no_viewport=True)
    page = context.new_page()
    page.goto(url_name)

    yield page

    context.close()
    browser.close()


# --------------------------
# Hook: Capture Screenshot on Failure + Embed in HTML Report
# --------------------------
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("browserInstance", None)
        if page:
            reports_dir = os.path.join(os.getcwd(), "reports", "screenshots")
            os.makedirs(reports_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = rep.nodeid.replace("::", "_").replace("/", "_")
            screenshot_path = os.path.join(reports_dir, f"{test_name}_{timestamp}.png")

            page.screenshot(path=screenshot_path, full_page=True)
            print(f"📸 Screenshot saved at {screenshot_path}")

             # Attach to Allure
            with open(screenshot_path, "rb") as f:
                allure.attach(
                    f.read(),
                    name=f"Screenshot_{timestamp}",
                    attachment_type=allure.attachment_type.PNG
                )
            # Embed into pytest-html report
            if item.config.pluginmanager.hasplugin("html"):
                extra = getattr(rep, "extra", [])
                html = f'<div><img src="{screenshot_path}" alt="screenshot" style="width:600px;height:auto;" onclick="window.open(this.src)" /></div>'
                from pytest_html import extras
                extra.append(extras.html(html))
                rep.extra = extra


# --------------------------
# Hook: Configure pytest-html report path
# --------------------------
def pytest_configure(config):
    if not config.option.htmlpath:
        reports_dir = os.path.join(os.getcwd(), "reports")
        os.makedirs(reports_dir, exist_ok=True)
        config.option.htmlpath = os.path.join(reports_dir, "report.html")


# Needed so pytest-html plugin is accessible in makereport
def pytest_html_report_title(report):
    report.title = "Playwright Test Report"
