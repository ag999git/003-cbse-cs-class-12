# Model paper 3

*Model papers · Model paper 3, online only: the whole paper, set in a phone shop and its service centre, with the answer of each question folded under it, the paper as a PDF, and the files and tables its questions use.*

**How to use it.** Download the paper as a PDF ([model-paper-3.pdf](../assets/model-papers/model-paper-3.pdf){ download="model-paper-3.pdf" }, the paper and then its marking scheme, in the look of the book) and write it in three hours, as in the examination, without the book. Or write it from this page, with every answer closed. Then run your programs on the files and your queries on the tables at the end of this page, and only then open the answers and mark your paper.

*Computer Science (083), Class XII. Time allowed: 3 hours. Maximum marks: 70. In the pattern of the CBSE sample question paper 2026–27.*

| Section | Questions | Marks | Unit 1: Python | Unit 2: Networks | Unit 3: Databases |
|:-:|:-:|:-:|:-:|:-:|:-:|
| A | 1–21 | 21 × 1 = 21 | 12 | 3 | 6 |
| B | 22–28 | 7 × 2 = 14 | 10 | 2 | 2 |
| C | 29–31 | 3 × 3 = 9 | 9 | 0 | 0 |
| D | 32–35 | 4 × 4 = 16 | 4 | 0 | 12 |
| E | 36–37 | 2 × 5 = 10 | 5 | 5 | 0 |
| **All** | **37** | **70** | **40** | **10** | **20** |

**General instructions.**

- The paper has 37 questions, all compulsory. Some have an internal choice: attempt only one of the choices.
- All programming questions are to be answered using Python only. In a multiple-choice question, write the text of the correct answer as well as its letter.
- The answer of each question is folded under it, from the marking scheme: write the paper in three hours first, then open the answers and mark it.

## Section A (21 × 1 = 21 marks)

**1.** State True or False: the value of `7 / 7` is of type `int`. [1]

??? success "Show the answer"

    **Answer:** False. *Why:* `/` always gives a float: `7 / 7` is `1.0`. `7 // 7` is the int 1.

**2.** What is the value of `2 ** 3 ** 2 + -7 // 2`? [1]

(a) 508 (b) 60 (c) 509 (d) 61

??? success "Show the answer"

    **Answer:** (a) 508. *Why:* `**` works from the right: `3 ** 2` = 9, `2 ** 9` = 512; `-7 // 2` = −4 (down to the next whole number).

**3.** What does this code print? [1]

```python
model = "Nova-X14-5G"
parts = model.split("-")
print("/".join(parts[1:]), len(parts))
```

(a) `X14/5G 3` (b) `X14-5G 3` (c) `/X14/5G 3` (d) `X14/5G 2`

??? success "Show the answer"

    **Answer:** (a) `X14/5G 3`. *Why:* `split("-")` gives three parts; `join()` puts `/` between the last two.

**4.** What does this code print? [1]

```python
prices = [15999, 8999, 12499]
cheap = prices.sort()
print(cheap, sorted(prices, reverse=True)[0])
```

(a) `None 15999` (b) `[8999, 12499, 15999] 15999` (c) `None 8999` (d) an error

??? success "Show the answer"

    **Answer:** (a) `None 15999`. *Why:* `sort()` changes the list and returns `None`; `sorted()` returns a new list.

**5.** Which of these is a tuple of one item? [1]

(a) `(5)` (b) `(5,)` (c) `[5]` (d) `{5}`

??? success "Show the answer"

    **Answer:** (b) `(5,)`. *Why:* The comma makes the tuple; `(5)` is the number 5.

**6.** What does this code print? [1]

```python
repairs = {"R1": "Screen", "R2": "Battery", "R3": "Charger"}
part = repairs.pop("R2")
del repairs["R1"]
print(part, len(repairs))
```

(a) `Battery 1` (b) `R2 1` (c) `Battery 2` (d) `Screen 1`

??? success "Show the answer"

    **Answer:** (a) `Battery 1`. *Why:* `pop()` returns the value of `"R2"`; after `del`, one key is left.

**7.** What does this code print? [1]

```python
for i in range(1, 6, 2):
    for j in range(i, 0, -2):
        print(j, end="")
    print(end=" ")
```

(a) `1 31 531` (b) `1 3 5` (c) `135 31 1` (d) `1 13 135`

??? success "Show the answer"

    **Answer:** (a) `1 31 531`. *Why:* For `i` = 1, 3, 5, `j` counts down from `i` by 2.

**8.** After `import statistics`, what do `statistics.mode([4, 5, 4, 3, 5, 4])` and `statistics.median([3, 9, 5, 7])` give? [1]

(a) 4 and 6.0 (b) 4 and 7 (c) 5 and 6.0 (d) 4 and 5

??? success "Show the answer"

    **Answer:** (a) 4 and 6.0. *Why:* 4 occurs most often; the median of 3, 5, 7, 9 is the mean of 5 and 7.

**9.** A program has the function `def tax(amount, rate):`. Which statement calls it correctly? [1]

