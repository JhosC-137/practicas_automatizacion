import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

try:
    driver.get("https://automationexercise.com")
    driver.implicitly_wait(10)

    
    driver.find_element(By.LINK_TEXT, "Signup / Login").click()

   
    driver.find_element(By.NAME, "email").send_keys("ichu@gmail.com")
    driver.find_element(By.NAME, "password").send_keys("123")

    
    driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()
    time.sleep(2)
    assert "login" in driver.current_url, "Assert 1 Falló: El sitio redirigió a otra interfaz a pesar del error."


    error_banner = driver.find_element(By.XPATH, "//p[contains(text(), 'Your email or password is incorrect!')]")
    assert error_banner.text == "Your email or password is incorrect!", f"Assert 2 Falló: El mensaje no coincide: '{error_banner.text}'"


   
    os.makedirs("evidencias", exist_ok=True)
    driver.save_screenshot("evidencias/ejercicio3_login_incorrecto.png")
    print("Ejercicio 3: Ejecutado con éxito. Evidencias generadas.")

finally:
    driver.quit()