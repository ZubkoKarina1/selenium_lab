from selenium.webdriver.common.by import By
from .base_page import BasePage
import time

class LoginPage(BasePage):

    SIGNUP_LOGIN_LINK = (By.LINK_TEXT, "Signup / Login")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")
    LOGIN_EMAIL = (By.XPATH, "//input[@data-qa='login-email']")
    LOGIN_PASSWORD = (By.XPATH, "//input[@data-qa='login-password']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Login']")
    LOGGED_IN_TEXT = (By.XPATH, "//a[contains(text(), 'Logged in as')]")

    def open_main_page(self):
        """Відкрити головну сторінку"""
        self.open_url("https://automationexercise.com/")
        return self

    def logout(self):
        """Вийти з акаунту"""
        try:
            self.click(self.LOGOUT_LINK)
            print("✅ Виконано Logout")
            time.sleep(2)
        except:
            print("⚠️ Logout не потрібен або кнопка не знайдена")

    def go_to_login(self):
        """Перейти до форми входу"""
        time.sleep(2)
        self.click(self.SIGNUP_LOGIN_LINK)
        return self

    def login(self, email: str, password: str = "Test1234"):
        print(f"Спроба входу: {email}")
        self.send_keys(self.LOGIN_EMAIL, email)
        self.send_keys(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        time.sleep(2)
        return self

    def verify_successful_login(self, name: str):
        try:
            text = self.get_text(self.LOGGED_IN_TEXT)
            assert name in text, f"Очікувалося {name}, а знайдено: {text}"
            print(f"✅ Успішний вхід: {text}")
            return True
        except:
            print("❌ Не вдалося увійти (очікувано для негативних тестів)")
            return False