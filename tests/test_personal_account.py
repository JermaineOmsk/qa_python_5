import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import locators
from log_in import log_in_full_to_profile

class TestPersonalAccount:

    def test_go_to_personal_account(self,driver_chrome):
        log_in_full_to_profile(driver_chrome)
        assert driver_chrome.find_element(*locators.link_profile).text == 'Профиль'

    def test_from_personal_account_go_to_constructor(self,driver_chrome):
        log_in_full_to_profile(driver_chrome)
        driver_chrome.find_element(*locators.button_constructor).click() #ищем кнопку конструктор и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.button_place_order)) #ждем появления кнопки "оформить заказ"
        assert driver_chrome.find_element(*locators.button_place_order).text == 'Оформить заказ'

    def test_from_personal_account_click_logo(self,driver_chrome):
        log_in_full_to_profile(driver_chrome) 
        driver_chrome.find_element(*locators.logo_stellar).click() #кликаем на лого
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.button_place_order)) #ждем появления кнопки "оформить заказ"
        assert driver_chrome.find_element(*locators.button_place_order).text == 'Оформить заказ'

    def test_personal_account_log_out(self,driver_chrome):
        log_in_full_to_profile(driver_chrome)
        driver_chrome.find_element(*locators.button_log_out).click() #кликаем на кнопку выйти
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter)) #ждем прогрузки страницы до надписи вход
        assert driver_chrome.find_element(*locators.enter).text == 'Вход'