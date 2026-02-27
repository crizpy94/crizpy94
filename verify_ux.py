import os
import django
from playwright.sync_api import sync_playwright

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crm.settings')
django.setup()

from properties.models import Property

def run():
    # Ensure at least one property exists
    Property.objects.get_or_create(title="Test Property", price=100.00, description="Test Desc")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://localhost:8000")

        # Verify initial state
        print("Verifying property exists...")
        page.wait_for_selector("text=Test Property")

        # Handle dialog
        page.on("dialog", lambda dialog: dialog.accept())

        # Click delete
        print("Clicking delete...")
        page.click('button[aria-label="Delete Test Property"]')

        # Verify element fades out and is removed
        print("Verifying removal...")
        page.wait_for_selector("text=Test Property", state="detached")

        print("Verification successful!")
        browser.close()

if __name__ == "__main__":
    run()