(a) `tax 1000, 18` (b) `tax(1000, 18)` (c) `def tax(1000, 18)` (d) `tax[1000, 18]`

??? success "Show the answer"

    **Answer:** (b) `tax(1000, 18)`. *Why:* A call is the name with its arguments in round brackets; `def` only defines.

**10.** Which of these paths is absolute? [1]

(a) `r"data\stock.txt"` (b) `r"..\stock.txt"` (c) `r"C:\Shop\data\stock.txt"` (d) `"stock.txt"`

??? success "Show the answer"

    **Answer:** (c) `r"C:\Shop\data\stock.txt"`. *Why:* It starts at the drive; the others start at the working folder.

**11.** Which mode opens a binary file to add records at its end, keeping those already in it? [1]

(a) `"wb"` (b) `"rb"` (c) `"ab"` (d) `"a"`

??? success "Show the answer"

    **Answer:** (c) `"ab"`. *Why:* `"wb"` empties the file first; `"a"` is for a text file.

**12.** A shop keeps a customer's phone number in three files, and changes it in one of them only. The copies now disagree. This shows: [1]

(a) redundancy, and then inconsistency (b) a missing primary key (c) a foreign key (d) a NULL value

??? success "Show the answer"

    **Answer:** (a) redundancy, and then inconsistency. *Why:* The same data in three places is redundancy; copies that disagree are inconsistency.

**13.** In `CUSTOMER(CustID, Name, Mobile, City)`, `CustID` and `Mobile` are different for every customer; names and cities repeat. The candidate keys are: [1]

(a) `CustID` only (b) `CustID` and `Mobile` (c) `Name` and `City` (d) all four columns

??? success "Show the answer"

    **Answer:** (b) `CustID` and `Mobile`. *Why:* Each column can tell every row from the others.

**14.** Which command shows the columns of a table, with their types? [1]

(a) `SHOW TABLES` (b) `DESCRIBE` (c) `SELECT *` (d) `USE`

??? success "Show the answer"

    **Answer:** (b) `DESCRIBE`. *Why:* `SHOW TABLES` lists the tables; `SELECT *` shows the rows.

**15.** What does `SELECT Type, COUNT(*) FROM PHONE GROUP BY Type HAVING COUNT(*) > 2;` give on the table `PHONE` of Question 32? [1]

(a) `Smart 4` (b) `Smart 4`, `Basic 2` and `Tablet 2` (c) `Basic 2` and `Tablet 2` (d) no row

??? success "Show the answer"

    **Answer:** (a) `Smart 4`. *Why:* Only `Smart` has more than two rows.

**16.** `PHONE` (Question 32) has 6 columns and 8 rows; `SERVICE` (Question 34) has 5 columns and 5 rows. The degree and cardinality of their cartesian product are: [1]

(a) 11 and 40 (b) 30 and 13 (c) 11 and 13 (d) 30 and 40

??? success "Show the answer"

    **Answer:** (a) 11 and 40. *Why:* Columns add up, 6 + 5; rows multiply, 8 × 5.

**17.** Which of these is a valid IP address? [1]

(a) `192.168.1.256` (b) `172.16.300.1` (c) `10.0.25.7` (d) `192.168.1`

??? success "Show the answer"

    **Answer:** (c) `10.0.25.7`. *Why:* Four numbers, each from 0 to 255.

**18.** A smartwatch sends your steps to your phone by Bluetooth. This network is a: [1]

(a) PAN (b) LAN (c) MAN (d) WAN

??? success "Show the answer"

    **Answer:** (a) PAN. *Why:* A personal area network: a few metres, around one person.

!!! tip "Exam Byte"

    **Name the network by its distance.** Around one person, a few metres: a PAN. One building or campus: a LAN. A city: a MAN. A country or the world: a WAN. The kind of link, Bluetooth or cable, does not decide it.

**19.** Fill in the blank: a sender, a receiver, a message and a medium are not enough to communicate; the fifth component of data communication, the ____________, says how the message is sent and read. [1]

*Questions 20 and 21 are Assertion (A) and Reason (R) questions. Choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.*

??? success "Show the answer"

    **Answer:** protocol. *Why:* The others are the sender, the receiver, the message and the medium.

**20.** **A:** `count` is a global variable. A function whose lines are `global count` and `count = count + 1` adds 1 to it each time it is called. **R:** `global` tells Python that the name in the function is the global variable. [1]

??? success "Show the answer"

    **Answer:** (a). *Why:* Without `global`, `count = count + 1` would stop with `UnboundLocalError`.

**21.** **A:** After `DELETE FROM SERVICE;` the table `SERVICE` is still there, with no rows. **R:** `DELETE` removes rows; `DROP TABLE` removes the table. [1]

??? success "Show the answer"

    **Answer:** (a). *Why:* `DELETE` without `WHERE` removes every row and keeps the table.

    !!! tip "Exam Byte"

        **An assertion and reason answer is (a) only when R explains A.** Ask "A, because R?" If both are true but the "because" does not hold, the answer is (b).

## Section B (7 × 2 = 14 marks)

**22.** A. Differentiate between a function that returns a value and one that only prints it, with an example. [2]

