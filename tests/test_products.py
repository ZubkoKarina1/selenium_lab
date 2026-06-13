import pytest
import csv
from pages.products_page import ProductsPage

def load_test_data():
    """Завантажує тестові дані з CSV"""
    test_data = []
    with open("data/search_queries.csv", newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            test_data.append((row['query'], int(row['expected_min'])))
    return test_data

@pytest.mark.parametrize("search_query, expected_min", load_test_data())
def test_search_different_products(driver, search_query, expected_min):
    """
    Data Driven Test пошуку товарів з використанням Page Object Model
    """
    print(f"\n🚀 Тест для запиту: '{search_query}'")
    
    products_page = ProductsPage(driver)
    products_page.open()
    products_page.search_for(search_query)
    
    count = products_page.get_number_of_products()
    
    # Перевірка результату
    assert count >= expected_min, \
        f"Для '{search_query}' очікувалося мінімум {expected_min} товарів, знайдено {count}"
    
    # Вивід результатів
    if count > 0:
        info = products_page.get_products_info()
        for line in info:
            print("   " + line)
    
    print(f"✅ Тест '{search_query}' пройдено успішно!")