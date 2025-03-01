from bs4 import BeautifulSoup
import requests
import pandas as pd
from pymongo import MongoClient

def main():
    email = input("Enter your email ID: ")  # Get user's email
    max_jobs = int(input("Enter the number of jobs to scrape: "))  # Get max job count

    # Fetch user profile based on email
    profile = get_user_profile(email)
    if not profile:
        print("Profile not found. Please register in the system.")
        return
    
    df = getting_data(max_jobs)
    saving_data(df)

    # Filter jobs immediately based on profile details
    filter_jobs_xlsx(profile)

def get_user_profile(email):
    """Fetch user profile from MongoDB using email."""
    client = MongoClient("mongodb://localhost:27017/")
    db = client['jobsnap']
    profiles_collection = db['profiles']

    profile = profiles_collection.find_one({"personal.email": email})
    return profile  # Returns None if not found

def getting_data(max_jobs):
    """Scrape jobs from TimesJobs."""
    df_list = []
    jobs_scraped = 0
    n = 1

    while jobs_scraped < max_jobs:
        url = f'https://www.timesjobs.com/candidate/job-search.html?from=submit&actualTxtKeywords=python&searchBy=0&rdoOperator=OR&searchType=personalizedSearch&luceneResultSize=25&postWeek=60&txtKeywords=python&pDate=I&sequence={n}&startPage=1'
        
        headers = {"User-Agent": "Mozilla/5.0"}
        html_text = requests.get(url, headers=headers).text
        soup = BeautifulSoup(html_text, 'lxml')

        jobs = soup.find_all('li', class_='clearfix job-bx wht-shd-bx')
        if not jobs:
            print("No more jobs found.")
            break

        for job in jobs:
            if jobs_scraped >= max_jobs:
                break

            name = job.find('h2').text.strip()
            company = job.find('h3', class_="joblist-comp-name").text.strip()
            location_tag = job.find('li', class_='srp-zindex location-tru')
            location = location_tag.get_text(strip=True) if location_tag else "Not Available"
            
            skills = job.find('div', class_="srp-skills")
            skills = skills.text.strip() if skills else "Not Available"
            link = job.header.h2.a['href']

            # Extract experience
            experience_tag = job.find('ul', class_='top-jd-dtl mt-16 clearfix').find_all('li')[1]
            experience = experience_tag.get_text(strip=True) if experience_tag else "Not Available"

            # Extract salary
            salary_tag = job.find('ul', class_='top-jd-dtl mt-16 clearfix').find_all('li')[2]
            salary = salary_tag.get_text(strip=True) if salary_tag else "Not Available"

            df_list.append({'Position': name, 'Company': company, 'Location': location, 'Skills': skills,
                            'Experience': experience, 'Salary': salary, 'Link': link})
            jobs_scraped += 1

        n += 1
        print(f"Jobs scraped so far: {jobs_scraped}")

    return pd.DataFrame(df_list)

def saving_data(df):
    """Save the scraped jobs to an Excel file."""
    df.to_excel('jobs.xlsx', sheet_name='data', index=False)
    print("Jobs saved as 'jobs.xlsx'.")

def filter_jobs_xlsx(profile):
    """Filter jobs based on the user's profile information."""
    user_city = profile.get("personal", {}).get("city", "").lower()
    user_role = profile.get("personal", {}).get("role", "").lower()
    user_skills = set(skill.lower() for skill in profile.get("personal", {}).get("skills", []))

    df = pd.read_excel("jobs.xlsx")

    def matches_user(row):
        row_city = str(row.get("Location", "")).lower()
        row_position = str(row.get("Position", "")).lower()
        row_skills = set(map(str.lower, str(row.get("Skills", "")).split(',')))

        return (not user_city or user_city in row_city) and \
               (not user_role or user_role in row_position) and \
               (not user_skills or user_skills & row_skills)

    filtered_df = df[df.apply(matches_user, axis=1)]
    filtered_df.to_excel("filtered_jobs.xlsx", index=False)
    print(f"Filtered jobs saved as 'filtered_jobs.xlsx' with {len(filtered_df)} results.")

if __name__ == '__main__':
    main()
