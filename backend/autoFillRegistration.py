from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import pandas as pd

def read_job_data(file_path):
    # Read Excel file
    df = pd.read_excel(file_path, engine='openpyxl')
    
    # Convert to dictionary format
    job_listings = df.to_dict(orient='records')

    return job_listings

# Example usage
job_listings = read_job_data("filtered_jobs.xlsx")
edge_driver_path = "C:\\Users\\stmku\\OneDrive\\Desktop\\coldoc\\job snap\\edgedriver_win64\\msedgedriver.exe"


def autofill_registration(link):
    # Initialize Edge WebDriver
    service = Service(edge_driver_path)
    options = webdriver.EdgeOptions()
    options.add_argument("--start-maximized")  # Open browser maximized
    driver = webdriver.Edge(service=service, options=options)
    driver.get(link)

    try:
        # Wait until the pop-up appears
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "jd-banner-hide")))

        time.sleep(2)
        # Ensure it is visible and clickable
        pop_up_element = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "jd-banner-hide"))
        )

        # Click using JavaScript in case it is blocked
        driver.execute_script("arguments[0].click();", pop_up_element)
        print("Pop-up closed successfully!")

        # Wait for the Register button to be available
        register_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Register')]"))
        )

        # Click the Register button
        driver.execute_script("arguments[0].click();", register_button)
        print("Register button clicked successfully!")

        driver.find_element(By.ID, "emailAdd").send_keys("test@example.com")
        time.sleep(2)
        driver.find_element(By.ID, "passwordField").send_keys("SecurePass123")
        time.sleep(2)
        driver.find_element(By.ID, "retypePassword").send_keys("SecurePass123")
        time.sleep(2)
        driver.find_element(By.ID, "mobNumber").send_keys("9876543210")
        time.sleep(2)
        driver.find_element(By.ID, "cboWorkExpYear").send_keys("1")
        time.sleep(2)
        driver.find_element(By.ID, "cboWorkExpMonth").send_keys("1")

        # wait = WebDriverWait(driver, 10)
        # dropdown_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ui-multiselect")))
        # dropdown_button.click()

        # # Wait for the input field inside the dropdown to appear
        # search_box = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))
        # search_box.send_keys("Finance & Accounts")  # Enter the job function name
        # search_box.send_keys(Keys.RETURN)  # Press Enter

        # # Wait for the option to be selectable and click it
        # option = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(), 'Finance & Accounts')]")))
        # option.click()


        time.sleep(10)
        driver.quit()

    except Exception as e:
        print(f"An error occurred: {e}")


for job in job_listings:
    # print(job['Link'])
    autofill_registration(job["Link"])
