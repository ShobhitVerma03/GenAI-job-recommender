from jobspy import scrape_jobs
import pandas as pd

def fetch_linkedin_jobs(search_query, location="india", rows=15):
    """Fetches LinkedIn jobs for free using JobSpy."""
    try:
        jobs = scrape_jobs(
            site_name=["linkedin"],
            search_term=search_query,
            location=location,
            results_wanted=rows,
            country_across='india'
        )
        
        if jobs.empty:
            return []

        # Rename columns to match your existing app.py logic
        jobs = jobs.rename(columns={
            'company': 'companyName',
            'job_url': 'link',
            'location': 'location'
        })
        
        return jobs.to_dict('records')
    except Exception as e:
        print(f"LinkedIn Error: {e}")
        return []

def fetch_naukri_jobs(search_query, location="india", rows=15):
    """Fetches Naukri jobs for free using JobSpy."""
    try:
        # JobSpy supports naukri directly
        jobs = scrape_jobs(
            site_name=["naukri"],
            search_term=search_query,
            location=location,
            results_wanted=rows,
        )

        if jobs.empty:
            return []

        # Rename columns to match your existing app.py logic
        jobs = jobs.rename(columns={
            'company': 'companyName',
            'job_url': 'url', # Naukri logic in your app.py uses .get('url')
            'location': 'location'
        })
        
        return jobs.to_dict('records')
    except Exception as e:
        print(f"Naukri Error: {e}")
        return []