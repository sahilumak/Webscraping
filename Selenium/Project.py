from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import pandas as pd
import time
import matplotlib.pyplot as plt

driver = webdriver.Chrome()
driver.get("https://www.indeed.com/jobs?q=software+developer&l=")
time.sleep(3)

soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()


jobs = []
for card in soup.find_all('div', class_='job_seen_beacon'):
    title = card.find('h2').get_text(strip=True) if card.find('h2') else None
    company = card.find('span', class_='companyName')
    company = company.get_text(strip=True) if company else None
    location = card.find('div', class_='companyLocation')
    location = location.get_text(strip=True) if location else None
    summary = card.find('div', class_='job-snippet')
    summary = summary.get_text(" ", strip=True) if summary else None

    jobs.append({
        'Title': title,
        'Company': company,
        'Location': location,
        'Summary': summary
    })


df = pd.DataFrame(jobs)
print(df.head())



title_counts = df['Title'].value_counts().head(10)
print("\nTop Hiring Roles:\n", title_counts)


plt.figure(figsize=(10,5))
title_counts.plot(kind='bar')
plt.title('Top 10 Most Common Job Titles')
plt.xlabel('Job Title')
plt.ylabel('Count')
plt.tight_layout()
plt.show()

df.to_csv("job_postings.csv", index=False)
print("\nData saved to job_postings.csv")
