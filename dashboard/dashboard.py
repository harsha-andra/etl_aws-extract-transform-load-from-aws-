import streamlit as st
import boto3
import pandas as pd
from io import BytesIO
from datetime import datetime

BUCKET = "etl--demo"  # <-- Change this!

def load_data():
    s3 = boto3.client("s3")
    today = datetime.now().strftime("%Y-%m-%d")
    key = f"covid/processed/covid_agg_{today}.csv"
    try:
        obj = s3.get_object(Bucket=BUCKET, Key=key)
        df = pd.read_csv(BytesIO(obj["Body"].read()))
        return df
    except Exception as e:
        st.error(f"Could not load data: {e}")
        return pd.DataFrame()

st.title("Global COVID-19 Dashboard (from AWS S3)")

df = load_data()
if not df.empty:
    st.dataframe(df.head(20))
    st.bar_chart(df.set_index("country")[["cases", "deaths", "recovered"]].head(10))
else:
    st.info("No data available. Run ETL first!")
