from selenium.webdriver.common.by import By
from .base_page import BasePage
import time

class SignupPage(BasePage):

    SIGNUP_LOGIN_LINK = (By.LINK_TEXT, "Signup / Login")
    NAME_FIELD = (By.NAME, "name")
    EMAIL_FIELD = (By.XPATH, "//input[@data-qa='signup-email']")
    SIGNUP_BUTTON = (By.XPATH, "//button[text()='Signup']")

    GENDER_MR = (By.ID, "id_gender1")
    PASSWORD = (By.ID, "password")
    DAYS = (By.ID, "days")
    MONTHS = (By.ID, "months")
    YEARS = (By.ID, "years")
    NEWSLETTER = (By.ID, "newsletter")
    OPTIN = (By.ID, "optin")

    FIRST_NAME = (By.ID, "first_name")
    LAST_NAME = (By.ID, "last_name")
    ADDRESS1 = (By.ID, "address1")
    STATE = (By.ID, "state")
    CITY = (By.ID, "city")
    ZIPCODE = (By.ID, "zipcode")
    MOBILE = (By.ID, "mobile_number")

    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[text()='Create Account']")
    SUCCESS_MESSAGE = (By.XPATH, "//b[text()='Account Created!']")
    CONTINUE_BUTTON = (By.XPATH, "//a[contains(text(), 'Continue')]")

    def open_main_page(self):
        self.open_url("https://automationexercise.com/")
        return self

    def go_to_signup(self):
        self.click(self.SIGNUP_LOGIN_LINK)
        return self

    def register_new_user(self, name: str, email: str, password: str = "Test1234"):
        """Повна реєстрація в одному методі"""
        print(f"Реєстрація нового користувача: {name} ({email})")
        
        self.fill_signup_form(name, email)
        self.fill_account_details(password)
        self.fill_address_details()
        self.click_create_account()
        return self

    def fill_signup_form(self, name: str, email: str):
        self.send_keys(self.NAME_FIELD, name)
        self.send_keys(self.EMAIL_FIELD, email)
        self.click(self.SIGNUP_BUTTON)
        return self

    def fill_account_details(self, password: str):
        self.click(self.GENDER_MR)
        self.send_keys(self.PASSWORD, password)
        self.send_keys(self.DAYS, "10")
        self.send_keys(self.MONTHS, "May")
        self.send_keys(self.YEARS, "2000")
        self.click(self.NEWSLETTER)
        self.click(self.OPTIN)
        return self

    def fill_address_details(self):
        self.send_keys(self.FIRST_NAME, "John")
        self.send_keys(self.LAST_NAME, "Doe")
        self.send_keys(self.ADDRESS1, "Kyiv street 1")
        self.send_keys(self.STATE, "Kyiv")
        self.send_keys(self.CITY, "Kyiv")
        self.send_keys(self.ZIPCODE, "01001")
        self.send_keys(self.MOBILE, "1234567890")
        return self

    def click_create_account(self):
        self.click(self.CREATE_ACCOUNT_BTN)
        time.sleep(4)
        return self

    def verify_registration_success(self):
        try:
            text = self.get_text(self.SUCCESS_MESSAGE)
            print(f"✅ Реєстрація успішна: {text}")
            self.click(self.CONTINUE_BUTTON)
            return True
        except:
            self.driver.save_screenshot("registration_failed.png")
            print("❌ Не вдалося знайти повідомлення про успіх")
            return False