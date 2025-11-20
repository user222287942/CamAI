from playwright.sync_api import sync_playwright
import os

def verify_portfolio():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the local HTML file
        file_path = os.path.abspath("index.html")
        page.goto(f"file://{file_path}")

        # Set viewport size to desktop
        page.set_viewport_size({"width": 1920, "height": 1080})

        # Scroll to bottom to trigger all animations
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        page.wait_for_timeout(1000) # Wait for animations
        page.evaluate("window.scrollTo(0, 0)") # Scroll back up if needed, but full_page handles it?
        # Actually, if I scroll down, the elements become visible. If I scroll up, they stay visible (because I unobserve).

        # Let's scroll step by step to be sure
        for i in range(10):
            page.mouse.wheel(0, 500)
            page.wait_for_timeout(200)

        # Wait a bit more
        page.wait_for_timeout(1000)

        # Take a full page screenshot
        page.screenshot(path="verification/portfolio_full.png", full_page=True)

        browser.close()

if __name__ == "__main__":
    verify_portfolio()
