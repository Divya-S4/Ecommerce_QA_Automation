from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_product_search():

    options = Options()
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 20)

    # Open website
    driver.get("https://automationexercise.com/")

    driver.maximize_window()

    # Wait for Products link using its href
    products_link = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "a[href='/products']")
        )
    )

    products_link.click()

    # Wait for search box
    search_box = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "search_product")
        )
    )

    # Search for Blue Top
    search_box.send_keys("Blue Top")

    # Click search
    search_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "submit_search")
        )
    )

    search_button.click()

    # Wait for Blue Top
    product = wait.until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//div[@class='productinfo text-center']//p[contains(text(),'Blue Top')]"
            )
        )
    )

    # Verify product
    assert product.is_displayed()