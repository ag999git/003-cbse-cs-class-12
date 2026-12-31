# Model paper 2

*Model papers · Model paper 2, online only: the whole paper, set in an online bookshop, with the answer of each question folded under it, the paper as a PDF, and the files and tables its questions use.*

**How to use it.** Download the paper as a PDF ([model-paper-2.pdf](../assets/model-papers/model-paper-2.pdf){ download="model-paper-2.pdf" }, the paper and then its marking scheme, in the look of the book) and write it in three hours, as in the examination, without the book. Or write it from this page, with every answer closed. Then run your programs on the files and your queries on the tables at the end of this page, and only then open the answers and mark your paper.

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

**1.** State True or False: `True` is a keyword of Python, and `2nd_copy` is a valid identifier. [1]

??? success "Show the answer"

    **Answer:** False. *Why:* `True` is a keyword, but a name cannot begin with a digit: `2nd_copy` is not an identifier.

**2.** What is the value of `not 5 > 3 or 2 + 2 == 4 and 3 < 1`? [1]

(a) `True` (b) `False` (c) `1` (d) an error

??? success "Show the answer"

    **Answer:** (b) `False`. *Why:* Comparisons, then `not`, `and`, `or`: `False or (True and False)`.

**3.** What does this code print? [1]

```python
title = "the silent reader"
print(title.find("e"), title.count("e"), title.upper()[4:10])
```

(a) `2 4 SILENT` (b) `3 4 SILENT` (c) `2 3 SILEN` (d) `2 4 SILEN`

??? success "Show the answer"

    **Answer:** (a) `2 4 SILENT`. *Why:* The first `e` is at position 2; there are four; the capitals from position 4 to 9 spell `SILENT`.

**4.** `books = ["Maths", "Physics", "Hindi", "Physics"]`. Which statement leaves `books` as `["Maths", "Hindi", "Physics"]`? [1]

(a) `books.pop()` (b) `books.remove("Physics")` (c) `books.pop(2)` (d) `del books[3]`

??? success "Show the answer"

    **Answer:** (b) `books.remove("Physics")`. *Why:* It takes the first `"Physics"`; the others take the last item or `"Hindi"`.

**5.** Which of these changes the object itself, without making a new object? [1]

(a) `name = name + "!"`, where `name` is a string (b) `marks.append(90)`, where `marks` is a list (c) `t = t + (5,)`, where `t` is a tuple (d) `n = n + 1`, where `n` is an integer

??? success "Show the answer"

    **Answer:** (b) `marks.append(90)`. *Why:* A list is mutable; the other three make a new object.

**6.** What does this code print? [1]

```python
stock = {"B101": 4, "B102": 0}
stock.update({"B102": 6, "B103": 2})
for code, qty in stock.items():
    if qty > 3:
        print(code, end=" ")
```

(a) `B101 B102` (b) `B101` (c) `B101 B102 B103` (d) `B102`

??? success "Show the answer"

    **Answer:** (a) `B101 B102`. *Why:* `update()` changes `B102` to 6 and adds `B103` with 2; only 4 and 6 are above 3.

**7.** What does this code print? [1]

```python
n = 0
while n < 7:
    n += 2
    if n == 4:
        continue
    print(n, end=" ")
```

(a) `2 6 8` (b) `2 6` (c) `2 4 6` (d) `0 2 6`

??? success "Show the answer"

    **Answer:** (a) `2 6 8`. *Why:* `n` is 2, 4, 6, 8; at 4, `continue` skips `print()`.

**8.** After `import math`, which of these gives a `float`? [1]

(a) `math.ceil(4.2)` (b) `math.floor(4.8)` (c) `math.sqrt(16)` (d) `len("4.0")`

??? success "Show the answer"

    **Answer:** (c) `math.sqrt(16)`. *Why:* It gives `4.0`; `ceil()` and `floor()` give integers, and so does `len()`.

**9.** In `print(len(title), math.floor(price), discount(price))`, `discount()` is defined with `def` in the program. The three functions inside `print()` are, in order: [1]

(a) built-in, from a module, user-defined (b) from a module, built-in, user-defined (c) built-in, built-in, user-defined (d) user-defined, from a module, built-in

??? success "Show the answer"

    **Answer:** (a) built-in, from a module, user-defined. *Why:* `len()` needs no import; `floor()` comes from `math`; `discount()` is the program's own.

