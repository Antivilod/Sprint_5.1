import pytest
import time
from data.test_data import TestData  # Исправленный импорт

class TestRegistration:
    
    def test_successful_registration(self, login_page, profile_page):
        login_page.open_login_form()
        login_page.open_registration_form()
        
        email = f"test_user_{int(time.time())}@example.com"
        login_page.register_user(email, TestData.VALID_PASSWORD)
        
        assert profile_page.is_user_logged_in()
    
    def test_registration_invalid_email(self, login_page):
        login_page.open_login_form()
        login_page.open_registration_form()
        
        login_page.register_user(TestData.INVALID_EMAIL, "password", "password")
        
        assert login_page.are_fields_highlighted_red()
        assert login_page.is_error_visible()
    
    def test_registration_existing_user(self, login_page):
        login_page.open_login_form()
        login_page.open_registration_form()
        
        login_page.register_user(TestData.EXISTING_EMAIL, TestData.VALID_PASSWORD)
        
        assert login_page.are_fields_highlighted_red()
        assert login_page.is_error_visible()