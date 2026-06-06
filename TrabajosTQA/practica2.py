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
    driver.find_element(By.NAME, "email").send_keys("ichu777@gmail.com")
    driver.find_element(By.NAME, "password").send_keys("123456")

    driver.find_element(By.CSS_SELECTOR, 'button[data-qa="login-button"]').click()
    time.sleep(2) # Pausa técnica para estabilidad de carga

  
    assert "login" not in driver.current_url, f"Assert 1 Falló: El usuario permanece en la URL de login: {driver.current_url}"


    logged_in_element = driver.find_element(By.CSS_SELECTOR, "li:nth-child(10) > a")
    assert "Logged in as" in logged_in_element.text, f"Assert 2 Falló: No se detecta el login activo. Texto: {logged_in_element.text}"
   

    os.makedirs("evidencias", exist_ok=True)
    driver.save_screenshot("evidencias/ejercicio2_login_correcto.png")
    print("Ejercicio 2: Ejecutado con éxito. Evidencias generadas.")

finally:
    driver.quit()