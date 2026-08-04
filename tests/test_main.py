from helpers import wait, get_user_data
from selenium.webdriver.support import expected_conditions as EC
from urls import BASE_URL
from locators import *

class TestRegistration:

    def test_successful_registration(self,driver):
        driver.get(BASE_URL)
        user_data = get_user_data()

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()

        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()

        assert wait(driver).until(EC.url_contains("/login"))

    def test_registration_wrong_password(self,driver):
        user_data = get_user_data()
        driver.get(BASE_URL)

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()

        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys("123")  # короткий пароль
        wait(driver).until(EC.element_to_be_clickable(REGISTER_BUTTON)).click()

        error = wait(driver).until(EC.visibility_of_element_located(ERROR_WRONG_PASSWORD))
        assert error.is_displayed()

class TestLogin:

    def test_login_main_button(self,driver):
        user_data = get_user_data()
        driver.get(BASE_URL)

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()
        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(REGISTER_BUTTON)).click()
        wait(driver).until(EC.url_contains("/login"))

        driver.get(BASE_URL)
        wait(driver).until(EC.element_to_be_clickable(LOGIN_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()

        assert wait(driver).until(EC.url_to_be(BASE_URL))

    def test_login_personal_account(self,driver):
        user_data = get_user_data()
        driver.get(BASE_URL)
        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()
        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(REGISTER_BUTTON)).click()
        wait(driver).until(EC.url_contains("/login"))

        driver.get(BASE_URL)
        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()

        assert wait(driver).until(EC.url_to_be(BASE_URL))

    def test_login_from_register_form(self,driver):
        driver.get(BASE_URL)

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()
        wait(driver).until(EC.element_to_be_clickable(LOGIN_LINK)).click()

        assert wait(driver).until(EC.url_contains("/login"))

    def test_login_from_forgot_password(self,driver):
        driver.get(BASE_URL)
        wait(driver).until(EC.element_to_be_clickable(LOGIN_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(FORGOT_PASSWORD_LINK)).click()
        wait(driver).until(EC.element_to_be_clickable(LOGIN_LINK)).click()

        assert wait(driver).until(EC.url_contains("/login"))

class TestPersonalAccount:

    def test_go_to_personal_account(self,driver):
        user_data = get_user_data()
        driver.get(BASE_URL)

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()
        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(REGISTER_BUTTON)).click()
        wait(driver).until(EC.url_contains("/login"))

        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
        wait(driver).until(EC.url_to_be(BASE_URL))

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()

        assert wait(driver).until(EC.url_contains("/account"))

    def test_go_to_constructor_by_button(self,driver):
        user_data = get_user_data()
        driver.get(BASE_URL)

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()
        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(REGISTER_BUTTON)).click()
        wait(driver).until(EC.url_contains("/login"))

        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
        wait(driver).until(EC.url_to_be(BASE_URL))

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.url_contains("/account"))

        wait(driver).until(EC.element_to_be_clickable(CONSTRUCTOR_BUTTON)).click()
        assert wait(driver).until(EC.url_to_be(BASE_URL))

    def test_go_to_constructor_by_logo(self,driver):
        user_data = get_user_data()
        driver.get(BASE_URL)

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()
        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(REGISTER_BUTTON)).click()
        wait(driver).until(EC.url_contains("/login"))

        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
        wait(driver).until(EC.url_to_be(BASE_URL))
        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.url_contains("/account"))

        wait(driver).until(EC.element_to_be_clickable(LOGO)).click()
        assert wait(driver).until(EC.url_to_be(BASE_URL))

    def test_logout(self,driver):
        user_data = get_user_data()
        driver.get(BASE_URL)

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.element_to_be_clickable(REGISTER_LINK)).click()
        wait(driver).until(EC.visibility_of_element_located(NAME_INPUT)).send_keys(user_data["name"])
        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(REGISTER_BUTTON)).click()
        wait(driver).until(EC.url_contains("/login"))

        wait(driver).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(user_data["email"])
        wait(driver).until(EC.visibility_of_element_located(PASSWORD_INPUT)).send_keys(user_data["password"])
        wait(driver).until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
        wait(driver).until(EC.url_to_be(BASE_URL))

        wait(driver).until(EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)).click()
        wait(driver).until(EC.url_contains("/account"))
        wait(driver).until(EC.element_to_be_clickable(LOGOUT_BUTTON)).click()

        assert wait(driver).until(EC.url_contains("/login"))

class TestComponents:
    def test_bread(self,driver):
        driver.get(BASE_URL)
        sauces = wait(driver).until(EC.element_to_be_clickable(SAUCES))
        driver.execute_script("arguments[0].click();", sauces)
        bread = wait(driver).until(EC.element_to_be_clickable(BREAD))
        driver.execute_script("arguments[0].click();", bread)
        assert "current" in bread.get_attribute("class")
    def test_sauces(self,driver):
        driver.get(BASE_URL)
        sauces = wait(driver).until(EC.element_to_be_clickable(SAUCES))
        driver.execute_script("arguments[0].click();", sauces)
        assert "current" in sauces.get_attribute("class")
    def test_toppings(self,driver):
        driver.get(BASE_URL)
        topings = wait(driver).until(EC.element_to_be_clickable(TOPINGS))
        driver.execute_script("arguments[0].click();", topings)
        assert "current" in topings.get_attribute("class")