OR

B. Differentiate between a syntax error and a logical error, with an example of each.

??? success "Show the answer"

    A. A function that **returns** a value gives it back to the line that called it, which can keep it or use it in an expression; a function that only **prints** shows the value and returns `None`. *(1 mark)*

    An example, and its run *(1 mark)*:

    ```python linenums="1"
    def gst_return(price):
        return price * 18 // 100

    def gst_print(price):
        print(price * 18 // 100)

    x = gst_return(1000)
    y = gst_print(1000)
    print(x, y)
    ```

    ```text title="Output"
    180
    180 None
    ```

    B. A **syntax error** breaks the rules of Python, so the program does not start: `if price > 500` without its colon. A **logical error** lets the program run but gives a wrong answer: `average = m1 + m2 / 2` divides only `m2` by 2, so marks 80 and 60 give 110.0, not 70.0; the line should be `average = (m1 + m2) / 2`. *(1 mark each, with its example)*

**23.** The program below should count the phones priced 10000 or more. Rewrite it after removing all the errors, and underline each correction. [2]

```python linenums="1"
count = 0
prices = [12999, 8999 15499, 6999]
for p in prices
    if p >= 10000:
        count = count + 1
print("Phones of 10000 or more: " + count)
Print("Done")
```

??? success "Show the answer"

    *(½ mark for each correction)* The corrected program:

    ```python title="count.py" linenums="1"
    count = 0
    prices = [12999, 8999, 15499, 6999]                 # the comma
    for p in prices:                                    # the colon
        if p >= 10000:
            count = count + 1
    print("Phones of 10000 or more: " + str(count))     # str()
    print("Done")                                       # print, not Print
    ```

    It prints `Phones of 10000 or more: 2` and then `Done`.

**24.** A. `prices = [8999, 12499, 6999, 12499]`. Write statements: (I) to insert 15999 at position 1, and to show how many times 12499 occurs; (II) to reverse the list, and to show its first two items with a slice. [2]

OR

B. `stock = {"Nova X14": 5, "Pixie 2": 12, "Comet 5G": 0}`. Write statements: (I) to show the keys as a list, and the total of the values; (II) to show the stock of `"Aero Tab 8"` with `get()`, or 0 if it is not there.

??? success "Show the answer"

    A. (I) `prices.insert(1, 15999)` and `print(prices.count(12499))`, which shows 2. (II) `prices.reverse()` and `print(prices[:2])`, which shows `[12499, 6999]`. *(1 mark each)*

    B. (I) `print(list(stock.keys()), sum(stock.values()))`, which shows `['Nova X14', 'Pixie 2', 'Comet 5G'] 17`. (II) `print(stock.get("Aero Tab 8", 0))`, which shows 0. *(1 mark each)*

**25.** A. Which of the outputs (i) to (iv) can this program give? Also write the least and the greatest values that `n` can take. [2]

```python linenums="1"
import random
code = "SERVICE"
n = random.randint(2, 4)
for i in range(n):
    print(code[i], end="")
```

(i) `SE` (ii) `SERV` (iii) `ERV` (iv) `SERVI`

OR

B. Which of the outputs (i) to (iv) can this program give? Also write the least and the greatest values that `i` can take.

```python linenums="1"
import random
ram = (2, 4, 6, 8, 12)
i = random.randrange(1, 5, 2)
print(ram[i], ram[i - 1])
```

(i) `4 2` (ii) `6 4` (iii) `8 6` (iv) `12 8`

??? success "Show the answer"

    A. (i) and (ii). `n` is 2, 3 or 4, and the loop prints the first `n` letters: `SE`, `SER` or `SERV`. Least 2, greatest 4. *(1 mark for the outputs, ½ for each value)*

    B. (i) and (iii). `randrange(1, 5, 2)` gives 1 or 3: least 1, greatest 3. *(1 mark for the outputs, ½ for each value)*

**26.** Write the output of this program. [2]

```python linenums="1"
discount = 10

def price_after(price, extra=5):
    global discount
    discount = discount + extra
    return price - price * discount // 100

print(price_after(1000))
print(price_after(2000, 0), discount)
print(price_after(500, 15))
```

??? success "Show the answer"

    *(½ mark for each value)* The output:

    ```text title="Output"
    850
    1700 15
    350
    ```

    `discount` is global, so every call adds to it: 15, then 15 again (`extra` is 0), then 30. In the second line `discount` is read after the call has run.

**27.** A. The table `SPARE(PartNo, PName, Colour, Price)` was made without a primary key. Write SQL commands: (I) to make `PartNo` its primary key; (II) to remove its column `Colour`, and then to remove the table itself. [2]

OR

B. Differentiate between the data types `CHAR` and `VARCHAR`, with an example.

??? success "Show the answer"

    A. *(1 mark each)* The commands:

    ```sql
    ALTER TABLE SPARE ADD PRIMARY KEY (PartNo);
    ALTER TABLE SPARE DROP COLUMN Colour;
    DROP TABLE SPARE;
    ```

    B. `CHAR(n)` keeps every value at exactly `n` characters, filling the rest with spaces: for codes of one length, such as `PhoneID CHAR(4)`. `VARCHAR(n)` keeps only the characters given, up to `n`: for names, such as `Model VARCHAR(20)`. *(1 mark for the difference, 1 for the example)*

