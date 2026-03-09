from selenium.webdriver.common.by import By
from Pages.BasePage import BasePage
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage(BasePage):
        PROFILE_ICON = (By.XPATH, "//div[@class='user-name-div']")
        LOGOUT_BUTTON = (By.XPATH, "//div[normalize-space()='Log out']")
        POP_UP_AD = (By.XPATH, "//button[@aria-label='Close popup']")
        Frame = (By.XPATH, "(//div[@class='common-popup-main-container']//child::div)[1]")

        def click_profile_icon(self):
            self.click(self.PROFILE_ICON)

        def click_logout(self):
            self.click(self.LOGOUT_BUTTON)

        def logout(self):
            self.click_profile_icon()
            self.click_logout()

        def close_popup(self):
             self.click(self.POP_UP_AD)

        #def frame(self):
             #return self.driver.find_elemet(self.Frame)