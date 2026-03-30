# Procore — Alternative Data

Headcount and hiring trend analysis for Procore Technologies using LinkedIn employee data and job posting signals as alternative data sources.

## Research Questions

- Is Procore growing or contracting headcount across key departments?
- What roles is the company actively hiring for, and at what pace?
- How do hiring trends correlate with business momentum?

## Data Sources

- **LinkedIn** — Employee profile scraping for headcount estimation by department and tenure
- **Job Postings** — Active listings scraped to track hiring velocity and focus areas

## Folder Structure

```
Procore/
├── Code/
│   ├── pro_core_job_postings.py        # Scrapes Procore job postings
│   ├── procore_linkedin_profiles.py    # Scrapes LinkedIn employee profiles
│   └── Data/
│       └── procore_job_postings.csv    # Raw job postings data
```

## How to Run

```bash
# 1. Scrape job postings
python Code/pro_core_job_postings.py

# 2. Scrape LinkedIn profiles
python Code/procore_linkedin_profiles.py
```

> **Note:** LinkedIn scraping requires valid session cookies or a third-party API. Job postings scraping may require rotating proxies depending on rate limits.

## Key Outputs

- `procore_job_postings.csv` — Structured job listings with role, department, location, and date posted
