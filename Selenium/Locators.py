from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

executable_file = Service(r"C:\Chrome_Drivers\chromedriver.exe")
driver = webdriver.Chrome(service=executable_file)
driver.get("https://opensource-demo.orangehrmlive.com/")


# driver.maximize_window()


WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "username"))
).send_keys("Admin")

# driver.find_element(By.NAME,value='username').send_keys("Admin")
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME,'password'))
).send_keys("admin123")

WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR,'.oxd-button.oxd-button--medium.oxd-button--main.orangehrm-login-button'))
).click()




actual_title = driver.title
expected_title = "Orange HRM Live Website"

# WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.CSS_SELECTOR,'.oxd-input.oxd-input--active'))
# ).send_keys("hello world")

# WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.LINK_TEXT,'Leave'))
# ).click()

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME,"oxd-main-menu-item-wrapper"))
)

ele = driver.find_elements(By.CLASS_NAME,"oxd-main-menu-item-wrapper")
print(len(ele))

links = driver.find_elements(By.TAG_NAME, "a")
print(len(links))
# input("Press Enter to close the browser...")

# if actual_title == expected_title:
#     print("Test Case Passed")
# else:
#     print("Test Case Failed")
#
# print("Actual Title:",actual_title)
# print("Expected Title",expected_title)
#
driver.quit()