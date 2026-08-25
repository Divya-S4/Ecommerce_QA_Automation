import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_checkout():

    # ============================================================
    # SETUP
    # ============================================================

    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 30)

    try:

        # ========================================================
        # STEP 1 - OPEN WEBSITE
        # ========================================================

        print("\nSTEP 1: Opening website")

        driver.get("https://automationexercise.com/")

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        print("Website opened")

        # ========================================================
        # STEP 2 - OPEN PRODUCTS
        # ========================================================

        print("STEP 2: Opening Products")

        driver.get(
            "https://automationexercise.com/products"
        )

        wait.until(
            EC.presence_of_element_located(
                (By.ID, "search_product")
            )
        )

        print("Products page loaded")

        # ========================================================
        # STEP 3 - SEARCH BLUE TOP
        # ========================================================

        print("STEP 3: Searching Blue Top")

        search_box = driver.find_element(
            By.ID,
            "search_product"
        )

        search_box.clear()
        search_box.send_keys("Blue Top")

        search_button = driver.find_element(
            By.ID,
            "submit_search"
        )

        # JavaScript avoids advertisement interception
        driver.execute_script(
            "arguments[0].click();",
            search_button
        )

        # ========================================================
        # STEP 4 - FIND BLUE TOP
        # ========================================================

        print("STEP 4: Finding Blue Top")

        blue_top = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//p[normalize-space()='Blue Top']"
                )
            )
        )

        assert blue_top.is_displayed()

        print("Blue Top found")

        # ========================================================
        # STEP 5 - ADD BLUE TOP TO CART
        # ========================================================

        print("STEP 5: Adding Blue Top to cart")

        product_box = blue_top.find_element(
            By.XPATH,
            "./ancestor::div[contains(@class,'product-image-wrapper')]"
        )

        add_to_cart = product_box.find_element(
            By.CSS_SELECTOR,
            "a.add-to-cart"
        )

        driver.execute_script(
            """
            arguments[0].scrollIntoView({
                block: 'center'
            });
            """,
            add_to_cart
        )

        # JavaScript click because Google ads sometimes
        # intercept the normal Selenium click.
        driver.execute_script(
            "arguments[0].click();",
            add_to_cart
        )

        print("Blue Top added")

        # ========================================================
        # STEP 6 - CART CONFIRMATION
        # ========================================================

        print("STEP 6: Waiting for cart confirmation")

        view_cart = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//u[normalize-space()='View Cart']/parent::a"
                )
            )
        )

        print("Cart confirmation displayed")

        # ========================================================
        # STEP 7 - OPEN CART
        # ========================================================

        print("STEP 7: Opening Cart")

        driver.execute_script(
            "arguments[0].click();",
            view_cart
        )

        # ========================================================
        # STEP 8 - WAIT FOR CART
        # ========================================================

        print("STEP 8: Waiting for cart contents")

        wait.until(
            EC.url_contains("view_cart")
        )

        # IMPORTANT:
        # Wait for the actual Blue Top cart row.
        #
        # Blue Top product ID = 1
        # Cart row = id="product-1"

        cart_row = wait.until(
            EC.presence_of_element_located(
                (
                    By.ID,
                    "product-1"
                )
            )
        )

        print("Cart contents loaded")

        # ========================================================
        # STEP 9 - VERIFY BLUE TOP
        # ========================================================

        print("STEP 9: Verifying Blue Top")

        product_name = cart_row.find_element(
            By.XPATH,
            ".//td[contains(@class,'cart_description')]//a"
        )

        print("Product:", product_name.text)

        assert product_name.text.strip() == "Blue Top"

        print("Blue Top found in cart")

        # ========================================================
        # STEP 10 - VERIFY PRICE
        # ========================================================

        print("STEP 10: Verifying price")

        price = cart_row.find_element(
            By.XPATH,
            ".//td[contains(@class,'cart_price')]//p"
        )

        price_text = price.text.strip()

        print("Price:", price_text)

        assert price_text == "Rs. 500"

        # ========================================================
        # STEP 11 - VERIFY QUANTITY
        # ========================================================

        print("STEP 11: Verifying quantity")

        quantity = cart_row.find_element(
            By.XPATH,
            ".//td[contains(@class,'cart_quantity')]//button"
        )

        quantity_text = quantity.text.strip()

        print("Quantity:", quantity_text)

        assert quantity_text == "1"

        # ========================================================
        # STEP 12 - VERIFY TOTAL
        # ========================================================

        print("STEP 12: Verifying total")

        total = cart_row.find_element(
            By.XPATH,
            ".//td[contains(@class,'cart_total')]//p"
        )

        total_text = total.text.strip()

        print("Total:", total_text)

        assert total_text == "Rs. 500"

        # ========================================================
        # STEP 13 - FIND CHECKOUT
        # ========================================================

        print("STEP 13: Finding Checkout")

        checkout = wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//a[contains(@class,'check_out')]"
                )
            )
        )

        print("Checkout button found")

        driver.execute_script(
            """
            arguments[0].scrollIntoView({
                block: 'center'
            });
            """,
            checkout
        )

        driver.execute_script(
            "arguments[0].click();",
            checkout
        )

        # ========================================================
        # STEP 14 - VERIFY CHECKOUT FLOW
        # ========================================================

        print("STEP 14: Verifying checkout flow")

        # Since the user is not logged in, Automation Exercise
        # can show the login/register requirement.

        wait.until(
            lambda d: (
                "checkout" in d.current_url.lower()
                or
                "login" in d.current_url.lower()
                or
                "Register" in d.find_element(
                    By.TAG_NAME,
                    "body"
                ).text
                or
                "login" in d.find_element(
                    By.TAG_NAME,
                    "body"
                ).text.lower()
            )
        )

        print("Checkout flow verified")

        print("\n============================================")
        print("              TEST PASSED")
        print("============================================")
        print("✓ Website opened")
        print("✓ Products page opened")
        print("✓ Blue Top searched")
        print("✓ Blue Top found")
        print("✓ Blue Top added to cart")
        print("✓ Cart opened")
        print("✓ Blue Top verified")
        print("✓ Price verified: Rs. 500")
        print("✓ Quantity verified: 1")
        print("✓ Total verified: Rs. 500")
        print("✓ Checkout flow verified")
        print("============================================")

    finally:

        driver.quit()