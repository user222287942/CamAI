from playwright.sync_api import sync_playwright
import os

def verify_portfolio():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Set desktop viewport
        page = browser.new_page(viewport={'width': 1920, 'height': 1080})

        # Get absolute path to index.html
        cwd = os.getcwd()
        file_path = f"file://{cwd}/index.html"

        print(f"Navigating to {file_path}")
        page.goto(file_path)

        # Verify Title
        print("Verifying Title...")
        title = page.locator(".hero-title")
        print(f"Title text: {title.inner_text()}")
        assert "CAMERON FORBES" in title.inner_text()

        # Verify Tagline
        print("Verifying Tagline...")
        tagline = page.locator(".hero-tagline")
        print(f"Tagline text: {tagline.inner_text()}")
        assert "BUILD" in tagline.inner_text()

        # Take screenshot of Hero Section
        print("Taking Hero Screenshot...")
        page.screenshot(path="verification/hero_screenshot_v2.png", full_page=False)

        # Scroll to timeline and take screenshot
        print("Taking Timeline Screenshot...")
        # Ensure the timeline is visible
        timeline_section = page.locator(".timeline-section")
        timeline_section.scroll_into_view_if_needed()
        # Wait a bit for any animations (though CSS animations might run, playwright usually waits for network idle)
        page.wait_for_timeout(1000)
        page.screenshot(path="verification/timeline_screenshot_v2.png")

        browser.close()

if __name__ == "__main__":
    verify_portfolio()
