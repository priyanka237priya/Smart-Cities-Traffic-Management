
from pyspark.sql import SparkSession
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "datasets"

# Start Spark
spark = SparkSession.builder \
    .appName("SmartCitiesDataProcessing") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Read Traffic Dataset
traffic_df = spark.read.csv(
    str(DATA_DIR / "traffic_data.csv"),
    header=True,
    inferSchema=True
)

# Read Grievance Dataset
grievance_df = spark.read.csv(
    str(DATA_DIR / "grievance_data.csv"),
    header=True,
    inferSchema=True
)

# Display Traffic Information
print("\n========== TRAFFIC DATA ==========")
traffic_df.printSchema()
traffic_df.show(5)
print("Traffic Records:", traffic_df.count())

# Display Grievance Information
print("\n========== GRIEVANCE DATA ==========")
grievance_df.printSchema()
grievance_df.show(5)
print("Grievance Records:", grievance_df.count())

spark.stop()
print("\nBoth datasets processed successfully!")