**28.** A. Expand and explain: (I) SMTP (II) VoIP. [2]

OR

B. Give two differences between HTML and XML.

??? success "Show the answer"

    A. (I) **SMTP, Simple Mail Transfer Protocol:** it sends e-mail, from the sender's computer to the mail server and on to the receiver's mail server. (II) **VoIP, Voice over Internet Protocol:** it carries phone calls over the Internet, the voice cut into packets like any other data. *(½ for each expansion, ½ for each explanation)*

    B. **HTML** (HyperText Markup Language) is the language in which web pages are written, to **display** data, with **fixed** tags such as `<p>`. **XML** (eXtensible Markup Language) is used to **store and transport** data, with tags the writer makes up, such as `<price>`. *(1 mark for each difference)*

## Section C (3 × 3 = 9 marks)

**29.** A. Write a function `find_word(word)` that reads the text file `Jobs.txt` with `readline()` in a loop, displays the lines in which `word` occurs as a word, in capital or small letters, and then the number of such lines. [3]

OR

B. Write a function `skip_first(n)` that displays the text of `Jobs.txt` without its first `n` characters, using `seek()`.

??? success "Show the answer"

    A. *(½ the header, ½ opening the file, 1 the loop with `readline()`, ½ the test, ½ the count)* The function, and a run:

    ```python title="jobs.py" linenums="1"
    def find_word(word):
        count = 0
        with open("Jobs.txt", "r") as f:
            line = f.readline()
            while line != "":
                if word.lower() in line.lower().split():
                    print(line, end="")
                    count += 1
                line = f.readline()
        print("Lines:", count)
    ```

    ```text title="Jobs.txt"
    Screen cracked, the screen must go
    Battery drains fast
    New screen guard fitted
    Charging port is loose
    ```

    ```python linenums="1"
    from jobs import find_word
    find_word("screen")
    ```

    ```text title="Output"
    Screen cracked, the screen must go
    New screen guard fitted
    Lines: 2
    ```

    B. *(½ the header, ½ opening the file, 1 `seek(n)`, 1 reading and displaying the rest)* The function, and a run on the same file:

    ```python title="skip.py" linenums="1"
    def skip_first(n):
        with open("Jobs.txt", "r") as f:
            f.seek(n)
            print(f.read(), end="")
    ```

    ```python linenums="1"
    from skip import skip_first
    skip_first(15)
    ```

    ```text title="Output"
     the screen must go
    Battery drains fast
    New screen guard fitted
    Charging port is loose
    ```

**30.** The list `customers` holds the names of the customers waiting at a service centre, such as `["Isha", "Rohan", "Arjun", "Meera", "Uday", "Kabir"]`. Write two functions: [3]

- `push_vowel(names, stack)`, which pushes onto the list `stack` every name that starts with a vowel;
- `pop_name(stack)`, which pops and returns the top name, or displays `Underflow` and returns `None` when the stack is empty.

For the list above, four calls of `pop_name()` return `Uday`, `Arjun` and `Isha`, and then display `Underflow`.

??? success "Show the answer"

    *(1½ marks for each function)* The functions, and a run:

    ```python title="waiting.py" linenums="1"
    def push_vowel(names, stack):
        for name in names:
            if name[0] in "AEIOUaeiou":
                stack.append(name)

    def pop_name(stack):
        if len(stack) == 0:
            print("Underflow")
            return None
        return stack.pop()
    ```

    !!! tip "Exam Byte"

        **Underflow:** test for an empty stack before `pop()`, or the program stops with `IndexError`.

    ```python linenums="1"
    from waiting import push_vowel, pop_name
    customers = ["Isha", "Rohan", "Arjun",
                 "Meera", "Uday", "Kabir"]
    stack = []
    push_vowel(customers, stack)
    for k in range(4):
        print(pop_name(stack))
    ```

    ```text title="Output"
    Uday
    Arjun
    Isha
    Underflow
    None
    ```

**31.** A. Write the output of this program. [3]

```python linenums="1"
def per_unit(costs, units):
    for c in costs:
        try:
            print(c // units, end=" ")
            units = units - 1
        except ZeroDivisionError:
            print("zero", end=" ")
        finally:
            print("|", end=" ")
    print()

per_unit([600, 300, 90], 2)
per_unit([45, 20], 3)
```

OR

B. Write a function `share()` that reads a bill amount and a number of people from the user, and displays each person's share. If the user types something that is not a whole number, it displays `Type whole numbers only`; if the number of people is 0, it displays `People cannot be 0`.

