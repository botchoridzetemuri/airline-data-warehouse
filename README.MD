# Airline Data Warehouse & ETL Pipeline

An end-to-end data engineering pipeline that ingests, transforms, and visualizes ~98.6K airline travel records. 

## 🛠️ Tech Stack
* **Data Warehouse:** Snowflake 
* **Orchestration:** Apache Airflow (Dockerized)
* **Transformations:** SQL (Stored Procedures, Snowflake Streams)
* **BI / Visualization:** Power BI

## ⚙️ Pipeline Architecture
The pipeline follows a Medallion-style architecture orchestrated by Airflow:
1. **RAW Layer:** Ingests raw data via external stage and `COPY INTO`.
2. **CLEAN Layer:** Standardizes and sanitizes data.
3. **DWH Layer:** Star schema (1 Fact table, 7 Dimension tables) loaded incrementally using **Snowflake Streams**.

*All pipeline runs are actively tracked in a custom `AUDIT.ETL_LOG` table (capturing run IDs, row counts, and execution status).*

## 🔒 Security & Governance
* **Secure Views & Row Access Policies:** `VW_FACT_TRAVEL_SECURE` feeds Power BI to enforce data governance.
* **Time Travel:** Configured for disaster recovery and historical querying.

## 📸 Project Visuals

### Airflow DAG Execution
![Airflow DAG](docs/Graph%20view.png)

### Power BI Dashboard
![Power BI Dashboard](docs/Airline_Dashboard.png)

### Snowflake Audit Log
![Audit Log](docs/Audit%20Log.png)