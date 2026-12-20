
from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("SmartCitiesTrafficManagement") \
    .master("local[*]") \
    .getOrCreate()

print("Spark started successfully!")

# Create sample traffic data
data = [
    (1, "Chennai", 120),
    (2, "Coimbatore", 90),
    (3, "Madurai", 100)
]

columns = ["id", "city", "vehicle_count"]

df = spark.createDataFrame(data, columns)

# Display data
df.show()

# Display total records
print("Total records:", df.count())

spark.stop()
