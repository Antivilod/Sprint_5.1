from selenium.webdriver.common.by import By

class LoginPageLocators:
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    EMAIL_FIELD = (By.NAME, "email")
    PASSWORD_FIELD = (By.NAME, "password")
    CONFIRM_PASSWORD_FIELD = (By.NAME, "confirmPassword")
    ERROR_FIELD = (By.CSS_SELECTOR, ".form__field--error")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".form__error")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")