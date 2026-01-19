from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://mini-mart-4242.web.app/products")
driver.find_element(By.NAME, "search").send_keys("Shirt")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
time.sleep(5)

driver.quit()
