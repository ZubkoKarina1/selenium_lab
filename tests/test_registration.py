import pytest
import random
from pages.signup_page import SignupPage
from pages.login_page import LoginPage

def test_full_registration_and_login(driver):
    """Позитивний сценарій: Реєстрація → Logout → Успішний Login"""
    
    name = "TestStudent"
    base_email = "teststudent"
    email = f"{base_email}_{random.randint(100000, 999999)}@example.com"
    password = "Test1234"

    print(f"\n=== Позитивний тест: Реєстрація + Логін ===")

    signup = SignupPage(driver)
    signup.open_main_page()
    signup.go_to_signup()
    signup.register_new_user(name, email, password)
    
    assert signup.verify_registration_success(), "Реєстрація не вдалася!"

    login = LoginPage(driver)
    login.logout()
    login.go_to_login()
    login.login(email, password)
    assert login.verify_successful_login(name), "Успішний вхід не підтверджено!"

    print("🎉 Позитивний тест пройшов успішно!")


@pytest.mark.parametrize("email, password, test_name", [
    ("wrongemail@example.com", "Test1234", "Неправильний email"),
    ("teststudent_999999@example.com", "WrongPass123", "Неправильний пароль"),
    ("wrongemail@example.com", "WrongPass123", "Неправильні email і пароль"),
])
def test_negative_login(driver, email, password, test_name):
    """Негативні тести входу"""
    
    print(f"\n=== Негативний тест: {test_name} ===")
    
    login = LoginPage(driver)
    login.open_main_page()
    login.go_to_login()
    login.login(email, password)
    
    # Для негативних тестів вхід НЕ повинен пройти
    success = login.verify_successful_login("TestStudent")
    assert not success, f"Тест '{test_name}' провалився — вхід мав бути невдалим!"
    
    print(f"✅ Негативний тест '{test_name}' пройшов успішно")