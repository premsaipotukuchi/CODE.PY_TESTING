from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

APP_URL = "https://code-py-peach.vercel.app/"

def test_wrong_answer_output():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)

    try:
        # -------- HOME --------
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

        # -------- ENTER WRONG ANSWER --------
        answer_box = wait.until(
            EC.presence_of_element_located((By.XPATH, "//textarea"))
        )
        answer_box.clear()
        answer_box.send_keys("20")   # WRONG answer

        # Submit
        wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Submit Answer')]"))
        ).click()

        # -------- VERIFY FEEDBACK --------
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//*[normalize-space()='Feedback']"))
        )

        # Check Correct Output is still 15
        correct_output = wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                "//label[normalize-space()='Correct Output']/following-sibling::pre"
            ))
        )
        assert correct_output.text.strip() == "15"

        # Check Your Answer is 20
        your_answer = wait.until(
            EC.presence_of_element_located((
                By.XPATH,
                "//div[.//text()[contains(., 'Your Answer')]]//div[contains(text(),'20')]"
            ))
        )
        assert your_answer.is_displayed()

        # Check score is NOT 100%
        score = wait.until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), '%')]"))
        )
        assert "100%" not in score.text

        print("✅ Test passed: Wrong answer handled correctly")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_wrong_answer_output()