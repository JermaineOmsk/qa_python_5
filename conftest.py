import pytest
from urls import url
from selenium import webdriver
@pytest.fixture

def driver_chrome():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    yield driver 
    driver.quit()

    