
import pandas as pd
import matplotlib.pyplot as plt
# 1. Load grievance dataset
df = pd.read_csv("datasets/grievance_data.csv")

# 2. Display first five records
print("First Five Records:")
print(df.head())

# 3. Display dataset shape
print("Dataset Shape:")
print(df.shape)

# 4. Display column names
print("Column Names:")
print(df.columns)

# 5. Dataset information
print("Dataset Information:")
df.info()

# 6. Check missing values
print("Missing Values:")
print(df.isnull().sum())

# 7. Check duplicate records
print("Duplicate Records:")
print(df.duplicated().sum())

# 8. Statistical summary
print("Statistical Summary:")
print(df.describe(include="all"))

# Display all column names
print("All Column Names:")
print(df.columns.tolist())

# Display first 10 records clearly
print("First 10 Grievance Records:")
print(df.head(10).to_string())


# GRIEVANCE DATA CLEANING

# 1. Remove duplicate records
df = df.drop_duplicates()

print("After removing duplicates:")
print(df.duplicated().sum())

# 2. Handle missing text and category values
df = df.dropna(subset=["Text", "Category"])

# 3. Remove extra spaces from text
df["Text"] = df["Text"].str.strip()

# 4. Remove empty text records
df = df[df["Text"] != ""]

# 5. Check missing values
print("Missing Values After Cleaning:")
print(df.isnull().sum())

# 6. Display cleaned dataset
print("Cleaned Grievance Dataset:")
print(df.head())

# 7. Save cleaned dataset
df.to_csv("datasets/grievance_data_cleaned.csv", index=False)

print("Grievance dataset cleaned successfully!")


# TEXT PREPROCESSING

# 1. Convert text into lowercase
df["Text_clean"] = df["Text"].str.lower()

# 2. Remove punctuation
df["Text_clean"] = df["Text_clean"].str.replace(
    r'[^a-z0-9\s]', ' ', regex=True
)

# 3. Remove extra spaces
df["Text_clean"] = df["Text_clean"].str.replace(
    r'\s+', ' ', regex=True
)

# 4. Remove leading and trailing spaces
df["Text_clean"] = df["Text_clean"].str.strip()

# 5. Display original and preprocessed text
print("Text Preprocessing Results:")
print(df[["Text", "Text_clean"]].head(10))

# 6. Save preprocessed dataset
df.to_csv(
    "datasets/grievance_data_preprocessed.csv",
    index=False
)

print("Text preprocessing completed successfully!")


# EXPLORATORY DATA ANALYSIS (EDA)

# 1. Count grievances in each category
print("Grievance Category Distribution:")
print(df["Category"].value_counts())

# 2. Find the most common grievance category
print("Most Common Grievance:")
print(df["Category"].value_counts().idxmax())

# 3. Calculate text length
df["Text_Length"] = df["Text_clean"].str.len()

print("Grievance Text Length:")
print(df["Text_Length"].describe())

# 4. Display total grievances
print("Total Grievances:")
print(len(df))


# DATA VISUALIZATION

# 1. Grievance Category Distribution
category_counts = df["Category"].value_counts()

plt.figure(figsize=(12, 6))
category_counts.plot(kind="bar")

plt.title("Grievance Category Distribution")
plt.xlabel("Grievance Category")
plt.ylabel("Number of Complaints")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("dashboard/grievance_category.png")
plt.show()


# 2. Grievance Text Length Distribution
plt.figure(figsize=(10, 6))

plt.hist(df["Text_Length"], bins=20)

plt.title("Grievance Text Length Distribution")
plt.xlabel("Text Length")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("dashboard/grievance_text_length.png")
plt.show()

print("Grievance Visualizations Created Successfully!")


