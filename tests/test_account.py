from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from urls import Urls

class TestAccountNavigation:
    def test_go_to_personal_account(self, driver, authorized_user):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.PROFILE_PAGE))
        assert driver.current_url == Urls.PROFILE_PAGE

    def test_go_to_constructor_from_account(self, driver, authorized_user):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.PROFILE_PAGE))
        driver.find_element(*Locators.CONSTRUCTOR_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.BASE_URL))
        assert driver.current_url == Urls.BASE_URL

    def test_go_to_constructor_from_account_via_logo(self, driver, authorized_user):
        driver.find_element(*Locators.PERSONAL_ACCOUNT_LINK).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.PROFILE_PAGE))
        driver.find_element(*Locators.LOGO).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(Urls.BASE_URL))
        assert driver.current_url == Urls.BASE_URL