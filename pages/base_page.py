from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    """Базовий клас для всіх Page Objectів"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)  # 15 секунд очікування
    
    def open_url(self, url):
        """Відкрити сторінку"""
        self.driver.get(url)
        print(f"✅ Відкрито сторінку: {url}")
    
    def find_element(self, locator):
        """Знайти один елемент з очікуванням"""
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_elements(self, locator):
        """Знайти кілька елементів"""
        return self.wait.until(EC.presence_of_all_elements_located(locator))
    
    def click(self, locator):
        """Надійний клік (обходить рекламу та iframe)"""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(1)
            element.click()
            print(f"✅ Клікнуто по елементу")
        except:
            # Якщо звичайний клік не спрацював — використовуємо JavaScript
            try:
                element = self.find_element(locator)
                self.driver.execute_script("arguments[0].click();", element)
                print(f"✅ Клікнуто через JavaScript")
            except Exception as e:
                print(f"❌ Не вдалося клікнути: {e}")
                raise
    
    def send_keys(self, locator, text):
        """Ввести текст у поле (з перевіркою типу елемента)"""
        element = self.find_element(locator)
        
        # Для dropdown (<select>) не робимо clear()
        if element.tag_name == "select":
            element.send_keys(text)
        else:
            element.clear()
            element.send_keys(text)
        
        print(f"✅ Введено: {text} у {locator}")
    
    def get_text(self, locator):
        """Отримати текст елемента"""
        return self.find_element(locator).text