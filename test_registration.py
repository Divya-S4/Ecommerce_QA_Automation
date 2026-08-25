import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_registration():

    # =====================================================
    # SETUP
    # =====================================================

    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 30)

    # Generate a unique email
    unique_email = f"divya_{int(time.time())}@example.com"

    try:

        # =====================================================
        # STEP 1 - OPEN WEBSITE
        # =====================================================

        print("\nSTEP 1: Opening website")

        driver.get("https://automationexercise.com/")

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        print("Website opened")

        # =====================================================
        # STEP 2 - OPEN SIGNUP / LOGIN
        # =====================================================

        print("STEP 2: Opening Signup/Login")

        signup_login = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[contains(@href,'/login')]"
                )
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            signup_login
        )

        wait.until(
            EC.url_contains("login")
        )

        print("Signup/Login page opened")

        # =====================================================
        # STEP 3 - ENTER NAME
        # =====================================================

        print("STEP 3: Entering name")

        name = wait.until(
            EC.visibility_of_element_located(
                (
                    By.CSS_SELECTOR,
                    "input[data-qa='signup-name']"
                )
            )
        )

        name.send_keys("Divya")

        # =====================================================
        # STEP 4 - ENTER EMAIL
        # =====================================================

        print("STEP 4: Entering email")

        email = driver.find_element(
            By.CSS_SELECTOR,
            "input[data-qa='signup-email']"
        )

        email.send_keys(unique_email)

        print("Email:", unique_email)

        # =====================================================
        # STEP 5 - CLICK SIGNUP
        # =====================================================

        print("STEP 5: Clicking Signup")

        signup_button = driver.find_element(
            By.CSS_SELECTOR,
            "button[data-qa='signup-button']"
        )

        driver.execute_script(
            "arguments[0].click();",
            signup_button
        )

        # =====================================================
        # STEP 6 - VERIFY ACCOUNT INFORMATION PAGE
        # =====================================================

        print("STEP 6: Verifying Account Information")

        wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//b[normalize-space()='Enter Account Information']"
                )
            )
        )

        print("Account Information page opened")

        # =====================================================
        # STEP 7 - SELECT TITLE
        # =====================================================

        print("STEP 7: Selecting title")

        title = wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    "id_gender2"
                )
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            title
        )

        # =====================================================
        # STEP 8 - ENTER PASSWORD
        # =====================================================

        print("STEP 8: Entering password")

        password = driver.find_element(
            By.ID,
            "password"
        )

        password.send_keys("Divya@123")

        # =====================================================
        # STEP 9 - SELECT DATE OF BIRTH
        # =====================================================

        print("STEP 9: Selecting date of birth")

        day = driver.find_element(
            By.ID,
            "days"
        )

        day.send_keys("4")

        month = driver.find_element(
            By.ID,
            "months"
        )

        month.send_keys("June")

        year = driver.find_element(
            By.ID,
            "years"
        )

        year.send_keys("2002")

        # =====================================================
        # STEP 10 - ENTER ADDRESS INFORMATION
        # =====================================================

        print("STEP 10: Entering address information")

        first_name = driver.find_element(
            By.ID,
            "first_name"
        )

        first_name.send_keys("Divya")

        last_name = driver.find_element(
            By.ID,
            "last_name"
        )

        last_name.send_keys("S")

        company = driver.find_element(
            By.ID,
            "company"
        )

        company.send_keys("Test Company")

        address1 = driver.find_element(
            By.ID,
            "address1"
        )

        address1.send_keys("Bangalore")

        # =====================================================
        # STEP 11 - SELECT COUNTRY
        # =====================================================

        print("STEP 11: Selecting country")

        country = driver.find_element(
            By.ID,
            "country"
        )

        country.send_keys("India")

        # =====================================================
        # STEP 12 - ENTER STATE
        # =====================================================

        state = driver.find_element(
            By.ID,
            "state"
        )

        state.send_keys("Karnataka")

        # =====================================================
        # STEP 13 - ENTER CITY
        # =====================================================

        city = driver.find_element(
            By.ID,
            "city"
        )

        city.send_keys("Bangalore")

        # =====================================================
        # STEP 14 - ENTER ZIPCODE
        # =====================================================

        zipcode = driver.find_element(
            By.ID,
            "zipcode"
        )

        zipcode.send_keys("560001")

        # =====================================================
        # STEP 15 - ENTER MOBILE NUMBER
        # =====================================================

        mobile = driver.find_element(
            By.ID,
            "mobile_number"
        )

        mobile.send_keys("9876543210")

        # =====================================================
        # STEP 16 - CREATE ACCOUNT
        # =====================================================

        print("STEP 16: Creating account")

        create_account = wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "button[data-qa='create-account']"
                )
            )
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            create_account
        )

        driver.execute_script(
            "arguments[0].click();",
            create_account
        )

        # =====================================================
        # STEP 17 - VERIFY ACCOUNT CREATED
        # =====================================================

        print("STEP 17: Verifying account creation")

        account_created = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//b[normalize-space()='Account Created!']"
                )
            )
        )

        assert account_created.is_displayed()

        print("Account Created!")

        # =====================================================
        # STEP 18 - CONTINUE
        # =====================================================

        print("STEP 18: Clicking Continue")

        continue_button = wait.until(
            EC.element_to_be_clickable(
                (
                    By.CSS_SELECTOR,
                    "a[data-qa='continue-button']"
                )
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            continue_button
        )

        # =====================================================
        # STEP 19 - VERIFY LOGGED-IN USER
        # =====================================================

        print("STEP 19: Verifying logged-in user")

        logged_user = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//a[contains(text(),'Logged in as')]"
                )
            )
        )

        assert "Divya" in logged_user.text

        print("Logged in successfully:", logged_user.text)

        # =====================================================
        # STEP 20 - DELETE ACCOUNT
        # =====================================================

        print("STEP 20: Deleting test account")

        delete_account = wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//a[contains(@href,'/delete_account')]"
                )
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            delete_account
        )

        # =====================================================
        # STEP 21 - VERIFY ACCOUNT DELETED
        # =====================================================

        print("STEP 21: Verifying account deletion")

        account_deleted = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//b[normalize-space()='Account Deleted!']"
                )
            )
        )

        assert account_deleted.is_displayed()

        print("Account Deleted!")

        # =====================================================
        # TEST RESULT
        # =====================================================

        print("\n============================================")
        print("          REGISTRATION TEST PASSED")
        print("============================================")
        print("✓ Website opened")
        print("✓ Signup/Login opened")
        print("✓ Unique email generated")
        print("✓ Signup completed")
        print("✓ Account information entered")
        print("✓ Account created")
        print("✓ Logged-in user verified")
        print("✓ Account deleted")
        print("============================================")

    finally:

        driver.quit()