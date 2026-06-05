import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    @allure.step("Найти элемент {locator}")
    def find_element(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Кликнуть на элемент {locator}")
    def click(self, locator):

        try:
            WebDriverWait(self.driver, 10).until(
                EC.invisibility_of_element_located(
                    (By.CSS_SELECTOR, ".Modal_modal_overlay__x2ZCr")
                )
            )
        except Exception:
            pass

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

        element.click()

    @allure.step("Ввести текст '{text}' в элемент {locator}")
    def send_keys(self, locator, text):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    @allure.step("Дождаться URL {url}")
    def wait_for_url(self, url):
        self.wait.until(EC.url_to_be(url))

    @allure.step("Проверить, отображается ли элемент {locator}")
    def is_displayed(self, locator):
        try:
            return self.find_element(locator).is_displayed()
        except Exception:
            return False

    @allure.step("Дождаться видимости элемента {locator}")
    def wait_for_visibility(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )
    
    @allure.step("Нажать клавишу ESC")
    def press_escape(self):
        """Нажимает клавишу ESC"""
        try:
            body = self.driver.find_element(By.TAG_NAME, "body")
            body.send_keys(Keys.ESCAPE)
        except:
            pass


    @allure.step("Получить название браузера")
    def get_browser_name(self):
        return self.driver.capabilities["browserName"].lower()
    
    @allure.step("Выполнить скрипт")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Прокрутить к элементу")
    def scroll_to_element(self, element):
        self.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", element)

    @allure.step("Перетащить элемент")
    def drag_and_drop_element(self, source, target):
        from seletools.actions import drag_and_drop
        drag_and_drop(self.driver, source, target)

    @allure.step("Навести мышь на элемент и кликнуть")
    def move_to_element_and_click(self, element):
        from selenium.webdriver.common.action_chains import ActionChains
        ActionChains(self.driver).move_to_element(element).click().perform()