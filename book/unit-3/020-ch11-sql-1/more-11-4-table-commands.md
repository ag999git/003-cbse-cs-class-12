# Online for 11.4: table commands

*Chapter 11 · section 11.4. Four tables to make and change, and fifteen `ALTER TABLE` commands with a mistake in each.*

![The parts of CREATE TABLE](../../assets/images/ch11/c11-create-v1.png){ width="680" }

*Figure 11.4 of the book, larger: each column has a name, a type and, if needed, a constraint.*

## Practice: four tables to make and change

First write `CREATE TABLE`. Then write one command for each wish of the owner. Different lengths for `VARCHAR` are right too.

**1.** **A parcel service: PARCEL.** Each parcel has a parcel number (a whole number, which finds the parcel), the name of the receiver (must be given), its weight in kg, such as 2.5, and the date on which it was sent.

*The owner's wishes:* (a) the phone number of the receiver is needed too; (b) names of up to 50 letters must fit, and a name must still be given; (c) the weight is no longer stored.

??? success "Answer"

    **Make it**

    ```sql
    CREATE TABLE PARCEL (
      ParcelNo INT PRIMARY KEY,
      Receiver VARCHAR(30) NOT NULL,
      Weight FLOAT,
      SentOn DATE);
    ```

    **Change it**

    (a)

    ```sql
    ALTER TABLE PARCEL ADD Phone CHAR(10);
    ```

    (b)

    ```sql
    ALTER TABLE PARCEL MODIFY Receiver VARCHAR(50) NOT NULL;
    ```

    (c)

    ```sql
    ALTER TABLE PARCEL DROP Weight;
    ```

    **The table at the end:** `DESCRIBE PARCEL;`

    ```text
    +----------+-------------+------+-----+---------+-------+
    | Field    | Type        | Null | Key | Default | Extra |
    +----------+-------------+------+-----+---------+-------+
    | ParcelNo | int         | NO   | PRI | NULL    |       |
    | Receiver | varchar(50) | NO   |     | NULL    |       |
    | SentOn   | date        | YES  |     | NULL    |       |
    | Phone    | char(10)    | YES  |     | NULL    |       |
    +----------+-------------+------+-----+---------+-------+
    ```

    In (b) the words `NOT NULL` are written again. Without them the rule would be lost.

**2.** **A garden shop: PLANT.** Each plant has a code of four characters, a name (must be given), its height in whole centimetres and its price in whole rupees. The table is made **without** a primary key.

*The owner's wishes:* (a) the code shall be the primary key; (b) the colour of the flowers is needed; (c) the height shall have a decimal point.

??? success "Answer"

    **Make it**

    ```sql
    CREATE TABLE PLANT (
      PlantCode CHAR(4),
      PlantName VARCHAR(20) NOT NULL,
      Height INT,
      Price INT);
    ```

    **Change it**

    (a)

    ```sql
    ALTER TABLE PLANT ADD PRIMARY KEY (PlantCode);
    ```

    (b)

    ```sql
    ALTER TABLE PLANT ADD Colour VARCHAR(10);
    ```

    (c)

    ```sql
    ALTER TABLE PLANT MODIFY Height FLOAT;
    ```

    **The table at the end:** `DESCRIBE PLANT;`

    ```text
    +-----------+-------------+------+-----+---------+-------+
    | Field     | Type        | Null | Key | Default | Extra |
    +-----------+-------------+------+-----+---------+-------+
    | PlantCode | char(4)     | NO   | PRI | NULL    |       |
    | PlantName | varchar(20) | NO   |     | NULL    |       |
    | Height    | float       | YES  |     | NULL    |       |
    | Price     | int         | YES  |     | NULL    |       |
    | Colour    | varchar(10) | YES  |     | NULL    |       |
    +-----------+-------------+------+-----+---------+-------+
    ```

    In (a) the column stands in brackets. `DESCRIBE` now shows `PRI`, and `NO` under `Null`.

**3.** **An animal doctor: PET.** Each pet has a number (which finds it), a name (must be given), its kind, such as Dog or Parrot, and a chip number of exactly 15 digits. Many pets have no chip, but no two have the same.

*The owner's wishes:* (a) the kind must always be given; (b) the date of birth is needed; (c) the primary key is removed, because a new numbering is planned.