??? success "Show the answer"

    A. *(1½ marks for each line)* The output:

    ```text title="Output"
    300 | 300 | zero |
    15 | 10 |
    ```

    Each `print()` inside the function ends with a space, and the `print()` at the end of the loop ends the line. When `units` is 0, `//` raises `ZeroDivisionError`; `finally` prints `|` every time, after the error too.

    B. *(½ the header, ½ reading the two numbers, ½ the share, ½ each of the two `except` blocks, ½ the messages)* The function, and a run:

    ```python title="share.py" linenums="1"
    def share():
        try:
            bill = int(input("Bill: "))
            people = int(input("People: "))
            print("Each pays", bill / people)
        except ValueError:
            print("Type whole numbers only")
        except ZeroDivisionError:
            print("People cannot be 0")
    ```

    ```python linenums="1"
    from share import share
    share()
    ```

    ```text title="Output"
    Bill: 1200
    People: 0
    People cannot be 0
    ```

## Section D (4 × 4 = 16 marks)

**32.** Consider the table `PHONE`: [4]

| PhoneID | Model | Type | Price | Stock | RAM |
|---|---|---|--:|--:|--:|
| F101 | Nova X14 | Smart | 15999 | 6 | 8 |
| F102 | Pixie 2 | Basic | 1499 | 20 | 1 |
| F103 | Aero Tab 8 | Tablet | 18999 | 3 | 6 |
| F104 | Comet 5G | Smart | 12499 | 0 | 6 |
| F105 | Nova X20 | Smart | 24999 | 4 | 12 |
| F106 | Pixie 3 | Basic | 1899 | 15 | 1 |
| F107 | Aero Tab 10 | Tablet | 27999 | 2 | 8 |
| F108 | Comet Lite | Smart | 8999 | 9 | 4 |

A. Write queries: (I) to display the details of the phones whose model contains `Tab`; (II) to display the models and prices of the phones whose type is neither `Basic` nor `Tablet`; (III) to display all the records in ascending order of type and, within a type, in descending order of price; (IV) to display the number of different RAM sizes.

OR

B. Write the output of:

- (I) `SELECT Model, Price FROM PHONE WHERE Model LIKE 'P%';`
- (II) `SELECT Type, SUM(Stock) FROM PHONE GROUP BY Type;`
- (III) `SELECT COUNT(DISTINCT Type) FROM PHONE;`
- (IV) `SELECT Model FROM PHONE WHERE RAM IN (6, 8) ORDER BY Price DESC;`

??? success "Show the answer"

    A. *(1 mark for each query)* The queries:

    ```sql
    SELECT * FROM PHONE WHERE Model LIKE '%Tab%';
    SELECT Model, Price FROM PHONE
      WHERE Type NOT IN ('Basic', 'Tablet');
    SELECT * FROM PHONE ORDER BY Type ASC, Price DESC;
    SELECT COUNT(DISTINCT RAM) FROM PHONE;
    ```

    !!! tip "Exam Byte"

        **`NOT IN` and `COUNT(DISTINCT ...)`.** `Type NOT IN ('Basic', 'Tablet')` is `Type <> 'Basic' AND Type <> 'Tablet'`. `COUNT(DISTINCT RAM)` counts each RAM size once: 1, 4, 6, 8 and 12 make 5.

    B. *(1 mark for each output)* The outputs:

    ```sql
    SELECT Model, Price FROM PHONE
    WHERE Model LIKE 'P%';
    ```

    ```text title="Output"
    +---------+-------+
    | Model   | Price |
    +---------+-------+
    | Pixie 2 |  1499 |
    | Pixie 3 |  1899 |
    +---------+-------+
    ```

    ```sql
    SELECT COUNT(DISTINCT Type)
    FROM PHONE;
    ```

    ```text title="Output"
    +----------------------+
    | COUNT(DISTINCT Type) |
    +----------------------+
    |                    3 |
    +----------------------+
    ```

    ```sql
    SELECT Type, SUM(Stock)
    FROM PHONE GROUP BY Type;
    ```

    ```text title="Output"
    +--------+------------+
    | Type   | SUM(Stock) |
    +--------+------------+
    | Smart  |         19 |
    | Basic  |         35 |
    | Tablet |          5 |
    +--------+------------+
    ```

    ```sql
    SELECT Model FROM PHONE WHERE RAM
    IN (6, 8) ORDER BY Price DESC;
    ```

    ```text title="Output"
    +-------------+
    | Model       |
    +-------------+
    | Aero Tab 10 |
    | Aero Tab 8  |
    | Nova X14    |
    | Comet 5G    |
    +-------------+
    ```

**33.** The CSV file `Phones.csv` holds one phone in each row: phone ID, model and price, such as `F101,Nova X14,15999`. Write two functions: [4]

- `copy_costly(limit)`, which reads `Phones.csv` and writes the rows whose price is above `limit` into a new CSV file `Costly.csv`, replacing what was in it;
- `count_rows()`, which reads `Costly.csv` and displays the number of its rows.

