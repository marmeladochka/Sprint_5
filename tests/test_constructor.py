from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from urls import Urls

class TestConstructor:
    def test_switch_to_sauces(self, driver):
        driver.get(Urls.BASE_URL)
        driver.find_element(*Locators.SAUCES_TAB).click()
        active_tab = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(Locators.ACTIVE_SAUCES_TAB)
        )
        assert "Соусы" in active_tab.text

    def test_switch_to_fillings(self, driver):
        driver.get(Urls.BASE_URL)
        driver.find_element(*Locators.FILLINGS_TAB).click()
        active_tab = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(Locators.ACTIVE_FILLINGS_TAB)
        )
        assert "Начинки" in active_tab.text

    def test_switch_to_buns(self, driver):
        driver.get(Urls.BASE_URL)
        driver.find_element(*Locators.SAUCES_TAB).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACTIVE_SAUCES_TAB))
        driver.find_element(*Locators.BUNS_TAB).click()
        active_tab = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(Locators.ACTIVE_BUNS_TAB)
        )
        assert "Булки" in active_tab.text