**10.** Which block runs whether or not an exception is raised in the `try` block? [1]

(a) `except` (b) `else` (c) `finally` (d) none of them

??? success "Show the answer"

    **Answer:** (c) `finally`. *Why:* `except` runs only on an exception, `else` only when there is none.

**11.** A text file that holds only English letters is opened with `f = open("Note.txt", "r")`, and then `f.read(5)` is run. What does `f.tell()` give now? [1]

(a) 0 (b) 4 (c) 5 (d) 6

??? success "Show the answer"

    **Answer:** (c) 5. *Why:* The pointer moves past the five letters read, one byte each.

**12.** In a table, the set of the values that a column may take is its: [1]

(a) tuple (b) domain (c) attribute (d) degree

??? success "Show the answer"

    **Answer:** (b) domain. *Why:* A tuple is a row, an attribute a column, the degree the number of columns.

**13.** Which constraint lets a column be NULL in some rows but never have the same value twice? [1]

(a) `PRIMARY KEY` (b) `NOT NULL` (c) `UNIQUE` (d) `DEFAULT`

??? success "Show the answer"

    **Answer:** (c) `UNIQUE`. *Why:* A primary key allows neither NULL nor a repeat; `NOT NULL` allows repeats.

**14.** The column `Rating` of the table `BOOK` is NULL in some rows. Which condition chooses those rows? [1]

(a) `WHERE Rating = NULL` (b) `WHERE Rating IS NULL` (c) `WHERE Rating == NULL` (d) `WHERE Rating = 'NULL'`

??? success "Show the answer"

    **Answer:** (b) `WHERE Rating IS NULL`. *Why:* Nothing is equal to NULL, not even NULL: `= NULL` chooses no row.

**15.** The column `Stars` of the table `REVIEW` has four rows: 4, 5, NULL and 3. What does `SELECT SUM(Stars), AVG(Stars) FROM REVIEW;` give? [1]

(a) 12 and 3.0000 (b) 12 and 4.0000 (c) NULL and NULL (d) 12 and NULL

??? success "Show the answer"

    **Answer:** (b) 12 and 4.0000. *Why:* Both leave out the NULL: 4 + 5 + 3 = 12, and 12 ÷ 3 = 4.

**16.** `BOOK` (Question 32) has 7 columns and `PUBLISHER` (Question 34) has 3; only `PubID` is in both. How many columns has `BOOK NATURAL JOIN PUBLISHER`? [1]

(a) 10 (b) 9 (c) 21 (d) 7

??? success "Show the answer"

    **Answer:** (b) 9. *Why:* 7 + 3 columns, with the common column `PubID` shown once.

**17.** A phone call keeps one path for the whole call; a chat message is cut into parts that may take different paths. These are: [1]

(a) circuit and packet switching (b) packet and circuit switching (c) circuit switching, both (d) packet switching, both

??? success "Show the answer"

    **Answer:** (a) circuit and packet switching. *Why:* Circuit switching reserves one path first; packet switching sends each packet by itself.

**18.** Which wireless medium does the remote of a television use? [1]

(a) radio waves (b) microwaves (c) infrared (d) optical fibre

??? success "Show the answer"

    **Answer:** (c) infrared. *Why:* It works over a short distance and does not pass through walls.

!!! tip "Exam Byte"

    **Read all four choices.** Two choices are often nearly right; the answer is the one that is right in every word. Cross out first the ones you can show are wrong.

**19.** Fill in the blank: NSFNET was built from 1986 so that ____________ everywhere in the USA could be connected. [1]

*Questions 20 and 21 are Assertion (A) and Reason (R) questions. Choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.*

??? success "Show the answer"

    **Answer:** universities. *Why:* National Science Foundation Network: faster than ARPANET.

**20.** **A:** A CSV file can be opened and read in a text editor such as Notepad. **R:** A CSV file is a text file whose values are separated by commas. [1]

??? success "Show the answer"

    **Answer:** (a). *Why:* Notepad shows text; a CSV file is plain text, so it opens there.

**21.** **A:** After `SELECT Price AS Cost FROM BOOK;` the table `BOOK` still has a column `Price` and no column `Cost`. **R:** An alias given with `AS` names a column only in the result of that query. [1]

??? success "Show the answer"

    **Answer:** (a). *Why:* `AS` gives the heading of the result; the table is not changed.

