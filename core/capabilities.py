from appium.options.android import UiAutomator2Options


def android_telegram_options():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "emulator-5554"

    options.app_package = "org.telegram.messenger"
    options.app_activity = "org.telegram.ui.LaunchActivity"

    options.automation_name = "UiAutomator2"
    options.no_reset = True

    return options
