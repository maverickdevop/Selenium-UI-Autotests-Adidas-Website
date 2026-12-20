"""Generic helpers shared by all Page Objects.

Page Objects only find elements and perform actions; they return data, and the tests decide what is correct.
"""
from __future__ import annotations

from urllib.parse import urljoin

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import settings

Locator = tuple[str, str]


class BasePage:
    path = ""  # page address relative to BASE_URL

    def __init__(self, driver: WebDriver, timeout: int = settings.timeout):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    # --- navigation ---
    def open(self):
        self.driver.get(urljoin(settings.base_url, self.path))
        return self

    @property
    def title(self) -> str:
        return self.driver.title

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    # --- finding elements (always with explicit waits, never time.sleep) ---
    def visible(self, locator: Locator) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def all_visible(self, locator: Locator) -> list[WebElement]:
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def all_present(self, locator: Locator) -> list[WebElement]:
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def is_visible(self, locator: Locator, timeout: float | None = None) -> bool:
        """Returns False instead of raising, for checks like 'is the banner shown?'."""
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # --- actions ---
    def click(self, locator: Locator) -> None:
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator: Locator, text: str) -> None:
        field = self.visible(locator)
        field.clear()
        field.send_keys(text)

    def text_of(self, locator: Locator) -> str:
        return self.visible(locator).text.strip()

    def texts_of(self, locator: Locator) -> list[str]:
        return [element.text.strip() for element in self.all_visible(locator)]

    def wait_until_hidden(self, locator: Locator) -> None:
        self.wait.until(EC.invisibility_of_element_located(locator))
