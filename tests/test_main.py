from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait(driver, timeout=10):
    return WebDriverWait(driver, timeout)

# ====================== 1. УСПЕШНАЯ РЕГИСТРАЦИЯ ======================
def test_successful_registration(driver, user_data):
    driver.get("https://stellarburgers.education-services.ru/")

    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()

    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()

    wait(driver).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url

# ====================== 2. ОШИБКА НЕКОРРЕКТНОГО ПАРОЛЯ ===================
def test_registration_wrong_password(driver, user_data):
    driver.get("https://stellarburgers.education-services.ru/")

    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()

    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys("123")  # короткий пароль
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()

    error = wait(driver).until(EC.visibility_of_element_located((By.XPATH, '//p[text()="Некорректный пароль"]')))
    assert error.is_displayed()

# ====================== 3. ВХОД ЧЕРЕЗ «ВОЙТИ В АККАУНТ» ======================
def test_login_main_button(driver, user_data):
    # Регистрация
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()
    wait(driver).until(EC.url_contains("/login"))

    # Вход через главную
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text() = 'Войти в аккаунт']"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти']"))).click()

    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))
    assert driver.current_url == "https://stellarburgers.education-services.ru/"

# ====================== 4. ВХОД ЧЕРЕЗ «ЛИЧНЫЙ КАБИНЕТ» ======================
def test_login_personal_account(driver, user_data):
    # Регистрация
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()
    wait(driver).until(EC.url_contains("/login"))

    # Вход через Личный кабинет
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти']"))).click()

    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))

# ====================== 5. ВХОД ЧЕРЕЗ ФОРМУ РЕГИСТРАЦИИ ======================
def test_login_from_register_form(driver, user_data):
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Войти']"))).click()

    wait(driver).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url

# ====================== 6. ВХОД ЧЕРЕЗ ВОССТАНОВЛЕНИЕ ПАРОЛЯ ======================
def test_login_from_forgot_password(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text() = 'Войти в аккаунт']"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text() = 'Восстановить пароль']"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text() = 'Войти']"))).click()

    wait(driver).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url

# ====================== 7. ПЕРЕХОД В ЛИЧНЫЙ КАБИНЕТ ======================
def test_go_to_personal_account(driver, user_data):
    # Регистрация + вход
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()
    wait(driver).until(EC.url_contains("/login"))

    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти']"))).click()
    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))

    # Переход в личный кабинет
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.url_contains("/account"))
    assert "/account" in driver.current_url

# ====================== 8. ПЕРЕХОД В КОНСТРУКТОР (кнопка) ======================
def test_go_to_constructor_by_button(driver, user_data):
    # Регистрация + вход
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()
    wait(driver).until(EC.url_contains("/login"))

    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти']"))).click()
    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))


    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.url_contains("/account"))


    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//p[text()='Конструктор']"))).click()
    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))

# ====================== 9. ПЕРЕХОД В КОНСТРУКТОР (логотип) ======================
def test_go_to_constructor_by_logo(driver, user_data):

    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()
    wait(driver).until(EC.url_contains("/login"))

    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти']"))).click()
    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.url_contains("/account"))

    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/']"))).click()
    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))

# ====================== 10. ВЫХОД ИЗ АККАУНТА ======================
def test_logout(driver, user_data):
    # Регистрация + вход
    driver.get("https://stellarburgers.education-services.ru/")
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Зарегистрироваться']"))).click()
    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["name"])
    driver.find_element(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input").send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    driver.find_element(By.CSS_SELECTOR, "#root > div > main > div > form > button").click()
    wait(driver).until(EC.url_contains("/login"))

    wait(driver).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input[name='name']"))).send_keys(user_data["email"])
    driver.find_element(By.CSS_SELECTOR, "input[name='Пароль']").send_keys(user_data["password"])
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Войти']"))).click()
    wait(driver).until(EC.url_to_be("https://stellarburgers.education-services.ru/"))
    # В личный кабинет и выход
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div > header > nav > a > p"))).click()
    wait(driver).until(EC.url_contains("/account"))
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Выход']"))).click()
    wait(driver).until(EC.url_contains("/login"))
    assert "/login" in driver.current_url

# ====================== 11. ПРОВЕРКА ВКЛАДОК(булки,соусы,начинки) ======================
def test_constructor_tabs(driver):
    driver.get("https://stellarburgers.education-services.ru/")

    bread = driver.find_element(By.XPATH, "//div[contains(@class, 'tab') and .//span[text()='Булки']]")
    driver.execute_script("arguments[0].click();", bread)
    assert "current" in bread.get_attribute("class")

    sauces = driver.find_element(By.XPATH, "//div[contains(@class, 'tab') and .//span[text()='Соусы']]")
    driver.execute_script("arguments[0].click();", sauces)
    assert "current" in sauces.get_attribute("class")

    topings = driver.find_element(By.XPATH, "//div[contains(@class, 'tab') and .//span[text()='Начинки']]")
    driver.execute_script("arguments[0].click();", topings)
    assert "current" in topings.get_attribute("class")