## Section B (7 × 2 = 14 marks)

**22.** A. Differentiate between a local and a global variable, with an example. [2]

OR

B. Write a function `min_max(prices)` that returns both the least and the greatest price of a list, and a statement that calls it and receives the two values in two variables.

??? success "Show the answer"

    A. A **local** variable is given its value inside a function and is known only there; a **global** variable is given its value outside every function and can be read anywhere in the program. *(1 mark)* Example: in the program below `shop` is global and `total` is local to `bill()`; `print(total)` outside the function would stop with `NameError`. *(1 mark)*

    !!! tip "Exam Byte"

        **The example earns its mark** only if it shows the difference: say which name is local and which is global, and what happens when each is used outside the function.

    ```python linenums="1"
    shop = "Book Nook"          # global

    def bill(price):
        total = price + 40      # local
        print(shop, total)

    bill(360)
    ```

    ```text title="Output"
    Book Nook 400
    ```

    B. *(1 mark the function, ½ returning both, ½ the call)* The function, and a run:

    ```python title="minmax.py" linenums="1"
    def min_max(prices):
        return min(prices), max(prices)
    ```

    ```python linenums="1"
    from minmax import min_max
    low, high = min_max([399, 249, 899, 550])
    print(low, high)
    ```

    ```text title="Output"
    249 899
    ```

    `return` gives the two values as one tuple, and `low, high = ...` unpacks it into the two names.

**23.** The function below should print the price of one copy, or `No copies` when the number of copies is 0, and then always `Done`. Rewrite it after removing all the errors, and underline each correction. [2]

```python linenums="1"
def per_copy(total, copies)
    try:
        print(total / copies)
    except ZeroDivisonError:
        print("No copies")
    Finally:
        print("Done")
per_copy(500 0)
```

??? success "Show the answer"

    *(½ mark for each correction)* The corrected function:

    ```python title="copy.py" linenums="1"
    def per_copy(total, copies):            # the colon
        try:
            print(total / copies)
        except ZeroDivisionError:           # the name spelt right
            print("No copies")
        finally:                            # finally, in small letters
            print("Done")
    per_copy(500, 0)                        # the comma
    ```

    It prints `No copies` and then `Done`.

**24.** A. `formats = ("Paperback", "Hardcover", "Paperback", "eBook")`. Write statements: (I) to show how many times `"Paperback"` occurs, and the position of `"eBook"`; (II) to make a list `fl` from `formats`, and add `"Audiobook"` at its end. [2]

OR

B. `title = "The Silent Reader"`. Write statements: (I) to make a new string in which `"Silent"` is replaced by `"Quiet"`; (II) to show the words of `title` as a list, and whether `title` ends with `"Reader"`.

??? success "Show the answer"

    A. (I) `print(formats.count("Paperback"), formats.index("eBook"))`, which shows `2 3`. (II) `fl = list(formats)` and `fl.append("Audiobook")`. *(1 mark each)*

    B. (I) `new = title.replace("Silent", "Quiet")` (II) `print(title.split(), title.endswith("Reader"))`, which shows `['The', 'Silent', 'Reader'] True`. *(1 mark each)*

!!! tip "Exam Byte"

    **Possible outputs: work out the range first.** Write down every value the random function can give, then run the program in your head once for each value. An output is possible only if one of those runs prints it exactly. The least and the greatest values are the ends of that range.

**25.** A. Which of the outputs (i) to (iv) can this program give? Also write the least and the greatest values that `k` can take. [2]

```python linenums="1"
import random
shelves = ["A", "B", "C", "D", "E"]
k = int(random.random() * 3) + 1
print(shelves[k - 1], shelves[k], sep="-")
```

(i) `A-B` (ii) `B-C` (iii) `D-E` (iv) `C-D`

OR

B. Which of the outputs (i) to (iv) can this program give? Also write the least and the greatest values that `n` can take.

```python linenums="1"
import random
code = "BOOKWORM"
n = random.randint(2, 4)
print(code[n:n + 3])
```

(i) `OKW` (ii) `BOO` (iii) `WOR` (iv) `ORM`

??? success "Show the answer"

    A. (i), (ii) and (iv). `random.random()` is from 0 up to, but not including, 1, so `int(random.random() * 3)` is 0, 1 or 2, and `k` is 1, 2 or 3: least 1, greatest 3. *(1 mark for the outputs, ½ for each value)*

    B. (i) and (iii). `n` is 2, 3 or 4, and the slices are `OKW`, `KWO` and `WOR`: least 2, greatest 4. *(1 mark for the outputs, ½ for each value)*

