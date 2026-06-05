import allure
from pages.base_page import BasePage
from locators.reset_password_page_locators import ResetPasswordPageLocators
from selenium.webdriver.support import expected_conditions as EC


class ResetPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликнуть на кнопку показать/скрыть пароль")
    def click_show_password_button(self):
        while True:
            try:
                self.click(ResetPasswordPageLocators.SHOW_PASSWORD_BUTTON)
                return
            except:
                pass

    @allure.step("Получить тип поля пароля")
    def get_password_field_type(self):
        field = self.wait.until(EC.visibility_of_element_located(ResetPasswordPageLocators.PASSWORD_INPUT))
        return field.get_attribute("type")
    
    @allure.step("Проверить, отображается ли поле пароля")
    def is_password_field_displayed(self):
        return self.is_displayed(ResetPasswordPageLocators.PASSWORD_INPUT)
    
    @allure.step("Проверить, отображается ли поле для кода")
    def is_code_field_displayed(self):
        return self.is_displayed(ResetPasswordPageLocators.CODE_INPUT)
    
    @allure.step("Проверить, отображается ли кнопка 'Сохранить'")
    def is_save_button_displayed(self):
        return self.is_displayed(ResetPasswordPageLocators.SAVE_BUTTON)
    
    @allure.step("Проверить, активно ли поле пароля (подсвечено)")
    def is_password_field_active(self):
        """Проверяет, стало ли поле активным после клика по кнопке 'глазик'"""
        try:
            self.wait.until(
                EC.visibility_of_element_located(ResetPasswordPageLocators.ACTIVE_PASSWORD_FIELD)
            )
            return True
        except:
            return False