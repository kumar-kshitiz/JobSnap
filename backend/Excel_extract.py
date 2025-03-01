import pandas as pd
import os
import time
from fpdf import FPDF
from ai import process_pdfs  # Import AI processing function
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

def read_job_data(file_path):
    df = pd.read_excel(file_path, engine='openpyxl')
    return df.to_dict(orient='records')

def generate_job_description_pdf(job_role, skills, output_dir, index):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", style='B', size=16)
    pdf.cell(200, 10, "Job Role & Skills", ln=True, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", style='', size=12)
    pdf.cell(200, 10, f"Job Role: {job_role}", ln=True)
    pdf.ln(5)
    pdf.multi_cell(0, 10, f"Skills: {skills}")
    job_desc_pdf = os.path.join(output_dir, f"job_desc_{index + 1}.pdf")
    pdf.output(job_desc_pdf)
    return job_desc_pdf

def process_job_entry(job, index, output_dir, base_resume):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    job_role = job.get("Position", "Unknown")
    skills = job.get("Skills", "None")
    print(f"🔹 Processing job entry {index + 1}: {job_role}")
    
    job_desc_pdf = generate_job_description_pdf(job_role, skills, output_dir, index)
    output_pdf = os.path.join(output_dir, "Company_resume.pdf")
    
    process_pdfs(job_desc_pdf, base_resume, output_pdf)
    print(f"✅ Updated resume saved: {output_pdf}")
    
    autofill_registration(job["Link"], output_pdf)

def autofill_registration(link, resume_path):
    edge_driver_path = "D:\\Vinu\\Downloads\\edgedriver_win64\\msedgedriver.exe"
    service = Service(edge_driver_path)
    options = webdriver.EdgeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Edge(service=service, options=options)
    driver.get(link)

    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        time.sleep(2)

        # Close pop-up if present
        try:
            pop_up_element = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.ID, "jd-banner-hide")))
            driver.execute_script("arguments[0].click();", pop_up_element)
            print("Pop-up closed successfully!")
        except:
            print("No pop-up found.")

        # Click the Register button
        register_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Register')]"))
        )
        driver.execute_script("arguments[0].click();", register_button)
        print("Register button clicked successfully!")

        # EXACT SAME FORMAT AS EXPERIENCE INPUTS
        email_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "emailAdd")))
        email_input.send_keys("test@example.com")
        time.sleep(2)

        password_input = driver.find_element(By.ID, "passwordField")
        password_input.send_keys("SecurePass123")
        time.sleep(2)

        retype_password_input = driver.find_element(By.ID, "retypePassword")
        retype_password_input.send_keys("SecurePass123")
        time.sleep(2)

        mobile_number_input = driver.find_element(By.ID, "mobNumber")
        mobile_number_input.send_keys("9876543210")
        time.sleep(2)

        work_exp_year_input = driver.find_element(By.ID, "cboWorkExpYear")
        work_exp_year_input.send_keys("1")

        work_exp_month_input = driver.find_element(By.ID, "cboWorkExpMonth")
        work_exp_month_input.send_keys("1")
        time.sleep(2)

        # EXACT SAME FORMAT USED HERE
        location_input = driver.find_element(By.ID, "curLocation")
        location_input.send_keys("New York, USA")
        time.sleep(2)

        key_skills_input = driver.find_element(By.ID, "token-input-keySkills")
        key_skills_input.send_keys("Python, SQL, MVC")
        time.sleep(2)

        resume_input = driver.find_element(By.ID, "resumeFile_basic")  # Locate the resume input field
        resume_input.send_keys(resume_path)
        time.sleep(2)
        resume_input.send_keys(resume_path)
        print("✅ Resume uploaded successfully!")

        time.sleep(10)  # Allow form submission manually if needed

    except Exception as e:
        print(f"❌ Error: {e}")

    finally:
        driver.quit()



def main():
    excel_file = "filtered_jobs.xlsx"
    output_directory = "output_pdfs"
    base_resume = "uploads/resume.pdf"
    job_listings = read_job_data(excel_file)
    
    for index, job in enumerate(job_listings):
        process_job_entry(job, index, output_directory, base_resume)
    
if __name__ == "__main__":
    main()
