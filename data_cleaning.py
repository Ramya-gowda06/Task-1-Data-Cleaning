import pandas as pd

# Load dataset
df = pd.read_csv("data/marketing_campaign.csv", sep="\t")

# Check missing values before cleaning
print("Missing values before cleaning:")
print(df.isnull().sum())

# Fill missing Income values with median
median_income = df["Income"].median()
df["Income"] = df["Income"].fillna(median_income)

# Check missing values after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nMedian Income:", median_income)
# Check duplicates before removal
print("\nDuplicates before cleaning:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Check duplicates after removal
print("Duplicates after cleaning:", df.duplicated().sum())
# Standardize column names
df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

# Display updated column names
print("\nStandardized Column Names:")
print(df.columns.tolist())
# Standardize text columns
df["education"] = df["education"].str.strip().str.lower()

df["marital_status"] = df["marital_status"].str.strip().str.lower()

# Display unique values
print("\nEducation Values:")
print(df["education"].unique())

print("\nMarital Status Values:")
print(df["marital_status"].unique())
# Check frequency of marital status values
print("\nMarital Status Counts:")
print(df["marital_status"].value_counts())
# Handle unusual marital status values
df["marital_status"] = df["marital_status"].replace({
    "absurd": "other",
    "yolo": "other"
})

# Check updated values
print("\nUpdated Marital Status Counts:")
print(df["marital_status"].value_counts())
# Convert customer date column to datetime
df["dt_customer"] = pd.to_datetime(
    df["dt_customer"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Display date data type
print("\nDate Column Data Type:")
print(df["dt_customer"].dtype)

# Display first five dates
print("\nFirst Five Dates:")
print(df["dt_customer"].head())
# Check data types
print("\nData Types After Cleaning:")
print(df.dtypes)

# Check if any date values became missing
print("\nMissing Dates:", df["dt_customer"].isnull().sum())
# Check numerical data for outliers
print("\nIncome Statistics:")
print(df["income"].describe())

# Calculate outlier limits using IQR
Q1 = df["income"].quantile(0.25)
Q3 = df["income"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

# Count outliers
outliers = df[
    (df["income"] < lower_limit) |
    (df["income"] > upper_limit)
]

print("\nNumber of Income Outliers:", len(outliers))
# Final data quality check
print("\nFinal Dataset Information:")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Total Missing Values:", df.isnull().sum().sum())
print("Total Duplicate Rows:", df.duplicated().sum())
# Save cleaned dataset
df.to_csv("cleaned_dataset.csv", index=False, date_format="%d-%m-%Y")

print("\nCleaned dataset saved successfully!")