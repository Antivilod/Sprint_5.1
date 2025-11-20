import pytest
from data.test_data import TestData

class TestAds:
    
    def test_create_ad_unauthorized(self, login_page, profile_page):
        profile_page.click_element(profile_page.locators.CREATE_AD_BUTTON)

        auth_modal = login_page.find_element(login_page.locators.AUTH_MODAL)
        assert "Чтобы разместить объявление, авторизуйтесь" in auth_modal.text

    def test_create_ad_authorized(self, login_page, profile_page):
        login_page.open_login_form()
        login_page.login_user(TestData.EXISTING_USER_EMAIL, TestData.EXISTING_USER_PASSWORD)

        profile_page.create_ad(**TestData.AD_DATA)

        profile_page.go_to_profile()

        ads_count = profile_page.get_my_ads_count()
        assert ads_count > 0