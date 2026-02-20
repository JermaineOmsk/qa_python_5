import pytest
from selenium import webdriver
@pytest.fixture
#driver_and_open_start_page_stellar_burger
def driver_chrome():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://stellarburgers.education-services.ru/")
    yield driver 
    driver.quit()

    