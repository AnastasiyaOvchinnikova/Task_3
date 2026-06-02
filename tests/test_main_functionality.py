import pytest
import allure
from selenium.webdriver.common.by import By
from data import MAIN_PAGE_URL, FEED_URL
from pages.main_page import MainPage
from pages.login_page import LoginPage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_go_to_constructor(self, browser):
        main_page = MainPage(browser)
        main_page.click_constructor()
        
        assert main_page.is_constructor_title_displayed()

    @allure.title("Переход по клику на «Лента заказов»")
    def test_go_to_feed(self, browser):
        main_page = MainPage(browser)
        main_page.click_feed()
        
        assert main_page.is_feed_title_displayed()

    @allure.title("Клик на ингредиент — открывается всплывающее окно с деталями")
    def test_click_ingredient_opens_modal(self, browser):
        main_page = MainPage(browser)
        
        main_page.click_bun_ingredient()
        modal = main_page.wait_for_ingredient_modal()
        
        assert modal.is_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_modal_by_cross(self, browser):
        main_page = MainPage(browser)
        
        main_page.click_bun_ingredient()
        main_page.wait_for_ingredient_modal()
        main_page.close_ingredient_modal()
        
        assert not main_page.is_displayed(MainPageLocators.MODAL_INGREDIENT)

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер данного ингредиента")
    @pytest.mark.parametrize("ingredient_name, ingredient_locator", [
        ("Соус Spicy-X", MainPageLocators.SAUCE_INGREDIENT),
    ])
    def test_ingredient_counter_increases(self, browser, ingredient_name, ingredient_locator):
        main_page = MainPage(browser)
        
        counter_locator = (By.XPATH, f"//a[.//img[@alt='{ingredient_name}']]//p[contains(@class, 'counter_counter__num')]")
        
        counter_element = main_page.wait.until(
            EC.visibility_of_element_located(counter_locator)
        )
        initial_value = counter_element.text
        
        main_page.drag_ingredient_to_constructor(ingredient_locator)
        
        main_page.wait.until(
            lambda d: counter_element.text != initial_value
        )
        
        new_value = counter_element.text
        assert int(new_value) > int(initial_value), f"Каунтер должен увеличиться: было {initial_value}, стало {new_value}"

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_auth_user_can_create_order(self, browser, auth_user):
        main_page = MainPage(browser)
        login_page = LoginPage(browser)
        
        main_page.click_personal_account()
        login_page.login(auth_user["email"], auth_user["password"])
        
        main_page.add_ingredients()
        main_page.click_order_button()
        
        order_number = main_page.get_order_number_from_modal()
        assert order_number.isdigit()