from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

edge_driver_path = "C:\\Users\\vedan\\jobsnap\\backend\\msedgedriver.exe"

# Initialize Edge WebDriver
service = Service(edge_driver_path)
options = webdriver.EdgeOptions()
options.add_argument("--start-maximized")  # Open browser maximized
driver = webdriver.Edge(service=service, options=options)
driver.get("https://www.timesjobs.com/job-detail/python-developer-laksh-human-resource-mumbai-1-to-3-yrs-jobid-ak3vdW639qBzpSvf__PLUS__uAgZw==&source=srp")
try:
    # Wait until the pop-up appears
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "jd-banner-hide")))

    # Ensure it is visible and clickable
    pop_up_element = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "jd-banner-hide"))
    )

    # Click using JavaScript in case it is blocked
    driver.execute_script("arguments[0].click();", pop_up_element)
    print("Pop-up closed successfully!")

    # Wait for the login button to be available
    login_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Login')]"))
    )

    # Click the login button
    driver.execute_script("arguments[0].click();", login_button)
    print("Login button clicked successfully!")

    # Wait for email input field and enter email
    email_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "j_username"))
    )
    email_field.send_keys("vedantrajput224@gmail.com")
    print("Email entered!")
    time.sleep(1)
    # Wait for password input field and enter password
    password_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "j_password"))
    )
    password_field.send_keys("vedant@1")
    print("Password entered!")
    time.sleep(10)
    apply_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//a[contains(@class, 'apply-btn-size') and contains(text(), 'Apply')]"))
    )
    # iframe = driver.find_element(By.TAG_NAME, "iframe")
    # driver.switch_to.frame(iframe)

    driver.execute_script("arguments[0].scrollIntoView();", apply_button)

    # Ensure it's clickable
    # WebDriverWait(driver, 10).until(EC.element_to_be_clickable(apply_button))

    # Click using JavaScript to bypass potential blockers
    driver.execute_script("arguments[0].click();", apply_button)
    print("Apply button clicked successfully!")

    time.sleep(50)

    close_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//svg[contains(@width, '30pt')]"))
    )
    close_button.click()
    print("✅ Pop-up closed.")



    time.sleep(1000)



except Exception as e:
    print("An error occurred:", e)
