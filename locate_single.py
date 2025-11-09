from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
quary = "Laptop"
driver.get(f"https://www.amazon.in/s?k={quary}&ref=nb_sb_noss")
elem = driver.find_element(By.CLASS_NAME, "puis-card-container")
print(elem.get_attribute("outerHTML"))
time.sleep(10)
driver.close()