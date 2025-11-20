from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProfilePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def get_welcome_message(self):
        return self.driver.find_element(By.CLASS_NAME, "welcome-message").text
    
    def get_profile_info(self):
        return self.driver.find_element(By.CLASS_NAME, "profile-info").text
    
    def is_profile_loaded(self):
        return "profile" in self.driver.current_url
    
    def logout(self):
        self.driver.find_element(By.ID, "logout-button").click()