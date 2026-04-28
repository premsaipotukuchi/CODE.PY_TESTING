from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_navigation():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        # Open your app (change URL if needed)
        driver.get("https://code-py-peach.vercel.app/")  

        # Click on "Practice" link using href
        practice_link = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@href='/practice']"))
        )
        practice_link.click()

        # Verify URL contains /practice
        wait.until(EC.url_contains("/practice"))
        assert "/practice" in driver.current_url

        print("✅ Practice navigation test PASSED")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_navigation()