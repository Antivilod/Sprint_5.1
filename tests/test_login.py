import pytest
from data.test_data import TestData  # Исправленный импорт

class TestLogin:
    
    def test_successful_login(self, login_page, profile_page):
        login_page.open_login_form()
        
        login_page.login_user(TestData.EXISTING_USER_EMAIL, TestData.EXISTING_USER_PASSWORD)
        
        assert profile_page.is_user_logged_in()
    
    def test_logout(self, login_page, profile_page):
        login_page.open_login_form()
        login_page.login_user(TestData.EXISTING_USER_EMAIL, TestData.EXISTING_USER_PASSWORD)
        
        profile_page.logout()
        
        assert profile_page.is_login_button_visible()