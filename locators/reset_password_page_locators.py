from selenium.webdriver.common.by import By


class ResetPasswordPageLocators:
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    CODE_INPUT = (By.XPATH, "//input[@name='name']")
    SHOW_PASSWORD_BUTTON = (By.XPATH, "//div[contains(@class, 'input__icon-action')]")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")
    RECOVERY_TITLE = (By.XPATH, "//h2[text()='Восстановление пароля']")
    ACTIVE_PASSWORD_FIELD = (By.XPATH, "//div[contains(@class, 'input_status_active')]")