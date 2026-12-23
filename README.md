# 🚦 Smart Cities: Traffic Management & Citizen Grievance Analytics

## 📌 Project Overview
Urban areas face severe traffic congestion during peak hours alongside delays in resolving citizen complaints due to manual sorting. This project builds an end-to-end data analytics and machine learning solution to monitor city traffic patterns, uncover congestion bottlenecks, and automate citizen grievance routing across municipal departments. 

---

## 🎯 Objectives
* **Traffic Pattern Analysis:** Analyze vehicle flow across city junctions to identify peak congestion hours and high-density zones.
* **Data Centralization & Governance:** Clean, anonymize, and integrate raw traffic and citizen grievance datasets into a unified analytical warehouse.
* **Automated Grievance Routing:** Build a Machine Learning text classification model with a **70% confidence threshold** to auto-route clear complaints and flag uncertain ones for human review.
* **Interactive Decision Support:** Design a 3-page Power BI dashboard to help city officials optimize signal timings, plan diversions, and track complaint resolution.

---

## 🛠️ Technologies Used
* **Programming & Data Processing:** Python, Pandas, Polars
* **Data Warehousing & Modeling:** SQLite, dbt Core
* **Machine Learning:** Scikit-Learn (TF-IDF Vectorization & Classification)
* **Data Visualization & BI:** Microsoft Power BI
* **Pipeline & Architecture Design:** Apache Airflow, Airbyte, Postman, AWS S3 (Configuration & Blueprints)
* **Version Control & IDE:** Git, GitHub, VS Code

---

## 📊 Dataset
1. **Traffic Flow Dataset (`traffic_data_cleaned.csv`):**
   * **Volume:** 2,976 records tracking over 340,000 vehicles.
   * **Key Attributes:** Junction ID, timestamp, vehicle counts, traffic volume trends, and congestion indicators.
2. **Citizen Grievance Dataset (`grievance_data_preprocessed.csv`):**
   * **Volume:** 614 anonymized citizen complaints across 14 municipal categories.
   * **Key Attributes:** Grievance ID, complaint description, category/department label, submission date, and resolution status.

---

## 🤖 Machine Learning
* **Goal:** Automatically classify incoming citizen grievances into the correct municipal department.
* **Approach:** Preprocessed complaint text and trained a supervised text classification model using **Scikit-Learn**.
* **Confidence-Based Routing Rule:**
  * **≥ 70% Confidence:** Auto-routed directly to the assigned department (68 of 123 test records).
  * **< 70% Confidence:** Flagged for manual human verification to prevent misrouting (55 of 123 test records).
* **Performance:** Achieved **100% test accuracy** on auto-routed predictions across the 123-record test split.

---

## 📈 Power BI Dashboard
An interactive, dark-themed **3-Page Power BI Report** built for municipal decision-makers:
* **Page 1 – Smart City Overview:** High-level KPIs covering total traffic records (2,976), total vehicles (340K+), total grievances (614), and department-wise complaint distribution.
* **Page 2 – Traffic Congestion Analytics:** Peak-hour traffic trends, junction-level comparisons, and bottleneck identification for signal optimization.
* **Page 3 – Citizen Grievance & ML Insights:** Category breakdowns, resolution tracking, and confidence-threshold routing metrics.

---

## 📁 Project Structure
```text
Smart-Cities-Traffic-Management/
│
├── data/
│   ├── traffic_data_cleaned.csv
│   └── grievance_data_preprocessed.csv
│
├── notebooks_and_scripts/
│   ├── data_cleaning_and_eda.py
│   └── grievance_classification_model.py
│
├── pipeline_configs/
│   ├── airflow_dag.py
│   ├── dbt_models.sql
│   ├── dbt_tests.yml
│   └── s3_airbyte_postman.md
│
├── powerbi/
│   ├── Smart_City_Dashboard.pbix
│   └── dashboard_screenshots/
│
├── docs/
│   ├── Project_Report.pdf
│   └── Smart_City_Presentation.pptx
│
└── README.md
```

---

## ✅ Conclusion
This project demonstrates how combining data engineering, machine learning, and business intelligence solves real-world urban management challenges. By identifying peak traffic bottlenecks and introducing a human-in-the-loop ML routing system, city authorities can reduce congestion delays and accelerate citizen service delivery.

---

## 👩‍💻 Author
**Priyanka C**  
*B.Sc. Data Science*  
🔗 GitHub: [priyanka237priya](https://github.com/priyanka237priya)
