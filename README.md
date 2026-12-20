# Task 1: Data Cleaning and Preprocessing

## Project Overview
This project focuses on cleaning and preprocessing the Customer Personality Analysis dataset using Python and Pandas.

## Dataset
- Dataset: Customer Personality Analysis
- Original rows: 2,240
- Original columns: 29

## Data Cleaning Steps
1. Identified missing values in the dataset.
2. Replaced missing income values with the median.
3. Checked and removed duplicate records.
4. Standardized column names to lowercase.
5. Cleaned text values in Education and Marital Status.
6. Grouped unusual marital status values (`absurd` and `yolo`) under `other`.
7. Converted the customer registration date into datetime format.
8. Identified income outliers using the IQR method.
9. Saved the cleaned dataset as `cleaned_dataset.csv`.

## Final Results
- Total rows: 2,240
- Total columns: 29
- Missing values: 0
- Duplicate rows: 0
- Income outliers identified: 8 (retained for further review)

## Tools Used
- Python
- Pandas
- Visual Studio Code

## Files Included
- `data/marketing_campaign.csv` – Original dataset
- `data_cleaning.py` – Python cleaning code
- `cleaned_dataset.csv` – Cleaned dataset
- `README.md` – Project documentation