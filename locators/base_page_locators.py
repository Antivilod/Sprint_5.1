from selenium.webdriver.common.by import By

class BasePageLocators:
    LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    USER_AVATAR = (By.CSS_SELECTOR, ".header__user-avatar")
    USER_NAME = (By.CSS_SELECTOR, ".header__user-name")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    AUTH_MODAL = (By.CSS_SELECTOR, ".modal__title")