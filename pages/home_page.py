from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.search_results_page import SearchResultsPage


class HomePage(BasePage):
    path = ""

    SEARCH_INPUT = (By.CSS_SELECTOR, "input[data-auto-id='searchinput-desktop']")
    SEARCH_DROPDOWN = (By.CSS_SELECTOR, "[data-auto-id='search-results-container']")
    SUGGESTIONS = (By.CSS_SELECTOR, "a[data-auto-id='search-suggestion']")
    QUICK_PRODUCTS = (By.CSS_SELECTOR, "a[data-auto-id='search-product']")
    # The "See all" link has no test id; it is the only dropdown link that leads to the search page.
    SEE_ALL_RESULTS = (By.CSS_SELECTOR, "[data-auto-id='search-results-container'] a[href*='/search?q=']")

    def is_search_input_visible(self) -> bool:
        return self.is_visible(self.SEARCH_INPUT)

    def type_search_query(self, query: str) -> "HomePage":
        self.click(self.SEARCH_INPUT)
        self.type(self.SEARCH_INPUT, query)
        self.visible(self.SEARCH_DROPDOWN)
        return self

    def suggestions(self) -> list[str]:
        return self.texts_of(self.SUGGESTIONS)

    def quick_product_names(self) -> list[str]:
        return self.texts_of(self.QUICK_PRODUCTS)

    def open_all_results(self) -> SearchResultsPage:
        self.click(self.SEE_ALL_RESULTS)
        results = SearchResultsPage(self.driver)
        results.wait_until_loaded()
        return results
