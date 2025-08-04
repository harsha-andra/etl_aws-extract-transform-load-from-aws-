import pandas as pd
import boto3
import json
from datetime import datetime
from io import BytesIO

s3 = boto3.client("s3")
BUCKET = "etl--demo"  # <-- Change this!

def process():
    today = datetime.now().strftime("%Y-%m-%d")
    raw_key = f"covid/raw/covid_raw_{today}.json"

    # Download raw JSON from S3
    raw_obj = s3.get_object(Bucket=BUCKET, Key=raw_key)
    raw_data = json.load(raw_obj["Body"])

    # Convert to DataFrame, aggregate by country
    df = pd.DataFrame(raw_data)
    agg = df[["country", "cases", "deaths", "recovered", "active", "todayCases", "todayDeaths"]]
    agg = agg.sort_values(by="cases", ascending=False)
    # Save CSV to buffer
    buf = BytesIO()
    agg.to_csv(buf, index=False)
    buf.seek(0)
    s3.upload_fileobj(buf, BUCKET, f"covid/processed/covid_agg_{today}.csv")
    print(f"Processed data uploaded to s3://{BUCKET}/covid/processed/covid_agg_{today}.csv")

if __name__ == "__main__":
    process()
