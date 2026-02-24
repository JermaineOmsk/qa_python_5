import pytest
from user_data import random_user 
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import locators

class TestRegistration:
    def test_success_registration(self,driver_chrome):
        driver_chrome.find_element(*locators.button_personal_account).click() #ищем кнопку личный кабинет и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter)) #ждем прогрузки страницы до надписи вход
        driver_chrome.find_element(*locators.link_reg).click() #кликаем на ссылку регистрации
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.registration)) #ждем прогрузку страницы до надписи регистрация
        driver_chrome.find_element(*locators.name).send_keys(random_user.name)
        driver_chrome.find_element(*locators.password).send_keys(random_user.valid_password)
        while True:
            driver_chrome.find_element(*locators.email).clear()
            driver_chrome.find_element(*locators.email).send_keys(random_user.mail)
            driver_chrome.find_element(*locators.button_reg).click()
            try:
                WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter))
                assert driver_chrome.find_element(*locators.enter).text == 'Вход'
                break  
            except Exception as e:
                if driver_chrome.find_element(*locators.wrong_user).text == "Такой пользователь уже существует":
                    continue  
                

    def test_negative_registration(self,driver_chrome):
        driver_chrome.find_element(*locators.button_personal_account).click() #ищем кнопку личный кабинет и кликаем на нее
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter)) #ждем прогрузки страницы до надписи вход
        driver_chrome.find_element(*locators.link_reg).click() #кликаем на ссылку регистрации
        WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.registration)) #ждем прогрузку страницы до надписи регистрация
        driver_chrome.find_element(*locators.name).send_keys(random_user.name) #вводим рандомное имя в поле с плейсхолдеров имя
        driver_chrome.find_element(*locators.email).send_keys(random_user.mail) #вводим рандомное мыло в поле с плейсхолдеров мыло
        driver_chrome.find_element(*locators.password).send_keys(random_user.not_valid_password ) #вводим неправильный пароль в поле с плейсхолдером пароль
        driver_chrome.find_element(*locators.button_reg).click() #кликаем на кнопку регистрации 
        assert driver_chrome.find_element(*locators.wrong_pass).text == 'Некорректный пароль'
