# core/pages/telegram_main_page.py
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TelegramMainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    # ----------------- Chat List -----------------
    def wait_chat_list_opened(self):
        """Ждём, пока откроется список чатов (главный экран)."""
        chat_list_xpath = "//android.widget.FrameLayout[@content-desc='Chats'] | " \
                          "//android.widget.LinearLayout[contains(@resource-id,'chat_list')]"
        self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, chat_list_xpath)))
        return self

    # ----------------- Side Menu -----------------
    def open_side_menu(self):
        """Нажать кнопку меню (гамбургер)"""
        menu_btn_xpath = "//android.widget.ImageButton[@content-desc='Open navigation drawer']"
        self.wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, menu_btn_xpath))).click()
        return self

    def wait_side_menu_opened(self):
        """Ждём, пока боковое меню реально откроется"""
        side_menu_xpath = "//android.widget.FrameLayout[contains(@resource-id,'drawer_layout')]"
        self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, side_menu_xpath)))
        return self

    # ----------------- Wallet -----------------
    def open_wallet(self):
        """Выбираем пункт Wallet в боковом меню"""
        wallet_xpath = "//android.widget.CheckedTextView[@text='Wallet'] | " \
                       "//android.widget.TextView[@text='Wallet']"
        self.wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, wallet_xpath))).click()
        return self

    # ----------------- Terms of Use -----------------
    def wait_terms_screen(self):
        """Ждём, пока откроется экран Terms"""
        checkbox_xpath = "//android.widget.CheckBox[contains(@text,'I agree to the Terms of Use')]"
        self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, checkbox_xpath)))
        return self

    def accept_terms(self):
        """Отметить чекбокс 'I agree to the Terms of Use'"""
        checkbox_xpath = "//android.widget.CheckBox[contains(@text,'I agree to the Terms of Use')]"
        self.wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, checkbox_xpath))).click()
        return self

    def tap_continue(self):
        """Нажать кнопку Continue"""
        continue_xpath = "//android.widget.TextView[@text='Continue' and @enabled='true']"
        self.wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, continue_xpath))).click()
        return self
