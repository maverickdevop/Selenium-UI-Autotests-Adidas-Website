"""Product search on adidas.fi: from the home page to the product page."""
import pytest

from config import test_data as data
from pages.cookie_banner import CookieBanner
from pages.home_page import HomePage


@pytest.mark.smoke
def test_home_page_has_expected_title(home_page):
    assert data.HOME_TITLE in home_page.title


def test_cookie_banner_can_be_accepted(driver):
    HomePage(driver).open()
    banner = CookieBanner(driver)

    assert banner.is_shown(), "cookie banner is not shown on the first visit"
    banner.accept_all()
    assert not banner.is_shown(timeout=2), "cookie banner is still visible after accepting"


@pytest.mark.smoke
def test_search_input_is_visible(home_page):
    assert home_page.is_search_input_visible()


def test_search_suggests_matching_products(home_page):
    home_page.type_search_query(data.SEARCH_QUERY)

    names = home_page.quick_product_names()
    assert names, "the search dropdown shows no products"
    not_matching = [n for n in names if data.EXPECTED_KEYWORD not in n.lower()]
    assert not not_matching, f"products that do not match '{data.EXPECTED_KEYWORD}': {not_matching}"

    suggestions = home_page.suggestions()
    assert any(data.EXPECTED_KEYWORD in s.lower() for s in suggestions), f"no matching suggestion in {suggestions}"


@pytest.mark.smoke
def test_see_all_opens_search_results(home_page):
    results = home_page.type_search_query(data.SEARCH_QUERY).open_all_results()

    assert data.EXPECTED_KEYWORD in results.heading().lower()
    assert results.product_count() > 0
    titles = results.product_titles(limit=10)
    not_matching = [t for t in titles if data.EXPECTED_KEYWORD not in t.lower()]
    assert not not_matching, f"results that do not match '{data.EXPECTED_KEYWORD}': {not_matching}"


def test_product_cards_open_matching_product_pages(home_page):
    results = home_page.type_search_query(data.SEARCH_QUERY).open_all_results()
    links = results.product_links(limit=data.PRODUCTS_TO_CHECK)
    assert len(links) == data.PRODUCTS_TO_CHECK, f"expected {data.PRODUCTS_TO_CHECK} product cards, got {len(links)}"

    problems = []
    for url in links:
        product = results.open_product(url)
        title = product.product_title()
        if data.EXPECTED_KEYWORD not in title.lower():
            problems.append(f"{url}: title '{title}'")
        if not product.has_add_to_bag_button():
            problems.append(f"{url}: no 'Add to bag' button")
    # All cards are checked before failing, so one run shows every broken product.
    assert not problems, "\n".join(problems)
