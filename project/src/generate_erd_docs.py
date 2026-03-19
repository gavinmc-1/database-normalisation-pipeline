from pathlib import Path
from config import PROJECT_ROOT

ERD_DIR = PROJECT_ROOT / "docs" / "erd"

ERDS = {
    "ex01_1nf.md": """
# Exercise 1 - 1NF

```mermaid
erDiagram
    ORDER_LINES_!1NF {
        int OrderID PK
        date OrderDate
        string CustomerID
        string CustomerName
        string CustomerAddress
        string BookID PK
        string BookTitle
        string AuthorName
        int Quantity
        decimal UnitPrice
    }
""",
    "ex01_2nf.md": """
# Exercise 1 - 2NF

```mermaid
erDiagram
    ORDERS_2NF {
        int OrderID PK
        date OrderDate
        string CustomerID
        string CustomerName
        string CustomerAddress
    }
    BOOKS_2NF {
        string BookID PK
        string BookTitle
        string AuthorName
        decimal UnitPrice
    }
    ORDER_ITEMS_2NF {
        int OrderID PK
        string BookID PK
        int Quantity
    }

    
    ORDERS_2NF ||--o{ ORDER_LINES_2NF : contains
    BOOKS_2NF ||--o{ ORDER_LINES_2NF : appears_in
""",
    "ex01_3nf.md": """
# Exercise 1 - 3NF

```mermaid
erDiagram
    ORDERS_3NF {
        int OrderID PK
        date OrderDate
        string CustomerID
    }
    CUSTOMERS_3NF {
        string CustomerID PK
        string CustomerName
        string CustomerAddress
    }
    BOOKS_3NF {
        string BookID PK
        string BookTitle
        string AuthorName
        decimal UnitPrice
    }
    ORDER_ITEMS_3NF {
        int OrderID PK
        string BookID PK
        int Quantity
    }

    
    ORDERS_3NF ||--o{ ORDER_LINES_3NF : contains
    BOOKS_3NF ||--o{ ORDER_LINES_3NF : appears_in
    CUSTOMERS_3NF ||--o{ ORDERS_3NF : places
""",
    "ex02_1nf.md": """
# Exercise 2 - 1NF

```mermaid
erDiagram
    MODULE_REGISTRATIONS_1NF {
        string RegistrationID PK
        date RegDate
        string StudentID
        string StudentName
        string StudentEmail
        string ProgrammeID
        string ProgrammeName
        string ModuleID PK
        string ModuleTitle
        string LecturerID
        string LecturerName
        int Credits
    }
""",
    "ex02_2nf.md": """
# Exercise 2 - 2NF

```mermaid
erDiagram
    STUDENTS_2NF {
        string RegistrationID PK
        date RegDate
        string StudentID
        string StudentName
        string StudentEmail
        string ProgrammeID
        string ProgrammeName
    }
    MODULES_2NF {
        string ModuleID PK
        string ModuleTitle
        string LecturerID
        string LecturerName
        int Credits
    }
    REGISTRATIONS_2NF {
        string RegistrationID PK
        string ModuleID PK
    }

    
    STUDENTS_2NF ||--o{ REGISTRATIONS_2NF : has
    MODULES_2NF ||--o{ REGISTRATIONS_2NF : includes
""",
    "ex02_3nf.md": """
# Exercise 2 - 3NF

```mermaid
erDiagram
    STUDENTS_3NF {
        string StudentID PK
        string StudentName
        string StudentEmail
        string ProgrammeID FK
    }
    PROGRAMMES_3NF {
        string ProgrammeID PK
        string ProgrammeName
    }
    MODULES_3NF {
        string ModuleID PK
        string ModuleTitle
        string LecturerID FK
        int Credits
    }
    LECTURERS_3NF {
        string LecturerID PK
        string LecturerName
    }
    REGISTRATIONS_3NF {
        string RegistrationID PK
        date RegDate
        string StudentID FK
        string ModuleID FK
    }

    PROGRAMMES_3NF ||--o{ STUDENTS_3NF : offers
    STUDENTS_3NF ||--o{ REGISTRATIONS_3NF : makes
    MODULES_3NF ||--o{ REGISTRATIONS_3NF : selected_in
    LECTURERS_3NF ||--o{ MODULES_3NF : teaches
""",
    "ex03_1nf.md": """
# Exercise 3 - 1NF 

```mermaid
erDiagram
    APPOINTMENTS_1NF {
    string ApptID PK
    date ApptDate
    string PatientID
    string PatientName
    string PatientAddress
    string DoctorID
    string DoctorName
    string DeptID
    string DeptName
    string MedicineID PK
    string MedicineName
    string Dosage
    int Quantity
}
""",
    "ex03_2nf.md": """
# Exercise 3 - 2NF

```mermaid
erDiagram
    APPOINTMENTS_2NF {
    string ApptID PK
    date ApptDate
    string PatientID
    string PatientName
    string PatientAddress
    string DoctorID
    string DoctorName
    string DeptID
    string DeptName
}
    MEDICINES_2NF {
    string MedicineID PK
    string MedicineName
    string Dosage
}   
    PRESCRIPTIONS_2NF {
    string ApptID PK
    string MedicineID PK
    int Quantity
}
    APPOINTMENTS_2NF ||--o{ PRESCRIPTIONS_2NF : includes
    MEDICINES_2NF ||--o{ PRESCRIPTIONS_2NF : prescribed_as

""",
    "ex03_3nf.md": """
# Exercise 3 - 3NF

```mermaid
erDiagram
    PATIENTS_3NF {
    string PatientID PK
    string PatientName
    string PatientAddress
}
    DEPARTMENTS_3NF {
    string DeptID PK
    string DeptName
}
    DOCTORS_3NF {
    string DoctorID PK
    string DoctorName
    string DeptID FK
}
    APPOINTMENTS_3NF {
    string ApptID PK
    date ApptDate
    string PatientID FK
    string DoctorID FK
}
    MEDICINES_3NF {
    string MedicineID PK
    string MedicineName
    string Dosage
}   
    PRESCRIPTIONS_3NF {
    string ApptID PK
    string MedicineID PK
    int Quantity
}
    PATIENTS_3NF ||--o{ APPOINTMENTS_3NF : attends
    DOCTORS_3NF ||--o{ APPOINTMENTS_3NF : handles
    DEPARTMENTS_3NF ||--o{ DOCTORS_3NF : contains
    APPOINTMENTS_3NF ||--o{ PRESCRIPTIONS_3NF : includes
    MEDICINES_3NF ||--o{ PRESCRIPTIONS_3NF : prescribed
""",
}

def generate_erd_docs() -> None:
    ERD_DIR.mkdir(parents=True, exist_ok=True)

    for filename, content in ERDS.items():
        output_path = ERD_DIR / filename
        output_path.write_text(content.strip() + "\n", encoding="utf-8")
        print(f"Created: {output_path}")
    
if __name__ == "__main__":
    generate_erd_docs()