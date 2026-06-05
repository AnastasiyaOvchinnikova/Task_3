import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликнуть на 'Личный Кабинет'")
    def click_personal_account(self):
        while True:
            try:
                self.click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
                return
            except:
                pass

    @allure.step("Кликнуть на 'Конструктор'")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

        self.wait.until(
            EC.visibility_of_element_located(
                MainPageLocators.CONSTRUCTOR_AREA
            )
        )

    @allure.step("Кликнуть на 'Лента Заказов'")
    def click_feed(self):
        self.click(MainPageLocators.FEED_BUTTON)

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_ingredient_to_constructor(self, ingredient_locator):
        ingredient = self.find_element(ingredient_locator)
        constructor = self.find_element(MainPageLocators.CONSTRUCTOR_AREA)
        browser_name = self.get_browser_name()
        self.scroll_to_element(ingredient)
        
        if browser_name == "firefox":
            self.drag_and_drop_element(ingredient, constructor)
        else:
            action_chains = ActionChains(self.driver)
            action_chains.drag_and_drop(ingredient, constructor).perform()

    @allure.step("Добавить ингредиенты в конструктор")
    def add_ingredients(self):
        self.drag_ingredient_to_constructor(
            MainPageLocators.BUN_INGREDIENT
        )

        self.drag_ingredient_to_constructor(
            MainPageLocators.SAUCE_INGREDIENT
        )

        self.drag_ingredient_to_constructor(
            MainPageLocators.FILLING_INGREDIENT
        )

    @allure.step("Кликнуть на ингредиент 'Булка' (для открытия модалки)")
    def click_bun_ingredient(self):
        self.click(MainPageLocators.BUN_INGREDIENT)

    @allure.step("Кликнуть на 'Оформить заказ'")
    def click_order_button(self):
        self.wait.until(
            EC.visibility_of_element_located(
                MainPageLocators.CONSTRUCTOR_AREA
            )
        )

        button = self.wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.ORDER_BUTTON
            )
        )

        button.click()

    @allure.step("Дождаться появления модального окна ингредиента")
    def wait_for_ingredient_modal(self):
        return self.wait_for_visibility(
            MainPageLocators.MODAL_INGREDIENT
        )

    @allure.step("Закрыть модальное окно ингредиента")
    def close_ingredient_modal(self):
        close_button = self.wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.MODAL_CLOSE_BUTTON
            )
        )

        self.move_to_element_and_click(close_button)

        self.wait.until(
            EC.invisibility_of_element_located(
                MainPageLocators.MODAL_INGREDIENT
            )
        )

    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        close_button = self.wait.until(
            EC.element_to_be_clickable(
                MainPageLocators.MODAL_CLOSE_BUTTON
            )
        )
        while True:
            try:
                close_button.click()
                self.wait.until(
                EC.invisibility_of_element_located(
                MainPageLocators.ORDER_MODAL
                ))
                return
            except:
                pass



    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        order_number_element = self.wait.until(
            EC.visibility_of_element_located(
                MainPageLocators.ORDER_NUMBER_IN_MODAL
            )
        )

        def is_valid_number(driver):
            text = order_number_element.text
            return text.isdigit() and text != "9999"

        self.wait.until(is_valid_number)

        return order_number_element.text
    

    @allure.step("Проверить, что отображается заголовок 'Соберите бургер'")
    def is_constructor_title_displayed(self):
        return self.find_element(MainPageLocators.CONSTRUCTOR_TITLE).is_displayed()
    
    @allure.step("Проверить, что отображается заголовок 'Лента заказов'")
    def is_feed_title_displayed(self):
        return self.find_element(MainPageLocators.FEED_TITLE).is_displayed()
    
    @allure.step("Проверить, отображается ли модальное окно ингредиента")
    def is_ingredient_modal_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(MainPageLocators.MODAL_INGREDIENT)
            )
            return True
        except:
            return False