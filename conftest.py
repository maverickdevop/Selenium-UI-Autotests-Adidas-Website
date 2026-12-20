"""Fixtures: a fresh browser per test, ready-to-use pages, and a screenshot when a test fails."""
from __future__ import annotations

import re
from pathlib import Path

import pytest
from selenium import webdriver

from config.settings import settings
from pages.cookie_banner import CookieBanner
from pages.home_page import HomePage

REPORTS = Path(__file__).parent / "reports"


def pytest_addoption(parser):
    parser.addoption("--browser-name", default=settings.browser, choices=["chrome", "firefox"])
    parser.addoption("--headed", action="store_true", help="show the browser window")


def _create_driver(browser: str, headless: bool) -> webdriver.Remote:
    width, height = settings.window_size.split(",")
    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(int(width), int(height))
        return driver

    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={width},{height}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--lang=en-US")
    # Selenium Manager downloads a matching chromedriver automatically.
    return webdriver.Chrome(options=options)


@pytest.fixture
def driver(request):
    """A new browser for every test: tests do not share state and can run in any order."""
    headless = settings.headless and not request.config.getoption("--headed")
    driver = _create_driver(request.config.getoption("--browser-name"), headless)
    driver.set_page_load_timeout(settings.timeout * 3)
    yield driver
    driver.quit()


def _open_home(driver) -> HomePage:
    page = HomePage(driver).open()
    if page.is_access_denied():
        # Not a product bug: the site refused this network. Report it clearly instead of 6 timeouts.
        pytest.skip("adidas.fi bot protection denied access from this network")
    return page


@pytest.fixture
def fresh_home_page(driver) -> HomePage:
    """Home page exactly as a first-time visitor sees it (cookie banner included)."""
    return _open_home(driver)


@pytest.fixture
def home_page(driver) -> HomePage:
    """Home page with the cookie banner already dismissed."""
    page = _open_home(driver)
    CookieBanner(driver).dismiss_if_shown()
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Saves a screenshot and the page HTML of a failed test to reports/."""
    outcome = yield
    report = outcome.get_result()
    driver = item.funcargs.get("driver")
    if report.when == "call" and report.failed and driver is not None:
        REPORTS.mkdir(exist_ok=True)
        name = re.sub(r"[^\w-]+", "_", item.nodeid)[-120:]
        driver.save_screenshot(str(REPORTS / f"{name}.png"))
        (REPORTS / f"{name}.html").write_text(driver.page_source, encoding="utf-8")
        # Shown in the console and the HTML report: often enough to see what the browser really got.
        body = driver.execute_script("return document.body ? document.body.innerText : ''") or ""
        report.sections.append(("page at failure", f"URL: {driver.current_url}\nTitle: {driver.title}\n{body[:500]}"))
