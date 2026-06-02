import allure
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators
from data import LOGIN_PAGE_URL


class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликнуть на 'История заказов'")
    def click_order_history(self):
        self.click(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step("Кликнуть на 'Выход'")
    def click_logout(self):
        self.click(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Дождаться выхода из аккаунта")
    def wait_for_logout(self):
        self.wait_for_url(LOGIN_PAGE_URL)

    @allure.step("Проверить, что отображается кнопка «Выход»")
    def is_logout_button_displayed(self):
        return self.find_element(ProfilePageLocators.LOGOUT_BUTTON).is_displayed()
    
    @allure.step("Проверить, что кнопка «История заказов» активна")
    def is_order_history_link_active(self):
        return self.find_element(ProfilePageLocators.ORDER_HISTORY_LINK_ACTIVE).is_displayed()