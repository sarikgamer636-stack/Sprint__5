from selenium.webdriver.support.ui import WebDriverWait
import random

def wait(driver, timeout=10):
    return WebDriverWait(driver, timeout)

def generate_email():
    number = random.randint(100, 999)
    return f"Jenya_Sarapulov_51_{number}@ya.ru"

def generate_password():
    return str(random.randint(100000, 999999))

def get_user_data():
    return {
        "name": "Евгений",
        "email": generate_email(),
        "password": generate_password()
    }