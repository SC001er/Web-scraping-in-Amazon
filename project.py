from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
quary = "Laptop"
file = 0
for i in range(1,20):
    driver.get(f"https://www.amazon.in/s?k={quary}&page={i}&ref=nb_sb_noss")
    elems = driver.find_elements(By.CLASS_NAME, "puis-card-container")
    print(f"{len(elems)} items found")
    for elem in elems :
        d = elem.get_attribute("outerHTML")
        with open(f"data/{quary}_{file}.html", "w", encoding="utf-8") as f:
            f.write(d)
            file += 1
    # print(elem.get_attribute("text"))
    time.sleep(10)
driver.close()