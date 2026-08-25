import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_add_product_to_cart():

    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 30)

    try:

        # =========================================================
        # STEP 1 - OPEN WEBSITE
        # =========================================================

        print("\nSTEP 1: Opening website")

        driver.get("https://automationexercise.com/")

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        print("Website opened")

        # =========================================================
        # STEP 2 - OPEN PRODUCTS DIRECTLY
        # =========================================================

        print("STEP 2: Opening Products")

        # Direct navigation is more reliable than clicking
        # the Products menu on Automation Exercise.

        driver.get(
            "https://automationexercise.com/products"
        )

        search_box = wait.until(
            EC.presence_of_element_located(
                (By.ID, "search_product")
            )
        )

        print("Products page loaded")

        # =========================================================
        # STEP 3 - SEARCH BLUE TOP
        # =========================================================

        print("STEP 3: Searching Blue Top")

        search_box.clear()
        search_box.send_keys("Blue Top")

        search_button = wait.until(
            EC.presence_of_element_located(
                (By.ID, "submit_search")
            )
        )

        driver.execute_script(
            "arguments[0].click();",
            search_button
        )

        # =========================================================
        # STEP 4 - FIND BLUE TOP
        # =========================================================

        print("STEP 4: Finding Blue Top")

        blue_top = wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//p[normalize-space()='Blue Top']"
                )
            )
        )

        assert blue_top.is_displayed()

        print("Blue Top found")

        # =========================================================
        # STEP 5 - FIND PRODUCT CONTAINER
        # =========================================================

        print("STEP 5: Adding Blue Top to cart")

        product_container = blue_top.find_element(
            By.XPATH,
            "./ancestor::div[contains(@class,'product-image-wrapper')]"
        )

        add_to_cart = product_container.find_element(
            By.CSS_SELECTOR,
            "a.add-to-cart"
        )

        # Scroll product into view

        driver.execute_script(
            """
            arguments[0].scrollIntoView({
                block: 'center'
            });
            """,
            add_to_cart
        )

        # JavaScript click avoids overlay problems

        driver.execute_script(
            "arguments[0].click();",
            add_to_cart
        )

        print("Blue Top added")

        # =========================================================
        # STEP 6 - WAIT FOR CART CONFIRMATION
        # =========================================================

        print("STEP 6: Waiting for cart confirmation")

        wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    "//u[normalize-space()='View Cart']"
                )
            )
        )

        print("Cart confirmation displayed")

        time.sleep(2)

        # =========================================================
        # STEP 7 - OPEN CART DIRECTLY
        # =========================================================

        print("STEP 7: Opening Cart")

        # Again, direct navigation is more reliable.

        driver.get(
            "https://automationexercise.com/view_cart"
        )

        # =========================================================
        # STEP 8 - WAIT FOR CART
        # =========================================================

        print("STEP 8: Waiting for cart contents")

        wait.until(
            EC.url_contains("view_cart")
        )

        wait.until(
            EC.presence_of_element_located(
                (By.ID, "cart_info")
            )
        )

        print("Cart page loaded")

        # =========================================================
        # STEP 9 - VERIFY BLUE TOP
        # =========================================================

        print("STEP 9: Verifying Blue Top")

        # Do NOT use:
        #
        # //a[normalize-space()='Blue Top']
        #
        # because the website can render the cart differently.
        #
        # Instead, inspect the cart product links.

        cart_products = wait.until(
            lambda d: [
                element
                for element in d.find_elements(
                    By.CSS_SELECTOR,
                    "#cart_info a"
                )
                if element.text.strip() == "Blue Top"
            ]
        )

        assert len(cart_products) > 0, \
            "Blue Top was not found in the cart"

        print("Blue Top found in cart")

        # =========================================================
        # STEP 10 - VERIFY PRODUCT ROW
        # =========================================================

        print("STEP 10: Verifying cart row")

        blue_top_cart = cart_products[0]

        cart_row = blue_top_cart.find_element(
            By.XPATH,
            "./ancestor::tr"
        )

        print("Cart row found")

        # =========================================================
        # STEP 11 - VERIFY PRICE
        # =========================================================

        print("STEP 11: Verifying price")

        price = cart_row.find_element(
            By.XPATH,
            ".//td[contains(@class,'cart_price')]//p"
        )

        print("Price:", price.text)

        assert "500" in price.text

        # =========================================================
        # STEP 12 - VERIFY QUANTITY
        # =========================================================

        print("STEP 12: Verifying quantity")

        quantity = cart_row.find_element(
            By.XPATH,
            ".//td[contains(@class,'cart_quantity')]//button"
        )

        print("Quantity:", quantity.text)

        assert quantity.text.strip() == "1"

        # =========================================================
        # STEP 13 - VERIFY TOTAL
        # =========================================================

        print("STEP 13: Verifying total")

        total = cart_row.find_element(
            By.XPATH,
            ".//td[contains(@class,'cart_total')]//p"
        )

        print("Total:", total.text)

        assert "500" in total.text

        # =========================================================
        # FINAL RESULT
        # =========================================================

        print("\n============================================")
        print("        ADD TO CART TEST PASSED")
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
        print("============================================")

    finally:

        driver.quit()