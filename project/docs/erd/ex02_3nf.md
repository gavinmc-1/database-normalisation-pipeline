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
