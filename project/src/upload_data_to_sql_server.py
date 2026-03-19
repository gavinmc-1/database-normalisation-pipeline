from pathlib import Path
from urllib.parse import quote_plus

import pandas as pd
import sqlalchemy as sa
from sqlalchemy import text

from config import DATABASE, RAW_DATA_DIR, SERVER


DATASETS = {
    "ex01_customer_book_orders_unf.csv": "raw_ex01_customer_book_orders",
    "ex02_module_registrations_unf.csv": "raw_ex02_module_registrations",
    "ex03_hospital_appointments_unf.csv": "raw_ex03_hospital_appointments",
}


def make_connection_string(database: str) -> str:
    params = quote_plus(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={SERVER};"
        f"DATABASE={database};"
        f"Trusted_Connection=yes;"
        f"TrustServerCertificate=yes;"
    )
    return f"mssql+pyodbc:///?odbc_connect={params}"


def create_database_if_not_exists() -> None:
    master_engine = sa.create_engine(
        make_connection_string("master"),
        isolation_level="AUTOCOMMIT",
    )

    with master_engine.connect() as conn:
        result = conn.execute(
            text("SELECT name FROM sys.databases WHERE name = :db_name"),
            {"db_name": DATABASE},
        ).fetchone()

        if result is None:
            print(f"Creating database: {DATABASE}")
            conn.execute(text(f"CREATE DATABASE [{DATABASE}]"))
        else:
            print(f"Database already exists: {DATABASE}")


def upload_csv_to_table(engine: sa.Engine, csv_path: Path, table_name: str) -> None:
    df = pd.read_csv(csv_path)

    for col in df.columns:
        if "Date" in col:
            try:
                df[col] = pd.to_datetime(df[col], dayfirst=True)
            except Exception:
                pass

    df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    print(f"Uploaded {len(df)} rows to {table_name}")


def upload_all_raw_data() -> None:
    if not RAW_DATA_DIR.exists():
        raise FileNotFoundError(f"Raw data folder not found: {RAW_DATA_DIR}")

    create_database_if_not_exists()
    engine = sa.create_engine(make_connection_string(DATABASE))

    for filename, table_name in DATASETS.items():
        csv_path = RAW_DATA_DIR / filename

        if not csv_path.exists():
            print(f"Skipping missing file: {filename}")
            continue

        print(f"Uploading {filename} -> {table_name}")
        upload_csv_to_table(engine, csv_path, table_name)


if __name__ == "__main__":
    upload_all_raw_data()