from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os


# Initialize Edge WebDriver
driver = webdriver.Edge()
driver.get("https://www.timesjobs.com/job-detail/python-developer-talpro-india-private-limited-bengaluru-bangalore-5-to-15-yrs-jobid-Pq7UUOQ82S5zpSvf_PLUS_uAgZw==&source=srp")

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

#-----------------under construction -------------------------
    # svg_element = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.XPATH, "//svg"))
    # )

    # Click using JavaScript
    # driver.execute_script("arguments[0].click();", svg_element)
    # print("SVG clicked successfully!")

    upload_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[text()='Upload Resume']"))
    )
    upload_button.click()
    time.sleep(2)  # Give time for file input to appear

    # Step 2: Locate the file input field
    file_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))
    )

    # Step 3: Provide the absolute file path
    file_path = os.path.abspath("cv.pdf")  # Make sure cv.pdf is in the script's directory
    file_input.send_keys(file_path)
    print("File uploaded successfully!")
#--------------------u c------------------------------

    time.sleep(1000)



except Exception as e:
    print("An error occurred:", e)