import boto3
import pandas as pd
import io

S3_BUCKET = "salesdata-pipeline"
RAW_KEY = "raw/sales_data.csv"
PROCESSED_KEY = "processed/sales_clean.parquet"

s3 = boto3.client("s3")

raw_df = pd.read_csv(io.BytesIO(s3.get_object(Bucket=S3_BUCKET, Key=RAW_KEY)["Body"].read()))
clean_df = pd.read_parquet(io.BytesIO(s3.get_object(Bucket=S3_BUCKET, Key=PROCESSED_KEY)["Body"].read()))

raw_df.columns = [c.lower() for c in raw_df.columns]

print("\n===== BEFORE vs AFTER =====")
print(f"Rows: {len(raw_df)} → {len(clean_df)}")
print(f"Nulls: {raw_df.isnull().sum().sum()} → {clean_df.isnull().sum().sum()}")
print(f"Duplicates: {raw_df.duplicated().sum()} → {clean_df.duplicated().sum()}")

print("\n===== KPIs =====")
print(f"Total Revenue: ₹{clean_df['total_revenue'].sum():,.2f}")
print(f"Orders: {len(clean_df)}")
print(f"Avg Order Value: ₹{clean_df['total_revenue'].mean():,.2f}")
