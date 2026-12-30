# Chapter 6: Binary files and CSV files: questions

*Chapter 6 · Questions (online). 80 questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*

| Page | Questions |
| --- | :-: |
| [Multiple-choice questions](01-mcq.md) | 12 |
| [Fill in the blanks](02-fill-in.md) | 6 |
| [True or false](03-true-false.md) | 8 |
| [Assertion and reason](04-assertion-reason.md) | 6 |
| [Short-answer questions](05-short-answer.md) | 8 |
| [Predict the output](06-predict-the-output.md) | 12 |
| [Find and correct the errors](07-find-the-errors.md) | 6 |
| [Write the binary-file functions](08-write-the-binary-functions.md) | 12 |
| [Write the CSV functions](09-write-the-csv-functions.md) | 10 |
| **All** | **80** |


The ten CBSE papers of 2023–24 to 2026–27 ask 24 binary-file parts and 19 CSV parts (Table 6.10 of the book), so the two *Write the functions* pages have the most questions, each in a paper's shape with a new file and a new test. In the pages of programs the answer is folded: write yours first, then open it. Every file a question uses is shown above it, and is on the [data-files page](../data-files.md) where the book uses it.

## Change one thing

Each row changes one line of a program of the book. Say what will happen, then open the answer: the changed program was run on the book's file.

**1.** *Add customers* (the book's program). In `with open("Customers.dat", "ab") as cust_file:`, write `with open("Customers.dat", "wb") as cust_file:`.

??? success "Answer"

    ```text title="Output"
    Id: 104
    Name: Nisha
    Points: 60
    More (y/n)? n
    ```
    ```text title="Customers.dat · after the run: the records in it"
    [104, 'Nisha', 60]
    ```

    *What happened:* Only the new customer is left: `wb` emptied the file before the `dump()`.

**2.** *The reading loop* (the book's program). In `with open("Customers.dat", "rb") as cust_file:`, write `with open("Customers.dat", "r") as cust_file:`.

??? success "Answer"

    ```text title="Output and error"
    Error on line 6:
    TypeError: a bytes-like object is required, not 'str'
    ```
    *What happened:* A text file gives strings, and `pickle.load()` needs bytes.

**3.** *Count and total* (the book's program). Take out `next(reader)`.

??? success "Answer"

    ```text title="Output and error"
    Error on line 11:
    ValueError: invalid literal for int() with base 10: 'amount'
    ```
    *What happened:* The header row is read as an order, and `int("amount")` stops the program.

**4.** *Search with a test* (the book's program). Take out `found = False`.

??? success "Answer"

    ```text title="Output and error"
    Asha 250
    Meera 120
    Error on line 14:
    UnboundLocalError: cannot access local variable 'found' where it is not associated with a value
    ```
    *What happened:* The first call works: Asha and Meera pass and set `found`. In `show_above(500)` no customer passes, so `found` is never given a value, and `if not found` stops the program.

**5.** *Writing the day's orders* (the book's program). In `with open("Sales.csv", "w", newline="") as sales_file:`, write `with open("Sales.csv", "w") as sales_file:`.

??? success "Answer"

    ```text title="Output"
    Orders written
    ```
    *What happened:* The program still runs, but on Windows every row now ends with `\r\r\n` on the disk: Python turned the writer's `\n` into `\r\n` once more. Read back with `csv.reader()`, the file gives an empty list after every row: `[['order_id', 'item', 'qty', 'amount'], [], ['501', 'Kurta', '2', '1598'], [], …]`.

**6.** *Add 50 points* (the book's program). In `with open("Customers.dat", "wb") as cust_file:  # step 3: write all`, write `with open("Customers.dat", "ab") as cust_file:  # step 3: write all`.

??? success "Answer"

    ```text title="Output"
    Customer id: 102
    Points updated
    ```
    ```text title="Customers.dat · after the run: the records in it"
    [101, 'Asha', 250]
    [102, 'Ravi', 80]
    [103, 'Meera', 120]
    [101, 'Asha', 250]
    [102, 'Ravi', 130]
    [103, 'Meera', 120]
    ```

    *What happened:* The file now holds six records: the old three, then all three again with Ravi at 130.

**7.** *Copy and count* (the book's program). In `open("Gold.dat", "wb") as gold_file`, write `open("Gold.dat", "ab") as gold_file`. The program has been run once already, so `Gold.dat` holds Asha; run it again.

??? success "Answer"

    ```text title="Output"
    1 copied
    ```
    ```text title="Gold.dat · after the run: the records in it"
    [101, 'Asha', 250]
    [101, 'Asha', 250]
    ```

    *What happened:* The copy adds Asha again: `ab` keeps the first copy, so every run adds one more.

**8.** *Count and total* (the book's program). In `int(row[3])`, write `row[3]`.

??? success "Answer"

    ```text title="Output and error"
    Error on line 12:
    TypeError: unsupported operand type(s) for +: 'int' and 'str'
    ```
    *What happened:* A number and a string cannot be added: `0 + '1598'` stops the program.

**9.** *load() four times* (the book's program). Take out line 7, the fourth `load()`.

??? success "Answer"

    ```text title="Output"
    0 [101, 'Asha', 250]
    27 [102, 'Ravi', 80]
    54 [103, 'Meera', 120]
    ```
    *What happened:* Three `load()` calls for three records: the program ends without an error.

## The 90-second recall

Say the fifteen answers aloud in a minute and a half, then open the fold to check.

1. Which module writes Python objects to a binary file?
2. Which mode makes a new, empty binary file to write?
3. Which mode adds records at the end of a binary file?
4. Which mode only reads a binary file?
5. What comes first in `pickle.dump()`: the object or the file?
6. What does `pickle.load()` raise at the end of the file?
7. What do `try` and `except EOFError` make of the reads?
8. The three steps of an update?
9. Why not change a record in place?
10. What must every CSV `open()` have?
11. Which call writes one row? Which writes many?
12. What type is every field from `csv.reader()`?
13. What skips the header row?
14. When must the header not be skipped?
15. Text, CSV or binary for a table that a spreadsheet opens?

??? success "The answers"

    1. `pickle`
    2. `wb`
    3. `ab`
    4. `rb`
    5. the object
    6. `EOFError`
    7. the reading loop
    8. read all, change in the list, write all back with `wb`
    9. a record that grows or shrinks breaks the next one
    10. `newline=""`
    11. `writerow()`; `writerows()`
    12. a string
    13. `next(reader)`, once, before the loop
    14. when the file has none
    15. CSV

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
