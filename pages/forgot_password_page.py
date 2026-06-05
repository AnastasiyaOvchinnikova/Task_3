import allure
from pages.base_page import BasePage
from locators.forgot_password_page_locators import ForgotPasswordPageLocators


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Ввести email")
    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    @allure.step("Кликнуть на кнопку 'Восстановить'")
    def click_recover_button(self):
        self.click(ForgotPasswordPageLocators.RECOVER_BUTTON)

    @allure.step("Проверить, что отображается заголовок 'Восстановление пароля'")
    def is_recovery_title_displayed(self):
        return self.find_element(ForgotPasswordPageLocators.RECOVERY_TITLE).is_displayed()