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
