from playwright.sync_api import sync_playwright
from framework.healer import heal_and_click, heal_and_fill

SITE = "automationexercise"
URL = "https://automationexercise.com"

def block_ads(page):
    page.route("**/*doubleclick*", lambda route: route.abort())
    page.route("**/*googlesyndication*", lambda route: route.abort())
    page.route("**/*googletagmanager*", lambda route: route.abort())
    page.route("**/*google_vignette*", lambda route: route.abort())
    page.route("**/*pagead*", lambda route: route.abort())

def test_navigate_to_products():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        block_ads(page)

        # Go directly to products page — skip homepage ads
        page.goto(f"{URL}/products")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2000)

        # INTENTIONALLY WRONG selector
        heal_and_click(page, ".products-link-broken",
                      "test_navigate_to_products", SITE,
                      "All Products heading on products page")

        assert "products" in page.url
        print("Products navigation test passed!")
        browser.close()

def test_search_product():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        block_ads(page)

        page.goto(f"{URL}/products")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2000)

        # INTENTIONALLY WRONG selectors
        heal_and_fill(page, "#search-input-broken", "dress",
                     "test_search_product", SITE,
                     "search input box on products page")

        heal_and_click(page, "#search-button-broken",
                      "test_search_product", SITE,
                      "search submit button next to search input")

        page.wait_for_timeout(2000)
        results = page.locator(".productinfo").count()
        assert results > 0
        print(f"Search test passed! Found {results} products")
        browser.close()

def test_signup_link():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        block_ads(page)

        page.goto(f"{URL}/login")
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(2000)

        # INTENTIONALLY WRONG selector
        heal_and_fill(page, "#email-broken", "test@example.com",
                     "test_signup_link", SITE,
                     "email input field on login page")

        assert "login" in page.url
        print("Signup page test passed!")
        browser.close()