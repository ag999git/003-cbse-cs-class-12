# Online for 11.2: data types and constraints

*Chapter 11 · section 11.2. First watch what `CHAR` and `VARCHAR` do with a word; then choose the types and rules for fifteen columns.*

## See it: a word in CHAR(10) and VARCHAR(10)

Type a word. The boxes show the places it takes in each type.

<div class="c11box" id="c11-char" data-n="10">
<noscript>This part needs JavaScript. The picture below shows the same for one word.</noscript>
</div>

![The city Pune in CHAR(10) and in VARCHAR(10)](../../assets/images/ch11/c11-char-varchar-v1.png){ width="680" }

*Figure 11.3 of the book, larger.*

**What to try**

1. A short word such as `Pune`. How many places stay empty in `CHAR(10)`?
2. A word of exactly ten letters, such as `Chandigarh`. Now both types take the same.
3. A longer word, such as `Visakhapatnam`. Both refuse it.
4. Two words, such as `New Delhi`. The space between them counts too.

## Practice: type and constraints

Fifteen columns. For each, write the name, the type and the constraints it needs, as you would write them inside `CREATE TABLE`. Read every word: "must be given", "no two" and "need not" decide.

### A school: the table STUDENT

**1.** The admission number, always five characters, such as `A1042`. It finds one student.

??? success "Answer"

    ```sql
    AdmNo CHAR(5) PRIMARY KEY
    ```

    All values have the same length: `CHAR`. It finds the row, so it is the primary key, and `NOT NULL UNIQUE` need not be written.

**2.** The student's name. It must be given.

??? success "Answer"

    ```sql
    SName VARCHAR(30) NOT NULL
    ```

    Names have different lengths. No `UNIQUE`: two students may have the same name.

**3.** The date of birth. It must be given.

??? success "Answer"

    ```sql
    DOB DATE NOT NULL
    ```

    A date is not a text: with `DATE`, MySQL refuses a day that does not exist, such as 31 February.

**4.** The percentage in the last examination, such as 82.5. A new student may have none.

??? success "Answer"

    ```sql
    Percentage FLOAT
    ```

    There is a decimal point. No constraint: a missing percentage is NULL, not 0.

**5.** The mobile number of a parent, ten digits. It must be given. Brothers and sisters may have the same.

??? success "Answer"

    ```sql
    Mobile CHAR(10) NOT NULL
    ```

    You never calculate with it, so it is a text of fixed length. **No `UNIQUE`:** a sister could not be entered.

**The whole table.** Put the five columns together:

??? success "The command, and what DESCRIBE shows"

    ```sql
    CREATE TABLE STUDENT (
      AdmNo CHAR(5) PRIMARY KEY,
      SName VARCHAR(30) NOT NULL,
      DOB DATE NOT NULL,
      Percentage FLOAT,
      Mobile CHAR(10) NOT NULL);
    ```

    ```text
    +------------+-------------+------+-----+---------+-------+
    | Field      | Type        | Null | Key | Default | Extra |
    +------------+-------------+------+-----+---------+-------+
    | AdmNo      | char(5)     | NO   | PRI | NULL    |       |
    | SName      | varchar(30) | NO   |     | NULL    |       |
    | DOB        | date        | NO   |     | NULL    |       |
    | Percentage | float       | YES  |     | NULL    |       |
    | Mobile     | char(10)    | NO   |     | NULL    |       |
    +------------+-------------+------+-----+---------+-------+
    ```

    Look at the columns `Null` and `Key`: they show the constraints you chose.

### A clinic: the table VISIT

**6.** The number of the visit: 1, 2, 3 and so on. It finds one visit.

??? success "Answer"

    ```sql
    VisitNo INT PRIMARY KEY
    ```

    A whole number that finds the row.

**7.** The blood group, such as `O+` or `AB-`. It may not be known.

??? success "Answer"

    ```sql
    BloodGroup VARCHAR(3)
    ```

    Two or three characters: the lengths differ. NULL means "not known".

**8.** The temperature, such as 98.6. The nurse must always write it down.

??? success "Answer"

    ```sql
    Temperature FLOAT NOT NULL
    ```

    A decimal point, and it must be given.

