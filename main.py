from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# --- CONFIGURACIÓN Y CAMUFLAJE ---
options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1080")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--lang=es-MX")

options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

driver = webdriver.Chrome(options=options)

print("Iniciando el asistente virtual...\n")

# ==========================================
# PARTE 1: BÚSQUEDA DE ACCIONES
# ==========================================
empresa = input("1. ¿De qué empresa quieres buscar la acción? (Ej. apple, microsoft): ")
driver.get(f"https://www.google.com/search?q=precio+acción+{empresa}")
time.sleep(3)

try:
    nombre_empresa = driver.find_element(By.CSS_SELECTOR, "div[class='PZPZlf ssJ7i B5dxMb']").text
    precio = driver.find_element(By.CSS_SELECTOR, "span[jsname='vWLAgc']").text
    print(f"¡Éxito! El precio de {nombre_empresa} es: ${precio}\n")
except Exception as e:
    print("No se pudo obtener el precio. Google bloqueó la búsqueda o cambió el diseño.\n")

# ==========================================
# PARTE 2: BÚSQUEDA DEL CLIMA
# ==========================================
ciudad = input("2. ¿De qué ciudad quieres saber el clima actual? (Ej. CDMX, Monterrey, Madrid): ")
driver.get(f"https://www.google.com/search?q=clima+en+{ciudad}")
time.sleep(3)

try:
   
    ubicacion = driver.find_element(By.ID, "wob_loc").text
    temperatura = driver.find_element(By.ID, "wob_tm").text
    condicion = driver.find_element(By.ID, "wob_dc").text
    
    print(f"¡Éxito! En {ubicacion} el clima es de {temperatura}°C y está {condicion}.")
except Exception as e:
    print("No se pudo obtener el clima en este momento.")


driver.quit()
print("\n¡Proceso terminado correctamente!")