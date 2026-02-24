import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import locators
from log_in import log_in

class TestLogIn:
    def test_log_in_click_button_log_in_account(self,driver_chrome):
        driver_chrome.find_element(*locators.button_log_in_account).click() #ищем кнопку войти в аккаунт и кликаем на нее
        log_in(driver_chrome)
        assert driver_chrome.find_element(*locators.button_place_order).text == 'Оформить заказ'

    def test_log_in_click_button_personal_account(self,driver_chrome):
        driver_chrome.find_element(*locators.button_personal_account).click() #ищем кнопку личный кабинет и кликаем на нее
        log_in(driver_chrome)
        assert driver_chrome.find_element(*locators.button_place_order).text == 'Оформить заказ'

    def test_log_in_click_button_registration_form(self,driver_chrome):
        driver_chrome.find_element(*locators.button_personal_account).click() #ищем кнопку личный кабинет и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter)) #ждем прогрузки страницы до надписи вход
        driver_chrome.find_element(*locators.link_reg).click() #кликаем на ссылку регистрации
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.registration)) #ждем прогрузку страницы до надписи регистрация
        driver_chrome.find_element(*locators.link_log_in).click() #кликаем на ссылку войти
        log_in(driver_chrome)
        assert driver_chrome.find_element(*locators.button_place_order).text == 'Оформить заказ'

    def test_log_in_click_button_password_recovery(self,driver_chrome):
        driver_chrome.find_element(*locators.button_personal_account).click() #ищем кнопку личный кабинет и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter)) #ждем прогрузки страницы до надписи вход
        driver_chrome.find_element(*locators.link_password_recovery).click() #кликаем на ссылку восстановления пароля
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.recovery_password)) #ждем прогрузки страницы до надписи восстановление пароля
        driver_chrome.find_element(*locators.link_log_in).click() #кликаем на ссылку войти
        log_in(driver_chrome)
        assert driver_chrome.find_element(*locators.button_place_order).text == 'Оформить заказ'