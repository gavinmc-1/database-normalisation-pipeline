import pandas as pd
import sqlalchemy as sa
from urllib.parse import quote_plus

from config import DATABASE, SERVER


def make_connection_string(database: str) -> str:
    params = quote_plus(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={SERVER};"
        f"DATABASE={database};"
        f"Trusted_Connection=yes;"
        f"TrustServerCertificate=yes;"
    )
    return f"mssql+pyodbc:///?odbc_connect={params}"


def normalise_ex01() -> None:
    engine = sa.create_engine(make_connection_string(DATABASE))

    df = pd.read_sql("SELECT * FROM raw_ex01_customer_book_orders", engine)

    # -------------------------
    # Stage 1: 1NF
    # -------------------------
    # Raw data is already row-based, so 1NF is effectively one row per order line
    stage1_1nf = df.copy()

    stage1_1nf.to_sql(
        "stage1_ex01_order_lines_1nf",
        engine,
        if_exists="replace",
        index=False
    )

    # -------------------------
    # Stage 2: 2NF
    # Remove partial dependencies from composite key (OrderID, BookID)
    # -------------------------
    stage2_orders = (
        df[["OrderID", "OrderDate", "CustomerID", "CustomerName", "CustomerAddress"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_books = (
        df[["BookID", "BookTitle", "AuthorName", "UnitPrice"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_order_items = (
        df[["OrderID", "BookID", "Quantity"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_orders.to_sql(
        "stage2_ex01_orders_2nf",
        engine,
        if_exists="replace",
        index=False
    )

    stage2_books.to_sql(
        "stage2_ex01_books_2nf",
        engine,
        if_exists="replace",
        index=False
    )

    stage2_order_items.to_sql(
        "stage2_ex01_order_items_2nf",
        engine,
        if_exists="replace",
        index=False
    )

    # -------------------------
    # Stage 3: 3NF
    # Remove transitive dependency: OrderID -> CustomerID -> CustomerName, CustomerAddress
    # -------------------------
    stage3_customers = (
        df[["CustomerID", "CustomerName", "CustomerAddress"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_orders = (
        df[["OrderID", "OrderDate", "CustomerID"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_books = stage2_books.copy()
    stage3_order_items = stage2_order_items.copy()

    stage3_customers.to_sql(
        "stage3_ex01_customers_3nf",
        engine,
        if_exists="replace",
        index=False
    )

    stage3_orders.to_sql(
        "stage3_ex01_orders_3nf",
        engine,
        if_exists="replace",
        index=False
    )

    stage3_books.to_sql(
        "stage3_ex01_books_3nf",
        engine,
        if_exists="replace",
        index=False
    )

    stage3_order_items.to_sql(
        "stage3_ex01_order_items_3nf",
        engine,
        if_exists="replace",
        index=False
    )

    print("Created Example 1 tables for 1NF, 2NF, and 3NF.")


if __name__ == "__main__":
    normalise_ex01()