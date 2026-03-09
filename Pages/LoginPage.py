from selenium.webdriver.common.by import By
from Pages.BasePage import BasePage

class LoginPage(BasePage):
        URL = "https://v2.zenclass.in/"
        USERNAME_INPUT = (By.ID, ":r1:")
        PASSWORD_INPUT = (By.ID, ":r2:")
        SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")
        ERROR_MESSAGE = (By.XPATH, "//p[contains(text(),'*Incorrect email!')]")
        PASSWORD_ERR_TEXT = (By.XPATH, "//p[contains(text(),'Password required!')]")

        def open(self):
            self.driver.get(self.URL)

        def enter_username(self, username):
            self.enter_text(self.USERNAME_INPUT, username)

        def enter_password(self, password):
            self.enter_text(self.PASSWORD_INPUT, password)

        def click_submit(self):
            self.click(self.SUBMIT_BUTTON)

        def login(self, username, password):
            self.enter_username(username)
            self.enter_password(password)
            self.click_submit()

        def is_username_displayed(self):
            return self.is_element_visible(self.USERNAME_INPUT)

        def is_password_displayed(self):
            return self.is_element_visible(self.PASSWORD_INPUT)

        def is_submit_button_enabled(self):
            return self.driver.find_element(*self.SUBMIT_BUTTON).is_enabled()

        def get_error_message(self):
            return self.driver.find_element(*self.ERROR_MESSAGE).text