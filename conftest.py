import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from helpers import create_user_via_api
from data import MAIN_PAGE_URL
from pages.login_page import LoginPage
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")


@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("--browser")
    if browser_name == "chrome":
        options = Options()
        options.add_argument("--window-size=1920,1080")
        # Отключаем предложение сохранить пароль в Chrome
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
        
    elif browser_name == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        

        # Отключаем предложение сохранить пароль
        options.set_preference("signon.rememberSignons", False)
        options.set_preference("services.passwordSavingEnabled", False)
        
        # Отключаем авто-заполнение форм (autofill)
        options.set_preference("signon.autofillForms", False)
        options.set_preference("signon.showAutoCompleteFooter", False)
        
        # Отключаем авто-заполнение адресов и кредитных карт
        options.set_preference("extensions.formautofill.addresses.enabled", False)
        options.set_preference("extensions.formautofill.creditCards.enabled", False)
        
        # Отключаем авто-заполнение форм в целом
        options.set_preference("browser.formfill.enable", False)
        
        # Отключаем уведомления
        options.set_preference("dom.webnotifications.enabled", False)
        geckodriver_path = r"D:\practicum\Project\Task_3\geckodriver.exe"
        driver = webdriver.Firefox(service=FirefoxService(geckodriver_path), options=options)
        #driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=options)
        
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
    
    driver.get(MAIN_PAGE_URL)
    
    # Кликаем на пустое место после загрузки страницы
    try:
        body = driver.find_element(By.TAG_NAME, "body")
        body.click()
    except:
        pass
    
    yield driver
    driver.quit()


@pytest.fixture
def auth_user():
    """Создаёт пользователя через API и возвращает его данные."""
    user_data = create_user_via_api()
    return user_data


@pytest.fixture
def login_and_add_ingredients(browser, auth_user):
    """Фикстура для логина и добавления ингредиентов"""
    main_page = MainPage(browser)
    
    main_page.click_personal_account()
    
    login_page = LoginPage(browser)
    login_page.login(auth_user["email"], auth_user["password"])
    
    main_page.wait_for_visibility(MainPageLocators.CONSTRUCTOR_BUTTON)
    main_page.add_ingredients()
    
    return main_page