import pandas as pd
import os

def analyze_data(df):
    results = {}

    results["top_roles"] = df["job_title"].value_counts().head(5)
    results["top_locations"] = df["location"].value_counts().head(5)

    skills_series = df["skills"].str.split(", ").explode()
    results["top_skills"] = skills_series.value_counts().head(10)

    return results


def save_results(results):
    os.makedirs("data/processed", exist_ok=True)

    for key, value in results.items():
        file_path = f"data/processed/{key}.csv"
        value.to_csv(file_path)
