import requests
import boto3
import os
from datetime import datetime

# AWS S3 setup
s3 = boto3.client("s3")
BUCKET = "etl--demo"   # <-- Change this!

def fetch_and_store():
    url = "https://disease.sh/v3/covid-19/countries"
    resp = requests.get(url)
    if resp.status_code != 200:
        raise Exception("Failed to fetch data")
    data = resp.json()

    # Save locally as backup
    today = datetime.now().strftime("%Y-%m-%d")
    raw_filename = f"covid_raw_{today}.json"
    with open(raw_filename, "w", encoding="utf-8") as f:
        import json
        json.dump(data, f)

    # Upload to S3
    s3.upload_file(raw_filename, BUCKET, f"covid/raw/{raw_filename}")
    print(f"Uploaded {raw_filename} to s3://{BUCKET}/covid/raw/{raw_filename}")

if __name__ == "__main__":
    fetch_and_store()
