import pytest
from core.driver_factory import create_android_driver


@pytest.fixture(scope="function")
def driver():
    driver = create_android_driver()
    yield driver
    driver.quit()