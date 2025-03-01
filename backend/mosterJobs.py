from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

def main():
    max_jobs = int(input("Enter the number of jobs to scrape: "))
    df = getting_data(max_jobs)
    saving_data(df)

def getting_data(max_jobs):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()

    query = "Web Developer"
    location = "Bengaluru"
    experience = "1"
    url = f"https://www.foundit.in/srp/results?query={query}&locations={location}&experienceRanges=1%7E1&experience={experience}&page=1"

    driver.get(url)
    time.sleep(5)  # Wait for page to load

    jobs_scraped = 0
    df_list = []

    while jobs_scraped < max_jobs:
        job_cards = driver.find_elements(By.CLASS_NAME, "cardContainer")  # Correct class

        if not job_cards:
            print("No more jobs found.")
            break

        for job in job_cards:
            if jobs_scraped >= max_jobs:
                break

            try:
                title = job.find_element(By.CLASS_NAME, "jobTitle").text.strip()
            except:
                title = "Not Available"

            try:
                company = job.find_element(By.CLASS_NAME, "companyName").text.strip()
            except:
                company = "Not Available"

            try:
                location = job.find_element(By.CSS_SELECTOR, ".details.location").text.strip()
            except:
                location = "Not Available"

            try:
                skills = job.find_element(By.CLASS_NAME, "skills").text.strip()
            except:
                skills = "Not Available"

            try:
                experience = job.find_element(By.CLASS_NAME, "details").text.strip()
            except:
                experience = "Not Available"

            try:
                expected_salary = job.find_element(By.CLASS_NAME, "salary").text.strip()
            except:
                expected_salary = "Not Available"

            try:
                job_link = job.get_attribute("onclick").split(',')[1].replace('"', '').strip()
                job_link = job_link.replace("\\/", "/")  # Fix escaping
            except:
                job_link = "Not Available"



            df_list.append({
                "Role": title,
                "Company": company,
                "Location": location,
                "Skills": skills,
                "Experience": experience,
                "Expected Salary": expected_salary,
                "Job Link": job_link
            })

            jobs_scraped += 1

        print(f"Jobs scraped so far: {jobs_scraped}")

    driver.quit()
    return pd.DataFrame(df_list)

def saving_data(df):
    df.to_excel('foundit_jobs.xlsx', sheet_name='data', index=False)
    print("Writing done. Saved as 'foundit_jobs.xlsx'.")

if __name__ == '__main__':
    main()
