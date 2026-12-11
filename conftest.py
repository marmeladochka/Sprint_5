import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from generator import Generator
from helpers import AuthHelper
from urls import Urls

@pytest.fixture()
def driver():
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument('--window-size=1920,1080')
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

@pytest.fixture()
def test_email():
    return Generator.generate_email()

@pytest.fixture()
def test_password():
    return Generator.generate_password()

@pytest.fixture()
def registered_user(driver, test_email, test_password):
    driver.get(Urls.REGISTER_PAGE)
    AuthHelper.register(driver, "Тест", test_email, test_password)
    WebDriverWait(driver, 10).until(EC.url_to_be(Urls.LOGIN_PAGE))
    return test_email, test_password

@pytest.fixture()
def authorized_user(driver, registered_user):
    email, password = registered_user
    driver.get(Urls.LOGIN_PAGE)
    AuthHelper.login(driver, email, password)
    WebDriverWait(driver, 10).until(EC.url_to_be(Urls.BASE_URL))
    return email, password