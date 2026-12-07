
import pandas as pd
import os

# Change this to your downloaded file location
file_path = "data/raw/yellow_tripdata_2025-01.parquet"

# Check file size
file_size = os.path.getsize(file_path) / (1024 * 1024)

print("Original File Size:", round(file_size, 2), "MB")

# Read dataset
df = pd.read_parquet(file_path)

# Dataset information
print("\nDataset Shape:", df.shape)

print("\nTotal Records:", len(df))

print("\nTotal Columns:", len(df.columns))

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nFirst 5 Records:")
print(df.head())


# Additional data quality checks

# Additional data quality checks

print("\n--- DATA QUALITY CHECKS ---")

# 1. Check date range
print("\nPickup Date Range:")
print("Earliest:", df["tpep_pickup_datetime"].min())
print("Latest:", df["tpep_pickup_datetime"].max())

# 2. Missing value percentages
print("\nMissing Value Percentages:")
print((df.isnull().mean() * 100).round(2))

# 3. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 4. Check invalid trip distances
print("\nNegative Trip Distances:")
print((df["trip_distance"] < 0).sum())

# 5. Check invalid fare amounts
print("\nNegative Fare Amounts:")
print((df["fare_amount"] < 0).sum())

# 6. Check invalid pickup/dropoff timestamps
print("\nDrop-off Before Pickup:")
print(
    (df["tpep_dropoff_datetime"] <
     df["tpep_pickup_datetime"]).sum()
)

# 7. Check missing pickup and dropoff locations
print("\nMissing Pickup Locations:")
print(df["PULocationID"].isnull().sum())

print("\nMissing Dropoff Locations:")
print(df["DOLocationID"].isnull().sum())


# Investigate negative fare amounts

print("\n--- NEGATIVE FARE INVESTIGATION ---")

# Select records with negative fares
negative_fares = df[df["fare_amount"] < 0]

print("\nTotal Negative Fare Records:")
print(len(negative_fares))

print("\nNegative Fare Amount Distribution:")
print(negative_fares["fare_amount"].describe())

print("\nFirst 10 Negative Fare Records:")

print(
    negative_fares[
        [
            "tpep_pickup_datetime",
            "tpep_dropoff_datetime",
            "PULocationID",
            "DOLocationID",
            "fare_amount",
            "payment_type",
            "total_amount"
        ]
    ].head(10).to_string(index=False)
)



# Analyze negative fares by payment type

print("\n--- NEGATIVE FARES BY PAYMENT TYPE ---")

negative_fares = df[df["fare_amount"] < 0]

payment_analysis = negative_fares.groupby(
    "payment_type"
).agg(
    record_count=("fare_amount", "count"),
    average_fare=("fare_amount", "mean"),
    minimum_fare=("fare_amount", "min"),
    maximum_fare=("fare_amount", "max"),
    average_total=("total_amount", "mean")
)

print(payment_analysis)

print("\nPayment Type Distribution:")
print(negative_fares["payment_type"].value_counts().sort_index())
