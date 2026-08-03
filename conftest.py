import pytest
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def generate_email():
    number = random.randint(100, 999)
    return f"Jenya_Sarapulov_51_{number}@ya.ru"


def generate_password():
    return str(random.randint(100000, 999999))


@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("detach", False)
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def user_data():
    return {
        "name": "Евгений",
        "email": generate_email(),
        "password": generate_password()
    }