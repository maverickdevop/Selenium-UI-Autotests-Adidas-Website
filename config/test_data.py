"""Test data in one place. The catalogue changes over time, so pick a long-living product line."""

HOME_TITLE = "adidas Official Website FI"

SEARCH_QUERY = "samba"
# Product names on the site mix cases ("Samba OG Shoes", "SAMBA OG SHOES"), so checks ignore case.
EXPECTED_KEYWORD = "samba"

# How many product cards from the results page to open and check.
PRODUCTS_TO_CHECK = 3
