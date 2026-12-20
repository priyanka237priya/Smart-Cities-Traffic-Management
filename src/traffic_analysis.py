import pandas as pd

# Load traffic dataset
df = pd.read_csv("datasets/traffic_data.csv")

# Display first five records
print("TRAFFIC DATASET")
print(df.head())

# Display number of rows and columns
print("Dataset Shape:")
print(df.shape)

# Display column names
print("Column Names:")
print(df.columns)

# Display dataset information
print("Dataset Information:")
df.info()

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Check duplicate records
print("Duplicate Records:")
print(df.duplicated().sum())

# Statistical Summary
print("Statistical Summary:")
print(df.describe())


# DATA CLEANING

# 1. Remove duplicate records
df = df.drop_duplicates()

print("After removing duplicates:")
print(df.duplicated().sum())

# 2. Handle missing values
for col in df.columns:
    if df[col].isnull().any():

        if df[col].dtype in ['int64', 'float64']:
            df[col] = df[col].fillna(df[col].median())

        else:
            df[col] = df[col].fillna(df[col].mode()[0])

print("Missing values after cleaning:")
print(df.isnull().sum())

# 3. Save cleaned dataset
df.to_csv("datasets/traffic_data_cleaned.csv", index=False)

print("Cleaned dataset saved successfully!")


# TRAFFIC DATA VISUALIZATION

import matplotlib.pyplot as plt

# 1. Vehicle Count Distribution
vehicle_columns = ["CarCount","BikeCount", "BusCount", "TruckCount"]

df[vehicle_columns].sum().plot(kind="bar")

plt.title("Total Vehicle Count by Type")
plt.xlabel("Vehicle Type")
plt.ylabel("Total Vehicles")
plt.tight_layout()

plt.savefig("dashboard/traffic_vehicle_count.png")
plt.show()


# 2. Traffic Situation Distribution
df["Traffic Situation"].value_counts().plot(kind="bar")

plt.title("Traffic Situation Distribution")
plt.xlabel("Traffic Situation")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig("dashboard/traffic_situation.png")
plt.show()

print("Traffic Visualizations Created Successfully!")


# TRAFFIC SITUATION ANALYSIS

print("\nTraffic Situation Analysis")

print(df["Traffic Situation"].value_counts())

df["Traffic Situation"].value_counts().plot(kind="bar", figsize=(8,5))

plt.title("Traffic Situation Distribution")
plt.xlabel("Traffic Situation")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.show()


# VEHICLE COUNT BY TRAFFIC SITUATION

vehicle_columns = ["CarCount", "BikeCount", "BusCount", "TruckCount"]

traffic_analysis = df.groupby("Traffic Situation")[vehicle_columns].mean()

print(traffic_analysis)

traffic_analysis.plot(kind="bar", figsize=(10,6))

plt.title("Average Vehicle Count by Traffic Situation")
plt.xlabel("Traffic Situation")
plt.ylabel("Average Vehicle Count")
plt.show()


# CHECK DATASET COLUMNS

print("\nDataset Columns:")
print(df.columns.tolist())








