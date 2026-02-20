
from user_data import user 
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import locators
def log_in_full_to_profile(driver_chrome):
    driver_chrome.find_element(*locators.button_personal_account).click() #ищем кнопку личный кабинет и кликаем на нее
    WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter)) #ждем прогрузки страницы до надписи вход
    driver_chrome.find_element(*locators.email).send_keys(user.mail) #вводим  ранее зарегистрированное мыло в поле с плейсхолдеров мыло
    driver_chrome.find_element(*locators.password).send_keys(user.valid_password) #вводим пароль в поле с плейсхолдером пароль
    driver_chrome.find_element(*locators.button_enter).click() #кликаем на кнопку "войти"
    WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.button_place_order)) #ждем появления кнопки "оформить заказ"
    driver_chrome.find_element(*locators.button_personal_account).click() #ищем кнопку личный кабинет и кликаем на нее
    WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.link_profile)) #ждем появления профиль

def log_in(driver_chrome):
    WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.enter)) #ждем прогрузки страницы до надписи вход
    driver_chrome.find_element(*locators.email).send_keys(user.mail) #вводим  ранее зарегистрированное мыло в поле с плейсхолдеров мыло
    driver_chrome.find_element(*locators.password).send_keys(user.valid_password) #вводим пароль в поле с плейсхолдером пароль
    driver_chrome.find_element(*locators.button_enter).click() #кликаем на кнопку "войти"
    WebDriverWait(driver_chrome, 5).until(expected_conditions.visibility_of_element_located(locators.button_place_order)) #ждем появления кнопки "оформить заказ"    