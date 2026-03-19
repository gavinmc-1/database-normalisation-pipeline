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
