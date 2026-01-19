from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://mini-mart-4242.web.app/Login")
driver.find_element(By.NAME, "email").send_keys("towsifabrar357@gmail.com")
driver.find_element(By.NAME, "password").send_keys("Sahil1234@")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

time.sleep(50)

driver.quit()

