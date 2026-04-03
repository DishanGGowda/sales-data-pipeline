# Sales Data ETL Pipeline

## 📌 Project Overview
This project simulates a real-world data engineering pipeline using Python and AWS S3.

Raw sales data is generated, stored in S3, cleaned using an ETL pipeline, and transformed into an analytics-ready format.

---

## 🧱 Architecture
Raw Data (CSV) → S3 (raw/) → ETL Pipeline → S3 (processed/) → KPIs

---

## ⚙️ Tech Stack
- Python (pandas, boto3)
- AWS S3
- Faker (data generation)

---

## 🚀 Features
- Generated realistic messy sales data
- Cleaned missing values, duplicates, and invalid records
- Converted CSV to Parquet format
- Computed key business metrics

---

## 📊 Results
- Rows: 520 → 488  
- Null values: 32 → 0  
- Duplicates: 17 → 0  
- Total Revenue: ₹2.86M  
- Avg Order Value: ₹5,863  

---

## 🧠 Key Learnings
- ETL pipeline design
- Data cleaning techniques
- Working with AWS S3
- Handling real-world messy data