**26.** Write the output of this program. [2]

```python linenums="1"
def bill(price, copies=1, rate=5):
    total = price * copies
    return total - total * rate // 100

print(bill(200))
print(bill(200, 3))
print(bill(150, 2, 10), bill(99, 3))
```

??? success "Show the answer"

    *(½ mark for each value)* The output:

    ```text title="Output"
    190
    570
    270 283
    ```

    `bill(200)` uses both defaults: 200 − 10. In the last call `297 * 5 // 100` is 14, not 14.85, because `//` keeps only the whole part.

**27.** A. Consider the table `BOOK` of Question 32. Write SQL commands: (I) to add the book `B109`, `City of Kites`, priced 349, giving only these three columns; (II) to delete the book `B106`. [2]

OR

B. Differentiate between DDL and DML commands, with two commands of each.

??? success "Show the answer"

    A. *(1 mark each)* The commands:

    ```sql
    INSERT INTO BOOK (BookID, Title, Price)
      VALUES ('B109', 'City of Kites', 349);
    DELETE FROM BOOK WHERE BookID = 'B106';
    ```

    B. **DDL** (Data Definition Language) commands make or change the design of tables: `CREATE TABLE`, `ALTER TABLE`. **DML** (Data Manipulation Language) commands add, change or remove rows: `INSERT`, `UPDATE`. *(½ for each meaning, ½ for each pair of commands)*

**28.** A. Differentiate between bandwidth and data transfer rate, and give the unit of each. [2]

OR

B. Differentiate between a domain name and a URL, with an example of each.

??? success "Show the answer"

    A. **Bandwidth** is the range of frequencies that a medium can carry, the highest minus the lowest; its unit is the hertz (Hz). **Data transfer rate** is the number of bits sent in one second; its unit is bits per second (bps). *(½ for each meaning, ½ for each unit)*

    B. A **domain name** is the name of a website, such as `example.com`. A **URL** is the full address of one page or file on the web, such as `https://www.example.com/books/new.html`: it holds the domain name. *(1 mark each, with its example)*

    !!! tip "Exam Byte"

        **`writelines()` adds no line ends.** It writes each string just as it is, so a line that should end must end with `"\n"` already. `readlines()` then gives one string for each line, with its `"\n"`.

## Section C (3 × 3 = 9 marks)

**29.** A. Write a function `save_reviews(lines)` that writes the strings of the list `lines`, each ending with `"\n"`, into the text file `Reviews.txt` with `writelines()`, replacing what was in it; then reads the file with `readlines()` and displays each line with its number, and then the number of lines. [3]

OR

B. Write a function `count_char(ch)` that reads the text file `Reviews.txt` with `read()` and displays how many times the letter `ch` occurs in it, in capital or small letters.

??? success "Show the answer"

    A. *(½ the header, ½ `writelines()` in mode `"w"`, ½ `readlines()`, 1 the numbered lines, ½ the count)* The function, and a run:

    ```python title="reviews.py" linenums="1"
    def save_reviews(lines):
        with open("Reviews.txt", "w") as f:
            f.writelines(lines)
        with open("Reviews.txt", "r") as f:
            all_lines = f.readlines()
        for i in range(len(all_lines)):
            print(i + 1, all_lines[i], end="")
        print("Lines:", len(all_lines))
    ```

    ```python linenums="1"
    from reviews import save_reviews
    save_reviews(["A good read\n",
                  "Fast delivery\n",
                  "Pages were torn\n"])
    ```

    ```text title="Output"
    1 A good read
    2 Fast delivery
    3 Pages were torn
    Lines: 3
    ```

    B. *(½ the header, ½ opening the file, ½ `read()`, 1 the count in both cases, ½ displaying it)* The function:

    ```python title="chars.py" linenums="1"
    def count_char(ch):
        with open("Reviews.txt", "r") as f:
            text = f.read()
        count = text.lower().count(ch.lower())
        print(ch, "occurs", count, "times")
    ```

    A run on the file that `save_reviews()` wrote above:

    ```text title="Reviews.txt"
    A good read
    Fast delivery
    Pages were torn
    ```

    ```python linenums="1"
    from chars import count_char
    count_char("a")
    ```

    ```text title="Output"
    a occurs 4 times
    ```

    !!! tip "Exam Byte"

        **`read()` gives the whole file as one string**, with its `"\n"` characters. That is why `count()` on it counts across every line at once, and `lower()` makes the count the same for capital and small letters.

