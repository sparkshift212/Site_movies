from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # Log all console messages
        page.on("console", lambda msg: print(f"Browser Console [{msg.type}]: {msg.text}"))
        page.on("pageerror", lambda err: print(f"Browser Error: {err}"))
        
        print("Navigating to homepage...")
        response = page.goto("http://127.0.0.1:8000/", wait_until="networkidle")
        print(f"Status Code: {response.status}")
        
        # Give JS a moment to run
        page.wait_for_timeout(2000)
        
        print("Taking screenshot...")
        page.screenshot(path="debug_homepage.png", full_page=True)
        
        browser.close()
        print("Done!")

if __name__ == "__main__":
    run()
