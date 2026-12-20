
import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

# =====================================
# SMART CITY MANAGEMENT DASHBOARD
# =====================================

st.set_page_config(
    page_title="Smart City Dashboard",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ Smart City Management Dashboard")
st.write("Traffic Management and Grievance Classification")

# Database connection
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "smart_city.db"

# Load database tables
conn = sqlite3.connect(DB_PATH)

traffic_df = pd.read_sql_query(
    "SELECT * FROM traffic", conn
)

grievance_df = pd.read_sql_query(
    "SELECT * FROM grievances", conn
)

conn.close()

# =====================================
# KEY PERFORMANCE INDICATORS
# =====================================

st.subheader("Project Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Traffic Records", len(traffic_df))

with col2:
    st.metric("Total Grievances", len(grievance_df))

# =====================================
# GRIEVANCE CATEGORY
# =====================================

st.subheader("Grievance Category Distribution")

category_col = next(
    (c for c in grievance_df.columns
     if c.strip().lower() == "category"),
    None
)

if category_col:
    fig, ax = plt.subplots(figsize=(8, 4))

    grievance_df[category_col].value_counts().plot(
        kind="bar", ax=ax
    )

    ax.set_xlabel("Grievance Category")
    ax.set_ylabel("Number of Grievances")
    ax.set_title("Grievance Category Distribution")

    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
else:
    st.warning(
        f"Category column not found. Available columns: "
        f"{grievance_df.columns.tolist()}"
    )

# =====================================
# GRIEVANCE TEXT LENGTH
# =====================================

st.subheader("Grievance Text Length")

text_col = next(
    (c for c in grievance_df.columns
     if c.lower() in ["text", "complaint", "grievance_text"]),
    None
)

if text_col:
    text_lengths = grievance_df[text_col].fillna("").astype(str).str.len()

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(text_lengths, bins=10)
    ax.set_xlabel("Text Length")
    ax.set_ylabel("Number of Grievances")
    ax.set_title("Grievance Text Length Distribution")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
else:
    st.warning("Grievance text column not found.")

# =====================================
# TRAFFIC SITUATION
# =====================================

st.subheader("Traffic Situation")

fig, ax = plt.subplots(figsize=(8, 4))

traffic_df["Traffic Situation"].value_counts().plot(
    kind="bar", ax=ax
)

ax.set_xlabel("Traffic Situation")
ax.set_ylabel("Number of Records")
ax.set_title("Traffic Situation Distribution")

plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# =====================================
# TRAFFIC VEHICLE COUNT
# =====================================

st.subheader("Traffic Vehicle Count")

fig, ax = plt.subplots(figsize=(8, 4))

traffic_df["Total"].plot(
    kind="hist",
    bins=15,
    ax=ax
)

ax.set_xlabel("Total Vehicle Count")
ax.set_ylabel("Frequency")
ax.set_title("Traffic Vehicle Count Distribution")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# =====================================
# DATA TABLES
# =====================================

st.subheader("Traffic Records")
st.dataframe(traffic_df, width="stretch")

st.subheader("Grievance Records")
st.dataframe(grievance_df, width="stretch")

st.success("Smart City Dashboard Loaded Successfully!")
