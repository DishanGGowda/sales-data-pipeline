import boto3
import pandas as pd
import io

# ✅ Your bucket name
S3_BUCKET = "salesdata-pipeline"

# Paths inside S3
RAW_KEY = "raw/sales_data.csv"
PROCESSED_KEY = "processed/sales_clean.parquet"


def read_raw():
    s3 = boto3.client("s3")
    obj = s3.get_object(Bucket=S3_BUCKET, Key=RAW_KEY)
    df = pd.read_csv(io.BytesIO(obj["Body"].read()))
    print(f"[READ] Loaded {len(df)} rows from S3")
    return df


def clean_data(df):
    # 1. lowercase columns
    df.columns = [c.lower() for c in df.columns]

    # 2. fix dates
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    before = len(df)
    df = df.dropna(subset=["order_date"])
    print(f"[CLEAN] Removed {before - len(df)} invalid dates")

    # 3. fill missing price
    df["unit_price"] = df["unit_price"].fillna(df["unit_price"].median())

    # 4. fill missing region
    df["region"] = df["region"].fillna("Unknown")

    # 5. remove duplicates
    before = len(df)
    df = df.drop_duplicates(subset=["order_id"])
    print(f"[CLEAN] Removed {before - len(df)} duplicates")

    # 6. remove invalid quantity
    before = len(df)
    df = df[df["quantity"] > 0]
    print(f"[CLEAN] Removed {before - len(df)} invalid quantity rows")

    # 7. create new column
    df["total_revenue"] = (df["quantity"] * df["unit_price"]).round(2)

    print(f"[FINAL] Clean dataset has {len(df)} rows")
    return df


def upload_clean(df):
    buffer = io.BytesIO()
    df.to_parquet(buffer, index=False)
    buffer.seek(0)

    boto3.client("s3").put_object(
        Bucket=S3_BUCKET,
        Key=PROCESSED_KEY,
        Body=buffer.getvalue()
    )

    print(f"[WRITE] Uploaded to s3://{S3_BUCKET}/{PROCESSED_KEY}")


def main():
    print("=== ETL PIPELINE START ===")
    df = read_raw()
    clean_df = clean_data(df)
    upload_clean(clean_df)
    print("=== PIPELINE COMPLETE ===")


if __name__ == "__main__":
    main()
