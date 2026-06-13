from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage

class ProductsPage(BasePage):
    """Page Object для сторінки товарів https://automationexercise.com/products"""
    
    # Локатори
    SEARCH_FIELD = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")
    PRODUCT_ITEMS = (By.CSS_SELECTOR, ".product-image-wrapper")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".productinfo p")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".productinfo h2")
    NO_PRODUCTS_MESSAGE = (By.XPATH, "//p[contains(text(), 'No products')] | //h2[contains(text(), 'No products')]")
    
    def open(self):
        self.open_url("https://automationexercise.com/products")
        return self
    
    def search_for(self, search_query):
        print(f"🔍 Пошук: '{search_query}'")
        self.send_keys(self.SEARCH_FIELD, search_query)
        self.click(self.SEARCH_BUTTON)
        return self
    
    def get_number_of_products(self):
        try:
            products = self.find_elements(self.PRODUCT_ITEMS)
            count = len(products)
            print(f"Знайдено товарів: {count}")
            return count
        except TimeoutException:
            print("Товарів не знайдено")
            return 0
    
    def get_products_info(self, max_count=6):
        try:
            products = self.find_elements(self.PRODUCT_ITEMS)[:max_count]
            results = []
            for i, product in enumerate(products, 1):
                try:
                    name = product.find_element(*self.PRODUCT_NAME).text.strip()
                    price = product.find_element(*self.PRODUCT_PRICE).text.strip()
                    results.append(f"{i}. {name} — {price}")
                except:
                    results.append(f"{i}. Не вдалося прочитати")
            return results
        except:
            return ["Товарів не знайдено"]