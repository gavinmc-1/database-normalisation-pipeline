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


def normalise_ex03() -> None:
    engine = sa.create_engine(make_connection_string(DATABASE))

    df = pd.read_sql("SELECT * FROM raw_ex03_hospital_appointments", engine)

    # -------------------------
    # Stage 1: 1NF
    # One row per appointment-medicine combination
    # Likely PK: (ApptID, MedicineID)
    # -------------------------
    stage1_1nf = df.copy()

    stage1_1nf.to_sql(
        "stage1_ex03_appointments_1nf",
        engine,
        if_exists="replace",
        index=False,
    )

    # -------------------------
    # Stage 2: 2NF
    # Remove partial dependencies from composite key
    # -------------------------
    stage2_appointments = (
        df[
            [
                "ApptID",
                "ApptDate",
                "PatientID",
                "PatientName",
                "PatientAddress",
                "DoctorID",
                "DoctorName",
                "DeptID",
                "DeptName",
            ]
        ]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_medicines = (
        df[["MedicineID", "MedicineName", "Dosage"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_prescriptions = (
        df[["ApptID", "MedicineID", "Quantity"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage2_appointments.to_sql(
        "stage2_ex03_appointments_2nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage2_medicines.to_sql(
        "stage2_ex03_medicines_2nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage2_prescriptions.to_sql(
        "stage2_ex03_prescriptions_2nf",
        engine,
        if_exists="replace",
        index=False,
    )

    # -------------------------
    # Stage 3: 3NF
    # Remove transitive dependencies:
    # PatientID -> PatientName, PatientAddress
    # DoctorID -> DoctorName, DeptID
    # DeptID -> DeptName
    # -------------------------
    stage3_patients = (
        df[["PatientID", "PatientName", "PatientAddress"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_departments = (
        df[["DeptID", "DeptName"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_doctors = (
        df[["DoctorID", "DoctorName", "DeptID"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_appointments = (
        df[["ApptID", "ApptDate", "PatientID", "DoctorID"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_medicines = (
        df[["MedicineID", "MedicineName", "Dosage"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_prescriptions = (
        df[["ApptID", "MedicineID", "Quantity"]]
        .drop_duplicates()
        .reset_index(drop=True)
    )

    stage3_patients.to_sql(
        "stage3_ex03_patients_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_departments.to_sql(
        "stage3_ex03_departments_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_doctors.to_sql(
        "stage3_ex03_doctors_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_appointments.to_sql(
        "stage3_ex03_appointments_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_medicines.to_sql(
        "stage3_ex03_medicines_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    stage3_prescriptions.to_sql(
        "stage3_ex03_prescriptions_3nf",
        engine,
        if_exists="replace",
        index=False,
    )

    print("Created Exercise 3 tables for 1NF, 2NF, and 3NF.")


if __name__ == "__main__":
    normalise_ex03()