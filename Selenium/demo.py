from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Path to chromedriver
service = Service(r"C:\Chrome_Drivers\chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Open the site
driver.get("https://opensource-demo.orangehrmlive.com/")

# Wait for the username field to be present
wait = WebDriverWait(driver, 20)
username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))

# Fill the form
username_field.send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")

# Click login
driver.find_element(By.CSS_SELECTOR, ".oxd-button.oxd-button--medium.oxd-button--main.orangehrm-login-button").click()

# Optional: check the title
wait.until(EC.title_is("OrangeHRM"))
if driver.title == "OrangeHRM":
    print("TEST CASE PASSED")
else:
    print("TEST CASE FAILED")

driver.quit()
