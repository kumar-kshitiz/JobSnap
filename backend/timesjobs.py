from bs4 import BeautifulSoup
import requests
import pandas as pd

def main():
    max_jobs = int(input("Enter the number of jobs to scrape: "))  # Take user input
    df = getting_data(max_jobs)
    saving_data(df)

def user_input():
    inn = input("Enter keywords (separate each with a comma): ")
    li = inn.split(',')
    s = "%2C".join([word.strip() for word in li])
    return f"Keywords={s}"

def getting_data(max_jobs):
    df_list = []  # List to store job data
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
                break  # Stop when reaching the desired number of jobs
            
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

            # print(job.prettify())

            df_list.append({'Position': name, 'Company': company, 'Location': location, 'Skills': skills,
                            'Experience': experience, 'Salary': salary, 'Link': link})
            jobs_scraped += 1

        n += 1  # Increment page number
        print(f"Jobs scraped so far: {jobs_scraped}")

    return pd.DataFrame(df_list)

def saving_data(df):
    df.to_excel('jobs.xlsx', sheet_name='data', index=False)
    print("Writing done. Saved as 'jobs.xlsx'.")

if __name__ == '__main__':
    main()