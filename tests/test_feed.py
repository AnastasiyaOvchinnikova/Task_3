import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage
from locators.feed_page_locators import FeedPageLocators


@allure.feature("Лента заказов")
class TestFeed:

    @allure.title("Клик на заказ — открывается всплывающее окно с деталями")
    def test_click_order_opens_modal(self, browser):
        main_page = MainPage(browser)
        feed_page = FeedPage(browser)
        
        main_page.click_feed()
        feed_page.wait_for_feed_load()
        
        feed_page.click_first_order()
        feed_page.wait_for_order_modal()
        
        modal = feed_page.wait_for_order_modal()
        assert modal.is_displayed()

    @allure.title("Заказы пользователя из «Истории заказов» отображаются в ленте")
    def test_user_orders_appear_in_feed(self, browser, login_and_add_ingredients):
        main_page = login_and_add_ingredients
        feed_page = FeedPage(browser)

        main_page.click_order_button()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        main_page.click_feed()
        feed_page.wait_for_feed_load()

        feed_order_number = feed_page.get_first_order_number()
        assert order_number in feed_order_number

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_counter_increases(self, browser, login_and_add_ingredients):
        main_page = login_and_add_ingredients
        feed_page = FeedPage(browser)

        main_page.click_feed()
        feed_page.wait_for_feed_load()
        initial_total = feed_page.get_total_counter()

        main_page.click_constructor()
        main_page.add_ingredients()
        main_page.click_order_button()
        main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        main_page.click_feed()
        feed_page.wait_for_feed_load()
        new_total = feed_page.get_total_counter()

        assert new_total > initial_total

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_counter_increases(self, browser, login_and_add_ingredients):
        main_page = login_and_add_ingredients
        feed_page = FeedPage(browser)

        main_page.click_feed()
        feed_page.wait_for_feed_load()
        initial_today = feed_page.get_today_counter()

        main_page.click_constructor()
        main_page.add_ingredients()
        main_page.click_order_button()
        main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        main_page.click_feed()
        feed_page.wait_for_feed_load()
        new_today = feed_page.get_today_counter()

        assert new_today > initial_today

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_appears_in_work_section(self, browser, login_and_add_ingredients):
        main_page = login_and_add_ingredients
        feed_page = FeedPage(browser)

        main_page.click_order_button()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        main_page.click_feed()
        feed_page.wait_for_feed_load()
        feed_page.wait_for_visibility(FeedPageLocators.ORDER_IN_WORK)
        order_in_work = feed_page.get_order_in_work()

        assert order_number in order_in_work