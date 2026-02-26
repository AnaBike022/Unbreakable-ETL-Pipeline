# Unbreakable GDP Data Pipeline

## Project Overview
This project implements a resilient production-style  ETL (Extract, Transform, Load) data pipeline that utilizes a defensive ETL pipeline designed to process and extract global GDP data.  The pipeline extracts global sales data, cleans and standardizes corrupted records, and loads the processed data into multiple storage formats without crashing. The pipeline techniques is commonly used in data engineering to ensure robustness, data quality, and operational stability

The system extracts data from an external source, surgically cleans and standardizes corrupted records, and loads the processed output into multiple storage (Parquet and JSON) formats optimized for different downstream consumers.


## Data Source

The pipeline ingests data from an external CSV source thus; the Global dataset with known upstream quality issues which includes dirty numeric values, missing fields, and inconsistent data formats.

## Key Features

1. Defensive extraction with key failure handling

2. Robust data cleaning using trial-and-error techniques

3. Safe handling of dirty numeric values and malformed dates

4. Data quality enforcement through filtering rules

5. Multi-format data persistence (Parquet and JSON)

6. Modular, deployment-ready Python design


## Setup
1. Clone this repository.
2. Install dependencies:
   "pip install -r requirements.txt"

## Usage
Run the pipeline using:
"python main.py"

## Error Handling (Defensive Programming)
This project utilizes a row-level "try/except" strategy within the transformation layer. By wrapping data cleaning functions in exception blocks, the pipeline logs malformed records (e.g., 'Pending' or 'TBD') and continues execution, ensuring high availability and a complete audit trail in "pipeline.log".

# Unbreakable Data Pipeline

This project implements a resilient, production-style data pipeline designed to handle unreliable upstream data sources. The pipeline extracts global sales data, cleans and standardizes corrupted records, and loads the processed data into multiple storage formats without crashing.

