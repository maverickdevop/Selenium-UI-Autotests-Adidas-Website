# Selenium UI tests for adidas.fi (Python, pytest, Page Object Model)

UI test automation for the product search on [adidas.fi](https://www.adidas.fi/):
from the home page and the cookie banner, through search suggestions and the results page,
to the product pages.

> This is a demo project against a live public website. The catalogue and the markup can change at any time.
> Locators were last checked against the live site in December 2026.

## What is tested

| Test | What it checks |
|---|---|
| `test_home_page_has_expected_title` | the home page opens with the expected title |
| `test_cookie_banner_can_be_accepted` | a first-time visitor sees the GDPR banner, and it closes after "Accept all" |
| `test_search_input_is_visible` | the search box is available |
| `test_search_suggests_matching_products` | typing a query shows suggestions and products that match it |
| `test_see_all_opens_search_results` | "See all" opens the results page: heading, product count, matching titles |
| `test_product_cards_open_matching_product_pages` | the first N product cards lead to product pages with a matching title and an "Add to bag" button |

## How it is built

- **Page Object Model.** `BasePage` has the shared helpers. Each page (`HomePage`, `SearchResultsPage`, `ProductPage`)
  and the `CookieBanner` component inherit from it and expose actions and data. **Assertions live in the tests**, not in the pages.
- **Independent tests.** Every test gets its own browser (function-scoped fixture), so tests can run alone or in any order.
  The `home_page` fixture opens the site and dismisses the cookie banner, so only the cookie test depends on the banner.
- **Stable locators.** CSS selectors on the site's own test attributes (`data-auto-id`, `data-testid`) instead of long positional XPath.
- **Explicit waits only**, no `time.sleep`.
- **No stale elements.** Product links are collected first and then opened one by one, instead of clicking cards and going back.
- **Checks that report everything.** The product-page test checks every card first and then lists all problems at once.
- **Configuration without code changes.** `BASE_URL`, `BROWSER`, `HEADLESS`, `TIMEOUT` and `WINDOW_SIZE` come from environment variables or `.env` (see `.env.example`).
  Test data is kept in `config/test_data.py`.
- **Failure artefacts.** A failed test saves a screenshot and the page HTML to `reports/` and prints the URL, title and page text in the report.
- **Bot protection is detected.** adidas.fi denies access to some networks, including cloud CI machines. When that happens, the tests are
  skipped with a clear reason instead of failing on timeouts.

## Project structure

```
config/
  settings.py          run settings from environment / .env
  test_data.py         search query, expected keyword, number of products to check
pages/
  base_page.py         shared waits and actions
  cookie_banner.py     GDPR consent dialog
  home_page.py         search box, suggestions, "See all"
  search_results_page.py
  product_page.py
tests/
  test_search_product.py
conftest.py            browser fixture, page fixtures, screenshot on failure
```

## Run it

Requires Python 3.10+ and Chrome or Firefox. Selenium Manager downloads the matching driver automatically.

```bash
pip install -r requirements.txt

pytest                                  # all tests, headless Chrome
pytest -m smoke                         # smoke set
pytest --browser-name=firefox           # Firefox
pytest --headed                         # watch the browser
pytest --html=reports/report.html --self-contained-html   # HTML report
```

## CI

GitHub Actions installs the project and collects the tests on every push. Live runs against adidas.fi are started manually
(**Actions → ui-tests → Run workflow**) for Chrome and Firefox. If the site's bot protection blocks the runner, those tests show as skipped with the reason.

## Author

**Viacheslav Smirnov**, QA Automation Engineer.
[LinkedIn](https://www.linkedin.com/in/viacheslav-smirnov-qa/)
