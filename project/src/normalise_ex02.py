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


def normalise_ex02() -> None:
    engine = sa.create_engine(make_connection_string(DATABASE))

    df = pd.read_sql("SELECT * FROM raw_ex02_module_registrations", engine)

    # -------------------------
    # Stage 1: 1NF
    # One row per registration-module combination
    # Likely PK: (RegistrationID, ModuleID)
    # -------------------------
    stage1_1nf = df.copy()

    stage1_1nf.to_sql(
        "stage1_ex02_module_registrations_1nf",
        engine,
        if_exists="replace",
        index=False,
    )

    # -------------------------
    # Stage 2: 2NF
    # Remove partial dependencies from composite key
    # -------------------------
    stage2_students = (
        df[
            [
                "RegistrationID",
                "RegDate",
                "StudentID",
                "StudentName",
                "StudentEmail",
                "ProgrammeID",
                "ProgrammeName",
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_modules = (
        df[
            [
                "ModuleID",
                "ModuleTitle",
                "LecturerID",
                "LecturerName",
                "Credits",
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_registrations = (
        df[["RegistrationID", "ModuleID"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_students.to_sql(
        "stage2_ex02_students_2nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage2_modules.to_sql(
        "stage2_ex02_modules_2nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage2_registrations.to_sql(
        "stage2_ex02_registrations_2nf",
        engine,
        if_exists="replace",
        index=False,
    )

    # -------------------------
    # Stage 3: 3NF
    # Remove transitive dependencies:
    # ProgrammeID -> ProgrammeName
    # LecturerID -> LecturerName
    # -------------------------
    stage3_students = (
        df[["StudentID", "StudentName", "StudentEmail", "ProgrammeID"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_programmes = (
        df[["ProgrammeID", "ProgrammeName"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_modules = (
        df[["ModuleID", "ModuleTitle", "LecturerID", "Credits"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_lecturers = (
        df[["LecturerID", "LecturerName"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_registrations = (
        df[["RegistrationID", "RegDate", "StudentID", "ModuleID"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_students.to_sql(
        "stage3_ex02_students_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_programmes.to_sql(
        "stage3_ex02_programmes_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_modules.to_sql(
        "stage3_ex02_modules_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_lecturers.to_sql(
        "stage3_ex02_lecturers_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_registrations.to_sql(
        "stage3_ex02_registrations_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    print("Created Exercise 2 tables for 1NF, 2NF, and 3NF.")


if __name__ == "__main__":
    normalise_ex02()