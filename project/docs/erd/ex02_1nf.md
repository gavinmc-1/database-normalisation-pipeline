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
