# The viva bank

*Chapter 16 · 147 viva questions with spoken answers, by chapter, new to this page: none of them is one of the book's 67. Every answer that Python or MySQL can decide was checked by running it.*

**How to use it.** Read a question, and say your answer aloud, in one or two sentences, before you open *Say*. The viva is spoken: an answer you have said once comes back more easily. Chapter 16 of the book has 67 more questions, and the questions on your own file and project come first (section 16.1). All 214 are also [flashcards](flashcards.md).

| Chapter | Questions |
|---|:-:|
| [1. Python revision 1](#chapter-1-python-revision-1) | 12 |
| [2. Python revision 2](#chapter-2-python-revision-2) | 13 |
| [3. Functions](#chapter-3-functions) | 11 |
| [4. Exception handling](#chapter-4-exception-handling) | 9 |
| [5. Files and text files](#chapter-5-files-and-text-files) | 11 |
| [6. Binary files and CSV files](#chapter-6-binary-files-and-csv-files) | 10 |
| [7. Stack](#chapter-7-stack) | 9 |
| [8. Computer networks 1](#chapter-8-computer-networks-1) | 12 |
| [9. Computer networks 2](#chapter-9-computer-networks-2) | 10 |
| [10. Database concepts](#chapter-10-database-concepts) | 9 |
| [11. SQL 1](#chapter-11-sql-1) | 11 |
| [12. SQL 2](#chapter-12-sql-2) | 9 |
| [13. Python with MySQL](#chapter-13-python-with-mysql) | 9 |
| [14. The practical file and the lab test](#chapter-14-the-practical-file-and-the-lab-test) | 6 |
| [15. The project](#chapter-15-the-project) | 6 |

## Chapter 1: Python revision 1

**1.** What is a token? Name its kinds.

??? success "Say"

    The smallest unit of a program that Python understands. The kinds are keywords, identifiers, literals, operators and punctuators.

**2.** Is `print` a keyword of Python?

??? success "Say"

    No. It is the name of a built-in function. Keywords are words such as `if`, `for`, `True` and `None`, which cannot be used as names.

**3.** Which of these are valid names: `total_1`, `1total`, `my-name`?

??? success "Say"

    Only `total_1`. A name cannot start with a digit, and `-` is the minus operator, not a letter.

**4.** What type of value does `input()` give?

??? success "Say"

    Always a string, even when the user types digits. To use it as a number, convert it with `int()` or `float()`.

**5.** What do `int("12") + 3` and `"12" + "3"` give?

??? success "Say"

    `15` and `"123"`: the first adds two numbers, the second joins two strings.

**6.** What does `2 ** 3 ** 2` give, and why?

??? success "Say"

    `512`. The power operator works from right to left, so `3 ** 2` is worked out first, and `2 ** 9` is 512.

**7.** What do `7 / 2` and `10 % 3` give?

??? success "Say"

    `3.5` and `1`. `/` always gives a float; `%` gives the remainder, which is why `n % 2 == 0` tests for an even number.

**8.** Why does `x != 0 and 10 / x > 1` never divide by zero?

??? success "Say"

    Because `and` stops at the first false part. When `x` is 0, `x != 0` is `False`, so `10 / x` is never worked out.

**9.** How is `break` different from `continue`?

??? success "Say"

    `break` leaves the loop at once; `continue` skips the rest of this turn and goes on with the next one.

**10.** What numbers does `range(2, 10, 3)` give?

??? success "Say"

    2, 5 and 8: it starts at 2, adds 3 each time, and stops before 10.

**11.** What is a logical error? Give an example.

??? success "Say"

    The program runs but gives a wrong answer. For example, `average = a + b / 2` divides only `b` by 2; it should be `(a + b) / 2`.

**12.** How is `is` different from `==`?

??? success "Say"

    `==` asks whether two values are equal; `is` asks whether two names refer to the very same object. Use `==` to compare values.

## Chapter 2: Python revision 2

**13.** What does `"Kurta"[1:4]` give?

??? success "Say"

    `"urt"`: the characters at places 1, 2 and 3. A slice stops before its end.

**14.** What does `"Kurta"[-1]` give?

??? success "Say"

    `"a"`: a negative index counts from the end, and -1 is the last character.

**15.** Why does `s[0] = "k"` fail when `s` is a string?

??? success "Say"

    A string is immutable: it cannot be changed in place, so Python raises a `TypeError`. Make a new string instead, such as `"k" + s[1:]`.

**16.** How is `split()` different from `join()`?

??? success "Say"

    `split()` cuts a string into a list of words; `join()` puts a list of strings together into one string, with the string before the dot between them.

**17.** How is `find()` different from `index()` when the text is not there?

??? success "Say"

    `find()` gives -1; `index()` raises a `ValueError`.

**18.** How is `append()` different from `extend()`?

??? success "Say"

    `append()` adds one item, even a whole list, at the end; `extend()` adds each item of a list one by one.

**19.** How is `pop()` different from `remove()`?

??? success "Say"

    `pop()` takes away an item by its place (the last one if no place is given) and gives it back; `remove()` takes away the first item equal to a value.

**20.** How is `sort()` different from `sorted()`?

??? success "Say"

    `sort()` changes the list itself and gives `None`; `sorted()` gives a new sorted list and leaves the old one as it was.

**21.** How do you write a tuple of one item?

??? success "Say"

    With a comma: `(5,)`. Without the comma, `(5)` is only the number 5 in brackets.

**22.** What does `d.get("x", 0)` give when `"x"` is not a key?

??? success "Say"

    `0`, the second value given. `d["x"]` would raise a `KeyError` instead.

**23.** What does `[1, 2] * 3` give?

??? success "Say"

    `[1, 2, 1, 2, 1, 2]`: the list repeated three times.

**24.** What are the mean, median and mode of 2, 3, 3 and 8?

??? success "Say"

    The mean is 4 (16 ÷ 4), the median 3.0 (the middle of 3 and 3), and the mode 3 (it comes most often).

**25.** What do `math.ceil(4.2)` and `math.floor(4.8)` give?

??? success "Say"

    `5` and `4`: `ceil()` goes up to the next whole number, `floor()` down.

## Chapter 3: Functions

**26.** Name the three kinds of function, with an example of each.

??? success "Say"

    Built-in functions such as `len()`; functions of a module such as `math.sqrt()`; and user-defined functions, which we write with `def`.

**27.** What happens when a function is called?

??? success "Say"

    Python jumps to the body of the function, runs it with the arguments in its parameters, and then comes back to the line of the call, with the value the function returned.

**28.** What are positional arguments?

??? success "Say"

    Arguments matched to the parameters by their order: in `area(5, 2)` for `def area(length, width)`, 5 goes to `length` and 2 to `width`.

**29.** Can a function return two values?

??? success "Say"

    Yes: `return a, b` gives them back together as a tuple, and the caller can take them apart with `x, y = f()`.

**30.** What is the scope of a name?

??? success "Say"

    The part of the program in which the name can be used: a local name only inside its function, a global name anywhere in the file.

**31.** A function changes a list passed to it. Does the caller see the change?

??? success "Say"

    Yes. The parameter and the caller's name refer to the same list, because a list is mutable.

**32.** What happens if a function is called before its `def` line has run?

??? success "Say"

    Python stops with a `NameError`: the function does not exist yet.

**33.** What is a docstring?

??? success "Say"

    A string written as the first line of a function's body, to say what the function does; `help()` shows it.

**34.** How is `print()` inside a function different from `return`?

??? success "Say"

    `print()` only shows a value on the screen; `return` gives the value back to the caller, which can store it or use it again.

**35.** Why are global variables best avoided?

??? success "Say"

    Any function can change them, so when one has a wrong value it is hard to find which function changed it. Parameters and `return` keep each function to itself.

**36.** What is a module, and how do you use one of your own?

??? success "Say"

    A module is a `.py` file of functions. Save it, write `import` and its name in another program, then call `name.function()`.

## Chapter 4: Exception handling

**37.** What is an exception?

??? success "Say"

    An error that happens while the program runs, such as dividing by zero. Unless it is handled, it stops the program.

**38.** What does `int("12.5")` raise?

??? success "Say"

    A `ValueError`: `int()` takes only the digits of a whole number. `int(float("12.5"))` gives 12.

**39.** What does `[1, 2][5]` raise?

??? success "Say"

    An `IndexError`: the list has no place 5.

**40.** What does `"5" + 5` raise?

??? success "Say"

    A `TypeError`: a string and a number cannot be added. Write `int("5") + 5` or `"5" + str(5)`.

**41.** Can one `try` have several `except` blocks?

??? success "Say"

    Yes, one for each kind of error, such as `ValueError` and `ZeroDivisionError`. Only the first that matches runs.

**42.** Why is an `except:` with no name risky?

??? success "Say"

    It catches every exception, even a mistake in your own code, such as a misspelt name, so the real error is hidden.

**43.** Why put only the risky lines inside `try`?

??? success "Say"

    So that you know which line raised the error, and so that other mistakes are not caught and hidden by the same `except`.

**44.** What happens if no `except` block matches the exception?

??? success "Say"

    The `finally` block still runs, and then the program stops with that exception, as if there were no `try`.

**45.** In what order are `try`, `except`, `else` and `finally` written?

??? success "Say"

    `try` first, then one or more `except` blocks, then `else`, and `finally` last.

## Chapter 5: Files and text files

**46.** What happens if a file opened in mode `"r"` is not there?

??? success "Say"

    Python raises a `FileNotFoundError`.

**47.** What does mode `"r+"` allow?

??? success "Say"

    Reading and writing the same file. The file must already be there, and nothing in it is removed when it is opened.

**48.** What does `write()` give back?

??? success "Say"

    The number of characters it wrote.

**49.** Does `write()` add a new line at the end?

??? success "Say"

    No. Write `"\n"` yourself where a line should end; `writelines()` adds no `"\n"` either.

**50.** What does `readline()` give at the end of a file?

??? success "Say"

    An empty string, `""`: that is how a loop knows to stop.

**51.** What does `read(5)` give?

??? success "Say"

    The next five characters of the file. The next `read()` goes on from there, because the file pointer has moved.

**52.** Why does `print(line)` in a loop over a file leave a blank line after each line?

??? success "Say"

    Each line read ends with `"\n"`, and `print()` adds one more. Write `print(line, end="")` or `line.rstrip("\n")`.

**53.** What is the file pointer?

??? success "Say"

    The place in the file where the next read or write happens. It moves forward with each read; in mode `"a"` it starts at the end.

**54.** Why would you call `seek(0)`?

??? success "Say"

    To go back to the start of the file, to read it again.

**55.** Why must a file be closed?

??? success "Say"

    What was written may wait in memory until the file is closed, and an open file cannot be used by other programs. `with` closes it by itself.

**56.** How can you count the lines of a text file?

??? success "Say"

    `len(f.readlines())`, or a counter that adds 1 in `for line in f`.

## Chapter 6: Binary files and CSV files

**57.** Why is a file for `pickle` opened in `"wb"` or `"rb"`?

??? success "Say"

    Because `pickle` writes and reads bytes, not characters: `b` opens the file in binary mode.

**58.** What is pickling?

??? success "Say"

    Turning a Python object, a list of a customer's details for example, into bytes that can be written to a file. Unpickling turns the bytes back into the object.

**59.** What happens if `pickle.load()` is given a file opened in `"r"`?

??? success "Say"

    It stops with an error: `load()` needs bytes, and a file in `"r"` gives strings. On most Windows computers the error is a `TypeError`; where the bytes cannot even be read as text, a `UnicodeDecodeError`.

**60.** How do you add records to the end of a binary file?

??? success "Say"

    Open it in mode `"ab"` and `dump()` each new record: the old records stay.

**61.** How do you search a binary file for a record?

??? success "Say"

    Read the records one by one with `load()` until `EOFError`, compare the field you want, and keep a flag such as `found` to say if none matched.

**62.** How do you change one record of a binary file?

??? success "Say"

    Read every record into a list, change the one that matches, and write the whole list back in mode `"wb"`.

**63.** What does `csv.reader()` give for each row?

??? success "Say"

    A list of strings, one for each value of the row: even the numbers are strings.

**64.** How do you skip the header row of a CSV file?

??? success "Say"

    Call `next(reader)` once before the loop: it reads the first row and throws it away.

**65.** Which kind of file would you choose for records that only a program reads?

??? success "Say"

    A binary file with `pickle`: it keeps lists and dictionaries as they are, with their numbers as numbers.

**66.** What does `writerows()` take?

??? success "Say"

    A list of rows, each row a list: it writes them all at once.

## Chapter 7: Stack

**67.** What is a peek?

??? success "Say"

    Looking at the top item without taking it off: `stack[-1]` with a list.

**68.** Is a stack a linear data structure?

??? success "Say"

    Yes: its items stand in one line, one after another, from the bottom to the top.

**69.** What does `stack[::-1]` show, and does it change the stack?

??? success "Say"

    The items from the top down, as a new list; the stack itself is not changed.

**70.** Can a stack kept in a Python list overflow?

??? success "Say"

    Only when the computer runs out of memory: a list grows as items are pushed, so it has no fixed size.

**71.** How do you test whether a stack is empty?

??? success "Say"

    `len(stack) == 0`, or `stack == []`.

**72.** What happens with `stack[-1]` on an empty list?

??? success "Say"

    An `IndexError`: there is no top item.

**73.** How would you reverse a word with a stack?

??? success "Say"

    Push each letter in turn, then pop them all: they come out last first.

**74.** Why are push and pop called operations of the stack?

??? success "Say"

    They are the only ways to change it: push adds at the top, pop takes from the top. Nothing goes in or out in the middle.

**75.** After push 5, push 8, push 2 and two pops, what is the size of the stack?

??? success "Say"

    1: only 5 is left.

## Chapter 8: Computer networks 1

**76.** What is a computer network?

??? success "Say"

    Two or more devices joined together, by cables or waves, to share data and resources such as a printer or the Internet.

**77.** Name the five components of data communication.

??? success "Say"

    The sender, the receiver, the message, the communication medium and the protocols.

**78.** What is a protocol?

??? success "Say"

    A set of rules that the sender and the receiver both follow, so that each understands the other.

**79.** What is a node?

??? success "Say"

    Any device on a network, such as a phone, a laptop, a printer or a switch.

**80.** How is a MAC address different from an IP address?

??? success "Say"

    A MAC address is given to the network card by its maker and never changes (48 bits); an IP address is given by the network the device joins, and changes when it joins another.

**81.** How long is an IPv6 address, and why was it made?

??? success "Say"

    128 bits. With the 32 bits of IPv4 there are only about 4.3 billion addresses, too few for every device.

**82.** In what unit is a data transfer rate measured?

??? success "Say"

    In bits per second: Kbps, Mbps and Gbps.

**83.** How is an optical fibre different from a twisted pair cable?

??? success "Say"

    An optical fibre carries light, so it is faster, goes farther and is not disturbed by electrical noise; a twisted pair carries electric signals and costs less.

**84.** How are radio waves different from microwaves?

??? success "Say"

    Radio waves go out in all directions and pass through walls; microwaves go in one direction and need a line of sight between the two towers.

**85.** Where are infrared waves used?

??? success "Say"

    For very short distances in one room, such as a TV remote: they need a line of sight and do not pass through walls.

**86.** How is an Ethernet card different from a Wi-Fi card?

??? success "Say"

    Both join a computer to a network. An Ethernet card takes a cable with an RJ45 plug; a Wi-Fi card uses radio waves.

**87.** What is RJ45?

??? success "Say"

    Registered Jack 45: the plug at the end of an Ethernet cable, which goes into the Ethernet card.

## Chapter 9: Computer networks 2

**88.** Give an example of a PAN.

??? success "Say"

    A phone joined to wireless earphones by Bluetooth, within a few metres.

**89.** How is a LAN different from a WAN?

??? success "Say"

    A LAN covers one building or campus and is fast and owned by one organisation; a WAN covers a country or the world, joining many LANs.

**90.** What is a bus topology, and one disadvantage of it?

??? success "Say"

    Every device is joined to one main cable, the backbone. If the backbone breaks, the whole network stops.

**91.** What is a tree topology?

??? success "Say"

    It puts bus and star together: groups of devices, each joined as a star, are joined to one main cable, the backbone.

**92.** What does FTP do?

??? success "Say"

    It moves files between two computers on a network, up or down.

**93.** What is PPP used for?

??? success "Say"

    Joining two devices directly to each other, point to point.

**94.** What do TCP and IP each do?

??? success "Say"

    TCP cuts the data into packets and puts them back together in order at the other end; IP gives each packet its address and finds its way.

**95.** What does DNS do?

??? success "Say"

    It turns a domain name, which people remember, into the IP address of the server, which the network needs.

**96.** How is a website different from a web page?

??? success "Say"

    A web page is one page; a website is all the pages under one domain name, linked together.

**97.** Name the parts of the URL `https://www.example.com/shop/index.html`.

??? success "Say"

    The protocol `https`, the domain name `www.example.com`, and the path `/shop/index.html` of the page on the server.

## Chapter 10: Database concepts

**98.** What is a database?

??? success "Say"

    An organised collection of data that belong together, kept so that it is easy to find, change and share.

**99.** What is a DBMS? Give an example.

??? success "Say"

    Software that makes a database and lets us store, change and ask for its data: MySQL is one.

**100.** Why use a database and not separate files?

??? success "Say"

    Data is kept once, not repeated in many files, so it does not disagree with itself; many users can share it safely.

**101.** What is a relation?

??? success "Say"

    A table of the relational model: rows and columns, each row a tuple, each column an attribute.

**102.** What is a domain?

??? success "Say"

    The set of values an attribute may take: for Qty, the whole numbers.

**103.** Can a primary key be NULL?

??? success "Say"

    No: a primary key must identify every row, so it is never NULL and never repeated.

**104.** Can a foreign key be NULL?

??? success "Say"

    Yes, unless the table forbids it. In the store, an order placed without an account has a NULL CustID.

**105.** What happens if an order names a product code that is not in PRODUCT?

??? success "Say"

    MySQL refuses the row: a foreign key value must be in the primary key of the other table.

**106.** How many attributes and how many tuples has the store's PRODUCT table?

??? success "Say"

    Degree 5 (PCode, PName, Category, Size, Price) and cardinality 6 (six products).

## Chapter 11: SQL 1

**107.** What is SQL?

??? success "Say"

    Structured Query Language: the language used to make tables and to ask a relational database for its data.

**108.** How do you see the tables of a database, and the structure of one?

??? success "Say"

    `SHOW TABLES;` lists them; `DESC PRODUCT;` shows the columns of one.

**109.** How is UNIQUE different from PRIMARY KEY?

??? success "Say"

    Both forbid two rows with the same value. A primary key is also never NULL, and a table has only one.

**110.** What does `DISTINCT` do?

??? success "Say"

    It shows each value once: `SELECT DISTINCT Category FROM PRODUCT;` gives three categories, not six rows.

**111.** Which names does `LIKE '_a%'` match?

??? success "Say"

    Names whose second letter is a: `_` is exactly one character, `%` any number.

**112.** Are both ends included in `BETWEEN 499 AND 699`?

??? success "Say"

    Yes: 499 and 699 are both in.

**113.** In which order does `ORDER BY` sort if you do not say?

??? success "Say"

    Ascending, the smallest first; `DESC` gives the largest first.

**114.** What is a column alias?

??? success "Say"

    A name for a column in the result: `SELECT PName AS Product FROM PRODUCT;`.

**115.** How is `ALTER TABLE` different from `UPDATE`?

??? success "Say"

    `ALTER TABLE` changes the design of the table, such as adding a column; `UPDATE` changes the values in its rows.

**116.** What does `UPDATE PRODUCT SET Price = Price + 100;` do?

??? success "Say"

    It raises the price of every product by 100: without a WHERE, every row is changed.

**117.** Can a SELECT work out a value?

??? success "Say"

    Yes: `SELECT PName, Price * 2 FROM PRODUCT;` shows each price doubled; the table is not changed.

## Chapter 12: SQL 2

**118.** Name the five aggregate functions.

??? success "Say"

    `SUM()`, `AVG()`, `MIN()`, `MAX()` and `COUNT()`: each gives one value for many rows.

**119.** How many cities does `COUNT(DISTINCT City)` give for the store's customers?

??? success "Say"

    Four: Pune comes twice but is counted once.

**120.** What does `GROUP BY` do?

??? success "Say"

    It puts the rows with the same value in a column into one group, so that an aggregate gives one answer for each group.

**121.** In what order are WHERE, GROUP BY, HAVING and ORDER BY written?

??? success "Say"

    WHERE, then GROUP BY, then HAVING, then ORDER BY.

**122.** What does `MAX()` give for a column of text?

??? success "Say"

    The value that comes last in alphabetical order.

**123.** Why write `ORDERS.PCode` in a join, and not only `PCode`?

??? success "Say"

    Both tables have a column PCode; without the table's name MySQL does not know which one is meant, and stops with an error.

**124.** How many rows does the equi-join of ORDERS and PRODUCT on PCode give?

??? success "Say"

    Six: each of the six orders matches exactly one product.

**125.** Why is the cartesian product rarely the answer you want?

??? success "Say"

    It pairs every row with every row, even rows that do not belong together; a join condition keeps only the pairs that match.

**126.** Does `AVG()` count a NULL as 0?

??? success "Say"

    No: it leaves the NULL out, both from the total and from the count.

## Chapter 13: Python with MySQL

**127.** Which module joins Python to MySQL?

??? success "Say"

    `mysql.connector`, installed with `pip install mysql-connector-python`.

**128.** What four values does `connect()` need?

??? success "Say"

    The host, the user, the password and the database.

**129.** What is a cursor?

??? success "Say"

    The object that sends a query to MySQL with `execute()` and holds the rows of the result.

**130.** What does `execute()` do?

??? success "Say"

    It sends one SQL statement to MySQL through the cursor.

**131.** What does `rowcount` give after an UPDATE?

??? success "Say"

    The number of rows the UPDATE changed.

**132.** What type of value does `fetchall()` give?

??? success "Say"

    A list of tuples: one tuple for each row.

**133.** How does a program get the number from `SELECT COUNT(*) FROM PRODUCT`?

??? success "Say"

    `cur.fetchone()[0]`: the only row, and the first value of it.

**134.** Why close the connection at the end?

??? success "Say"

    To free the connection on the server, which can serve only so many at a time.

**135.** Which statements need `commit()`?

??? success "Say"

    Those that change the data: INSERT, UPDATE and DELETE. A SELECT does not.

## Chapter 14: The practical file and the lab test

**136.** What must the report file hold?

??? success "Say"

    At least 15 Python programs, at least 5 sets of SQL queries and at least 4 programs of Python with MySQL.

**137.** Name the eight parts of an entry of the file.

??? success "Say"

    The number and title, the aim, the input and output, the steps, the program, the output, what I learnt, and the teacher's remark.

**138.** With which three kinds of input do you test a program?

??? success "Say"

    A normal one, a boundary one and a wrong one.

**139.** What is a boundary input? Give an example.

??? success "Say"

    An input at the very edge of what is allowed: 0 or 100 for marks, an empty file, an empty stack.

**140.** How are the 8 marks of the program in the lab test shared?

??? success "Say"

    60% for the logic, 20% for the documentation and 20% for the code quality.

**141.** Why write the steps before the program?

??? success "Say"

    The steps are the logic, the largest part of the marks; with them on paper, the program is only typed.

## Chapter 15: The project

**142.** How many students make one project?

??? success "Say"

    Two or three, as a group.

**143.** When should the project be started?

??? success "Say"

    At least six months before it must be handed in.

**144.** What does "tangible and useful" mean for a project?

??? success "Say"

    A program that a real person could use for a real problem, keeping its data in files or MySQL.

**145.** What is a test table?

??? success "Say"

    A table of each input tried, what was expected and what the program gave: it goes into the report.

**146.** Why are the GST rates of the worked project kept in a dictionary?

??? success "Say"

    So that when a rate changes, one line changes, and every invoice uses the new rate.

**147.** Why does the MySQL version of the project call `commit()` in `add_line()`?

??? success "Say"

    Without it the new line of the order would be lost when the program ends.

---

*The rates of networks, the numbers of the store and the outputs of code on this page were checked against the book's chapters and by running them; the store is the one of Chapters 10 to 13.*