??? success "Show the answer"

    *(2 marks for each function: ½ the header, ½ opening the files in the right modes, ½ the reader and the writer, ½ the test or the count)* The functions:

    ```python title="costly.py" linenums="1"
    import csv

    def copy_costly(limit):
        with open("Phones.csv", "r", newline="") as src:
            with open("Costly.csv", "w", newline="") as dst:
                w = csv.writer(dst)
                for row in csv.reader(src):
                    if int(row[2]) > limit:
                        w.writerow(row)

    def count_rows():
        with open("Costly.csv", "r", newline="") as f:
            n = len(list(csv.reader(f)))
        print("Rows:", n)
    ```

    A run on this `Phones.csv`, and the file it made:

    ```text title="Phones.csv"
    F101,Nova X14,15999
    F102,Pixie 2,1499
    F103,Aero Tab 8,18999
    F108,Comet Lite,8999
    ```

    ```python linenums="1"
    from costly import copy_costly, count_rows
    copy_costly(10000)
    count_rows()
    ```

    ```text title="Output"
    Rows: 2
    ```

    ```text title="Costly.csv after the run"
    F101,Nova X14,15999
    F103,Aero Tab 8,18999
    ```

    !!! tip "Exam Byte"

        **Two files open at once:** read one with `reader()`, write the other with `writer()`.

**34.** Consider the table `PHONE` of Question 32 and the table `SERVICE` of the repair jobs: [4]

| JobID | PhoneID | Customer | Charge | Days |
|---|---|---|--:|--:|
| J1 | F101 | Isha | 1200 | 2 |
| J2 | F104 | Rohan | 800 | 1 |
| J3 | F101 | Arjun | 2500 | 4 |
| J4 | F107 | Meera | 3000 | 5 |
| J5 | F108 | Kabir | 600 | 1 |

Write queries: (I) to display the customer, the model and the charge of every job of more than 1000, using the table aliases `P` and `S`; (II) to display the total charge of the jobs for each type of phone; (III) to increase by 10% the charge of every job that takes more than 3 days; (IV) a. to add a column `Status` of up to 10 characters to `SERVICE`, OR b. to display the natural join of `PHONE` and `SERVICE`.

??? success "Show the answer"

    *(1 mark for each query)* The queries:

    ```sql
    SELECT S.Customer, P.Model, S.Charge FROM PHONE P, SERVICE S
      WHERE P.PhoneID = S.PhoneID AND S.Charge > 1000;
    SELECT Type, SUM(Charge) FROM PHONE, SERVICE
      WHERE PHONE.PhoneID = SERVICE.PhoneID GROUP BY Type;
    UPDATE SERVICE SET Charge = Charge * 1.1 WHERE Days > 3;
    ALTER TABLE SERVICE ADD Status VARCHAR(10);
    SELECT * FROM PHONE NATURAL JOIN SERVICE;
    ```

    The last two lines are IV a and IV b.

**35.** The table `SERVICE` of Question 34 is in the MySQL database `PHONEDB`. The user is `root` and the password is `phone123`. Write a program that reads a job ID from the user and deletes that job, using `format()`; then displays how many rows were deleted, and the number of jobs left, read with `fetchone()`. [4]

??? success "Show the answer"

    *(½ importing and connecting, ½ the cursor, ½ the input, 1 the DELETE with `format()`, ½ `commit()` and `rowcount`, 1 the `COUNT(*)` and `fetchone()`)* The program:

    ```python linenums="1"
    import mysql.connector
    con = mysql.connector.connect(host="localhost", user="root",
                                  password="phone123", database="PHONEDB")
    cur = con.cursor()
    job = input("Job ID: ")
    cur.execute("DELETE FROM SERVICE WHERE JobID = '{}'".format(job))
    con.commit()
    print(cur.rowcount, "row deleted")
    cur.execute("SELECT COUNT(*) FROM SERVICE")
    row = cur.fetchone()
    print("Jobs left:", row[0])
    con.close()
    ```

## Section E (2 × 5 = 10 marks)

**36.** The binary file `Stock.dat` holds records, each a list `[PhoneID, Model, Type, Price]`, written one by one with `pickle`. [5]

(I) Write a function `count_type(t)` that returns the number of phones of the type `t` in the file. *(2 marks)*

(II) Write a function `discount(t)` that lowers the price of every phone of the type `t` to 90% of it, as a whole number, and writes the file again. *(3 marks)*

??? success "Show the answer"

    (I) *(½ the header, ½ opening in `"rb"`, ½ `load()` until `EOFError`, ½ the count)* (II) *(½ the header, 1 reading every record, ½ the change, 1 writing them all back in `"wb"`)* The functions:

    ```python title="stock.py" linenums="1"
    import pickle

    def count_type(t):
        n = 0
        with open("Stock.dat", "rb") as f:
            try:
                while True:
                    if pickle.load(f)[2] == t:
                        n += 1
            except EOFError:
                pass
        return n
    ```

    !!! tip "Exam Byte"

        **Read a pickled file to its end:** `load()` in a `while True` loop inside `try`, and `except EOFError` ends the loop. Never count the records first: the file does not know how many it holds.

    ```python title="disc.py" linenums="1"
    import pickle

    def discount(t):
        records = []
        with open("Stock.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[2] == t:
                        rec[3] = rec[3] * 90 // 100
                    records.append(rec)
            except EOFError:
                pass
        with open("Stock.dat", "wb") as f:
            for rec in records:
                pickle.dump(rec, f)
    ```

    A run: the smart phones counted, then their prices lowered:

    ```text title="Stock.dat: its records"
    ['F101', 'Nova X14', 'Smart', 15999]
    ['F102', 'Pixie 2', 'Basic', 1499]
    ['F104', 'Comet 5G', 'Smart', 12499]
    ```

    ```python linenums="1"
    from stock import count_type
    from disc import discount
    print(count_type("Smart"))
    discount("Smart")
    ```

    ```text title="Output"
    2
    ```

    ```text title="Stock.dat after the run: its records"
    ['F101', 'Nova X14', 'Smart', 14399]
    ['F102', 'Pixie 2', 'Basic', 1499]
    ['F104', 'Comet 5G', 'Smart', 11249]
    ```

    ```text title="Output"

    ```

    ```text title="Stock.dat after the run: its records"

    ```

