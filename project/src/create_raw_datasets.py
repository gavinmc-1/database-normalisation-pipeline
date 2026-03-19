import pandas as pd
from config import RAW_DATA_DIR


def create_raw_datasets() -> None:
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    datasets = {
        "ex01_customer_book_orders_unf.csv": [
            {"OrderID": 101, "OrderDate": "12/01/2026", "CustomerID": "C01", "CustomerName": "Aisha Khan", "CustomerAddress": "14 King Street", "BookID": "B01", "BookTitle": "Database Systems", "AuthorName": "John Lewis", "Quantity": 2, "UnitPrice": 25.00},
            {"OrderID": 101, "OrderDate": "12/01/2026", "CustomerID": "C01", "CustomerName": "Aisha Khan", "CustomerAddress": "14 King Street", "BookID": "B03", "BookTitle": "SQL Basics", "AuthorName": "Sarah Reed", "Quantity": 1, "UnitPrice": 18.00},
            {"OrderID": 102, "OrderDate": "14/01/2026", "CustomerID": "C02", "CustomerName": "Bilal Ahmed", "CustomerAddress": "22 Park Road", "BookID": "B02", "BookTitle": "Web Development", "AuthorName": "Emma Stone", "Quantity": 1, "UnitPrice": 30.00},
            {"OrderID": 102, "OrderDate": "14/01/2026", "CustomerID": "C02", "CustomerName": "Bilal Ahmed", "CustomerAddress": "22 Park Road", "BookID": "B03", "BookTitle": "SQL Basics", "AuthorName": "Sarah Reed", "Quantity": 3, "UnitPrice": 18.00},
            {"OrderID": 103, "OrderDate": "16/01/2026", "CustomerID": "C03", "CustomerName": "Hannah Ali", "CustomerAddress": "9 Green Lane", "BookID": "B01", "BookTitle": "Database Systems", "AuthorName": "John Lewis", "Quantity": 1, "UnitPrice": 25.00},
            {"OrderID": 103, "OrderDate": "16/01/2026", "CustomerID": "C03", "CustomerName": "Hannah Ali", "CustomerAddress": "9 Green Lane", "BookID": "B04", "BookTitle": "Python for Data", "AuthorName": "Mark Jones", "Quantity": 2, "UnitPrice": 28.00},
        ],
        "ex02_module_registrations_unf.csv": [
            {"RegistrationID": "R001", "RegDate": "05/09/2026", "StudentID": "S01", "StudentName": "Ahmed Raza", "StudentEmail": "ahmed@email.com", "ProgrammeID": "P10", "ProgrammeName": "Data Science", "ModuleID": "M01", "ModuleTitle": "Databases", "LecturerID": "L01", "LecturerName": "Dr Smith", "Credits": 20},
            {"RegistrationID": "R001", "RegDate": "05/09/2026", "StudentID": "S01", "StudentName": "Ahmed Raza", "StudentEmail": "ahmed@email.com", "ProgrammeID": "P10", "ProgrammeName": "Data Science", "ModuleID": "M02", "ModuleTitle": "Python Programming", "LecturerID": "L02", "LecturerName": "Dr Khan", "Credits": 20},
            {"RegistrationID": "R002", "RegDate": "06/09/2026", "StudentID": "S02", "StudentName": "Fatima Noor", "StudentEmail": "fatima@email.com", "ProgrammeID": "P11", "ProgrammeName": "Cyber Security", "ModuleID": "M03", "ModuleTitle": "Networks", "LecturerID": "L03", "LecturerName": "Dr Brown", "Credits": 20},
            {"RegistrationID": "R002", "RegDate": "06/09/2026", "StudentID": "S02", "StudentName": "Fatima Noor", "StudentEmail": "fatima@email.com", "ProgrammeID": "P11", "ProgrammeName": "Cyber Security", "ModuleID": "M04", "ModuleTitle": "Ethical Hacking", "LecturerID": "L04", "LecturerName": "Dr Wilson", "Credits": 20},
            {"RegistrationID": "R003", "RegDate": "06/09/2026", "StudentID": "S03", "StudentName": "Adam Yusuf", "StudentEmail": "adam@email.com", "ProgrammeID": "P10", "ProgrammeName": "Data Science", "ModuleID": "M01", "ModuleTitle": "Databases", "LecturerID": "L01", "LecturerName": "Dr Smith", "Credits": 20},
            {"RegistrationID": "R003", "RegDate": "06/09/2026", "StudentID": "S03", "StudentName": "Adam Yusuf", "StudentEmail": "adam@email.com", "ProgrammeID": "P10", "ProgrammeName": "Data Science", "ModuleID": "M05", "ModuleTitle": "Statistics", "LecturerID": "L05", "LecturerName": "Dr Patel", "Credits": 20},
        ],
        "ex03_hospital_appointments_unf.csv": [
            {"ApptID": "A1001", "ApptDate": "11/02/2026", "PatientID": "P01", "PatientName": "Sara Malik", "PatientAddress": "10 Hill Road", "DoctorID": "D01", "DoctorName": "Dr Adams", "DeptID": "DP1", "DeptName": "Cardiology", "MedicineID": "M01", "MedicineName": "Aspirin", "Dosage": "75mg", "Quantity": 30},
            {"ApptID": "A1001", "ApptDate": "11/02/2026", "PatientID": "P01", "PatientName": "Sara Malik", "PatientAddress": "10 Hill Road", "DoctorID": "D01", "DoctorName": "Dr Adams", "DeptID": "DP1", "DeptName": "Cardiology", "MedicineID": "M02", "MedicineName": "Beta Blocker", "Dosage": "50mg", "Quantity": 20},
            {"ApptID": "A1002", "ApptDate": "12/02/2026", "PatientID": "P02", "PatientName": "Hamza Ali", "PatientAddress": "4 River Street", "DoctorID": "D02", "DoctorName": "Dr Patel", "DeptID": "DP2", "DeptName": "Neurology", "MedicineID": "M03", "MedicineName": "Paracetamol", "Dosage": "500mg", "Quantity": 10},
            {"ApptID": "A1002", "ApptDate": "12/02/2026", "PatientID": "P02", "PatientName": "Hamza Ali", "PatientAddress": "4 River Street", "DoctorID": "D02", "DoctorName": "Dr Patel", "DeptID": "DP2", "DeptName": "Neurology", "MedicineID": "M04", "MedicineName": "Ibuprofen", "Dosage": "200mg", "Quantity": 15},
            {"ApptID": "A1003", "ApptDate": "13/02/2026", "PatientID": "P03", "PatientName": "Noor Khan", "PatientAddress": "88 Station Road", "DoctorID": "D01", "DoctorName": "Dr Adams", "DeptID": "DP1", "DeptName": "Cardiology", "MedicineID": "M01", "MedicineName": "Aspirin", "Dosage": "75mg", "Quantity": 60},
            {"ApptID": "A1003", "ApptDate": "13/02/2026", "PatientID": "P03", "PatientName": "Noor Khan", "PatientAddress": "88 Station Road", "DoctorID": "D01", "DoctorName": "Dr Adams", "DeptID": "DP1", "DeptName": "Cardiology", "MedicineID": "M05", "MedicineName": "Statin", "Dosage": "10mg", "Quantity": 30},
        ],
    }

    for filename, rows in datasets.items():
        df = pd.DataFrame(rows)

        for col in df.columns:
            if "Date" in col:
                df[col] = pd.to_datetime(df[col], dayfirst=True)

        output_path = RAW_DATA_DIR / filename
        df.to_csv(output_path, index=False)
        print(f"Saved: {output_path}")


if __name__ == "__main__":
    create_raw_datasets()