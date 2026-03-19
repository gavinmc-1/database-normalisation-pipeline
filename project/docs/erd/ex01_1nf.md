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
