
from selenium.webdriver.common.by import By


class HomePage:

    # Constructor
    def __init__(self, driver):
        self.driver = driver

    # Locators
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    # Check Manager link presence
    def is_manager_link_present(self):
        return self.driver.find_element(
            *self.MANAGER_LINK
        ).is_displayed()

    # Check New Customer link presence
    def is_new_customer_link_present(self):
        return self.driver.find_element(
            *self.NEW_CUSTOMER_LINK
        ).is_displayed()

    # Check both links
    def are_home_page_elements_present(self):
        return (
            self.is_manager_link_present()
            and self.is_new_customer_link_present()
        )
