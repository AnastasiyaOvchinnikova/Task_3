import allure
from data import LOGIN_PAGE_URL, PROFILE_URL, ORDER_HISTORY_URL
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Переход по клику на «Личный кабинет» (авторизованный)")
    def test_go_to_personal_account_auth(self, browser, auth_user):
        main_page = MainPage(browser)
        
        main_page.click_personal_account()
        login_page = LoginPage(browser)
        login_page.login(auth_user["email"], auth_user["password"])
        
        main_page.click_personal_account()
        profile_page = ProfilePage(browser)
        assert profile_page.is_logout_button_displayed()

    @allure.title("Переход в раздел «История заказов»")
    def test_go_to_order_history(self, browser, auth_user):
        main_page = MainPage(browser)
        
        main_page.click_personal_account()
        login_page = LoginPage(browser)
        login_page.login(auth_user["email"], auth_user["password"])
        
        main_page.click_personal_account()
        profile_page = ProfilePage(browser)
        profile_page.click_order_history()
        
        assert profile_page.is_order_history_link_active()

    @allure.title("Выход из аккаунта")
    def test_logout(self, browser, auth_user):
        main_page = MainPage(browser)
        
        main_page.click_personal_account()
        login_page = LoginPage(browser)
        login_page.login(auth_user["email"], auth_user["password"])
        
        main_page.click_personal_account()

        try:
            main_page.close_order_modal()
        except:
            pass 

        profile_page = ProfilePage(browser)
        profile_page.click_logout()
        profile_page.wait_for_logout()
        
        login_page = LoginPage(browser)
        assert login_page.is_login_button_displayed()