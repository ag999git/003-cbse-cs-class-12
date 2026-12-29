# Chapter 11: SQL 1: find and correct the error (5)

*Chapter 11 · Questions (online). Two marks each. Say what is wrong, and write the command correctly. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** *Meant:* A table for the guests of a hotel. [2] *(E · 11.4)*

```sql
CREATE TABLE GUEST (
  GNo INT PRIMARY KEY,
  GName VARCHAR,
  Phone CHAR(10),
);
```

??? success "Answer"

    ```sql
    CREATE TABLE GUEST (
      GNo INT PRIMARY KEY,
      GName VARCHAR(20),
      Phone CHAR(10)
    );
    ```

    (1) `VARCHAR` needs a length in brackets. (2) There is no comma after the last column.

**Q2.** *Meant:* The names and prices of the T-shirts. [2] *(M · 11.6, 11.7)*

```sql
SELECT PName Price
FROM PRODUCT
WHERE Category = T-shirt;
```

??? success "Answer"

    ```sql
    SELECT PName, Price
    FROM PRODUCT
    WHERE Category = 'T-shirt';
    ```

    (1) A comma is missing between the columns. (2) A text needs quotes. The first mistake is dangerous: without the comma, MySQL takes `Price` as a new heading for `PName` and shows no error.

**Q3.** *Meant:* Order 5007 of Bob: two pieces of P203 on 1 December 2026. [2] *(E · 11.5)*

```sql
INSERT INTO ORDERS (5007, 'C102', 'P203', 2, 1-12-2026);
```

??? success "Answer"

    ```sql
    INSERT INTO ORDERS VALUES (5007, 'C102', 'P203', 2, '2026-12-01');
    ```

    (1) The word `VALUES` is missing. (2) A date stands in quotes, in the form YYYY-MM-DD.

**Q4.** *Meant:* The customers from Pune and Kochi, by name. [2] *(M · 11.8, 11.10)*

```sql
SELECT Name, City FROM CUSTOMER
ORDER BY Name
WHERE City IN 'Pune', 'Kochi';
```

??? success "Answer"

    ```sql
    SELECT Name, City FROM CUSTOMER
    WHERE City IN ('Pune', 'Kochi')
    ORDER BY Name;
    ```

    (1) `WHERE` comes before `ORDER BY`: first the rows are chosen, then they are sorted. (2) The list after `IN` stands in brackets.

**Q5.** *Meant:* Remove only the city of Bob, C102. Bob stays a customer. [2] *(H · 11.9, 11.11)*

```sql
DELETE City FROM CUSTOMER
WHERE CustID = 'C102';
```

??? success "Answer"

    ```sql
    UPDATE CUSTOMER SET City = NULL
    WHERE CustID = 'C102';
    ```

    `DELETE` removes whole rows, so it can name no column. One value in a row is changed by `UPDATE`; "no value" is NULL.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
