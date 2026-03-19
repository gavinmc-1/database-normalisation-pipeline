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
