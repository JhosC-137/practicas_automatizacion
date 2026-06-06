import os
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
# 💡 IMPORTANTE: Añade estas dos líneas de importación arriba
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

try:
    driver.get("https://automationexercise.com")
    driver.implicitly_wait(10)

   
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(1.5)

    driver.find_element(By.ID, "susbscribe_email").send_keys("ichu7757@gmail.com")

    
    driver.find_element(By.ID, "subscribe").click()

    
    # 3. Hacer clic en enviar (ID)
    driver.find_element(By.ID, "subscribe").click()

    # ==================== LÍNEA CORREGIDA AQUI ====================
    wait = WebDriverWait(driver, 10)
    alert_box = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#success-subscribe")))

    # ==================== ASSERTS (VALIDACIONES) ====================
    assert alert_box.is_displayed(), "Assert 1 Falló: El banner de éxito no está visible en el navegador."
    assert alert_box.text == "You have been successfully subscribed!", f"Assert 2 Falló: El mensaje de éxito difiere: '{alert_box.text}'"
    os.makedirs("evidencias", exist_ok=True)
    driver.save_screenshot("evidencias/ejercicio6_suscripcion.png")
    print("Ejercicio 6: Ejecutado con éxito. Evidencias generadas.")

finally:
    driver.quit()