from datetime import datetime

from airflow.sdk import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator


with DAG(
    dag_id="airline_dwh_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["snowflake", "dwh", "airline"],
) as dag:

    load_raw = SQLExecuteQueryOperator(
        task_id="load_raw",
        conn_id="snowflake_default",
        sql="CALL AIRLINE_DWH.RAW.SP_LOAD_TRAVEL_RAW();",
    )

    load_clean = SQLExecuteQueryOperator(
        task_id="load_clean",
        conn_id="snowflake_default",
        sql="CALL AIRLINE_DWH.CLEAN.SP_LOAD_TRAVEL_CLEAN();",
    )

    load_fact = SQLExecuteQueryOperator(
        task_id="load_fact_from_stream",
        conn_id="snowflake_default",
        sql="CALL AIRLINE_DWH.DWH.SP_LOAD_FACT_FROM_STREAM();",
    )

    load_raw >> load_clean >> load_fact