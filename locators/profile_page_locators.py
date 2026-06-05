from selenium.webdriver.common.by import By


class ProfilePageLocators:
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    ORDER_HISTORY_LINK_ACTIVE = (By.CSS_SELECTOR, ".Account_link_active__2opc9")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")