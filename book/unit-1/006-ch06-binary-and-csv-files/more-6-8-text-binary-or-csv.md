# Online for 6.8: text, binary or CSV?

*Chapter 6 · section 6.8. The book compares the three kinds of file in Table 6.9; this page puts them on three cards and gives ten tasks to sort*

## Explained: the three kinds of file, on cards

!!! note "Text file"

    - Lines of characters, for people
    - Open in `r`, `w`, `a`
    - `write()`; `read()`, `readline()`, `readlines()`
    - Comes back as strings
    - Ends with `''`

!!! note "CSV file"

    - A table, a row per line, fields split by commas
    - Open in `r`, `w`, `a` with `newline=""`
    - `csv.writer()`, `writerow()`; `csv.reader()`
    - Comes back as lists of strings: `int()` first
    - The loop just ends

!!! note "Binary file"

    - Python objects as `pickle` bytes
    - Open in `rb`, `wb`, `ab`
    - `pickle.dump()`; `pickle.load()`
    - Comes back an equal object, numbers as numbers
    - `load()` raises `EOFError`

**Ask two questions.** Who will read the file, people or only this program? Is the data a table of plain values, or Python objects such as lists inside dictionaries? People and a table: CSV. People and running text: text. Only the program, and objects: binary.

## Practice: ten tasks: text, binary or CSV?

**1.** The store's notice for the window, to be printed: "Sale on Friday, 20% off".

??? success "Answer"

    **Text**: it is for people to read, line by line.

**2.** The day's orders, to be opened by the accounts team in a spreadsheet.

??? success "Answer"

    **CSV**: a table that a spreadsheet opens.

**3.** A game saves the player's level, score and a list of items, and loads them next time.

??? success "Answer"

    **Binary**: Python objects that only the program reads back, with their types.

**4.** A log of every login, one line each, read by a person when something goes wrong.

??? success "Answer"

    **Text**: lines written for people.

**5.** The marks of a class, to be sent to the school office, which uses a spreadsheet.

??? success "Answer"

    **CSV**: rows of fields that people and spreadsheets share.

**6.** An app keeps each customer as a dictionary, with a list of past orders inside it.

??? success "Answer"

    **Binary**: a dictionary holding a list: `pickle` keeps it as it is; CSV would flatten it into strings.

**7.** A teacher's comments on each project, a paragraph each.

??? success "Answer"

    **Text**: running text, not fields.

**8.** A price list that another shop's program will read.

??? success "Answer"

    **CSV**: plain text in a table form that any program can read; a pickled file can be read only by Python, and loading a stranger's pickle is unsafe.

**9.** A quiz app keeps its questions, each a list `[question, options, answer]`, for its own use.

??? success "Answer"

    **Binary**: lists that come back as lists, with no splitting.

**10.** The readings of a temperature sensor, every minute, to be drawn as a chart in a spreadsheet.

??? success "Answer"

    **CSV**: a time and a number in each row: a table for a spreadsheet.

**In the papers** this is a 1- or 2-mark "one difference" question; the book's model answer is in the Exam Corner.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
