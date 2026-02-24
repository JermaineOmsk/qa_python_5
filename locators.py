from selenium.webdriver.common.by import By
class locators:
    button_personal_account = (By.XPATH, '//p[text() = "Личный Кабинет"]') #кнопка "личный кабинет"
    enter = (By.XPATH, "//h2[text()='Вход']") #Надпись вход
    registration = (By.XPATH, "//h2[text()='Регистрация']") # надпись регистрация
    link_reg = (By.CSS_SELECTOR, "[href='/register']") #ссылка на страницу регистрации
    name = (By.XPATH, "//label[text()='Имя']/following-sibling::input") #поле имя
    email = (By.XPATH, "//label[text()='Email']/following-sibling::input") #поле мыло    
    password = (By.XPATH, "//label[text()='Пароль']/following-sibling::input") #поле пароль
    button_reg = (By.XPATH, '//button[text()="Зарегистрироваться"]') #кнопка "зарегистрироваться"
    wrong_pass = (By.XPATH, '//p[text() = "Некорректный пароль"]') #надпись красным цветом "некорректный пароль"
    button_log_in_account = (By.XPATH, '//button[text()="Войти в аккаунт"]') #кнопка "войти в аккаунт"
    button_enter = (By.XPATH, '//button[text()="Войти"]') #кнопка "войти" 
    button_place_order = (By.XPATH, '//button[text()="Оформить заказ"]') #кнопка "оформить заказ" 
    link_log_in = (By.CSS_SELECTOR, "[href='/login']") #ссылка на страницу входа
    link_password_recovery = (By.CSS_SELECTOR, "[href='/forgot-password']") #ссылка на страницу восстановления пароля
    recovery_password = (By.XPATH, "//h2[text()='Восстановление пароля']") # надпись восстановление пароля
    link_profile = (By.CSS_SELECTOR, "[href='/account/profile']") #ссылка на страницу профиля
    button_constructor = (By.XPATH, '//p[text() = "Конструктор"]') #кнгопка конструктор
    logo_stellar = (By.CSS_SELECTOR, "[xmlns='http://www.w3.org/2000/svg']") #логотип
    button_log_out = (By.XPATH, '//button[text()="Выход"]') #кнопка "Выход" 
    span_to_sauce = (By.XPATH, '//span[text() = "Соусы"]')#прокрутить до соусов
    span_to_topping = (By.XPATH, '//span[text() = "Начинки"]')#прокрутить до начинок
    span_to_bread = (By.XPATH, '//span[text() = "Булки"]')#прокрутить до булочек
    text_bread = (By.XPATH, "//h2[text()='Булки']") # надпись Булки
    text_sauce = (By.XPATH, "//h2[text()='Соусы']") # надпись Соусы
    text_topping= (By.XPATH, "//h2[text()='Начинки']") # надпись Начинки
    wrong_user = (By.XPATH, '//p[text() = "Такой пользователь уже существует"]') #Такой пользователь уже существует"