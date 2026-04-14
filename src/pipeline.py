from fetch_data import fetch_jobs
from clean_data import clean_data
from validate_data import validate_data
from analyze_data import analyze_data, save_results
from store_data import store_in_db

import argparse

def run_pipeline(limit=None):
    print("Starting pipeline...")

    df = fetch_jobs()

    # FIXED INDENTATION
    if df.empty:
        print("No data available. Stopping pipeline.")
        return

    if limit:
        df = df.head(limit)

    df = clean_data(df)

    validate_data(df)

    store_in_db(df)

    results = analyze_data(df)
    save_results(results)

    print("Pipeline completed!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, help="Limit number of rows")

    args = parser.parse_args()

    run_pipeline(limit=args.limit)
