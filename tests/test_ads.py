import pytest
from data.test_data import TestData  # Исправленный импорт

class TestAds:
    
    def test_create_ad_unauthorized(self, login_page, profile_page):
        profile_page.click_element(profile_page.locators.CREATE_AD_BUTTON)  # Исправлено: BUITON → BUTTON

        auth_modal = login_page.find_element(login_page.locators.AUTH_MODAL)  # Исправлено: model → modal
        assert "Чтобы разместить объявление, авторизуйтесь" in auth_modal.text

    def test_create_ad_authorized(self, login_page, profile_page):  # Исправлено: test_create_ad.authorized → test_create_ad_authorized
        login_page.open_login_form()
        login_page.login_user(TestData.EXISTING_USER_EMAIL, TestData.EXISTING_USER_PASSWORD)  # Исправлено: testData → TestData, PHALL → EMAIL

        profile_page.create_ad(**TestData.AD_DATA)  # Исправлено: create_ad** → create_ad(**)

        profile_page.go_to_profile()

        ads_count = profile_page.get_my_ads_count()
        assert ads_count > 0