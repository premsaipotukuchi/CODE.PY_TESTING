from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

APP_URL = "https://code-py-peach.vercel.app/"

def test_correct_answer_output():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)

    try:
        # Start from homepage
        driver.get(APP_URL)

        # Go to Practice
        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@href='/practice']"))
        ).click()

        wait.until(EC.url_contains("/practice"))

        # Click Start
        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Start']"))
        ).click()

        wait.until(EC.url_contains("/exercise/1"))

        # Type correct answer
        answer_box = wait.until(
            EC.presence_of_element_located((By.XPATH, "//textarea"))
        )
        answer_box.clear()
        answer_box.send_keys("15")

        # Submit answer
        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Submit Answer')]"))
        ).click()

        # Wait for Feedback section
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//*[normalize-space()='Feedback']"))
        )

        # Check Correct Output value from the <pre> tag after Correct Output label
        correct_output = wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                "//label[normalize-space()='Correct Output']/following-sibling::pre"
            ))
        )

        assert correct_output.text.strip() == "15"

        print("✅ Test passed: Correct Output is 15")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_correct_answer_output()