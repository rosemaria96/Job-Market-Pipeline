import sqlite3
import os

def store_in_db(df):
    try:
        # SAFE LOCATION (prevents Windows locking issues)
        db_path = os.path.join(os.path.expanduser("~"), "jobs.db")

        conn = sqlite3.connect(db_path, timeout=30)

        df.to_sql("jobs", conn, if_exists="replace", index=False)

        conn.commit()
        conn.close()

        print("Data stored successfully at:", db_path)

    except Exception as e:
        print("Database Error:", e)
