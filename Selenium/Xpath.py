from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


Service = Service(r"C:\Chrome_Drivers\chromedriver.exe")
driver = webdriver.Chrome(service=Service)

driver.get("https://opensource-demo.orangehrmlive.com/")


# -----------------***------Absolute XPATH::------***--------------------------
# WebDriverWait(driver, 10).until(
#     EC.presence_of_element_located((By.XPATH,'/html/body/div/div[1]/div/div[1]/div/div[2]/div[2]/form/div[1]/div/div[2]/input'))
# ).send_keys("Admin")


# -------------***--------Relative XPATH----------***-----------------------
# WebDriverWait(driver, 10).until(
#     EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Password']"))
# ).send_keys("Admin")



# Xpath With Operators:
# 1. OR Opreator:
WebDriverWait(driver,10).until(
    EC.presence_of_element_located((By.XPATH,"//input[@placeholder='Passwords' or @name='username'] ") )
 ).send_keys("Admin")

input("Press enter to continue...")
driver.quit()

