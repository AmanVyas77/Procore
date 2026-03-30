from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import re

# ---------------------------------------------------------------
# IMPORTANT: You must be logged into LinkedIn in Chrome, OR
# provide your credentials below to log in automatically.
# ---------------------------------------------------------------
LINKEDIN_EMAIL = "your_email@example.com"    # <-- Replace
LINKEDIN_PASSWORD = "your_password_here"      # <-- Replace

SEARCH_KEYWORD = "Procore"


def init_driver():
    options = Options()
    # options.add_argument("--headless")  # Uncomment to run without browser window
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    driver = webdriver.Chrome(options=options)
    return driver


def linkedin_login(driver):
    print("Logging into LinkedIn...")
    driver.get("https://www.linkedin.com/login")
    time.sleep(2)

    driver.find_element(By.ID, "username").send_keys(LINKEDIN_EMAIL)
    driver.find_element(By.ID, "password").send_keys(LINKEDIN_PASSWORD)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(3)
    print("Logged in.\n")


def get_people_count(driver, keyword):
    search_url = f"https://www.linkedin.com/search/results/people/?keywords={keyword}"
    print(f"Opening LinkedIn People search for: '{keyword}'...")
    driver.get(search_url)
    time.sleep(3)

    try:
        # LinkedIn shows result count in a element like "About 87,000 results"
        wait = WebDriverWait(driver, 10)
        result_el = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[contains(@class,'search-results-container')]//h2 | //span[contains(text(),'result')]")
            )
        )
        result_text = driver.find_element(
            By.XPATH, "//div[contains(@class,'pb2')]//h2 | //span[contains(text(),'result')]"
        ).text
        print(f"Raw result text found: '{result_text}'")

        # Extract the number from text like "About 87,000 results"
        numbers = re.findall(r"[\d,]+", result_text)
        if numbers:
            count = numbers[0].replace(",", "")
            print(f"\nEstimated LinkedIn users with '{keyword}' in profile: ~{int(count):,}")
        else:
            print("Could not parse a number from the result text.")

    except Exception as e:
        print(f"Could not find result count element: {e}")
        print("Tip: LinkedIn may have changed its page structure, or you may need to solve a CAPTCHA manually.")

    # Save a screenshot as a backup record
    driver.save_screenshot("linkedin_people_result.png")
    print("Screenshot saved as: linkedin_people_result.png")


def main():
    driver = init_driver()
    try:
        linkedin_login(driver)
        get_people_count(driver, SEARCH_KEYWORD)
    finally:
        print("\nClosing browser.")
        driver.quit()


if __name__ == "__main__":
    main()