**30.** The list `orders` holds the deliveries of a day as tuples (order ID, delivery partner, number of books), such as `[("D201", "Rohan", 3), ("D202", "Isha", 1), ("D203", "Neel", 5), ("D204", "Tara", 2)]`. Write two functions: [3]

- `push_heavy(orders, stack)`, which pushes onto the list `stack` a list `[order ID, partner]` for every order of more than 2 books;
- `pop_heavy(stack)`, which pops and displays the lists one by one, and displays `Stack empty` when none is left.

For the list above, `pop_heavy()` displays `['D203', 'Neel']`, `['D201', 'Rohan']` and then `Stack empty`.

??? success "Show the answer"

    *(1½ marks for each function)* The functions, and a run:

    ```python title="deliver.py" linenums="1"
    def push_heavy(orders, stack):
        for oid, partner, books in orders:
            if books > 2:
                stack.append([oid, partner])

    def pop_heavy(stack):
        while len(stack) > 0:
            print(stack.pop())
        print("Stack empty")
    ```

    ```python linenums="1"
    from deliver import push_heavy, pop_heavy
    orders = [("D201", "Rohan", 3), ("D202", "Isha", 1),
              ("D203", "Neel", 5), ("D204", "Tara", 2)]
    stack = []
    push_heavy(orders, stack)
    pop_heavy(stack)
    ```

    ```text title="Output"
    ['D203', 'Neel']
    ['D201', 'Rohan']
    Stack empty
    ```

!!! tip "Exam Byte"

    **Test your stack on the example.** The question says what the pop function must display. Run your two functions in your head on that list: the order of the pops is the reverse of the pushes.

**31.** A. Write the output of this program. [3]

```python linenums="1"
titles = ["Gita", "Godan", "Malgudi", "Gitanjali"]
d = {}
for t in titles:
    key = t[:2]
    d[key] = d.get(key, "") + t[-1]
print(d)
print(len(d), titles[-1][::3])
```

OR

B. Write a function `word_count(text)` that returns a dictionary of each word of the string `text` and the number of times it occurs. For `"to read or not to read"` it returns `{'to': 2, 'read': 2, 'or': 1, 'not': 1}`.

??? success "Show the answer"

    A. *(1½ marks for each line)* The output:

    ```text title="Output"
    {'Gi': 'ai', 'Go': 'n', 'Ma': 'i'}
    3 Gaa
    ```

    B. *(½ the header, ½ the empty dictionary, 1½ the loop and the count, ½ returning)* The function, and a run:

    ```python title="words.py" linenums="1"
    def word_count(text):
        counts = {}
        for w in text.split():
            counts[w] = counts.get(w, 0) + 1
        return counts
    ```

    ```python linenums="1"
    from words import word_count
    print(word_count("to read or not to read"))
    ```

    ```text title="Output"
    {'to': 2, 'read': 2, 'or': 1, 'not': 1}
    ```

## Section D (4 × 4 = 16 marks)

**32.** Consider the table `BOOK`: [4]

| BookID | Title | Genre | Price | Stock | PubID | Rating |
|---|---|---|--:|--:|---|--:|
| B101 | The Silent Reader | Fiction | 399 | 12 | P01 | 4 |
| B102 | Stars Above | Science | 550 | 0 | P02 | 5 |
| B103 | Rain Songs | Poetry | 249 | 7 | P03 | NULL |
| B104 | Code for Kids | Science | 699 | 4 | P02 | 4 |
| B105 | Monsoon Tales | Fiction | 299 | 20 | P01 | 3 |
| B106 | The Lost Map | Fiction | 450 | 0 | P04 | NULL |
| B107 | Leaves of Light | Poetry | 199 | 9 | P03 | 4 |
| B108 | Planet Atlas | Science | 899 | 2 | P04 | 5 |

A. Write queries: (I) to display the number of books of each genre; (II) to display the titles and prices of the books priced from 250 to 500; (III) to display the details of the books that have no rating yet; (IV) to display the highest price, under the heading `Costliest`.

OR

B. Write the output of:

- (I) `SELECT Title, Stock FROM BOOK WHERE Genre = 'Poetry';`
- (II) `SELECT Genre, MAX(Price) FROM BOOK GROUP BY Genre;`
- (III) `SELECT COUNT(Rating) FROM BOOK WHERE Price < 500;`
- (IV) `SELECT Title FROM BOOK WHERE Price BETWEEN 300 AND 600 AND Stock > 0;`

??? success "Show the answer"

    A. *(1 mark for each query)* The queries:

    ```sql
    SELECT Genre, COUNT(*) FROM BOOK GROUP BY Genre;
    SELECT Title, Price FROM BOOK WHERE Price BETWEEN 250 AND 500;
    SELECT * FROM BOOK WHERE Rating IS NULL;
    SELECT MAX(Price) AS Costliest FROM BOOK;
    ```

    !!! tip "Exam Byte"

        **`BETWEEN` includes both ends.** `Price BETWEEN 250 AND 500` is `Price >= 250 AND Price <= 500`. A heading asked for in the question is given with `AS`; without it the heading is `MAX(Price)`.

    B. *(1 mark for each output)* The outputs:

    ```sql
    SELECT Title, Stock FROM BOOK
    WHERE Genre = 'Poetry';
    ```

    ```text title="Output"
    +-----------------+-------+
    | Title           | Stock |
    +-----------------+-------+
    | Rain Songs      |     7 |
    | Leaves of Light |     9 |
    +-----------------+-------+
    ```

    ```sql
    SELECT COUNT(Rating) FROM BOOK
    WHERE Price < 500;
    ```

    ```text title="Output"
    +---------------+
    | COUNT(Rating) |
    +---------------+
    |             3 |
    +---------------+
    ```

    ```sql
    SELECT Genre, MAX(Price)
    FROM BOOK GROUP BY Genre;
    ```

    ```text title="Output"
    +---------+------------+
    | Genre   | MAX(Price) |
    +---------+------------+
    | Fiction |        450 |
    | Science |        899 |
    | Poetry  |        249 |
    +---------+------------+
    ```

    ```sql
    SELECT Title FROM BOOK WHERE Price
    BETWEEN 300 AND 600 AND Stock > 0;
    ```

    ```text title="Output"
    +-------------------+
    | Title             |
    +-------------------+
    | The Silent Reader |
    +-------------------+
    ```

!!! tip "Exam Byte"

    **NULL is not zero.** `COUNT(column)`, `SUM()` and `AVG()` leave out the rows where the column is NULL; only `COUNT(*)` counts every row. Read the column for NULLs before you count.

**33.** Write two functions for the CSV file `Sales.csv`: [4]

- `save_sales(rows)`, which writes the header `OrderID, Book, Copies, Amount` and then all the rows of the list `rows` into `Sales.csv` with `writerows()`, replacing what was in it;
- `total_amount()`, which reads `Sales.csv`, leaves out the header, and displays the total of the column `Amount`.

??? success "Show the answer"

    *(2 marks for each function: ½ the header, ½ opening the file in the right mode, ½ the writer or the reader, ½ `writerows()` or the total)* The functions:

    ```python title="sales.py" linenums="1"
    import csv

    def save_sales(rows):
        with open("Sales.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["OrderID", "Book", "Copies", "Amount"])
            w.writerows(rows)
    ```

    ```python title="total.py" linenums="1"
    import csv

    def total_amount():
        total = 0
        with open("Sales.csv", "r", newline="") as f:
            r = csv.reader(f)
            next(r)                         # leaves out the header
            for row in r:
                total += int(row[3])
        print("Total amount:", total)
    ```

    A run: three orders written, then their total, and the file it made:

    ```python linenums="1"
    from sales import save_sales
    from total import total_amount
    save_sales([["S1", "Rain Songs", 2, 498],
                ["S2", "Planet Atlas", 1, 899],
                ["S3", "Monsoon Tales", 3, 897]])
    total_amount()
    ```

    ```text title="Output"
    Total amount: 2294
    ```

    ```text title="Sales.csv after the run"
    OrderID,Book,Copies,Amount
    S1,Rain Songs,2,498
    S2,Planet Atlas,1,899
    S3,Monsoon Tales,3,897
    ```

    !!! tip "Exam Byte"

        **`next(r)` reads the header and throws it away**, so the loop starts at the first order.

**34.** Consider the table `BOOK` of Question 32 and the table `PUBLISHER`: [4]

