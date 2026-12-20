from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "h1[data-auto-id='product-title']")
    PRICE = (By.CSS_SELECTOR, "[data-testid='main-price']")
    ADD_TO_BAG = (By.CSS_SELECTOR, "button[data-auto-id='add-to-bag']")

    def product_title(self) -> str:
        return self.text_of(self.TITLE)

    def has_price(self) -> bool:
        return self.is_visible(self.PRICE)

    def has_add_to_bag_button(self) -> bool:
        return self.is_visible(self.ADD_TO_BAG)
