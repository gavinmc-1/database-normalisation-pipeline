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
