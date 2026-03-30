import csv
from jobspy import scrape_jobs
import pandas as pd

# 1. Define the search terms for Procore job postings
search_terms = [
    "Procore",
    "Construction Project Manager Procore",
    "Field Superintendent Procore"
]

all_jobs = []

print("Starting search for Procore-related job postings...\n")

# 2. Loop through all search terms and scrape each one
for term in search_terms:
    print(f"Searching for: '{term}'...")
    try:
        jobs = scrape_jobs(
            site_name=["linkedin", "indeed", "google"],
            search_term=term,
            location="United States",
            results_wanted=25,
            country_indeed="USA"
        )
        print(f"  Found {len(jobs)} postings for '{term}'")
        all_jobs.append(jobs)
    except Exception as e:
        print(f"  Error scraping '{term}': {e}")

# 3. Combine all results and remove duplicates (same job may appear for multiple terms)
if all_jobs:
    combined = pd.concat(all_jobs, ignore_index=True)
    combined.drop_duplicates(subset=["title", "company", "location"], inplace=True)
    combined.to_csv("procore_job_postings.csv", index=False)
    print(f"\nDone! {len(combined)} unique job postings saved to: procore_job_postings.csv")
else:
    print("\nNo results found.")