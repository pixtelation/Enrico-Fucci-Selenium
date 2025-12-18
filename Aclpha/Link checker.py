import requests
import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# 1. Setup Chrome Options for Automation Bypass
options = Options()
options.add_experimental_option("detach", True)
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--maximize-window")

# 2. Initialize Driver with Service and Options
driver_service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=driver_service, options=options)

try:
    # 3. Navigate to the website
    print("Navigating to website...")
    driver.get("http://fashioninteriors.com/")
    time.sleep(3) # Give page time to load dynamic content

    # 4. Find all links and filter duplicates using a Set
    all_elements = driver.find_elements(By.TAG_NAME, "a")
    unique_links = set()
    
    for element in all_elements:
        href = element.get_attribute('href')
        if href:
            unique_links.add(href)

    print(f"Found {len(unique_links)} unique links. Starting validation...\n")

    # 5. Define Headers to bypass 403 Forbidden
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8"
    }

    # 6. Iterate through unique links
    for ref in sorted(unique_links):
        # Only check web URLs
        if ref.startswith('http'):
            try:
                # Use a session or direct request with headers
                response = requests.get(ref, headers=headers, timeout=10, allow_redirects=True)
                
                status = response.status_code
                print(f"[{status}] - {ref}")
                
            except requests.exceptions.RequestException as e:
                print(f"[ERROR] - {ref} | Reason: {e}")
        else:
            print(f"[SKIPPED] - {ref} (Not a web URL)")

finally:
    print("\nProcess finished.")
    # driver.quit() # Uncomment this if you want the browser to close automatically