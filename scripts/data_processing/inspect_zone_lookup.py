import pandas as pd
import os

file_path = "data/raw/taxi_zone_lookup.csv"

# Check whether the file exists
if not os.path.exists(file_path):
    print("File not found. Check the file location.")
    exit()

# Read CSV
zones = pd.read_csv(file_path)

# Inspect dataset
print("Dataset Shape:", zones.shape)

print("\nColumn Names:")
print(zones.columns.tolist())

print("\nFirst 10 Records:")
print(zones.head(10))

print("\nData Types:")
print(zones.dtypes)

print("\nMissing Values:")
print(zones.isnull().sum())

print("\nDuplicate Location IDs:")
print(zones["LocationID"].duplicated().sum())

print("\nNumber of Unique Location IDs:")
print(zones["LocationID"].nunique())

print("\nBoroughs:")
print(zones["Borough"].unique())


# Identify rows containing missing values

print("\nRows with Missing Values:")

missing_rows = zones[ zones.isnull().any(axis=1) ]

print(missing_rows.to_string(index=False))

print("\nTotal Rows with Missing Values:")
print(len(missing_rows))
