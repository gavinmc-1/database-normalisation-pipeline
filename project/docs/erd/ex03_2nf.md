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