**37.** A phone service company is setting up a network in its service centre in Shimla, in four blocks. [5]

| From | To | Distance |
|---|---|--:|
| Repair | Store | 40 m |
| Repair | Reception | 120 m |
| Repair | Admin | 70 m |
| Store | Reception | 90 m |
| Store | Admin | 60 m |
| Reception | Admin | 110 m |

| Block | Computers |
|---|--:|
| Repair | 45 |
| Store | 15 |
| Reception | 10 |
| Admin | 25 |

(I) Suggest the most suitable block for the server, with a reason. (II) Draw the best layout of cables between the blocks, and name its topology. (III) A training centre across a hill, 3 km away, must be connected, and no cable can be laid. Suggest a wireless medium. (IV) Where would you place (a) a switch and (b) a repeater? Give a reason. (V) A. Which device connects the centre's network to the telephone line of its Internet connection? OR B. What does a gateway do?

**Plan your three hours.** Read the whole paper first, choose your ORs, and keep to the times below; a section that takes longer can borrow only from the ten minutes at the end.

| Part | Questions | Marks | Minutes |
|---|:-:|:-:|:-:|
| Reading the paper | all | – | 10 |
| Section A | 1–21 | 21 | 35 |
| Section B | 22–28 | 14 | 30 |
| Section C | 29–31 | 9 | 25 |
| Section D | 32–35 | 16 | 45 |
| Section E | 36–37 | 10 | 25 |
| Checking | all | – | 10 |
| **All** | **37** | **70** | **180** |

??? success "Show the answer"

    *(1 mark for each part)* (I) **Repair**: it has the most computers (45), so most of the traffic stays inside it. (II) A **star** with Repair at the centre: cables Repair–Store (40 m), Repair–Reception (120 m) and Repair–Admin (70 m). (III) **Microwaves**, passed from tower to tower (or a satellite link): no cable can be laid. (IV) (a) A **switch** in every block, to connect its computers; (b) a **repeater** on the cable Repair–Reception, the only one longer than 100 m. (V) A. A **modem**: it changes the network's digital signals to the analog signals of the telephone line, and back. OR B. A **gateway** is the entry and exit point of a network: it can join networks that use different protocols, translating between them.

    !!! tip "Exam Byte"

        **A case study answer names the reason.** "Repair" alone may earn half a mark; "Repair, because it has the most computers" earns the mark. The distances and the counts in the question are there to be used.

!!! tip "Exam Byte"

    **A program answer is marked step by step.** Even a program that you cannot finish earns the marks of its steps: the header, the opening of the file, the loop. Write what you can, in order.

## Marking your paper

*Half marks are given step by step, as in CBSE's marking schemes; any other correct answer, or correct code that does the same, gets the same marks. Each question follows the kind of question its place has in every paper since 2024–25: Section A that of CBSE 2025, CBSE 2026 and the sample paper 2026–27; Sections B to E, "Based on: CBSE SQP 2026–27", the question of the same number.*

Mark your paper with the scheme, then fill in the table. A unit far below its share is the one to revise first: its chapters are named in the blueprint of this paper, on the book's website.

| Section | Questions | Out of | Your marks |
|:-:|:-:|:-:|:-:|
| A | 1–21 | 21 | |
| B | 22–28 | 14 | |
| C | 29–31 | 9 | |
| D | 32–35 | 16 | |
| E | 36–37 | 10 | |
| **All** | **37** | **70** | |

| Unit | Questions | Out of | Your marks |
|---|---|:-:|:-:|
| 1 · Python | 1–11, 20, 22–26, 29–31, 33, 36 | 40 | |
| 2 · Networks | 17–19, 28, 37 | 10 | |
| 3 · Databases | 12–16, 21, 27, 32, 34, 35 | 20 | |

## The kind of question in each slot

For each question: its section, its marks, its unit, the kind of question and how hard it is. An OR row is the internal choice of the question above it, for the same marks.

