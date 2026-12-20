from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CookieBanner(BasePage):
    """The GDPR consent dialog shown on the first visit. A component, not a page: it can appear anywhere."""

    DIALOG = (By.CSS_SELECTOR, "dialog.cookie-consent-modal")
    ACCEPT = (By.CSS_SELECTOR, "[data-auto-id='glass-gdpr-default-consent-accept-button']")
    REJECT = (By.CSS_SELECTOR, "[data-auto-id='glass-gdpr-default-consent-reject-button-central']")

    def is_shown(self, timeout: float = 5) -> bool:
        return self.is_visible(self.DIALOG, timeout)

    def accept_all(self) -> None:
        self.click(self.ACCEPT)
        self.wait_until_hidden(self.DIALOG)

    def reject_all(self) -> None:
        self.click(self.REJECT)
        self.wait_until_hidden(self.DIALOG)

    def dismiss_if_shown(self) -> None:
        """Used by fixtures: tests that are not about cookies should not depend on the banner."""
        if self.is_shown():
            self.reject_all()
