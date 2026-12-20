# Smart Cities – Traffic Management & Citizen Grievance Analytics

An end-to-end Data Engineering, Business Intelligence, and Machine Learning project analyzing **2,976 urban traffic intervals** and **614 citizen grievances** to optimize city congestion and automate municipal complaint routing.

## Project Architecture & Data Model
* **End-to-End Architecture:** `diagrams/architecture_and_dataflow.png`
* **Star Schema / ER Diagram:** `diagrams/er_star_schema.png`

## Repository Structure
* `dashboard/` – Power BI (`.pbix`) file and 3-page dashboard screenshots
* `datasets/` – Cleaned traffic & preprocessed grievance CSVs
* `dbt_project/` – dbt Core SQL mart models & schema tests
* `diagrams/` – draw.io architecture & ER diagrams (`.png` & `.drawio`)
* `docs/` – Project Report (`Project_Report.pdf`), Data Dictionary & KPI notes
* `ml_model/` – TF-IDF + Logistic Regression classifier & 70% review rule
* `pipeline_configs/` – Airflow DAG, AWS S3/Airbyte design & Postman collection
* `sql/` – PostgreSQL DDL & analytical SQL queries
* `src/` – Python, Polars & PySpark data processing scripts

## Setup & Execution Runbook
1. **Install Dependencies:** `pip install pandas polars pyspark psycopg2-binary scikit-learn joblib`
2. **Database Setup:** Create `smart_city` database in PostgreSQL and run `sql/create_tables.sql`.
3. **Run ETL & Processing:** `python src/polars_analysis.py` and `python src/pyspark_data_processing.py`
4. **Load Warehouse:** `python import_to_postgres.py`
5. **Run ML Classifier:** `python ml_model/train_grievance_model.py`
6. **Open Dashboard:** Open `dashboard/Smart_City_Dashboard.pbix` in Power BI Desktop.
