# Smart Cities – Traffic Management & Citizen Grievance Analytics
**Final Technical Project Report**

## 1. Problem Statement
Rapid urban growth creates two critical operational challenges for municipal authorities: severe traffic congestion during peak commuting hours and delays in routing citizen infrastructure complaints to the right municipal departments. Manual triage of citizen grievances slows down response times, while fragmented traffic logs prevent proactive congestion management.

## 2. Methodology & Technology Stack
This project implements an end-to-end data engineering, analytics, and machine learning solution:
* **Data Processing:** Python, Pandas, Polars, and PySpark for high-speed cleaning, null handling, and text preprocessing.
* **Data Warehousing & Modeling:** PostgreSQL (`smart_city` database) with a Star Schema design (`traffic_data`, `grievance_data`, and dimension tables) and dbt Core models/tests.
* **Pipeline & Cloud Architecture:** Apache Airflow DAG orchestration, Airbyte ingestion configs, AWS S3 Medallion zones (`raw`, `processed`, `curated`), and Postman API specs.
* **Machine Learning:** TF-IDF vectorization + Logistic Regression classifier with a 70% confidence threshold for human-in-the-loop review.
* **Business Intelligence:** Interactive 3-page dark-themed Power BI dashboard.

## 3. Key Findings & Results
* **Traffic Patterns (2,976 Intervals):** Total volume reached **340,000 vehicles**, averaging **114.22 vehicles per 15-minute interval** with a peak spike of **279 vehicles**. Cars account for the largest share of road volume, with congestion peaking during weekday rush hours.
* **Citizen Grievances (614 Complaints):** Complaints average **141.10 characters** in length across key municipal categories (Water Supply, Roads & Traffic, Sanitation, Electricity, Streetlights).
* **ML Classification Performance:** The TF-IDF + Logistic Regression model accurately classifies incoming complaints by department while automatically flagging low-confidence (`< 0.70`) tickets for manual operator review.

## 4. Limitations & Future Recommendations
* **Limitations:** Current traffic records represent fixed 15-minute intervals without live GPS/IoT sensor streaming, and the grievance dataset contains 614 historical records.
* **Recommendations:** Deploy real-time Kafka/IoT traffic feeds, integrate the FastAPI/Postman grievance endpoint with live municipal portals, and retrain the classifier monthly on human-reviewed tickets.
