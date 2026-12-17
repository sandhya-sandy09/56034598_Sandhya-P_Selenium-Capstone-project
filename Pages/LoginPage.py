
from selenium.webdriver.common.by import By


class LoginPage:

    # Constructor
    def __init__(self, driver):
        self.driver = driver

    # Locators
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    # Enter User ID
    def enter_user_id(self, user_id):
        self.driver.find_element(*self.USER_ID).send_keys(user_id)

    # Enter Password
    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    # Click Login
    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    # Click Reset
    def click_reset(self):
        self.driver.find_element(*self.RESET_BUTTON).click()
    # Read back populated values
    def get_user_id_value(self):
        return self.driver.find_element(*self.USER_ID).get_attribute("value")

    def get_password_value(self):
        return self.driver.find_element(*self.PASSWORD).get_attribute("value")

    # Check UI element presence
    def is_login_page_elements_present(self):
        return (
            self.driver.find_element(*self.USER_ID).is_displayed()
            and self.driver.find_element(*self.PASSWORD).is_displayed()
            and self.driver.find_element(*self.LOGIN_BUTTON).is_displayed()
            and self.driver.find_element(*self.RESET_BUTTON).is_displayed()
        )
