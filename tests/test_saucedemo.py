import pytest
from playwright.sync_api import sync_playwright
from framework.healer import heal_and_click, heal_and_fill

SITE = "saucedemo"
URL = "https://www.saucedemo.com"

def test_login_saucedemo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(URL)
        page.wait_for_load_state("networkidle")

        # INTENTIONALLY WRONG selectors to simulate UI change
        heal_and_fill(page, "#user-name-broken", "standard_user",
                     "test_login_saucedemo", SITE,
                     "username input field on login page")

        heal_and_fill(page, "#password-broken", "secret_sauce",
                     "test_login_saucedemo", SITE,
                     "password input field on login page")

        heal_and_click(page, "#login-button-broken",
                      "test_login_saucedemo", SITE,
                      "login submit button")

        # Verify login worked
        page.wait_for_url("**/inventory.html", timeout=10000)
        assert "inventory" in page.url
        print("✅ Login test passed!")

        browser.close()


def test_add_to_cart_saucedemo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(URL)
        page.wait_for_load_state("networkidle")

        # Login first with correct selectors
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")
        page.wait_for_url("**/inventory.html")

        # INTENTIONALLY WRONG selector for add to cart
        heal_and_click(page, ".btn_add_to_cart_broken",
                      "test_add_to_cart_saucedemo", SITE,
                      "add to cart button for first product")

        # Verify item added to cart
        cart_count = page.locator(".shopping_cart_badge").text_content()
        assert cart_count == "1"
        print("✅ Add to cart test passed!")

        browser.close()


def test_checkout_saucedemo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(URL)
        page.wait_for_load_state("networkidle")

        # Login
        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")
        page.wait_for_url("**/inventory.html")

        # Add item to cart
        page.click(".btn_primary")
        
        # INTENTIONALLY WRONG selector for cart
        heal_and_click(page, ".shopping_cart_link_broken",
                      "test_checkout_saucedemo", SITE,
                      "shopping cart icon in top right")

        # Verify cart page
        assert "cart" in page.url
        print("✅ Checkout navigation test passed!")

        browser.close()