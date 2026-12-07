
import pandas as pd
import os

# File locations
input_file = "data/raw/yellow_tripdata_2025-01.parquet"
output_file = "data/processed/yellow_tripdata_2025-01_cleaned.parquet"

# Read original dataset
print("Reading original dataset...")

df = pd.read_parquet(input_file)

original_count = len(df)

print("Original records:", original_count)

# Remove records where drop-off occurs before pickup
print("\nCleaning invalid timestamps...")

df = df[
    df["tpep_dropoff_datetime"] >=
    df["tpep_pickup_datetime"]
].copy()

# Remove duplicate records if any
df = df.drop_duplicates()

# Generate a unique trip ID for this dataset
df = df.reset_index(drop=True)
df.insert(0, "trip_id", range(1, len(df) + 1))

# Preserve negative fares and optional missing values
cleaned_count = len(df)
removed_count = original_count - cleaned_count

# Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

df.to_parquet(output_file, index=False)

# Display results
print("\n--- CLEANING SUMMARY ---")

print("Original records:", original_count)
print("Cleaned records:", cleaned_count)
print("Removed records:", removed_count)

print("\nFinal dataset shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nCleaned dataset saved to:")
print(output_file)
