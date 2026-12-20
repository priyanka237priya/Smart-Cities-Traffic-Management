
import pandas as pd

# Read traffic dataset
traffic = pd.read_csv("datasets/traffic_data.csv")

# Read grievance dataset
grievance = pd.read_csv("datasets/grievance_data.csv")

# Display traffic columns
print("TRAFFIC DATA COLUMNS:")
print(traffic.columns.tolist())

# Display grievance columns
print("\nGRIEVANCE DATA COLUMNS:")
print(grievance.columns.tolist())

# Display dataset shapes
print("\nTraffic Dataset Size:", traffic.shape)
print("Grievance Dataset Size:", grievance.shape)
