# locators/profile_page_locators.py
from selenium.webdriver.common.by import By

class ProfilePageLocators:
    AD_TITLE = (By.NAME, "title")
    AD_DESCRIPTION = (By.NAME, "description")
    AD_PRICE = (By.NAME, "price")
    AD_CATEGORY = (By.NAME, "category")
    AD_CITY = (By.NAME, "city")
    AD_CONDITION_NEW = (By.XPATH, "//input[@value='new']")
    AD_CONDITION_USED = (By.XPATH, "//input[@value='used']")
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")
    MY_ADS_SECTION = (By.CSS_SELECTOR, ".profile__ads")
    AD_ITEM = (By.CSS_SELECTOR, ".ad-item")
    PROFILE_BUTTON = (By.CSS_SELECTOR, ".header__profile-link")