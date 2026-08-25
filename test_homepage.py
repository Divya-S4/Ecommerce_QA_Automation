from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time


def test_open_website():

    options = Options()
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)

    driver.get("https://automationexercise.com/")

    driver.maximize_window()

    time.sleep(5)