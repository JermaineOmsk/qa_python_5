import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import locators
from log_in import log_in_full_to_profile

class TestConstructor:
    def test_span_to_sauce(self,driver_chrome):
        log_in_full_to_profile(driver_chrome)
        driver_chrome.find_element(*locators.button_constructor).click() #ищем кнопку конструктор и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.button_place_order)) #ждем появления кнопки "оформить заказ"
        driver_chrome.find_element(*locators.span_to_sauce).click() #ищем кнопку соусы  и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.text_sauce)) #ждем появления надписи "соусы"
        assert driver_chrome.find_element(*locators.text_sauce).text == 'Соусы'

    def test_span_to_topping(self,driver_chrome):
        log_in_full_to_profile(driver_chrome)
        driver_chrome.find_element(*locators.button_constructor).click() #ищем кнопку конструктор и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.button_place_order)) #ждем появления кнопки "оформить заказ"
        driver_chrome.find_element(*locators.span_to_topping).click() #ищем кнопку начинки  и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.text_topping)) #ждем появления надписи "Начинки"
        assert driver_chrome.find_element(*locators.text_topping).text == 'Начинки'    

    def test_span_to_bread(self,driver_chrome):
        log_in_full_to_profile(driver_chrome)
        driver_chrome.find_element(*locators.button_constructor).click() #ищем кнопку конструктор и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.button_place_order)) #ждем появления кнопки "оформить заказ"
        driver_chrome.find_element(*locators.span_to_sauce).click() #ищем кнопку соусы  и кликаем на нее
        driver_chrome.find_element(*locators.span_to_bread).click() #ищем кнопку булки  и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.text_bread)) #ждем появления надписи "Булки"
        assert driver_chrome.find_element(*locators.text_bread).text == 'Булки'    