**9.** The doctor's remarks, at most 100 characters. Often there are none.

??? success "Answer"

    ```sql
    Remarks VARCHAR(100)
    ```

    `CHAR(100)` would fill every short remark up to 100 places.

**10.** The receipt number, exactly 8 letters and digits. Every visit gets one, and no two are the same. `VisitNo` is the primary key already.

??? success "Answer"

    ```sql
    ReceiptNo CHAR(8) NOT NULL UNIQUE
    ```

    It is a candidate key too, but a table has only one primary key. For the other one write both constraints.

**The whole table.** Put the five columns together:

??? success "The command, and what DESCRIBE shows"

    ```sql
    CREATE TABLE VISIT (
      VisitNo INT PRIMARY KEY,
      BloodGroup VARCHAR(3),
      Temperature FLOAT NOT NULL,
      Remarks VARCHAR(100),
      ReceiptNo CHAR(8) NOT NULL UNIQUE);
    ```

    ```text
    +-------------+--------------+------+-----+---------+-------+
    | Field       | Type         | Null | Key | Default | Extra |
    +-------------+--------------+------+-----+---------+-------+
    | VisitNo     | int          | NO   | PRI | NULL    |       |
    | BloodGroup  | varchar(3)   | YES  |     | NULL    |       |
    | Temperature | float        | NO   |     | NULL    |       |
    | Remarks     | varchar(100) | YES  |     | NULL    |       |
    | ReceiptNo   | char(8)      | NO   | UNI | NULL    |       |
    +-------------+--------------+------+-----+---------+-------+
    ```

    Look at the columns `Null` and `Key`: they show the constraints you chose.

### A railway: the table TICKET

**11.** The PNR, exactly ten digits. It finds one ticket.

??? success "Answer"

    ```sql
    PNR CHAR(10) PRIMARY KEY
    ```

    It looks like a number, but nobody adds PNRs, and a zero at the start would be lost in a number.

**12.** The train number, always five digits, such as `02951`. It must be given, and many tickets have the same one.

??? success "Answer"

    ```sql
    TrainNo CHAR(5) NOT NULL
    ```

    As an `INT`, `02951` would become 2951. Many tickets are for one train: no `UNIQUE`.

**13.** The date of the journey. It must be given.

??? success "Answer"

    ```sql
    JDate DATE NOT NULL
    ```

    With `DATE` the tickets can be compared and sorted by day.

**14.** The number of passengers on the ticket. It must be given.

??? success "Answer"

    ```sql
    Passengers INT NOT NULL
    ```

    A whole number, and the railway adds these numbers up.

**15.** The e-mail address, at most 40 characters. It need not be given, but one address may stand on only one ticket.

??? success "Answer"

    ```sql
    Email VARCHAR(40) UNIQUE
    ```

    `UNIQUE` without `NOT NULL`: several tickets without an address are allowed, two with the same address are not.

**The whole table.** Put the five columns together:

??? success "The command, and what DESCRIBE shows"

    ```sql
    CREATE TABLE TICKET (
      PNR CHAR(10) PRIMARY KEY,
      TrainNo CHAR(5) NOT NULL,
      JDate DATE NOT NULL,
      Passengers INT NOT NULL,
      Email VARCHAR(40) UNIQUE);
    ```

    ```text
    +------------+-------------+------+-----+---------+-------+
    | Field      | Type        | Null | Key | Default | Extra |
    +------------+-------------+------+-----+---------+-------+
    | PNR        | char(10)    | NO   | PRI | NULL    |       |
    | TrainNo    | char(5)     | NO   |     | NULL    |       |
    | JDate      | date        | NO   |     | NULL    |       |
    | Passengers | int         | NO   |     | NULL    |       |
    | Email      | varchar(40) | YES  | UNI | NULL    |       |
    +------------+-------------+------+-----+---------+-------+
    ```

    Look at the columns `Null` and `Key`: they show the constraints you chose.

**A length is your choice.** `VARCHAR(30)` or `VARCHAR(40)` for a name are both right. A `CHAR` must have exactly the length of its values.

<script src="../../../assets/javascripts/ch11-see.js"></script>

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
