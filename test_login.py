from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_valid_login():

    # ==========================================
    # CONFIGURATION
    # ==========================================

    EMAIL = "Email"
    PASSWORD = "Password"

    # ==========================================
    # OPEN CHROME
    # ==========================================

    options = Options()

    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")

    driver = webdriver.Chrome(options=options)

    # Keep Selenium waits reasonable
    wait = WebDriverWait(driver, 30)

    try:

        # ==========================================
        # STEP 1 - OPEN WEBSITE
        # ==========================================

        print("\nSTEP 1: Opening website")

        driver.get("https://automationexercise.com/")

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        print("Website opened")

        # ==========================================
        # STEP 2 - OPEN LOGIN
        # ==========================================

        print("STEP 2: Opening Login page")

        login_link = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@href,'/login')]")
            )
        )

        login_link.click()

        wait.until(
            EC.url_contains("login")
        )

        print("Login page opened")

        # ==========================================
        # STEP 3 - ENTER EMAIL
        # ==========================================

        print("STEP 3: Entering email")

        email = wait.until(
            EC.visibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "input[data-qa='login-email']"
                )
            )
        )

        email.clear()
        email.send_keys(EMAIL)

        print("Email entered")

        # ==========================================
        # STEP 4 - ENTER PASSWORD
        # ==========================================

        print("STEP 4: Entering password")

        password = wait.until(
            EC.visibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "input[data-qa='login-password']"
                )
            )
        )

        password.clear()
        password.send_keys(PASSWORD)

        print("Password entered")

        # ==========================================
        # STEP 5 - CLICK LOGIN
        # ==========================================

        print("STEP 5: Clicking Login")

        login_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "button[data-qa='login-button']"
                )
            )
        )

        login_button.click()

        print("Login button clicked")

        # ==========================================
        # STEP 6 - VERIFY LOGIN
        # ==========================================

        print("STEP 6: Verifying successful login")

        logged_in_text = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//a[contains(.,'Logged in as')]"
                )
            )
        )

        assert "Logged in as" in logged_in_text.text

        print("Login successful")
        print("User:", logged_in_text.text)

        # ==========================================
        # TEST PASSED
        # ==========================================

        print("\n============================================")
        print("          VALID LOGIN TEST PASSED")
        print("============================================")
        print("✓ Website opened")
        print("✓ Login page opened")
        print("✓ Email entered")
        print("✓ Password entered")
        print("✓ Login button clicked")
        print("✓ Successful login verified")
        print("============================================")

    finally:

        driver.quit()