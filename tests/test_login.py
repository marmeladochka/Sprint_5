from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from urls import Urls
from helpers import AuthHelper

class TestLogin:
    def test_login_from_main_page(self, driver, registered_user):
        email, password = registered_user
        driver.get(Urls.BASE_URL)
        driver.find_element(*Locators.LOGIN_BUTTON_MAIN).click()
        AuthHelper.login(driver, email, password)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.BASE_URL))
        assert driver.current_url == Urls.BASE_URL

    def test_login_from_personal_account_button(self, driver, registered_user):
        email, password = registered_user
        driver.get(Urls.BASE_URL)
        driver.find_element(*Locators.PERSONAL_ACCOUNT_LINK).click()
        AuthHelper.login(driver, email, password)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.BASE_URL))
        assert driver.current_url == Urls.BASE_URL

    def test_login_from_registration_form(self, driver, registered_user):
        email, password = registered_user
        driver.get(Urls.REGISTER_PAGE)
        driver.find_element(*Locators.LOGIN_LINK_ON_REGISTER).click()
        AuthHelper.login(driver, email, password)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.BASE_URL))
        assert driver.current_url == Urls.BASE_URL

    def test_login_from_forgot_password_form(self, driver, registered_user):
        email, password = registered_user
        driver.get(Urls.LOGIN_PAGE)
        driver.find_element(*Locators.FORGOT_PASSWORD_LINK).click()
        driver.find_element(*Locators.LOGIN_LINK_ON_FORGOT).click()
        AuthHelper.login(driver, email, password)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.BASE_URL))
        assert driver.current_url == Urls.BASE_URL