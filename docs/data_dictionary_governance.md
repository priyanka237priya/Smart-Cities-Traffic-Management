# Data Dictionary & Data Governance Checklist

## 1. Data Dictionary

### Table 1: `traffic_data` (2,976 Records)

| Column Name | Data Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `id` | `INTEGER (PK)` | Unique auto-incremented row identifier | `1` |
| `date` | `DATE` | Date of traffic observation | `2025-10-10` |
| `time` | `TIME` | 15-minute observation timestamp | `08:30:00` |
| `day_of_week` | `VARCHAR(20)` | Day name derived from date | `Tuesday` |
| `car_count` | `INTEGER` | Total cars recorded in the interval | `84` |
| `bike_count` | `INTEGER` | Total two-wheelers recorded | `21` |
| `bus_count` | `INTEGER` | Total buses recorded | `12` |
| `truck_count` | `INTEGER` | Total heavy trucks recorded | `7` |
| `total` | `INTEGER` | Sum of all vehicle categories | `124` |
| `traffic_situation` | `VARCHAR(20)` | Congestion level (`low`, `normal`, `high`, `heavy`) | `normal` |

### Table 2: `grievance_data` (614 Records)

| Column Name | Data Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `grievance_id` | `VARCHAR(20) (PK)` | Anonymized citizen complaint ID | `GRVH900001` |
| `category` | `VARCHAR(50)` | Municipal department category | `Water Supply` |
| `text` | `TEXT` | Raw citizen complaint description | `No water supply since morning...` |
| `cleaned_text` | `TEXT` | Lowercased, stopword-removed NLP text | `water supply since morning` |
| `text_length` | `INTEGER` | Character count of complaint text | `141` |
| `predicted_category` | `VARCHAR(50)` | ML classifier predicted department | `Water Supply` |
| `confidence` | `FLOAT` | Model prediction probability (`0.0` to `1.0`) | `0.91` |
| `decision_status` | `VARCHAR(30)` | Routing rule (`Auto-Route` vs `Flag for Human Review`) | `Auto-Route to Department` |

---

## 2. Data Governance & Privacy Checklist
- [x] **PII Anonymization:** Citizen names, phone numbers, email addresses, and residential door numbers are stripped; synthetic IDs (`GRVH900001`–`GRVH900614`) are enforced.
- [x] **Schema & Null Validation:** Primary keys (`id`, `grievance_id`) and critical fields (`total`, `category`) are validated via SQL constraints and dbt `not_null` / `unique` tests.
- [x] **Access Control:** PostgreSQL database (`smart_city`) uses role-based credentials; S3 storage enforces IAM least-privilege policies and AES-256 encryption.
- [x] **Human-in-the-Loop AI Safeguard:** Predictions below `70%` confidence are routed to human operators rather than auto-assigned.
