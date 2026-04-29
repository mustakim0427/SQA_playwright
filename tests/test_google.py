import re
from playwright.sync_api import expect

def test_google_search(page):
    page.goto("https://www.google.com/ncr")
    try:
        page.get_by_role("button", name="Accept all").click(timeout=5000)
    except:
        print("No pop-up found")
    page.get_by_role("combobox",name="Search").fill("Playwright Python")
    page.keyboard.press("Enter")
    expect(page).to_have_title(re.compile("Playwright", re.IGNORECASE))
    
 
 





# The abooove code opens google, accepts the cookies, search for playwright python and asserrts title contains playwright python. The test will fail if the title does not contain playwright python.       
## pytest .\tests\test_google.py --browser=chromium --headed --screenshot=on --html=report1.html