??? success "Answer"

    **Make it**

    ```sql
    CREATE TABLE PET (
      PetNo INT PRIMARY KEY,
      PetName VARCHAR(15) NOT NULL,
      Kind VARCHAR(10),
      ChipNo CHAR(15) UNIQUE);
    ```

    **Change it**

    (a)

    ```sql
    ALTER TABLE PET MODIFY Kind VARCHAR(10) NOT NULL;
    ```

    (b)

    ```sql
    ALTER TABLE PET ADD DOB DATE;
    ```

    (c)

    ```sql
    ALTER TABLE PET DROP PRIMARY KEY;
    ```

    **The table at the end:** `DESCRIBE PET;`

    ```text
    +---------+-------------+------+-----+---------+-------+
    | Field   | Type        | Null | Key | Default | Extra |
    +---------+-------------+------+-----+---------+-------+
    | PetNo   | int         | NO   |     | NULL    |       |
    | PetName | varchar(15) | NO   |     | NULL    |       |
    | Kind    | varchar(10) | NO   |     | NULL    |       |
    | ChipNo  | char(15)    | YES  | UNI | NULL    |       |
    | DOB     | date        | YES  |     | NULL    |       |
    +---------+-------------+------+-----+---------+-------+
    ```

    In (c) the name of the column is not written: a table has only one primary key. The column `PetNo` stays, and so does its `NO` under `Null`.

**4.** **A school that lends its halls: two tables.** `HALL`: the hall number (a whole number, finds the hall) and the number of seats (must be given). `BOOKING`: the booking number (a whole number, finds the booking), the hall number (must be given, and must be a hall that exists), the date (must be given).

*The owner's wishes:* (a) the name of the person who books is needed; (b) all of this was only a test: remove both tables.

??? success "Answer"

    **Make it**

    ```sql
    CREATE TABLE HALL (
      HallNo INT PRIMARY KEY,
      Seats INT NOT NULL);
    CREATE TABLE BOOKING (
      BookingNo INT PRIMARY KEY,
      HallNo INT NOT NULL,
      BDate DATE NOT NULL,
      FOREIGN KEY (HallNo)
        REFERENCES HALL(HallNo));
    ```

    **Change it**

    (a)

    ```sql
    ALTER TABLE BOOKING ADD BookedBy VARCHAR(20);
    ```

    (b)

    ```sql
    DROP TABLE BOOKING;
    DROP TABLE HALL;
    ```

    `HALL` is made first and removed last. While `BOOKING` points to it, MySQL refuses `DROP TABLE HALL;`.

## Practice: find the mistake in ALTER TABLE

Fifteen commands. Each has **one** mistake. The task stands before the command; find the mistake and write the command correctly. `COUPON` has the columns `Code CHAR(6)`, `Percent INT` and `Serial INT`; whether it has a primary key is said in the task.

**1.** Add a column `DOB` to `CUSTOMER`.

```sql
ALTER CUSTOMER ADD DOB DATE;
```

??? success "Answer"

    The word `TABLE` is missing.

    ```sql
    ALTER TABLE CUSTOMER ADD DOB DATE;
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'CUSTOMER ADD DOB DATE' at line 1`

**2.** Add a column `DOB` to `CUSTOMER`.

```sql
ALTER TABLE CUSTOMER ADD DOB;
```

??? success "Answer"

    The type is missing. A new column always needs one.

    ```sql
    ALTER TABLE CUSTOMER ADD DOB DATE;
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '' at line 1`

**3.** Add a column `DOB` to `CUSTOMER`.

```sql
ALTER TABLE CUSTOMER ADD DATE DOB;
```

??? success "Answer"

    First the name, then the type, as in `CREATE TABLE`.

    ```sql
    ALTER TABLE CUSTOMER ADD DOB DATE;
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'DOB' at line 1`

**4.** Remove the column `Size` from `PRODUCT`.

```sql
ALTER TABLE PRODUCT DELETE Size;
```

??? success "Answer"

    `DELETE` removes rows. A column is taken out with `DROP`.

    ```sql
    ALTER TABLE PRODUCT DROP Size;
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'DELETE Size' at line 1`

**5.** Add a column `Colour` to `PRODUCT`.

```sql
ALTER TABLE PRODUCT INSERT Colour VARCHAR(10);
```

??? success "Answer"

    `INSERT` adds rows. A column is added with `ADD`.

    ```sql
    ALTER TABLE PRODUCT ADD Colour VARCHAR(10);
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'INSERT Colour VARCHAR(10)' at line 1`

