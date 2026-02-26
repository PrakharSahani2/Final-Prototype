import xml.etree.ElementTree as ET
import asyncio
from playwright.async_api import async_playwright
import os


# ----------------------------
# highlight helper (for summary page)
# ----------------------------
async def highlight_field(page, field_id):
    selector = f"#{field_id}"   #  now using ID instead of name
    el = await page.query_selector(selector)

    if el:
        await el.scroll_into_view_if_needed()

        await page.evaluate("""
            (el) => {
                el.style.border = '4px solid red';
                el.style.backgroundColor = '#ffe6e6';
                el.style.transition = 'all 0.3s ease-in-out';
            }
        """, el)

        await page.wait_for_timeout(300)
        print(f"✅ Highlighted: {field_id}")
    else:
        print(f"⚠️ Field not found on page: {field_id}")


# ----------------------------
# extract fields from XML scenario
# (only fields with source="scenario")
# ----------------------------
def extract_highlight_fields(xml_string):

    tree = ET.fromstring(xml_string)

    fields = []

    for f in tree.findall(".//field"):
        source = f.get("source")
        field_id = f.get("id")

        if source == "scenario":
            fields.append(field_id)

    return list(set(fields))  # remove duplicates


# ----------------------------
# MAIN UI VALIDATION
# ----------------------------
async def run_ui_validation(xml_string, summary_url):

    # get scenario id
    tree = ET.fromstring(xml_string)
    scenario_id = tree.get("scenario_id", "default")

    # create screenshot directory
    screenshot_dir = f"screenshots/{scenario_id}"
    os.makedirs(screenshot_dir, exist_ok=True)

    # extract fields to highlight
    fields_to_highlight = extract_highlight_fields(xml_string)

    print("\n Fields to highlight:", fields_to_highlight)

    async with async_playwright() as p:

        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        # open summary page
        await page.goto(summary_url)
        await page.wait_for_load_state("networkidle")

        # ---------------- highlight fields ----------------
        for field in fields_to_highlight:
            await highlight_field(page, field)

        # ---------------- screenshot TOP ----------------
        await page.evaluate("window.scrollTo(0, 0)")
        await page.wait_for_timeout(500)

        await page.screenshot(
            path=f"{screenshot_dir}/top_view.png",
            full_page=False
        )
        print("📸 Saved: top_view.png")

        # ---------------- scroll to bottom ----------------
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        await page.wait_for_timeout(800)

        # ---------------- screenshot BOTTOM ----------------
        await page.screenshot(
            path=f"{screenshot_dir}/bottom_view.png",
            full_page=False
        )
        print("Saved: bottom_view.png")

        await browser.close()


# ----------------------------
# RUNNER
# ----------------------------
if __name__ == "__main__":

    # load XML from file (example)
    with open("scenario.xml", "r") as f:
        xml_data = f.read()

    SUMMARY_URL = "http://localhost:5500/summary.html"

    asyncio.run(run_ui_validation(xml_data, SUMMARY_URL))
