from appium import webdriver
from core.capabilities import android_telegram_options


APPIUM_SERVER_URL = "http://localhost:4723"


def create_android_driver():
    return webdriver.Remote(
        command_executor=APPIUM_SERVER_URL,
        options=android_telegram_options()
    )
