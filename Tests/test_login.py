
import os
import pytest

from dotenv import load_dotenv
from Pages.LoginPage import LoginPage
from Utilities.utilities import Utilities

load_dotenv()


# TC1: Validate Login Page Title
def test_login_page_title(driver):

    url = os.getenv("URL")
    expected_title = os.getenv("LOGIN_PAGE_TITLE")

    driver.get(url)

    assert driver.title == expected_title


# TC2: Validate Login Page UI Elements
def test_login_page_elements(driver):

    url = os.getenv("URL")
    driver.get(url)

    login_page = LoginPage(driver)

    assert login_page.is_login_page_elements_present()


# TC3: Validate Successful Login
def test_successful_login(driver):

    url = os.getenv("URL")
    expected_title = os.getenv("MANAGER_HOME_TITLE")

    driver.get(url)

    user_id, password = Utilities.read_login_data()

    login_page = LoginPage(driver)

    login_page.enter_user_id(user_id)
    login_page.enter_password(password)

    assert login_page.get_user_id_value() == str(user_id)
    assert login_page.get_password_value() == str(password)

    login_page.click_login()

    assert driver.title == expected_title
