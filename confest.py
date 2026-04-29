import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()
@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close() 
    
    
    
    
    
## Starte the browser (Chromium) once per session 
## Create a new page for each test and closed
##After tests are done, browser is closed 
# Fixture page
# uses the broser fixture , creates a new for each test, yields page gives the test a fresh tab, after test, it closes the tab