# Power BI Dashboard KPI Definitions & Refresh Strategy

## 1. Core KPI Definitions (DAX / Aggregations)
* **Total Traffic Records (`2,976`):** `COUNTROWS(traffic_data)` — Total 15-minute traffic intervals analyzed.
* **Total Vehicles (`340K`):** `SUM(traffic_data[total])` — Cumulative vehicle count across all monitored intersections.
* **Average Vehicles per Interval (`114.22`):** `AVERAGE(traffic_data[total])` — Mean vehicle volume per 15-minute window.
* **Peak Traffic Volume (`279`):** `MAX(traffic_data[total])` — Highest single-interval congestion spike recorded.
* **Total Citizen Grievances (`614`):** `COUNTROWS(grievance_data)` — Total citizen service requests processed.
* **Average Complaint Length (`141.10`):** `AVERAGE(grievance_data[text_length])` — Mean character length per citizen complaint.

## 2. Dashboard Pages
1. **Page 1 – Smart City Overview:** High-level executive KPIs, traffic situation distribution donut chart, and page navigation buttons.
2. **Page 2 – Traffic Management Analytics:** Vehicle breakdown by type (Cars, Bikes, Buses, Trucks), peak traffic trends by day of week, and congestion slicers.
3. **Page 3 – Grievance Classification Analytics:** Complaint volume by municipal department, average text length metrics, and category filters.

## 3. Data Refresh & Maintenance Notes
* **Connection Mode:** Import Mode connected to PostgreSQL (`smart_city` database) / curated CSV extracts.
* **Refresh Schedule:** Configured for daily scheduled refresh at `02:00 UTC` immediately following the daily Airflow ETL and dbt pipeline run.