| PubID | PName | City |
|---|---|---|
| P01 | Lotus Press | Delhi |
| P02 | Bright Minds | Bengaluru |
| P03 | Kavya House | Kolkata |
| P04 | Globe Books | Mumbai |

Write queries: (I) to display the title of each book with the name of its publisher, using a natural join; (II) to display the number of books from each city of the publishers; (III) to display the title, genre and price of every book, in ascending order of genre and, within a genre, in descending order of price; (IV) a. to delete the books priced below 250, OR b. to remove the column `Rating` from `BOOK`.

??? success "Show the answer"

    *(1 mark for each query)* The queries:

    ```sql
    SELECT Title, PName FROM BOOK NATURAL JOIN PUBLISHER;
    SELECT City, COUNT(*) FROM BOOK NATURAL JOIN PUBLISHER GROUP BY City;
    SELECT Title, Genre, Price FROM BOOK ORDER BY Genre ASC, Price DESC;
    DELETE FROM BOOK WHERE Price < 250;
    ALTER TABLE BOOK DROP COLUMN Rating;
    ```

    The last two lines are IV a and IV b. The first two may also be written as equi-joins, with `WHERE BOOK.PubID = PUBLISHER.PubID`.

**35.** The table `BOOK` of Question 32 is in the MySQL database `BOOKDB`. The user is `root` and the password is `books123`. Write a program that reads a genre and a percentage from the user and lowers by that percentage the price of every book of that genre, using `format()`; then displays how many books were changed, and then every book of that genre, one row at a time with `fetchone()`. [4]

??? success "Show the answer"

    *(½ importing and connecting, ½ the cursor, ½ the input, 1 the UPDATE with `format()`, ½ `commit()` and `rowcount`, 1 the SELECT and `fetchone()` in a loop)* The program:

    ```python linenums="1"
    import mysql.connector
    con = mysql.connector.connect(host="localhost", user="root",
                                  password="books123", database="BOOKDB")
    cur = con.cursor()
    genre = input("Genre: ")
    pc = int(input("Percent: "))
    q = ("UPDATE BOOK SET Price = Price - Price * {} / 100"
         " WHERE Genre = '{}'")
    cur.execute(q.format(pc, genre))
    con.commit()
    print(cur.rowcount, "books changed")
    cur.execute("SELECT * FROM BOOK WHERE Genre = '{}'".format(genre))
    row = cur.fetchone()
    while row is not None:
        print(row)
        row = cur.fetchone()
    con.close()
    ```

    !!! tip "Exam Byte"

        **`rowcount` after an UPDATE** is the number of rows the command changed. Read it after `execute()`; `commit()` keeps the change, and leaves `rowcount` as it was.

## Section E (2 × 5 = 10 marks)

**36.** The binary file `Books.dat` holds records, each a dictionary such as `{"id": "B101", "title": "The Silent Reader", "price": 399}`, written one by one with `pickle`. [5]

(I) Write a function `write_books(books)` that writes every dictionary of the list `books` into `Books.dat`, replacing what was in it. *(2 marks)*

(II) Write a function `show_cheap(limit)` that displays the title and price of every book of `Books.dat` priced below `limit`, and displays `No record` if there is none. *(3 marks)*

??? success "Show the answer"

    (I) *(½ the header, ½ opening in `"wb"`, ½ the loop, ½ `dump()`)* (II) *(½ the header, 1 reading every record with `load()` until `EOFError`, ½ the test, ½ displaying, ½ the message)* The functions:

    ```python title="bookfile.py" linenums="1"
    import pickle

    def write_books(books):
        with open("Books.dat", "wb") as f:
            for b in books:
                pickle.dump(b, f)

    def show_cheap(limit):
        found = False
        with open("Books.dat", "rb") as f:
            try:
                while True:
                    b = pickle.load(f)
                    if b["price"] < limit:
                        print(b["title"], b["price"])
                        found = True
            except EOFError:
                pass
        if not found:
            print("No record")
    ```

    A run: three books written, then two searches:

    ```python linenums="1"
    from bookfile import write_books, show_cheap
    write_books([{"id": "B101", "title": "The Silent Reader", "price": 399},
                 {"id": "B103", "title": "Rain Songs", "price": 249},
                 {"id": "B107", "title": "Leaves of Light", "price": 199}])
    show_cheap(300)
    show_cheap(100)
    ```

    ```text title="Output"
    Rain Songs 249
    Leaves of Light 199
    No record
    ```

