
import os

from dotenv import load_dotenv
from Pages.LoginPage import LoginPage
from Pages.HomePage import HomePage
from Utilities.utilities import Utilities

load_dotenv()


# Common login method
def login_to_application(driver):

    url = os.getenv("URL")

    driver.get(url)

    user_id, password = Utilities.read_login_data()

    login_page = LoginPage(driver)

    login_page.enter_user_id(user_id)
    login_page.enter_password(password)
    login_page.click_login()


# TC4: Validate Manager Home Page Title
def test_manager_home_page_title(driver):

    login_to_application(driver)

    expected_title = os.getenv("MANAGER_HOME_TITLE")

    assert driver.title == expected_title


# TC5: Validate Manager and New Customer Links
def test_home_page_elements(driver):

    login_to_application(driver)

    home_page = HomePage(driver)

    assert home_page.are_home_page_elements_present()