| Q | Section | Marks | Unit | Kind of question | Difficulty |
|:-:|:-:|:-:|---|---|---|
| 1 | A | 1 | Unit 1 · Python | True or false | Easy |
| 2 | A | 1 | Unit 1 · Python | MCQ: evaluate | Medium |
| 3 | A | 1 | Unit 1 · Python | MCQ: predict the output | Medium |
| 4 | A | 1 | Unit 1 · Python | MCQ: predict the output | Medium |
| 5 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 6 | A | 1 | Unit 1 · Python | MCQ: predict the output | Medium |
| 7 | A | 1 | Unit 1 · Python | MCQ: predict the output | Medium |
| 8 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 9 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 10 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 11 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 12 | A | 1 | Unit 3 · Databases | MCQ | Easy |
| 13 | A | 1 | Unit 3 · Databases | MCQ | Easy |
| 14 | A | 1 | Unit 3 · Databases | MCQ | Easy |
| 15 | A | 1 | Unit 3 · Databases | MCQ: predict the output | Medium |
| 16 | A | 1 | Unit 3 · Databases | MCQ | Easy |
| 17 | A | 1 | Unit 2 · Networks | MCQ | Easy |
| 18 | A | 1 | Unit 2 · Networks | MCQ | Easy |
| 19 | A | 1 | Unit 2 · Networks | Fill in the blank | Easy |
| 20 | A | 1 | Unit 1 · Python | Assertion and reason | Medium |
| 21 | A | 1 | Unit 3 · Databases | Assertion and reason | Medium |
| 22 | B | 2 | Unit 1 · Python | Differentiate | Easy |
| 22 OR |  | 2 | Unit 1 · Python | Differentiate |  |
| 23 | B | 2 | Unit 1 · Python | Correct the code | Medium |
| 24 | B | 2 | Unit 1 · Python | Write statements | Easy |
| 24 OR |  | 2 | Unit 1 · Python | Write statements |  |
| 25 | B | 2 | Unit 1 · Python | Possible outputs + values | Medium |
| 25 OR |  | 2 | Unit 1 · Python | Possible outputs + values |  |
| 26 | B | 2 | Unit 1 · Python | Predict the output | Hard |
| 27 | B | 2 | Unit 3 · Databases | Write commands | Easy |
| 27 OR |  | 2 | Unit 3 · Databases | Differentiate |  |
| 28 | B | 2 | Unit 2 · Networks | Expand and explain | Easy |
| 28 OR |  | 2 | Unit 2 · Networks | Differentiate |  |
| 29 | C | 3 | Unit 1 · Python | Write a function | Medium |
| 29 OR |  | 3 | Unit 1 · Python | Write a function |  |
| 30 | C | 3 | Unit 1 · Python | Write two functions | Medium |
| 31 | C | 3 | Unit 1 · Python | Predict the output | Hard |
| 31 OR |  | 3 | Unit 1 · Python | Write a function |  |
| 32 | D | 4 | Unit 3 · Databases | Write queries | Medium |
| 32 OR |  | 4 | Unit 3 · Databases | Predict the output |  |
| 33 | D | 4 | Unit 1 · Python | Write two functions | Medium |
| 34 | D | 4 | Unit 3 · Databases | Write queries | Medium |
| 35 | D | 4 | Unit 3 · Databases | Write a program | Hard |
| 36 | E | 5 | Unit 1 · Python | Write two functions | Hard |
| 37 | E | 5 | Unit 2 · Networks | Case: five parts | Medium |

## The files and tables of the paper

- **Question 29 (a text file)**: [Jobs.txt](../assets/model-papers/Jobs.txt){ download="Jobs.txt" }.
- **Question 33 (a CSV file)**: [Phones.csv](../assets/model-papers/Phones.csv){ download="Phones.csv" }.
- **Question 36 (a binary file of records)**: [Stock.dat](../assets/model-papers/Stock.dat){ download="Stock.dat" }, or make it yourself with [make_stock.py](../assets/model-papers/make_stock.py){ download="make_stock.py" }.

Put each file in the folder of your program before you run it. A program that changes its file changes your copy: download it again for a fresh start.

`make_stock.py`:

```python
# Makes Stock.dat, the file of Model paper 3, Question 36
import pickle

records = [['F101', 'Nova X14', 'Smart', 15999],
           ['F102', 'Pixie 2', 'Basic', 1499],
           ['F104', 'Comet 5G', 'Smart', 12499]]
with open("Stock.dat", "wb") as f:
    for rec in records:
        pickle.dump(rec, f)
print(len(records), "records written")
```

[paper-3-tables.sql](../assets/model-papers/paper-3-tables.sql){ download="paper-3-tables.sql" } makes the database `PHONEDB` with the tables of Questions 14 to 16, 32, 34 and 35: PHONE (8 rows), SERVICE (5 rows). In MySQL, `source` the file, as [MySQL: the first ten minutes](../get-started/mysql-first-ten-minutes.md) shows; run it again to undo the changes of an `UPDATE`, an `INSERT` or a `DELETE`.

[paper-3-q27.sql](../assets/model-papers/paper-3-q27.sql){ download="paper-3-q27.sql" } makes the table `SPARE` of Question 27, without its primary key, in a database of its own, so that you can try your `ALTER TABLE`.

---

*Every output on this page was made by running the code with Python 3.12 and the queries with MySQL 8.4, on these files and tables.*

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Model paper 3 (online).
