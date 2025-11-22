import csv
from playwright.sync_api import sync_playwright

LOGIN_URL = "https://mtpos.innonest.net/login-page"
CUSTOMER_PAGE_URL = "https://mtpos.innonest.net/customer-page"


EMAIL = "admin@gmail.com"
PASSWORD = "123456789"
CSV_FILE = "customers.csv"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # ✅ Login
    page.goto(LOGIN_URL, wait_until="networkidle")
    page.locator("input[type='email']").fill(EMAIL)
    page.locator("input[type='Password']").fill(PASSWORD)

    with page.expect_navigation(wait_until="networkidle"):
        page.get_by_role("button", name="Sign In").click()
        page.wait_for_url("**/dashboard-page")

    print("✅ Login Successful")

    # ✅ Go to Customer Page
    page.goto(CUSTOMER_PAGE_URL, wait_until="networkidle")

    # ✅ Read CSV
    with open(CSV_FILE, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["customerName"]
            email = row["customerEmail"]
            mobile = row["customerMobile"]

            print(f"➡ Adding Customer: {name}")

            # ✅ Open Create Modal

            page.locator("a[href='/customer-save-page?id=0']").click()
            page.wait_for_url("**/customer-save-page**")


            # ✅ Fill Form
            page.locator("#name").fill(name)
            page.locator("#email").fill(email)
            page.locator("#mobile").fill(mobile)

            # ✅ Submit
            page.locator("button[type='submit']").click()

            # Wait for modal to close or request to finish
            page.wait_for_timeout(1200)

            print(f"✅ Saved: {name}")

    browser.close()
    print("🎉 All Customers Added Successfully!")
