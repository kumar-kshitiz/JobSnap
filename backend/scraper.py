# backend/scraper.py
import requests
from bs4 import BeautifulSoup

def scrape_indeed_jobs(keyword, location, max_pages=1):
    """
    Scrape Indeed job listings for a given keyword and location.
    This code may break if Indeed changes its layout or blocks scraping.
    """
    jobs = []
    base_url = "https://www.indeed.com/jobs"

    for page in range(max_pages):
        params = {
            "q": keyword,
            "l": location,
            "start": page * 10  # Indeed paginates in increments of 10
        }
        response = requests.get(base_url, params=params, timeout=10)
        if response.status_code != 200:
            print(f"❌ Request failed with status {response.status_code}")
            break

        soup = BeautifulSoup(response.text, "html.parser")

        # Adjust selectors as Indeed changes HTML frequently
        job_cards = soup.find_all("td", class_="resultContent")
        if not job_cards:
            print("❌ No job cards found. Possibly blocked or layout changed.")
            break

        for card in job_cards:
            title_elem = card.find("h2", class_="jobTitle")
            company_elem = card.find("span", class_="companyName")
            location_elem = card.find("div", class_="companyLocation")
            summary_elem = card.find("div", class_="job-snippet")

            title = title_elem.get_text(strip=True) if title_elem else "N/A"
            company = company_elem.get_text(strip=True) if company_elem else "N/A"
            loc = location_elem.get_text(strip=True) if location_elem else "N/A"
            summary = summary_elem.get_text(strip=True) if summary_elem else ""

            job_url = None
            if title_elem:
                link_tag = title_elem.find("a")
                if link_tag and link_tag.get("href"):
                    job_url = "https://www.indeed.com" + link_tag["href"]

            jobs.append({
                "title": title,
                "company": company,
                "location": loc,
                "summary": summary,
                "url": job_url
            })

    return jobs
