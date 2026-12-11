from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from urls import Urls
from helpers import AuthHelper

class TestRegistration:
    def test_successful_registration(self, driver, test_email, test_password):
        driver.get(Urls.REGISTER_PAGE)
        AuthHelper.register(driver, "Тест", test_email, test_password)
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.LOGIN_PAGE))
        assert driver.current_url == Urls.LOGIN_PAGE

    def test_invalid_password_error(self, driver, test_email):
        driver.get(Urls.REGISTER_PAGE)
        short_password = "12345"
        AuthHelper.register(driver, "Тест", test_email, short_password)
        error = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(Locators.ERROR_INVALID_PASSWORD)
        )
        assert error.text == "Некорректный пароль"