from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time


def test_invalid_login():

    options = Options()
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)

    driver.get("https://automationexercise.com/")

    driver.maximize_window()

    # Click Signup / Login
    driver.find_element(By.LINK_TEXT, "Signup / Login").click()

    # Enter invalid email
    driver.find_element(By.NAME, "email").send_keys("invalid_test@example.com")

    # Enter invalid password
    driver.find_element(By.NAME, "password").send_keys("WrongPassword123")

    # Click Login
    driver.find_element(
        By.CSS_SELECTOR,
        "button[data-qa='login-button']"
    ).click()

    time.sleep(3)

    # Verify error message
    error_message = driver.find_element(
        By.XPATH,
        "//p[contains(text(),'Your email or password is incorrect!')]"
    ).text

    assert error_message == "Your email or password is incorrect!"