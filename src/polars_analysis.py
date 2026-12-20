
import polars as pl
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset folder
DATA_DIR = BASE_DIR / "datasets"

# Dataset file paths
TRAFFIC_FILE = DATA_DIR / "traffic_data_cleaned.csv"
GRIEVANCE_FILE = DATA_DIR / "grievance_data_preprocessed.csv"


# ======================================
# TRAFFIC DATA ANALYSIS USING POLARS
# ======================================

print("\n========== TRAFFIC DATA ANALYSIS ==========")

traffic_df = pl.read_csv(TRAFFIC_FILE)

print("\nTraffic Dataset:")
print(traffic_df)

print("\nTraffic Shape:")
print(traffic_df.shape)

print("\nTraffic Columns:")
print(traffic_df.columns)

print("\nTraffic Missing Values:")
print(traffic_df.null_count())

print("\nTraffic Duplicate Records:")
print(traffic_df.is_duplicated().sum())

vehicle_columns = [
    col for col in ["CarCount", "BikeCount", "BusCount", "TruckCount"]
    if col in traffic_df.columns
]

if vehicle_columns:
    print("\nTotal Vehicle Counts:")
    print(traffic_df.select([
        pl.col(col).sum().alias(col)
        for col in vehicle_columns
    ]))

if "Traffic Situation" in traffic_df.columns:
    print("\nTraffic Situation Distribution:")
    print(
        traffic_df.group_by("Traffic Situation")
        .len()
        .sort("len", descending=True)
    )


# ======================================
# GRIEVANCE DATA ANALYSIS USING POLARS
# ======================================

print("\n========== GRIEVANCE DATA ANALYSIS ==========")

grievance_df = pl.read_csv(GRIEVANCE_FILE)

print("\nGrievance Dataset:")
print(grievance_df)

print("\nGrievance Shape:")
print(grievance_df.shape)

print("\nGrievance Columns:")
print(grievance_df.columns)

print("\nGrievance Missing Values:")
print(grievance_df.null_count())

print("\nGrievance Duplicate Records:")
print(grievance_df.is_duplicated().sum())

if "category" in grievance_df.columns:
    print("\nGrievance Category Distribution:")
    print(
        grievance_df.group_by("category")
        .len()
        .sort("len", descending=True)
    )

if "text" in grievance_df.columns:
    print("\nAverage Grievance Text Length:")
    print(
        grievance_df.select(
            pl.col("text").str.len_chars().mean()
            .alias("Average Text Length")
        )
    )


# ======================================
# SAVE PROCESSED OUTPUTS
# ======================================

OUTPUT_DIR = DATA_DIR / "polars_output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

traffic_df.write_csv(OUTPUT_DIR / "traffic_polars_output.csv")
grievance_df.write_csv(OUTPUT_DIR / "grievance_polars_output.csv")

print("\nPolars analysis completed successfully!")
