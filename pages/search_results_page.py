from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.product_page import ProductPage


class SearchResultsPage(BasePage):
    path = "search"

    HEADING = (By.CSS_SELECTOR, "h1[data-testid='search-heading-title']")
    PRODUCT_COUNT = (By.CSS_SELECTOR, "[data-testid='product-count-indicator']")
    # Regular result cards only: the featured carousel above them can contain other products.
    PRODUCT_CARDS = (By.CSS_SELECTOR, "article[data-testid='plp-product-card']")
    CARD_TITLE = (By.CSS_SELECTOR, "[data-testid='product-card-title']")
    CARD_LINK = (By.CSS_SELECTOR, "a[data-testid='product-card-description-link']")

    def wait_until_loaded(self) -> "SearchResultsPage":
        self.visible(self.HEADING)
        self.all_present(self.PRODUCT_CARDS)
        return self

    def heading(self) -> str:
        return self.text_of(self.HEADING)

    def product_count(self) -> int:
        digits = "".join(ch for ch in self.text_of(self.PRODUCT_COUNT) if ch.isdigit())
        return int(digits or 0)

    def product_titles(self, limit: int | None = None) -> list[str]:
        cards = self.all_present(self.PRODUCT_CARDS)[:limit]
        return [card.find_element(*self.CARD_TITLE).text.strip() for card in cards]

    def product_links(self, limit: int) -> list[str]:
        """Links are collected first, then opened one by one.

        Clicking a card and going back re-renders the grid, so stored elements would go stale.
        """
        cards = self.all_present(self.PRODUCT_CARDS)[:limit]
        return [card.find_element(*self.CARD_LINK).get_attribute("href") for card in cards]

    def open_product(self, url: str) -> ProductPage:
        self.driver.get(url)
        return ProductPage(self.driver)
