import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
from selenium.webdriver.support.wait import WebDriverWait


class FeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликнуть на первый заказ в ленте")
    def click_first_order(self):
        self.click(FeedPageLocators.ORDER_CARD)

    @allure.step("Дождаться открытия модального окна заказа")
    def wait_for_order_modal(self):
        return self.wait_for_visibility(FeedPageLocators.ORDER_MODAL)

    @allure.step("Дождаться загрузки ленты заказов (появления первого заказа)")
    def wait_for_feed_load(self):
        self.wait.until(EC.visibility_of_element_located(FeedPageLocators.ORDER_CARD))

    @allure.step("Получить номер первого заказа в ленте")
    def get_first_order_number(self):
        return self.get_text(FeedPageLocators.ORDER_NUMBER_IN_FEED)

    @allure.step("Получить счётчик 'Выполнено за всё время'")
    def get_total_counter(self):
        text = self.get_text(FeedPageLocators.COUNTER_TOTAL)
        return int(text)

    @allure.step("Получить счётчик 'Выполнено за сегодня'")
    def get_today_counter(self):
        text = self.get_text(FeedPageLocators.COUNTER_TODAY)
        return int(text)

    @allure.step("Получить номер заказа в разделе 'В работе'")
    def get_order_in_work(self):
        return self.get_text(FeedPageLocators.ORDER_IN_WORK)
    
    @allure.step("Проверить, отображается ли модальное окно заказа")
    def is_order_modal_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(FeedPageLocators.ORDER_MODAL)
            )
            return True
        except:
            return False