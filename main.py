from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.webdriver import WebDriver
from fake_useragent import UserAgent
import time
from database import email, password

def get_data():
    #Делаем драйвер
    url = "https://kwork.ru/"
    options = webdriver.ChromeOptions()
    ua = UserAgent()
    options.add_argument('--window-size=1920,1080')
    options.add_argument(f"user-agent={ua.random}")
    options.page_load_strategy = 'eager'
    options.add_argument('--headless')
    driver = webdriver.Chrome(options=options)
    driver.get(url)
    time.sleep(2)
 
    #Регистрация
    print("Начало регистрации")
    driver.find_element(By.XPATH, '//*[@id="app-header"]/div/div[2]/div[1]/div/div[4]/ul/li[1]/span').click()
    time.sleep(5)
    driver.save_screenshot("email.png")
    driver.find_element(By.XPATH, '//*[@id="app-header"]/div/div[1]/div[1]/div/div/div[2]/div/div[1]/form/div[1]/div/input').send_keys(email)
    driver.find_element(By.XPATH, '//*[@id="app-header"]/div/div[1]/div[1]/div/div/div[2]/div/div[1]/form/div[2]/div/input').send_keys(password)
    driver.find_element(By.XPATH, '//*[@id="app-header"]/div/div[1]/div[1]/div/div/div[2]/div/div[1]/form/button').click()
    print("Успешная регистрация")

    #Вывод данных
    print("Начинаем собирать информацию")
    time.sleep(10)
    main_button = driver.find_element(By.XPATH, '//*[@id="app-header"]/div/div[4]/div[1]/div/div[3]/div[2]/a[3]')
    driver.execute_script('arguments[0].scrollIntoView(true);', main_button)
    driver.save_screenshot("look_mistake.png")
    main_button.click()
    return driver

def info(driver: WebDriver):


    #Цикл для работы бота 
    while True:
        
        #Подготавливаем переменную для дальнейшего сравнения
        with open('text.txt') as file:
            last_text = file.read()
        #Ищем первую карточку заказа 
        time.sleep(2)
        element = driver.find_element(By.CLASS_NAME, 'want-card--hover')
        all_text = ''

        driver.execute_script('arguments[0].scrollIntoView(true);', element)
        more_text = element.find_element(By.CLASS_NAME, "kw-link-dashed")
        if more_text.is_displayed():
            more_text.click()
        time.sleep(0.5)
        predloj = element.find_elements(By.CLASS_NAME, 'd-inline')[1].text

        all_text += predloj
        all_text += '\n\n'

        print("Закончили собирать инфу")
        with open('text.txt', 'w') as file:
            file.write(all_text)
        
        #Если изменились данные то воззвращаем их тг боту
        if all_text != last_text:
            return predloj
        
        #Обновляем сраницу(с помощью команды driver.refresh() новые заявки не появляются)
        other_button = driver.find_element(By.XPATH, '//*[@id="app-header"]/div/div[5]/div[1]/div/div[3]/div[2]/a[3]')
        driver.execute_script("arguments[0].scrollIntoView(true);", other_button)
        other_button.click()
        time.sleep(5)
        print('Начинаем занаво')
        
def main():
    get_data()

if __name__ == "__main__":
    main()