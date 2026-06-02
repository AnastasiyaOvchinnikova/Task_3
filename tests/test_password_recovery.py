import allure
from data import FORGOT_PASSWORD_URL
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from locators.reset_password_page_locators import ResetPasswordPageLocators


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_go_to_forgot_password_page(self, browser):
        main_page = MainPage(browser)
        
        main_page.click_personal_account()
        login_page = LoginPage(browser)
        login_page.click_forgot_password_link()
        forgot_password_page = ForgotPasswordPage(browser)
        
        assert forgot_password_page.is_recovery_title_displayed()

    @allure.title("Ввод почты и клик по кнопке «Восстановить» открывает поля для сброса пароля")
    def test_recover_password(self, browser, auth_user):
        main_page = MainPage(browser)
        
        main_page.click_personal_account()
        login_page = LoginPage(browser)
        login_page.click_forgot_password_link()
        
        forgot_page = ForgotPasswordPage(browser)
        reset_page = ResetPasswordPage(browser)
        
        forgot_page.enter_email(auth_user["email"])
        forgot_page.click_recover_button()
        
        reset_page.wait_for_visibility(ResetPasswordPageLocators.PASSWORD_INPUT)
        
        assert reset_page.is_password_field_displayed()
        assert reset_page.is_code_field_displayed()
        assert reset_page.is_save_button_displayed()

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_show_password_button_changes_field_type(self, browser, auth_user):
        main_page = MainPage(browser)
        
        main_page.click_personal_account()
        login_page = LoginPage(browser)
        login_page.click_forgot_password_link()
        
        forgot_page = ForgotPasswordPage(browser)
        reset_page = ResetPasswordPage(browser)
        
        forgot_page.enter_email(auth_user["email"])
        forgot_page.click_recover_button()
        
        reset_page.wait_for_visibility(ResetPasswordPageLocators.PASSWORD_INPUT)
        
        initial_type = reset_page.get_password_field_type()
        assert initial_type == "password"
        
        reset_page.click_show_password_button()
        
        new_type = reset_page.get_password_field_type()
        assert new_type == "text"