
# import necessary libraries
import pandas as pd
import logging
import os
from datetime import datetime

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)    

import pandas as pd

# ---------------------------
# STEP 1: EXTRACT
# ---------------------------
def extract(url):
    try:
        df = pd.read_csv(url)
        return df
    except Exception:
        print("Pipeline Failed: Data Source Unreachable.")
        return None


# ---------------------------
# STEP 2A: CASTING
# ---------------------------
def clean_value_column(df):
    if "Value" not in df.columns:
        return df

    cleaned_values = []

    for value in df["Value"]:
        try:
            value = str(value).replace("$", "").replace(",", "").strip()
            if value.lower() == "pending":
                cleaned_values.append(None)
            else:
                cleaned_values.append(float(value))
        except Exception:
            cleaned_values.append(None)

    df["Value"] = cleaned_values
    return df


# ---------------------------
# STEP 2B: DATE STANDARDIZATION
# ---------------------------
def clean_date_columns(df):
    if "Year" in df.columns:
        df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    return df


# ---------------------------
# STEP 2C: FILTERING
# ---------------------------
def filter_missing_countries(df):
    if "Country Name" in df.columns:
        df = df.dropna(subset=["Country Name"])
    return df


# ---------------------------
# TRANSFORM ORCHESTRATOR
# ---------------------------
def transform(df):
    if df is None or df.empty:
        print("Transform skipped: No data to process.")
        return df

    df = df.copy()
    df = clean_value_column(df)
    df = clean_date_columns(df)
    df = filter_missing_countries(df)

    return df


# ---------------------------
# STEP 3: LOAD
# ---------------------------
def load(df):
    if df is None or df.empty:
        print("Load skipped: No data to save.")
        return

    try:
        df.to_parquet("processed_sales.parquet", index=False)
        print("Parquet file saved successfully.")
    except Exception as e:
        print(f"Failed to save Parquet file: {e}")

    try:
        df.to_json("processed_sales.json", orient="records", indent=2)
        print("JSON file saved successfully.")
    except Exception as e:
        print(f"Failed to save JSON file: {e}")


# ---------------------------
# PIPELINE RUNNER
# ---------------------------
def main():
    url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
    raw_df = extract(url)
    clean_df = transform(raw_df)
    load(clean_df)


if __name__ == "__main__":
    main()
