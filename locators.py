from selenium.webdriver.common.by import By

# Главная / шапка
PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")  # Кнопка «Личный Кабинет»
LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text() = 'Войти в аккаунт']")  # Кнопка «Войти в аккаунт»
CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")  # Кнопка «Конструктор»
LOGO = (By.CSS_SELECTOR, "a[href='/']")  # Логотип

# Регистрация
REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")  # Ссылка «Зарегистрироваться»
NAME_INPUT = (By.CSS_SELECTOR, "input[name='name']")  # Поле «Имя»
EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле «Email»
PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Пароль']")  # Поле «Пароль»
REGISTER_BUTTON = (By.CSS_SELECTOR, "#root > div > main > div > form > button")  # Кнопка «Зарегистрироваться»
ERROR_WRONG_PASSWORD = (By.XPATH, '//p[text()="Некорректный пароль"]')  # Ошибка пароля
LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # Ссылка «Войти»

# Вход
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка «Войти»
FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text() = 'Восстановить пароль']")  # «Восстановить пароль»

# Личный кабинет
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")  # Кнопка «Выход»

# Конструктор
BREAD = (By.XPATH, "//div[contains(@class, 'tab') and .//span[text()='Булки']]")  # Вкладка «Булки»
SAUCES = (By.XPATH, "//div[contains(@class, 'tab') and .//span[text()='Соусы']]")  # Вкладка «Соусы»
TOPINGS = (By.XPATH, "//div[contains(@class, 'tab') and .//span[text()='Начинки']]")  # Вкладка «Начинки»