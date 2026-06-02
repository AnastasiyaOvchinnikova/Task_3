# import allure
# from pages.base_page import BasePage
# from locators.register_page_locators import RegisterPageLocators


# class RegisterPage(BasePage):
#     def __init__(self, driver):
#         super().__init__(driver)

#     @allure.step("Ввести имя")
#     def enter_name(self, name):
#         self.send_keys(RegisterPageLocators.NAME_INPUT, name)

#     @allure.step("Ввести email")
#     def enter_email(self, email):
#         self.send_keys(RegisterPageLocators.EMAIL_INPUT, email)

#     @allure.step("Ввести пароль")
#     def enter_password(self, password):
#         self.send_keys(RegisterPageLocators.PASSWORD_INPUT, password)

#     @allure.step("Кликнуть на кнопку 'Зарегистрироваться'")
#     def click_register_button(self):
#         self.click(RegisterPageLocators.REGISTER_BUTTON)

#     @allure.step("Получить текст ошибки")
#     def get_error_message(self):
#         return self.get_text(RegisterPageLocators.ERROR_MESSAGE)

#     @allure.step("Кликнуть на ссылку 'Войти'")
#     def click_login_link(self):
#         self.click(RegisterPageLocators.LOGIN_LINK)