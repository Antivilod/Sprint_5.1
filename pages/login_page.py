from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def get_username_field(self):
        return self.driver.find_element(By.ID, "username")
    
    def get_password_field(self):
        return self.driver.find_element(By.ID, "password")
    
    def get_login_button(self):
        return self.driver.find_element(By.ID, "login-button")
    
    def login(self, username, password):
        self.get_username_field().send_keys(username)
        self.get_password_field().send_keys(password)
        self.get_login_button().click()
    
    def get_error_message(self):
        return self.driver.find_element(By.CLASS_NAME, "error-message").text