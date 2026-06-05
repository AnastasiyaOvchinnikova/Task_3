from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопки в хэдере
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    
    # Область конструктора
    CONSTRUCTOR_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor')]")
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")

    # Ингредиенты
    BUN_INGREDIENT = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")
    SAUCE_INGREDIENT = (By.XPATH, "//img[@alt='Соус Spicy-X']")
    FILLING_INGREDIENT = (By.XPATH, "//img[@alt='Мясо бессмертных моллюсков Protostomia']")
    
    # Кнопка оформления заказа
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    
    # Модальное окно ингредиента
    MODAL_INGREDIENT = (By.XPATH, "//div[contains(@class, 'Modal_modal__contentBox')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    
    # Номер заказа в модальном окне
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")
    
    # Модальное окно заказа
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal_opened')]")
    ORDER_MODAL_CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'close')]")