from selenium.webdriver.common.by import By


class FeedPageLocators:
    ORDER_CARD = (By.XPATH, "//a[contains(@class, 'OrderHistory_link')]")
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_orderBox')]")
    ORDER_NUMBER_IN_FEED = (By.XPATH, "(//a[contains(@class, 'OrderHistory_link')]//p[contains(@class, 'text_type_digits-default')])[1]")
    COUNTER_TOTAL = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    COUNTER_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    ORDER_IN_WORK = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul//li[contains(@class, 'text_type_digits-default')]")