import unittest
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestYandexAuth(unittest.TestCase):
    def setUp(self):
        service = Service('C:\\Pyhton\\C\\WebDrivers\\chromedriver-win64\\chromedriver.exe')
        self.driver = webdriver.Chrome(service=service)
        self.driver.implicitly_wait(10)

    def test_auth(self):
        driver = self.driver
        driver.get("https://passport.yandex.ru/auth/")

        print("Этап: ждем ввода номера телефона.")
        phone_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "passp-field-phone"))
        )
        phone_field.send_keys("916664802")
        phone_field.send_keys(Keys.RETURN)

        print("Этап: ждем кнопки 'Далее'.")
        next_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'Button') and contains(text(), 'Далее')]"))
        )
        next_button.click()  # Нажимаем кнопку "Далее"

        time.sleep(2)  # Ждем некоторое время после нажатия кнопки

        print("Этап: ждем ввода логина.")
        login_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "login"))
        )
        login_field.send_keys("edvrd9999@yandex.ru")
        login_field.send_keys(Keys.RETURN)

        print("Этап: ждем ввода пароля.")
        password_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.NAME, "passwd"))
        )
        password_field.send_keys("vvorkjwfkdaukuev")
        password_field.send_keys(Keys.RETURN)

        WebDriverWait(driver, 10).until(
            EC.title_contains("Яндекс")
        )
        self.assertIn("Яндекс", driver.title)

    def tearDown(self):
        self.driver.quit()

if __name__ == '__main__':
    unittest.main()