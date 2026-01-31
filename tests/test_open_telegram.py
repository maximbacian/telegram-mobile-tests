# tests/test_open_telegram.py
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from core.pages.telegram_main_page import TelegramMainPage

@pytest.mark.android
def test_accept_terms_and_continue():
    # ----------------- Настройки драйвера -----------------
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"  # или реальное устройство
    options.app_package = "org.telegram.messenger"
    options.app_activity = "org.telegram.ui.LaunchActivity"
    options.automation_name = "UiAutomator2"
    options.no_reset = True  # чтобы не сбрасывать данные приложения

    driver = webdriver.Remote(
        command_executor="http://localhost:4723",
        options=options
    )

    page = TelegramMainPage(driver)

    # ----------------- Сценарий -----------------
    page \
        .wait_chat_list_opened() \
        .open_side_menu() \
        .wait_side_menu_opened() \
        .open_wallet() \
        .wait_terms_screen() \
        .accept_terms() \
        .tap_continue()

    # ----------------- Проверка успешного перехода -----------------
    # Например, после Continue должен появиться основной экран Wallet
    wallet_header_xpath = "//android.widget.TextView[@text='Wallet']"
    page.wait.until(lambda d: d.find_element_by_xpath(wallet_header_xpath).is_displayed())

    # ----------------- Завершение сессии -----------------
    driver.quit()
