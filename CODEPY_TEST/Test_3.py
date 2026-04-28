from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

APP_URL = "https://code-py-peach.vercel.app/"

def select_dropdown_option(driver, wait, dropdown_index, option_text):
    # Open dropdown
    dropdown = wait.until(
        EC.element_to_be_clickable((By.XPATH, f"(//button[@role='combobox'])[{dropdown_index}]"))
    )
    dropdown.click()

    # Click option
    option = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            f"//*[(@role='option' or @role='menuitem') and normalize-space()='{option_text}']"
        ))
    )
    option.click()

    # Verify selected value is shown
    selected_value = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            f"(//button[@role='combobox'])[{dropdown_index}]//span[@data-slot='select-value']"
        ))
    )

    assert selected_value.text.strip() == option_text, \
        f"Expected {option_text}, but got {selected_value.text}"

    print(f"✅ Selected and verified: {option_text}")


def test_practice_dropdowns():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(APP_URL)

        # Go to Practice page
        practice_link = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[@href='/practice']"))
        )
        practice_link.click()

        wait.until(EC.url_contains("/practice"))
        print("✅ Practice page opened")

        # Language dropdown = 1st combobox
        for language in ["Python", "JavaScript"]:
            select_dropdown_option(driver, wait, 1, language)

        # Difficulty dropdown = 2nd combobox
        for difficulty in ["Easy", "Medium", "Hard"]:
            select_dropdown_option(driver, wait, 2, difficulty)

        print("🎉 All dropdown tests passed")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_practice_dropdowns()