**6.** Cities of up to 25 letters must fit.

```sql
ALTER TABLE CUSTOMER UPDATE City VARCHAR(25);
```

??? success "Answer"

    `UPDATE` changes values. The type of a column is changed with `MODIFY`.

    ```sql
    ALTER TABLE CUSTOMER MODIFY City VARCHAR(25);
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'UPDATE City VARCHAR(25)' at line 1`

**7.** Cities of up to 25 letters must fit.

```sql
ALTER TABLE CUSTOMER MODIFY City 25;
```

??? success "Answer"

    The whole type is written, not only the new length.

    ```sql
    ALTER TABLE CUSTOMER MODIFY City VARCHAR(25);
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '25' at line 1`

**8.** Add a column `Colour` to `PRODUCT`.

```sql
ALTER TABLE PRODUCT ADD Colour VARCHAR;
```

??? success "Answer"

    `VARCHAR` needs its length.

    ```sql
    ALTER TABLE PRODUCT ADD Colour VARCHAR(10);
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '' at line 1`

**9.** `COUPON` has no primary key. Make `Code` the primary key.

```sql
ALTER TABLE COUPON ADD PRIMARY KEY Code;
```

??? success "Answer"

    The column must stand in brackets.

    ```sql
    ALTER TABLE COUPON ADD PRIMARY KEY (Code);
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '' at line 1`

**10.** `COUPON` has the primary key `Code`. Remove the key.

```sql
ALTER TABLE COUPON DROP PRIMARY KEY (Code);
```

??? success "Answer"

    When the key is removed, its column is not named: there is only one key.

    ```sql
    ALTER TABLE COUPON DROP PRIMARY KEY;
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '(Code)' at line 1`

**11.** `COUPON` has the primary key `Code`. From now on `Serial` shall be the primary key.

```sql
ALTER TABLE COUPON ADD PRIMARY KEY (Serial);
```

??? success "Answer"

    A table has only one primary key. The old one must go first.

    ```sql
    ALTER TABLE COUPON DROP PRIMARY KEY;
    ALTER TABLE COUPON ADD PRIMARY KEY (Serial);
    ```

    MySQL says: `ERROR 1068 (42000): Multiple primary key defined`

**12.** Remove the column `Size` from `PRODUCT`.

```sql
ALTER TABLE PRODUCT DROP COLUMN Size VARCHAR(3);
```

??? success "Answer"

    To remove a column its name is enough. The word `COLUMN` is allowed.

    ```sql
    ALTER TABLE PRODUCT DROP COLUMN Size;
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'VARCHAR(3)' at line 1`

**13.** Add a column `Colour` to `PRODUCT`.

```sql
ALTER TABLE PRODUCT ADD 'Colour' VARCHAR(10);
```

??? success "Answer"

    Quotes are for values. The names of columns and tables have none.

    ```sql
    ALTER TABLE PRODUCT ADD Colour VARCHAR(10);
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ''Colour' VARCHAR(10)' at line 1`

**14.** Add two columns to `PRODUCT`, `Weight` and `Colour`.

```sql
ALTER TABLE PRODUCT ADD Weight FLOAT, Colour VARCHAR(10);
```

??? success "Answer"

    One `ADD` does not serve two columns written like this. Two commands are always right.

    ```sql
    ALTER TABLE PRODUCT ADD Weight FLOAT;
    ALTER TABLE PRODUCT ADD Colour VARCHAR(10);
    ```

    MySQL says: `ERROR 1064 (42000): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near 'Colour VARCHAR(10)' at line 1`

**15.** Names of up to 30 letters must fit in `CUSTOMER`. A name must still be given.

```sql
ALTER TABLE CUSTOMER MODIFY Name VARCHAR(30);
```

??? success "Answer"

    **This one gives no error**, and so it is the most dangerous. But `NOT NULL` has gone: `MODIFY` writes the whole rule anew.

    ```sql
    ALTER TABLE CUSTOMER MODIFY Name VARCHAR(30) NOT NULL;
    ```

**Two sets of words to keep apart.** For **columns**: `ADD`, `MODIFY`, `DROP`, always inside `ALTER TABLE`. For **rows**: `INSERT`, `UPDATE`, `DELETE`. Commands 4, 5 and 6 mix the two sets.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
