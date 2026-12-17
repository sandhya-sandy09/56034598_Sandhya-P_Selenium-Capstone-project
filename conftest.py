
import pytest
import os

from selenium import webdriver
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@pytest.fixture
def driver():

    browser = os.getenv("BROWSER")

    if browser.lower() == "chrome":
        driver = webdriver.Chrome()

    elif browser.lower() == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError("Unsupported browser")

    # Maximize browser window
    driver.maximize_window()

    # Provide browser to test case
    yield driver

    # Close browser after test execution
    driver.quit()
