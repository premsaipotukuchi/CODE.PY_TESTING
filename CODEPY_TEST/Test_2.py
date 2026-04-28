from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_navbar_links():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://code-py-peach.vercel.app/")

        # ---------- PRACTICE ----------
        practice = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@href='/practice']"))
        )
        practice.click()

        wait.until(EC.url_contains("/practice"))
        assert "/practice" in driver.current_url
        print("✅ Practice link works")

        driver.back()

        # ---------- PROGRESS ----------
        progress = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@href='/progress']"))
        )
        progress.click()

        wait.until(EC.url_contains("/progress"))
        assert "/progress" in driver.current_url
        print("✅ Progress link works")

        driver.back()

        # ---------- SETTINGS ----------
        settings = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@href='/settings']"))
        )
        settings.click()

        wait.until(EC.url_contains("/settings"))
        assert "/settings" in driver.current_url
        print("✅ Settings link works")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_navbar_links()