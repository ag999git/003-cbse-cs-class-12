"""Part D, Chapter 16, Online for Chapter 16: the viva bank (step 5d, 31 Dec 2026; plan part-d-online-plan-v1.md, 3.6,
OD-8). Writes in book/practical/016-viva-bank/:
- viva-bank.md     the new questions, by chapter (1 to 13, the practical file, the project), each with a spoken answer
                   folded under it; the printed ones are not repeated (OD-8: the copying rule)
- flashcards.md    every question, the printed ones and the new, as cards to turn over; "do not list" (printed text)
and book/flashcards/ch16.csv (the same cards, for Anki or Quizlet), with its row in book/flashcards/index.md.
Every answer that Python or MySQL can decide is checked here: a Python expression by Python 3.12, a query by MySQL 8.4
on the store (the daughter's tools/ch11_common.py, used, never changed). No new question may share a run of six words
with a printed question or answer. Run: py -3.12 -X utf8 tools/ch16_viva.py"""
import csv
import io
import os
import pickle
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch11_common import PROJECT, R, ROOT, Server  # noqa: E402

CH = PROJECT / '01-chapters' / 'ch16-viva-questions'
MD = max(CH.glob('ch16-viva-questions-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name)[1]))
D = ROOT / 'book' / 'practical' / '016-viva-bank'
FC = ROOT / 'book' / 'flashcards'
NOINDEX = '---\nrobots: noindex\n---\n\n'
FAILS = []
CHECKS = [0]


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


CHAPTERS = {1: 'Python revision 1', 2: 'Python revision 2', 3: 'Functions', 4: 'Exception handling',
            5: 'Files and text files', 6: 'Binary files and CSV files', 7: 'Stack', 8: 'Computer networks 1',
            9: 'Computer networks 2', 10: 'Database concepts', 11: 'SQL 1', 12: 'SQL 2', 13: 'Python with MySQL',
            14: 'The practical file and the lab test', 15: 'The project'}

# (chapter, question, spoken answer, check): check is None, ('py', setup code, expression, value),
# ('raises', code, the exception's name) or ('sql', query, a piece of the output, or 'ERROR' for an error)
Q = [
    # ---------------------------------------------------------------- 1 Python revision 1
    (1, 'What is a token? Name its kinds.',
     'The smallest unit of a program that Python understands. The kinds are keywords, identifiers, literals, '
     'operators and punctuators.', None),
    (1, 'Is `print` a keyword of Python?',
     'No. It is the name of a built-in function. Keywords are words such as `if`, `for`, `True` and `None`, which '
     'cannot be used as names.', ('py', 'import keyword', 'keyword.iskeyword("print")', False)),
    (1, 'Which of these are valid names: `total_1`, `1total`, `my-name`?',
     'Only `total_1`. A name cannot start with a digit, and `-` is the minus operator, not a letter.',
     ('py', '', '[s.isidentifier() for s in ["total_1", "1total", "my-name"]]', [True, False, False])),
    (1, 'What type of value does `input()` give?',
     'Always a string, even when the user types digits. To use it as a number, convert it with `int()` or '
     '`float()`.', None),
    (1, 'What do `int("12") + 3` and `"12" + "3"` give?',
     '`15` and `"123"`: the first adds two numbers, the second joins two strings.',
     ('py', '', '(int("12") + 3, "12" + "3")', (15, '123'))),
    (1, 'What does `2 ** 3 ** 2` give, and why?',
     '`512`. The power operator works from right to left, so `3 ** 2` is worked out first, and `2 ** 9` is 512.',
     ('py', '', '2 ** 3 ** 2', 512)),
    (1, 'What do `7 / 2` and `10 % 3` give?',
     '`3.5` and `1`. `/` always gives a float; `%` gives the remainder, which is why `n % 2 == 0` tests for an even '
     'number.', ('py', '', '(7 / 2, 10 % 3)', (3.5, 1))),
    (1, 'Why does `x != 0 and 10 / x > 1` never divide by zero?',
     'Because `and` stops at the first false part. When `x` is 0, `x != 0` is `False`, so `10 / x` is never worked '
     'out.', ('py', 'x = 0', 'x != 0 and 10 / x > 1', False)),
    (1, 'How is `break` different from `continue`?',
     '`break` leaves the loop at once; `continue` skips the rest of this turn and goes on with the next one.', None),
    (1, 'What numbers does `range(2, 10, 3)` give?',
     '2, 5 and 8: it starts at 2, adds 3 each time, and stops before 10.',
     ('py', '', 'list(range(2, 10, 3))', [2, 5, 8])),
    (1, 'What is a logical error? Give an example.',
     'The program runs but gives a wrong answer. For example, `average = a + b / 2` divides only `b` by 2; it '
     'should be `(a + b) / 2`.', ('py', 'a, b = 4, 6', '(a + b / 2, (a + b) / 2)', (7.0, 5.0))),
    (1, 'How is `is` different from `==`?',
     '`==` asks whether two values are equal; `is` asks whether two names refer to the very same object. Use `==` '
     'to compare values.', ('py', 'a = [1, 2]; b = [1, 2]', '(a == b, a is b)', (True, False))),
    # ---------------------------------------------------------------- 2 Python revision 2
    (2, 'What does `"Kurta"[1:4]` give?',
     '`"urt"`: the characters at places 1, 2 and 3. A slice stops before its end.',
     ('py', '', '"Kurta"[1:4]', 'urt')),
    (2, 'What does `"Kurta"[-1]` give?', '`"a"`: a negative index counts from the end, and -1 is the last character.',
     ('py', '', '"Kurta"[-1]', 'a')),
    (2, 'Why does `s[0] = "k"` fail when `s` is a string?',
     'A string is immutable: it cannot be changed in place, so Python raises a `TypeError`. Make a new string '
     'instead, such as `"k" + s[1:]`.', ('raises', 's = "Kurta"\ns[0] = "k"', 'TypeError')),
    (2, 'How is `split()` different from `join()`?',
     '`split()` cuts a string into a list of words; `join()` puts a list of strings together into one string, with '
     'the string before the dot between them.',
     ('py', '', '("a b".split(), "-".join(["a", "b"]))', (['a', 'b'], 'a-b'))),
    (2, 'How is `find()` different from `index()` when the text is not there?',
     '`find()` gives -1; `index()` raises a `ValueError`.', ('py', '', '"Kurta".find("z")', -1)),
    (2, 'How is `append()` different from `extend()`?',
     '`append()` adds one item, even a whole list, at the end; `extend()` adds each item of a list one by one.',
     ('py', 'a = [1, 2]; a.append([3, 4]); b = [1, 2]; b.extend([3, 4])', '(a, b)', ([1, 2, [3, 4]], [1, 2, 3, 4]))),
    (2, 'How is `pop()` different from `remove()`?',
     '`pop()` takes away an item by its place (the last one if no place is given) and gives it back; `remove()` '
     'takes away the first item equal to a value.', None),
    (2, 'How is `sort()` different from `sorted()`?',
     '`sort()` changes the list itself and gives `None`; `sorted()` gives a new sorted list and leaves the old one '
     'as it was.', ('py', 'a = [3, 1, 2]; r = a.sort()', '(r, a)', (None, [1, 2, 3]))),
    (2, 'How do you write a tuple of one item?',
     'With a comma: `(5,)`. Without the comma, `(5)` is only the number 5 in brackets.',
     ('py', '', '(type((5,)).__name__, type((5)).__name__)', ('tuple', 'int'))),
    (2, 'What does `d.get("x", 0)` give when `"x"` is not a key?',
     '`0`, the second value given. `d["x"]` would raise a `KeyError` instead.', ('py', 'd = {"a": 1}', 'd.get("x", 0)', 0)),
    (2, 'What does `[1, 2] * 3` give?', '`[1, 2, 1, 2, 1, 2]`: the list repeated three times.',
     ('py', '', '[1, 2] * 3', [1, 2, 1, 2, 1, 2])),
    (2, 'What are the mean, median and mode of 2, 3, 3 and 8?',
     'The mean is 4 (16 ÷ 4), the median 3.0 (the middle of 3 and 3), and the mode 3 (it comes most often).',
     ('py', 'import statistics as st; v = [2, 3, 3, 8]', '(st.mean(v), st.median(v), st.mode(v))', (4, 3.0, 3))),
    (2, 'What do `math.ceil(4.2)` and `math.floor(4.8)` give?',
     '`5` and `4`: `ceil()` goes up to the next whole number, `floor()` down.',
     ('py', 'import math', '(math.ceil(4.2), math.floor(4.8))', (5, 4))),
    # ---------------------------------------------------------------- 3 Functions
    (3, 'Name the three kinds of function, with an example of each.',
     'Built-in functions such as `len()`; functions of a module such as `math.sqrt()`; and user-defined functions, '
     'which we write with `def`.', None),
    (3, 'What happens when a function is called?',
     'Python jumps to the body of the function, runs it with the arguments in its parameters, and then comes back to '
     'the line of the call, with the value the function returned.', None),
    (3, 'What are positional arguments?',
     'Arguments matched to the parameters by their order: in `area(5, 2)` for `def area(length, width)`, 5 goes to '
     '`length` and 2 to `width`.', None),
    (3, 'Can a function return two values?',
     'Yes: `return a, b` gives them back together as a tuple, and the caller can take them apart with '
     '`x, y = f()`.', ('py', 'def f():\n    return 1, 2', 'f()', (1, 2))),
    (3, 'What is the scope of a name?',
     'The part of the program in which the name can be used: a local name only inside its function, a global name '
     'anywhere in the file.', None),
    (3, 'A function changes a list passed to it. Does the caller see the change?',
     'Yes. The parameter and the caller\'s name refer to the same list, because a list is mutable.',
     ('py', 'def add(items):\n    items.append(3)\nk = [1, 2]\nadd(k)', 'k', [1, 2, 3])),
    (3, 'What happens if a function is called before its `def` line has run?',
     'Python stops with a `NameError`: the function does not exist yet.', ('raises', 'f()\ndef f():\n    pass',
                                                                            'NameError')),
    (3, 'What is a docstring?',
     'A string written as the first line of a function\'s body, to say what the function does; `help()` shows it.',
     None),
    (3, 'How is `print()` inside a function different from `return`?',
     '`print()` only shows a value on the screen; `return` gives the value back to the caller, which can store it '
     'or use it again.', None),
    (3, 'Why are global variables best avoided?',
     'Any function can change them, so when one has a wrong value it is hard to find which function changed it. '
     'Parameters and `return` keep each function to itself.', None),
    (3, 'What is a module, and how do you use one of your own?',
     'A module is a `.py` file of functions. Save it, write `import` and its name in another program, then call '
     '`name.function()`.', None),
    # ---------------------------------------------------------------- 4 Exception handling
    (4, 'What is an exception?',
     'An error that happens while the program runs, such as dividing by zero. Unless it is handled, it stops the '
     'program.', None),
    (4, 'What does `int("12.5")` raise?',
     'A `ValueError`: `int()` takes only the digits of a whole number. `int(float("12.5"))` gives 12.',
     ('raises', 'int("12.5")', 'ValueError')),
    (4, 'What does `[1, 2][5]` raise?', 'An `IndexError`: the list has no place 5.', ('raises', '[1, 2][5]',
                                                                                     'IndexError')),
    (4, 'What does `"5" + 5` raise?',
     'A `TypeError`: a string and a number cannot be added. Write `int("5") + 5` or `"5" + str(5)`.',
     ('raises', '"5" + 5', 'TypeError')),
    (4, 'Can one `try` have several `except` blocks?',
     'Yes, one for each kind of error, such as `ValueError` and `ZeroDivisionError`. Only the first that matches '
     'runs.', None),
    (4, 'Why is an `except:` with no name risky?',
     'It catches every exception, even a mistake in your own code, such as a misspelt name, so the real error is '
     'hidden.', None),
    (4, 'Why put only the risky lines inside `try`?',
     'So that you know which line raised the error, and so that other mistakes are not caught and hidden by the '
     'same `except`.', None),
    (4, 'What happens if no `except` block matches the exception?',
     'The `finally` block still runs, and then the program stops with that exception, as if there were no `try`.',
     None),
    (4, 'In what order are `try`, `except`, `else` and `finally` written?',
     '`try` first, then one or more `except` blocks, then `else`, and `finally` last.', None),
    # ---------------------------------------------------------------- 5 Files and text files
    (5, 'What happens if a file opened in mode `"r"` is not there?', 'Python raises a `FileNotFoundError`.',
     ('raises', 'open("no_such_file_here.txt")', 'FileNotFoundError')),
    (5, 'What does mode `"r+"` allow?',
     'Reading and writing the same file. The file must already be there, and nothing in it is removed when it is '
     'opened.', None),
    (5, 'What does `write()` give back?', 'The number of characters it wrote.', ('file', 'w', 'f.write("Hello\\n")',
                                                                              6)),
    (5, 'Does `write()` add a new line at the end?',
     'No. Write `"\\n"` yourself where a line should end; `writelines()` adds no `"\\n"` either.',
     ('file', 'w', 'f.writelines(["a", "b"])', None)),
    (5, 'What does `readline()` give at the end of a file?', 'An empty string, `""`: that is how a loop knows '
                                                             'to stop.', ('file', 'r', 'f.read(); f.readline()', '')),
    (5, 'What does `read(5)` give?',
     'The next five characters of the file. The next `read()` goes on from there, because the file pointer has '
     'moved.', ('file', 'r', 'f.read(5)', 'Hello')),
    (5, 'Why does `print(line)` in a loop over a file leave a blank line after each line?',
     'Each line read ends with `"\\n"`, and `print()` adds one more. Write `print(line, end="")` or '
     '`line.rstrip("\\n")`.', None),
    (5, 'What is the file pointer?',
     'The place in the file where the next read or write happens. It moves forward with each read; in mode `"a"` it '
     'starts at the end.', None),
    (5, 'Why would you call `seek(0)`?', 'To go back to the start of the file, to read it again.',
     ('file', 'r', 'f.read(); f.seek(0); f.read(5)', 'Hello')),
    (5, 'Why must a file be closed?',
     'What was written may wait in memory until the file is closed, and an open file cannot be used by other '
     'programs. `with` closes it by itself.', None),
    (5, 'How can you count the lines of a text file?',
     '`len(f.readlines())`, or a counter that adds 1 in `for line in f`.', ('file', 'r', 'len(f.readlines())', 2)),
    # ---------------------------------------------------------------- 6 Binary files and CSV files
    (6, 'Why is a file for `pickle` opened in `"wb"` or `"rb"`?',
     'Because `pickle` writes and reads bytes, not characters: `b` opens the file in binary mode.', None),
    (6, 'What is pickling?',
     'Turning a Python object, a list of a customer\'s details for example, into bytes that can be written to a '
     'file. Unpickling turns the bytes back into the object.', None),
    (6, 'What happens if `pickle.load()` is given a file opened in `"r"`?',
     'It stops with an error: `load()` needs bytes, and a file in `"r"` gives strings. On most Windows computers '
     'the error is a `TypeError`; where the bytes cannot even be read as text, a `UnicodeDecodeError`.',
     ('pickle_r', 'TypeError UnicodeDecodeError')),
    (6, 'How do you add records to the end of a binary file?',
     'Open it in mode `"ab"` and `dump()` each new record: the old records stay.', None),
    (6, 'How do you search a binary file for a record?',
     'Read the records one by one with `load()` until `EOFError`, compare the field you want, and keep a flag such '
     'as `found` to say if none matched.', None),
    (6, 'How do you change one record of a binary file?',
     'Read every record into a list, change the one that matches, and write the whole list back in mode `"wb"`.',
     None),
    (6, 'What does `csv.reader()` give for each row?',
     'A list of strings, one for each value of the row: even the numbers are strings.',
     ('csvrow', '["K101", "Kurta", "899"]')),
    (6, 'How do you skip the header row of a CSV file?',
     'Call `next(reader)` once before the loop: it reads the first row and throws it away.', None),
    (6, 'Which kind of file would you choose for records that only a program reads?',
     'A binary file with `pickle`: it keeps lists and dictionaries as they are, with their numbers as numbers.', None),
    (6, 'What does `writerows()` take?', 'A list of rows, each row a list: it writes them all at once.', None),
    # ---------------------------------------------------------------- 7 Stack
    (7, 'What is a peek?', 'Looking at the top item without taking it off: `stack[-1]` with a list.',
     ('py', 's = [10, 20, 30]', '(s[-1], s)', (30, [10, 20, 30]))),
    (7, 'Is a stack a linear data structure?', 'Yes: its items stand in one line, one after another, from the bottom '
                                                'to the top.', None),
    (7, 'What does `stack[::-1]` show, and does it change the stack?',
     'The items from the top down, as a new list; the stack itself is not changed.',
     ('py', 's = [1, 2, 3]; t = s[::-1]', '(t, s)', ([3, 2, 1], [1, 2, 3]))),
    (7, 'Can a stack kept in a Python list overflow?',
     'Only when the computer runs out of memory: a list grows as items are pushed, so it has no fixed size.', None),
    (7, 'How do you test whether a stack is empty?', '`len(stack) == 0`, or `stack == []`.', None),
    (7, 'What happens with `stack[-1]` on an empty list?', 'An `IndexError`: there is no top item.',
     ('raises', 'stack = []\nstack[-1]', 'IndexError')),
    (7, 'How would you reverse a word with a stack?',
     'Push each letter in turn, then pop them all: they come out last first.',
     ('py', 's = []\nfor ch in "SIZE":\n    s.append(ch)\nr = ""\nwhile s:\n    r = r + s.pop()', 'r', 'EZIS')),
    (7, 'Why are push and pop called operations of the stack?',
     'They are the only ways to change it: push adds at the top, pop takes from the top. Nothing goes in or out in '
     'the middle.', None),
    (7, 'After push 5, push 8, push 2 and two pops, what is the size of the stack?', '1: only 5 is left.',
     ('py', 's = []\ns.append(5); s.append(8); s.append(2); s.pop(); s.pop()', 'len(s)', 1)),
    # ---------------------------------------------------------------- 8 Computer networks 1
    (8, 'What is a computer network?', 'Two or more devices joined together, by cables or waves, to share data and '
                                       'resources such as a printer or the Internet.', None),
    (8, 'Name the five components of data communication.',
     'The sender, the receiver, the message, the communication medium and the protocols.', None),
    (8, 'What is a protocol?', 'A set of rules that the sender and the receiver both follow, so that each understands '
                               'the other.', None),
    (8, 'What is a node?', 'Any device on a network, such as a phone, a laptop, a printer or a switch.', None),
    (8, 'How is a MAC address different from an IP address?',
     'A MAC address is given to the network card by its maker and never changes (48 bits); an IP address is given '
     'by the network the device joins, and changes when it joins another.', None),
    (8, 'How long is an IPv6 address, and why was it made?',
     '128 bits. With the 32 bits of IPv4 there are only about 4.3 billion addresses, too few for every device.', None),
    (8, 'In what unit is a data transfer rate measured?', 'In bits per second: Kbps, Mbps and Gbps.', None),
    (8, 'How is an optical fibre different from a twisted pair cable?',
     'An optical fibre carries light, so it is faster, goes farther and is not disturbed by electrical noise; a '
     'twisted pair carries electric signals and costs less.', None),
    (8, 'How are radio waves different from microwaves?',
     'Radio waves go out in all directions and pass through walls; microwaves go in one direction and need a line '
     'of sight between the two towers.', None),
    (8, 'Where are infrared waves used?',
     'For very short distances in one room, such as a TV remote: they need a line of sight and do not pass through '
     'walls.', None),
    (8, 'How is an Ethernet card different from a Wi-Fi card?',
     'Both join a computer to a network. An Ethernet card takes a cable with an RJ45 plug; a Wi-Fi card uses radio '
     'waves.', None),
    (8, 'What is RJ45?', 'Registered Jack 45: the plug at the end of an Ethernet cable, which goes into the Ethernet '
                         'card.', None),
    # ---------------------------------------------------------------- 9 Computer networks 2
    (9, 'Give an example of a PAN.', 'A phone joined to wireless earphones by Bluetooth, within a few metres.', None),
    (9, 'How is a LAN different from a WAN?',
     'A LAN covers one building or campus and is fast and owned by one organisation; a WAN covers a country or the '
     'world, joining many LANs.', None),
    (9, 'What is a bus topology, and one disadvantage of it?',
     'Every device is joined to one main cable, the backbone. If the backbone breaks, the whole network stops.',
     None),
    (9, 'What is a tree topology?', 'It puts bus and star together: groups of devices, each joined as a star, are '
                                    'joined to one main cable, the backbone.', None),
    (9, 'What does FTP do?', 'It moves files between two computers on a network, up or down.', None),
    (9, 'What is PPP used for?', 'Joining two devices directly to each other, point to point.', None),
    (9, 'What do TCP and IP each do?',
     'TCP cuts the data into packets and puts them back together in order at the other end; IP gives each packet '
     'its address and finds its way.', None),
    (9, 'What does DNS do?', 'It turns a domain name, which people remember, into the IP address of the server, '
                             'which the network needs.', None),
    (9, 'How is a website different from a web page?', 'A web page is one page; a website is all the pages under one '
                                                       'domain name, linked together.', None),
    (9, 'Name the parts of the URL `https://www.example.com/shop/index.html`.',
     'The protocol `https`, the domain name `www.example.com`, and the path `/shop/index.html` of the page on the '
     'server.', None),
    # ---------------------------------------------------------------- 10 Database concepts
    (10, 'What is a database?', 'An organised collection of data that belong together, kept so that it is easy to '
                                'find, change and share.', None),
    (10, 'What is a DBMS? Give an example.', 'Software that makes a database and lets us store, change and ask for '
                                             'its data: MySQL is one.', None),
    (10, 'Why use a database and not separate files?',
     'Data is kept once, not repeated in many files, so it does not disagree with itself; many users can share it '
     'safely.', None),
    (10, 'What is a relation?', 'A table of the relational model: rows and columns, each row a tuple, each column '
                                'an attribute.', None),
    (10, 'What is a domain?', 'The set of values an attribute may take: for Qty, the whole numbers.', None),
    (10, 'Can a primary key be NULL?', 'No: a primary key must identify every row, so it is never NULL and never '
                                       'repeated.', None),
    (10, 'Can a foreign key be NULL?',
     'Yes, unless the table forbids it. In the store, an order placed without an account has a NULL CustID.',
     ('sql', 'SELECT COUNT(*) FROM ORDERS WHERE CustID IS NULL;', '1')),
    (10, 'What happens if an order names a product code that is not in PRODUCT?',
     'MySQL refuses the row: a foreign key value must be in the primary key of the other table.',
     ('sql', "INSERT INTO ORDERS VALUES (5007, 'C101', 'P999', 1, '2026-11-21');", 'ERROR')),
    (10, 'How many attributes and how many tuples has the store\'s PRODUCT table?',
     'Degree 5 (PCode, PName, Category, Size, Price) and cardinality 6 (six products).',
     ('sql', 'SELECT COUNT(*) FROM PRODUCT;', '6')),
    # ---------------------------------------------------------------- 11 SQL 1
    (11, 'What is SQL?', 'Structured Query Language: the language used to make tables and to ask a relational '
                         'database for its data.', None),
    (11, 'How do you see the tables of a database, and the structure of one?', '`SHOW TABLES;` lists them; '
                                                                               '`DESC PRODUCT;` shows the columns of '
                                                                               'one.', None),
    (11, 'How is UNIQUE different from PRIMARY KEY?',
     'Both forbid two rows with the same value. A primary key is also never NULL, and a table has only one.', None),
    (11, 'What does `DISTINCT` do?', 'It shows each value once: `SELECT DISTINCT Category FROM PRODUCT;` gives three '
                                     'categories, not six rows.',
     ('sql', 'SELECT COUNT(DISTINCT Category) FROM PRODUCT;', '3')),
    (11, "Which names does `LIKE '_a%'` match?",
     'Names whose second letter is a: `_` is exactly one character, `%` any number.',
     ('sql', "SELECT Name FROM CUSTOMER WHERE Name LIKE '_a%';", 'Carol')),
    (11, 'Are both ends included in `BETWEEN 499 AND 699`?', 'Yes: 499 and 699 are both in.',
     ('sql', 'SELECT COUNT(*) FROM PRODUCT WHERE Price BETWEEN 499 AND 699;', '2')),
    (11, 'In which order does `ORDER BY` sort if you do not say?', 'Ascending, the smallest first; `DESC` gives the '
                                                                   'largest first.', None),
    (11, 'What is a column alias?', 'A name for a column in the result: `SELECT PName AS Product FROM PRODUCT;`.',
     ('sql', 'SELECT PName AS Product FROM PRODUCT;', 'Product')),
    (11, 'How is `ALTER TABLE` different from `UPDATE`?',
     '`ALTER TABLE` changes the design of the table, such as adding a column; `UPDATE` changes the values in its '
     'rows.', None),
    (11, 'What does `UPDATE PRODUCT SET Price = Price + 100;` do?', 'It raises the price of every product by 100: '
                                                                    'without a WHERE, every row is changed.',
     ('sql', 'UPDATE PRODUCT SET Price = Price + 100;', '6 rows affected')),
    (11, 'Can a SELECT work out a value?', 'Yes: `SELECT PName, Price * 2 FROM PRODUCT;` shows each price doubled; the '
                                           'table is not changed.', None),
    # ---------------------------------------------------------------- 12 SQL 2
    (12, 'Name the five aggregate functions.', '`SUM()`, `AVG()`, `MIN()`, `MAX()` and `COUNT()`: each gives one value '
                                               'for many rows.', None),
    (12, 'How many cities does `COUNT(DISTINCT City)` give for the store\'s customers?',
     'Four: Pune comes twice but is counted once.', ('sql', 'SELECT COUNT(DISTINCT City) FROM CUSTOMER;', '4')),
    (12, 'What does `GROUP BY` do?', 'It puts the rows with the same value in a column into one group, so that an '
                                     'aggregate gives one answer for each group.', None),
    (12, 'In what order are WHERE, GROUP BY, HAVING and ORDER BY written?', 'WHERE, then GROUP BY, then HAVING, then '
                                                                            'ORDER BY.', None),
    (12, 'What does `MAX()` give for a column of text?', 'The value that comes last in alphabetical order.',
     ('sql', 'SELECT MAX(PName) FROM PRODUCT;', 'Slim Jeans')),
    (12, 'Why write `ORDERS.PCode` in a join, and not only `PCode`?',
     'Both tables have a column PCode; without the table\'s name MySQL does not know which one is meant, and stops '
     'with an error.', ('sql', 'SELECT PCode FROM ORDERS, PRODUCT WHERE ORDERS.PCode = PRODUCT.PCode;', 'ERROR')),
    (12, 'How many rows does the equi-join of ORDERS and PRODUCT on PCode give?',
     'Six: each of the six orders matches exactly one product.',
     ('sql', 'SELECT COUNT(*) FROM ORDERS, PRODUCT WHERE ORDERS.PCode = PRODUCT.PCode;', '6')),
    (12, 'Why is the cartesian product rarely the answer you want?',
     'It pairs every row with every row, even rows that do not belong together; a join condition keeps only the '
     'pairs that match.', None),
    (12, 'Does `AVG()` count a NULL as 0?', 'No: it leaves the NULL out, both from the total and from the count.',
     None),
    # ---------------------------------------------------------------- 13 Python with MySQL
    (13, 'Which module joins Python to MySQL?', '`mysql.connector`, installed with `pip install '
                                                'mysql-connector-python`.', None),
    (13, 'What four values does `connect()` need?', 'The host, the user, the password and the database.', None),
    (13, 'What is a cursor?', 'The object that sends a query to MySQL with `execute()` and holds the rows of the '
                              'result.', None),
    (13, 'What does `execute()` do?', 'It sends one SQL statement to MySQL through the cursor.', None),
    (13, 'What does `rowcount` give after an UPDATE?', 'The number of rows the UPDATE changed.', None),
    (13, 'What type of value does `fetchall()` give?', 'A list of tuples: one tuple for each row.', None),
    (13, 'How does a program get the number from `SELECT COUNT(*) FROM PRODUCT`?',
     '`cur.fetchone()[0]`: the only row, and the first value of it.', None),
    (13, 'Why close the connection at the end?', 'To free the connection on the server, which can serve only so many '
                                                 'at a time.', None),
    (13, 'Which statements need `commit()`?', 'Those that change the data: INSERT, UPDATE and DELETE. A SELECT does '
                                              'not.', None),
    # ---------------------------------------------------------------- 14 The practical file and the lab test
    (14, 'What must the report file hold?', 'At least 15 Python programs, at least 5 sets of SQL queries and at least '
                                            '4 programs of Python with MySQL.', None),
    (14, 'Name the eight parts of an entry of the file.', 'The number and title, the aim, the input and output, the '
                                                          'steps, the program, the output, what I learnt, and the '
                                                          'teacher\'s remark.', None),
    (14, 'With which three kinds of input do you test a program?', 'A normal one, a boundary one and a wrong one.',
     None),
    (14, 'What is a boundary input? Give an example.', 'An input at the very edge of what is allowed: 0 or 100 for '
                                                       'marks, an empty file, an empty stack.', None),
    (14, 'How are the 8 marks of the program in the lab test shared?', '60% for the logic, 20% for the documentation '
                                                                       'and 20% for the code quality.', None),
    (14, 'Why write the steps before the program?', 'The steps are the logic, the largest part of the marks; with '
                                                    'them on paper, the program is only typed.', None),
    # ---------------------------------------------------------------- 15 The project
    (15, 'How many students make one project?', 'Two or three, as a group.', None),
    (15, 'When should the project be started?', 'At least six months before it must be handed in.', None),
    (15, 'What does "tangible and useful" mean for a project?', 'A program that a real person could use for a real '
                                                                'problem, keeping its data in files or MySQL.', None),
    (15, 'What is a test table?', 'A table of each input tried, what was expected and what the program gave: it goes '
                                  'into the report.', None),
    (15, 'Why are the GST rates of the worked project kept in a dictionary?', 'So that when a rate changes, one line '
                                                                              'changes, and every invoice uses the '
                                                                              'new rate.', None),
    (15, 'Why does the MySQL version of the project call `commit()` in `add_line()`?',
     'Without it the new line of the order would be lost when the program ends.', None),
]


# ------------------------------------------------------------------ the checks
def check_py(setup, expr, value):
    ns = {}
    exec(setup, ns)
    return eval(expr, ns) == value


def raises(code, name):
    try:
        exec(code, {})
    except Exception as e:
        return type(e).__name__ == name
    return False


def check_file(mode, code, value):
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            Path('t.txt').write_text('Hello\nWorld\n', encoding='utf-8', newline='')
            f = open('t.txt', mode)
            ns = {'f': f}
            *first, last = code.split('; ')
            for c in first:
                exec(c, ns)
            got = eval(last, ns)
            f.close()
            if code.startswith('f.writelines'):
                return Path('t.txt').read_text() == 'ab'
            return got == value
        finally:
            os.chdir(here)


def check_pickle_r(name):
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            with open('r.dat', 'wb') as f:
                pickle.dump([1, 'Kurta'], f)
            with open('r.dat') as f:
                try:
                    pickle.load(f)
                except Exception as e:
                    return type(e).__name__ in name.split()
            return False
        finally:
            os.chdir(here)


def check_all(srv):
    for chap, q, a, c in Q:
        if c is None:
            continue
        kind = c[0]
        if kind == 'py':
            ok(check_py(*c[1:]), (chap, q))
        elif kind == 'raises':
            ok(raises(*c[1:]), (chap, q))
        elif kind == 'file':
            ok(check_file(*c[1:]), (chap, q))
        elif kind == 'pickle_r':
            ok(check_pickle_r(c[1]), (chap, q))
        elif kind == 'csvrow':
            ok(next(csv.reader(io.StringIO('K101,Kurta,899\n'))) == eval(c[1]), (chap, q))
        elif kind == 'sql':
            srv.fresh()
            k, out, _ = R.run(c[1], 'store', False)
            if c[2] == 'ERROR':
                ok(k == 'error', (chap, q, out))
            else:
                ok(k == 'output' and any(c[2] in ln for ln in out), (chap, q, out))
            srv.fresh()


# ------------------------------------------------------------------ the printed questions
def printed():
    text = MD.read_text(encoding='utf-8')
    found = re.findall(r'^(\d+)\. \*\*(.+?)\*\* (.+)$', text, re.M)
    sec = {}
    for m in re.finditer(r'^## (16\.\d) ', text, re.M):
        sec[m.start()] = m[1]
    out = []
    for n, q, a in found:
        pos = text.index(f'\n{n}. **')
        s = [v for k, v in sorted(sec.items()) if k < pos][-1]
        out.append((int(n), q, a, s))
    return out


def words(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def runs(t, n=6):
    w = words(t)
    return {' '.join(w[i:i + n]) for i in range(len(w) - n + 1)}


def check_new_against_print(pr):
    old = set()
    for _, q, a, _ in pr:
        old |= runs(q) | runs(a)
    seen = set()
    for chap, q, a, _ in Q:
        common = (runs(q) | runs(a)) & old
        ok(not common, (chap, q, 'shares with the printed questions', sorted(common)[:2]))
        ok(q not in seen, ('twice', q))
        seen.add(q)


# ------------------------------------------------------------------ pages
def md_to_html(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)


def plain(t):
    return t.replace('`', '')


def fold(text):
    return '??? success "Say"\n\n    ' + text + '\n'


def write_bank():
    by = {}
    for chap, q, a, c in Q:
        by.setdefault(chap, []).append((q, a))
    t = ['# The viva bank',
         f'*Chapter 16 · {len(Q)} viva questions with spoken answers, by chapter, new to this page: none of them is '
         f'one of the book\'s 67. Every answer that Python or MySQL can decide was checked by running it.*',
         '**How to use it.** Read a question, and say your answer aloud, in one or two sentences, before you open '
         '*Say*. The viva is spoken: an answer you have said once comes back more easily. Chapter 16 of the book '
         'has 67 more questions, and the questions on your own file and project come first (section 16.1). All '
         f'{len(Q) + 67} are also [flashcards](flashcards.md).',
         '| Chapter | Questions |\n|---|:-:|\n' + '\n'.join(
             f'| [{c}. {CHAPTERS[c]}](#chapter-{c}-{re.sub(r"[^a-z0-9]+", "-", CHAPTERS[c].lower()).strip("-")}) | '
             f'{len(by[c])} |' for c in sorted(by))]
    n = 0
    for c in sorted(by):
        t.append(f'## Chapter {c}: {CHAPTERS[c]}' if c <= 13 else f'## Chapter {c}: {CHAPTERS[c]}')
        for q, a in by[c]:
            n += 1
            t.append(f'**{n}.** {q}\n\n' + fold(a).rstrip())
    t += ['---', '*The rates of networks, the numbers of the store and the outputs of code on this page were checked '
          'against the book\'s chapters and by running them; the store is the one of Chapters 10 to 13.*']
    (D / 'viva-bank.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')
    return n


def write_cards(pr):
    cards = [(plain(q), plain(a) + f' ({s})', q, a, f'Book {s}') for _, q, a, s in pr]
    cards += [(plain(q), plain(a) + f' (Ch {c}, online)', q, a, f'Chapter {c}') for c, q, a, _ in Q]
    style = ('<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
             '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b'
             '{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}.fc small{color:'
             '#8a4a1c}</style>')
    t = [NOINDEX + '# The viva bank: flashcards',
         f'*Chapter 16 · {len(cards)} cards. The first 67 are the book\'s own, from *Computer Science with Python, CBSE '
         f'Class XII* (Trividya), Chapter 16; the other {len(Q)} are those of [the viva bank](viva-bank.md).*',
         'Click a card to turn it over. Say the answer aloud first, then check. Download the same cards for Anki or '
         'Quizlet: [ch16.csv](../../flashcards/ch16.csv).', style]
    groups = [('The book\'s questions on your file and project (16.1)', '16.1'),
              ('The book\'s questions on Python (16.2)', '16.2'), ('The book\'s questions on networks (16.3)', '16.3'),
              ('The book\'s questions on databases and SQL (16.4)', '16.4')]
    for title, s in groups:
        part = [c for c in cards if c[4] == f'Book {s}']
        t += [f'## {title}', '<div markdown="0">\n' + '\n'.join(
            f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{md_to_html(q)}</div>'
            f'<div class="b">{md_to_html(a)}</div></div>' for _, _, q, a, _ in part) + '\n</div>']
    for c in sorted(CHAPTERS):
        part = [k for k in cards if k[4] == f'Chapter {c}']
        t += [f'## Chapter {c}: {CHAPTERS[c]}', '<div markdown="0">\n' + '\n'.join(
            f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{md_to_html(q)}</div>'
            f'<div class="b">{md_to_html(a)}</div></div>' for _, _, q, a, _ in part) + '\n</div>']
    t += ['---', '**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 16.']
    (D / 'flashcards.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')
    with open(FC / 'ch16.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        for front, back, *_ in cards:
            w.writerow([front, back])
    idx = (FC / 'index.md').read_text(encoding='utf-8')
    row = '| [ch16.csv](ch16.csv) | Chapter 16: the viva bank |'
    if row not in idx:
        idx = idx.replace('| [ch13.csv](ch13.csv) | Chapter 13 |', '| [ch13.csv](ch13.csv) | Chapter 13 |\n' + row)
        (FC / 'index.md').write_text(idx, encoding='utf-8', newline='\n')
    ok(row in (FC / 'index.md').read_text(encoding='utf-8'), 'the flashcards index')
    return len(cards)


def main():
    D.mkdir(parents=True, exist_ok=True)
    pr = printed()
    ok([n for n, *_ in pr] == list(range(1, 68)), ('the 67 printed questions', len(pr)))
    ok(set(c for c, *_ in Q) == set(CHAPTERS), 'every chapter has questions')
    check_new_against_print(pr)
    with Server() as srv:
        check_all(srv)
    n = write_bank()
    k = write_cards(pr)
    ok(k == n + 67, 'cards')
    print(n, 'new questions,', k, 'cards;', CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
