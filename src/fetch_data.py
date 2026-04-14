import requests
import pandas as pd
import os
import json
import time

def fetch_jobs():
    url = "https://www.arbeitnow.com/api/job-board-api"

    all_jobs = []
    page = 1

    while url:
        print(f"Fetching page {page}...")

        try:
            response = requests.get(url, timeout=10)

            if response.status_code != 200:
                print(f"Error: Status {response.status_code}")
                break

            if not response.text.strip():
                print("Empty response received")
                break

            data = response.json()

        except Exception as e:
            print(f"API Error: {e}")
            break

        jobs = data.get("data", [])
        all_jobs.extend(jobs)

        # REAL pagination fix 
        url = data.get("links", {}).get("next")

        page += 1

        # Prevent 403 rate limit
        time.sleep(1.5)

    if not all_jobs:
        print("No data fetched. Exiting pipeline.")
        return pd.DataFrame()

    df = pd.DataFrame(all_jobs)

    os.makedirs("data/raw", exist_ok=True)

    df.to_csv("data/raw/jobs_raw.csv", index=False)

    with open("data/raw/jobs_raw.json", "w") as f:
        json.dump(all_jobs, f, indent=4)

    print(f"Fetched {len(df)} jobs!")

    return df
