def test_example():
    assert 1 + 1 == 2
    
import pytest
from playwright.sync_api import sync_playwright

def test_google_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context=browser.new_context()
        page = context.new_page()
        page.goto("https://www.google.com")
        page.wait_for_load_state("networkidle")
        title=page.title()
        print(title)
        assert page.title() == "Google"
        browser.close()