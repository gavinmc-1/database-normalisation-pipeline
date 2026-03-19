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
