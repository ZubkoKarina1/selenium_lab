import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    """Фікстура для Firefox з кращою стабільністю"""
    driver = None
    try:
        driver = webdriver.Firefox()
        driver.maximize_window()
        print("✅ Firefox запущено успішно")
        yield driver
    finally:
        if driver:
            try:
                driver.quit()
                print("✅ Браузер закрито")
            except:
                pass