**37.** An online bookshop is setting up a network in its warehouse in Nagpur, in four blocks. [5]

| From | To | Distance |
|---|---|--:|
| Store | Packing | 60 m |
| Store | Office | 110 m |
| Store | Dispatch | 90 m |
| Packing | Office | 75 m |
| Packing | Dispatch | 140 m |
| Office | Dispatch | 85 m |

| Block | Computers |
|---|--:|
| Store | 25 |
| Packing | 40 |
| Office | 70 |
| Dispatch | 20 |

(I) Suggest the most suitable block for the server, with a reason. (II) Draw the best layout of cables between the blocks, and name its topology. (III) The bookshop's head office is in Delhi, about 1000 km away. Which type of network joins the warehouse to it? (IV) In which block should the router that connects the warehouse to the Internet be placed? Give a reason. (V) A. Which protocol is used to upload the shop's web pages to its web server? OR B. What is web hosting?

??? success "Show the answer"

    *(1 mark for each part)* (I) **Office**: it has the most computers (70), so most of the traffic stays inside it. (II) A **star** with Office at the centre: cables Office–Store (110 m), Office–Packing (75 m) and Office–Dispatch (85 m). (III) A **WAN**, wide area network: it covers a country. (IV) In the **Office**, with the server: every block's traffic to the Internet already comes there along the star. (V) A. **FTP**, File Transfer Protocol: it copies files from one computer to another. OR B. Web hosting is a service that puts a website on the Internet, on its own web servers that run day and night.

    !!! tip "Exam Byte"

        **Every part of a case study wants its reason.** "Office" alone may get half the mark; "Office, because it has the most computers" gets all of it. Give the reason in one short sentence, as the scheme does.

!!! tip "Exam Byte"

    **Keep the last ten minutes** to read your answers: a missing colon, a bracket or a `commit()` costs half a mark each time.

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
| 4 | A | 1 | Unit 1 · Python | MCQ | Easy |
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
| 16 | A | 1 | Unit 3 · Databases | MCQ | Medium |
| 17 | A | 1 | Unit 2 · Networks | MCQ | Easy |
| 18 | A | 1 | Unit 2 · Networks | MCQ | Easy |
| 19 | A | 1 | Unit 2 · Networks | Fill in the blank | Easy |
| 20 | A | 1 | Unit 1 · Python | Assertion and reason | Medium |
| 21 | A | 1 | Unit 3 · Databases | Assertion and reason | Medium |
| 22 | B | 2 | Unit 1 · Python | Differentiate | Easy |
| 22 OR |  | 2 | Unit 1 · Python | Write and explain |  |
| 23 | B | 2 | Unit 1 · Python | Correct the code | Medium |
| 24 | B | 2 | Unit 1 · Python | Write statements | Easy |
| 24 OR |  | 2 | Unit 1 · Python | Write statements |  |
| 25 | B | 2 | Unit 1 · Python | Possible outputs + values | Medium |
| 25 OR |  | 2 | Unit 1 · Python | Possible outputs + values |  |
| 26 | B | 2 | Unit 1 · Python | Predict the output | Hard |
| 27 | B | 2 | Unit 3 · Databases | Write commands | Easy |
| 27 OR |  | 2 | Unit 3 · Databases | Differentiate |  |
| 28 | B | 2 | Unit 2 · Networks | Differentiate | Easy |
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

- **Question 29 B (a text file)**: [Reviews.txt](../assets/model-papers/Reviews.txt){ download="Reviews.txt" }.

Put each file in the folder of your program before you run it. A program that changes its file changes your copy: download it again for a fresh start.

[paper-2-tables.sql](../assets/model-papers/paper-2-tables.sql){ download="paper-2-tables.sql" } makes the database `BOOKDB` with the tables of Questions 14 to 16, 27, 32, 34 and 35: PUBLISHER (4 rows), BOOK (8 rows). In MySQL, `source` the file, as [MySQL: the first ten minutes](../get-started/mysql-first-ten-minutes.md) shows; run it again to undo the changes of an `UPDATE`, an `INSERT` or a `DELETE`.

---

*Every output on this page was made by running the code with Python 3.12 and the queries with MySQL 8.4, on these files and tables.*

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Model paper 2 (online).
