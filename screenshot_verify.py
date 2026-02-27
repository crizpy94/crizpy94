from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://localhost:8000")

        # Verify initial state
        print("Verifying property exists...")
        page.wait_for_selector("text=Test Property")
        page.screenshot(path="before_delete.png")

        # Handle dialog
        page.on("dialog", lambda dialog: dialog.accept())

        # Click delete
        print("Clicking delete...")
        page.click('button[aria-label="Delete Test Property"]')

        # Verify element fades out (wait for opacity change)
        # Note: Playwright might not catch the exact mid-transition state easily without careful timing,
        # but we can verify it's gone after.

        # Verify removal
        print("Verifying removal...")
        page.wait_for_selector("text=Test Property", state="detached")
        page.screenshot(path="after_delete.png")

        print("Verification successful!")
        browser.close()

if __name__ == "__main__":
    run()
