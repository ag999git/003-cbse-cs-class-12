---
robots: noindex
---

# Chapter 6: Binary files and CSV files: one-page summary

*Chapter 6 · Practise and revise. The whole chapter on one page: the ten points to learn by heart, the "In one line" sentences, the six binary modes, text against CSV against binary, the steps of the binary-file and CSV functions, and what the papers ask. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.*

## Ten points to learn by heart

- **Pickling**: an object to bytes (`dump()`); **unpickling**: bytes to the object (`load()`).
- **`pickle.dump(obj, f)`**: the object first; gives `None`; `f` in `wb` or `ab`.
- **`pickle.load(f)`**: the next object (one record, or a whole list); `EOFError` at the end; `f` in `rb`.
- **`wb`** creates (empties); **`ab`** adds; **`rb`** reads; `rb` never makes a file.
- **Update**: read all, change in a list, write all back with `wb`.
- **CSV**: a text file of rows, fields split by commas; `import csv`.
- **`newline=""`** in every `open()` of a CSV file.
- **`csv.writer(f)`**; `writerow(list)` one row; `writerows(list of lists)` many.
- **`csv.reader(f)`**: each row a list of **strings**; `int()` before a number test.
- **`next(reader)`** skips the header row.

## In one line

| Section | In one line |
| --- | --- |
| 6.1 Binary files and `pickle` | pickling turns a Python object into bytes and unpickling turns them back; a binary file is opened in `rb`, `wb`, `ab`, `rb+`, `wb+` or `ab+`, and "r keeps, w wipes, a adds" still holds. |
| 6.2 `dump()` and `load()` | `pickle.dump(record, file)` writes one object (here a record) and gives `None`; `pickle.load(file)` gives the next object; at the end `load()` raises `EOFError`, so records are read with `while True` inside `try … except EOFError`. |
| 6.3 Create, add and show | create a file with `wb`, add records with `ab`, one `dump()` for each record; show them all with `rb` and the reading loop; a file written as one object is read by one `load()`. |
| 6.4 Search | a search is the reading loop with a test; a flag tells after the loop whether anything matched; to copy, dump each match to a second file opened in `wb`, and count it if the question asks. |
| 6.5 Update | to update a binary file, read all the records into a list, change the ones that match, and write them all back with `wb`; changing a record in place with `rb+` breaks the file when the record grows or shrinks. |
| 6.6 CSV files and `writer()` | `import csv`, open in `w` or `a` with `newline=""`, `writer = csv.writer(f)`, then `writerow(list)` for one row or `writerows(list of lists)` for many; write the header only when `f.tell() == 0`. |
| 6.7 Reading a CSV file with `reader()` | `csv.reader(f)` gives each row as a list of strings; `next(reader)` skips the header; turn a number field into a number with `int()` or `float()` before adding or comparing it. |
| 6.8 Text, binary or CSV? | text for people, CSV for tables that people and spreadsheets share, binary for Python objects that come back with their types. |


## The six binary modes (Table 6.2)

| Mode | Like | What it does | If the file is not there | The pointer starts |
|:-:|:-:|---|---|---|
| `rb` | `r` | reads only | `FileNotFoundError` | at the start |
| `wb` | `w` | writes only; **empties** a file that is there | makes it | at the start |
| `ab` | `a` | writes only, at the end; keeps the records | makes it | at the end |
| `rb+` | `r+` | reads and writes; keeps the records | `FileNotFoundError` | at the start |
| `wb+` | `w+` | writes and reads; **empties** the file | makes it | at the start |
| `ab+` | `a+` | reads, and writes at the end | makes it | at the end |

## Text, CSV or binary? (Table 6.9)

| | Text file | CSV file | Binary file |
|---|---|---|---|
| Holds | lines of characters | rows of fields split by commas, as text | bytes made by `pickle` |
| Read by people? | yes, in any text editor | yes, in a text editor or a spreadsheet | no: only by a program |
| Module | none | `csv` | `pickle` |
| Opened in | `r`, `w`, `a` (and `+`) | `r`, `w`, `a`, with `newline=""` | `rb`, `wb`, `ab` (and `+`) |
| Written with | `write()`, `writelines()` | `writer.writerow()`, `writerows()` | `pickle.dump()` |
| Read with | `read()`, `readline()`, `readlines()` | `csv.reader()` | `pickle.load()` |
| A record comes back as | a string | a list of strings | an equal object: a list, with its numbers |
| At the end of the file | `''` | the loop ends | `EOFError` |

## The binary-file function in steps (Figure 6.7)

1. Start: `def` and the name.
2. `import pickle`; open the file: `rb` to read, `ab` to add, `wb` to create or write back.
3. Does the task add a record?
4. If yes: `input()` the values, with `int()` or `float()`; `pickle.dump(rec, f)`.
5. If not: `try:` and a `while True` loop, once.
6. `rec = pickle.load(f)`: got a record? `EOFError` means no: go to step 8.
7. Test it; show, copy, count or change it. Back to step 6.
8. After the loop: write all back with `wb` (an update), give the count, or the "not found" message.
9. End.

## The CSV function in steps (Figure 6.8)

1. Start: `def` and the name.
2. `import csv`; open the file with `newline=""`: `a` to add, `w` to create, `r` to read.
3. Does the task write a row?
4. If yes: `w = csv.writer(f)`; `w.writerow(row)`, the header first if the question asks.
5. If not: `r = csv.reader(f)`, and `next(r)` if there is a header, once.
6. Another row? `for row in r:` takes it; the loop ends when none is left.
7. `int()` or `float()` the number fields; test; count, total, show or write. Back to step 6.
8. After the loop: show or return the count or the total.
9. End.

## What the exam asks

| Topic | Typical question | Marks | How often |
|---|---|:-:|:-:|
| The binary-file program | Add records; show, search or copy them; update a field | 5 (2 + 3) | ★★★ |
| The CSV program | Add a row; count, show or total the rows that pass a test | 4 (2 + 2) | ★★★ |
| Binary modes | The mode to read only, or to add records | 1 | ★★ |
| Assertion and reason | `dump()` on a file opened `rb`; CSV is text; `rb` does not make a file | 1 | ★★ |
| Binary, CSV or text | One difference | 1–2 | ★ |

The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.
