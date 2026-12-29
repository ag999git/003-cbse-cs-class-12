# Chapter 11: SQL 1: write the command (10)

*Chapter 11 · Questions (online). The marks are in square brackets. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** You work with the database `Exam`. Write commands to (a) see the names of all the databases; (b) go into the database `Exam`; (c) see the columns of its table `TERM1`, with their types. [3] *(E · 11.3, 11.4 · Based on: CBSE 2024)*

??? success "Answer"

    ```sql
    SHOW DATABASES;
    ```

    ```sql
    USE Exam;
    ```

    ```sql
    DESCRIBE TERM1;
    ```

    `DESC TERM1;` is also right.

**Q2.** A school keeps its buses in a table `BUS`: `BusNo` (always 4 characters, the primary key), `Driver` (up to 25 characters, must be given), `Seats` (a whole number) and `BoughtOn` (a date). Write the command that makes the table. [2] *(E · 11.4)*

??? success "Answer"

    ```sql
    CREATE TABLE BUS (
      BusNo CHAR(4) PRIMARY KEY,
      Driver VARCHAR(25) NOT NULL,
      Seats INT,
      BoughtOn DATE);
    ```

    Commas between the columns, none after the last one.

    The table that it makes:

    ```text
    +----------+-------------+------+-----+---------+-------+
    | Field    | Type        | Null | Key | Default | Extra |
    +----------+-------------+------+-----+---------+-------+
    | BusNo    | char(4)     | NO   | PRI | NULL    |       |
    | Driver   | varchar(25) | NO   |     | NULL    |       |
    | Seats    | int         | YES  |     | NULL    |       |
    | BoughtOn | date        | YES  |     | NULL    |       |
    +----------+-------------+------+-----+---------+-------+
    ```

**Q3.** A new bus, B004, is driven by Judy. The number of seats and the date are not known yet. Add it to the table `BUS(BusNo, Driver, Seats, BoughtOn)`. Give two ways. [2] *(M · 11.5)*

??? success "Answer"

    ```sql
    INSERT INTO BUS (BusNo, Driver) VALUES ('B004', 'Judy');
    ```

    ```sql
    INSERT INTO BUS VALUES ('B004', 'Judy', NULL, NULL);
    ```

    Use one of them. In the first, the columns that you leave out become NULL by themselves.

**Q4.** Add two buses to `BUS(BusNo, Driver, Seats, BoughtOn)` with **one** command: B005, Heidi, 45 seats, bought on 1 April 2026; B006, Ivan, 45 seats, bought on 9 April 2026. [2] *(E · 11.5)*

??? success "Answer"

    ```sql
    INSERT INTO BUS VALUES
      ('B005', 'Heidi', 45, '2026-04-01'),
      ('B006', 'Ivan', 45, '2026-04-09');
    ```

    A pair of brackets for each row, a comma between them; the dates in quotes, the year first.

**Q5.** The bus B002 has a new driver, Dave, and only 48 seats now. Change the table `BUS`. [2] *(M · 11.11)*

??? success "Answer"

    ```sql
    UPDATE BUS
    SET Driver = 'Dave', Seats = 48
    WHERE BusNo = 'B002';
    ```

    One `SET`, and a comma between the two changes. `SET Driver = … AND Seats = …` is a common mistake.

**Q6.** The table `GUIDE(GID, GName, Salary, Allowance)` keeps the guides of a museum. Raise by 5% the salary of the guides who get an allowance. [2] *(M · 11.9, 11.11 · Based on: CBSE sample paper 2023–24)*

??? success "Answer"

    ```sql
    UPDATE GUIDE
    SET Salary = Salary + Salary * 5 / 100
    WHERE Allowance IS NOT NULL;
    ```

    A guide without an allowance has NULL there.

    The table afterwards:

    ```text
    +-----+-------+--------+-----------+
    | GID | GName | Salary | Allowance |
    +-----+-------+--------+-----------+
    | G01 | Frank |  31500 |      2000 |
    | G02 | Grace |  26000 |      NULL |
    | G03 | Heidi |  35700 |      1500 |
    +-----+-------+--------+-----------+
    ```

**Q7.** In the table `PLUMBER(PlumberID, PlName, Phone)`, remove the plumbers whose phone number is not known. [2] *(E · 11.9, 11.11 · Based on: CBSE 2025 (supplementary))*

??? success "Answer"

    ```sql
    DELETE FROM PLUMBER
    WHERE Phone IS NULL;
    ```

    Whole rows go, so the command is `DELETE`, without a star and without column names.

**Q8.** The column `Salary` of `GUIDE` was made as `INT`. (a) Change it so that it can hold 30500.50. (b) Then change the salary of G01 to this amount. [2] *(M · 11.4, 11.11 · Based on: CBSE 2025)*

??? success "Answer"

    ```sql
    ALTER TABLE GUIDE MODIFY Salary FLOAT;
    ```

    ```sql
    UPDATE GUIDE SET Salary = 30500.50 WHERE GID = 'G01';
    ```

    (a) is work on the design, (b) on the data.

**Q9.** In `LOCKER(RollNo, LockerNo, Floor1)`, `RollNo` is the primary key. The school wants `LockerNo` to be the primary key. Write the commands. [2] *(M · 11.4)*

??? success "Answer"

    ```sql
    ALTER TABLE LOCKER DROP PRIMARY KEY;
    ```

    ```sql
    ALTER TABLE LOCKER ADD PRIMARY KEY (LockerNo);
    ```

    First the old key goes: a table can have only one. MySQL refuses the second command if `LockerNo` has a NULL or a repeated value.

**Q10.** The table `OLDSTOCK` has the columns `ItemNo`, `ItemName` and `Remark`. Write a command to (a) remove all its rows and keep the table; (b) remove the column `Remark`; (c) remove the table. [3] *(M · 11.4, 11.11)*

??? success "Answer"

    ```sql
    DELETE FROM OLDSTOCK;
    ```

    ```sql
    ALTER TABLE OLDSTOCK DROP Remark;
    ```

    ```sql
    DROP TABLE OLDSTOCK;
    ```

    Three commands for three kinds of removing: rows, a column, a table.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
