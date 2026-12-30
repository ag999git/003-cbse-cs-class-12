---
robots: noindex
---

# Chapter 6: Binary files and CSV files: the Exam Bytes

*Chapter 6 · Practise and revise. The 20 Exam Bytes and the 8 Quick checks of the chapter in one place, in the order of the book. Read them the evening before the paper; for a Quick check, answer before you read the answer. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.*

## 6.1 Binary files and `pickle`

**1.** *(Quick check)* **From Chapter 5.** (1) What does `f.write(250)` do on a text file opened in `w`? (2) What type is each item of `"101,Asha,250\n".split(",")`? **Answer.** (1) It stops with `TypeError: write() argument must be str, not int`. (2) `str`, the number too: a text file keeps only characters.

**2.** **Never unpickle a file from someone you do not trust.** Pickled bytes can be made to run a program when they are loaded; open only the files your own programs wrote.

## 6.2 `dump()` and `load()`

**3.** **`seek()` and `tell()` in the papers:** CBSE 2024 (supplementary) asked the purpose of each, 1 mark each; the sample paper 2026–27 asks the difference, with an example (one of two choices). The model answers are in Chapter 5, Exam Corner.

## 6.3 Create, add and show

**4.** *(Quick check)* **Predict.** How many `load()` calls work after one `dump([1, 2, 3], f)`, and after three, `dump(1, f)`, `dump(2, f)`, `dump(3, f)`? **Answer.** One, which gives the list; three. One object for each `dump()`.

## 6.4 Search

**5.** **`found = False` goes before the loop, never inside it.** Inside, it would go back to `False` at every record, so after the loop it would tell only whether the last record matched. Set it to `True` only under the `if`.

**6.** **"Copy" in a question** means: read one file and write the matching records to another; the first file is not changed. Open the second with `wb`, unless the question says "add to" it.

## 6.5 Update

**7.** Until step 3 only the list changes: a program that stops before it leaves the file as it was.

**8.** `wb` empties the file the moment it opens it: read all the records first, then open with `wb`.

**9.** *(Quick check)* (1) The marks of roll 2 must go up by 5. Write the change line, with the record in `rec`. (2) A fare in `rec[4]` must go up by 10%. Write the change line. (3) Which mode for step 1, and which for step 3? **Answer.** (1) `if rec[0] == 2: rec[2] = rec[2] + 5`. (2) `rec[4] = rec[4] * 1.1`. (3) `rb`, then `wb`.

**10.** **Why not change the record inside the file?** A changed record may not fit its old place: 80 and 130 take one byte each, 300 two. Read all, change, write all back works for every change.

## 6.6 CSV files and `writer()`

**11.** A CSV file is a text file: Notepad shows it, and its mode has no `b`.

**12.** *(Quick check)* (1) What does `writer.writerow([501, "Kurta", 2, 1598])` write in the file? (2) What does the call give back? (3) Three rows written without `newline=""` are read back with `csv.reader()`. How many lists come back? **Answer.** (1) The line `501,Kurta,2,1598` and `\r\n`. (2) `18`, the characters written: 16 and the two of `\r\n`. (3) Six: each row, and an empty list `[]` after it.

**13.** Write `newline=""` in every CSV `open()`, for reading as well as writing: the `csv` module's own guide asks for it.

**14.** *(Quick check)* **Predict.** How many fields does `writer.writerow("PYTHON")` write? **Answer.** Six, `P,Y,T,H,O,N`: `writerow()` goes over a string one character at a time. `writerow(["PYTHON"])` writes one field.

## 6.7 Reading a CSV file with `reader()`

**15.** `int()` for whole numbers, `float()` for amounts with paise: `int("150.75")` stops with `ValueError`.

**16.** **An id is not a number to add.** An order id or a roll number, such as `"007"`, is only compared, so it can stay a string: `int("007")` is `7`, and the zeros are lost. Turn into numbers only the fields used in a sum or a `>` test.

## 6.8 Text, binary or CSV?

**17.** **One difference of a binary file over a CSV file:** a binary file gives the record back as a Python object equal to the one written, numbers as numbers; a CSV file gives every field as a string, to be turned back with `int()` or `float()`.

## Exam Corner: model answers

**18.** *(Quick check)* (1) Which steps of Figure 6.7 does a function take that counts the records with marks above 90? (2) Which steps of Figure 6.8 does a function take that adds a row? (3) In which step of Figure 6.8 does `int()` come? (4) In step 2 of an update, which mode? **Answer.** (1) 1, 2, 3 and 5 to 9: the test of step 7 adds 1 to the count, and step 8 shows or returns it. (2) 1 to 4 and 9. (3) Step 7, before the test. (4) `rb`; the file is opened again with `wb` in step 8.

## Quick practice: objective questions

**19.** *(Quick check)* True or false: `pickle.load(f)` works on a file `f` opened in `wb`. **Answer.** False: `load()` reads, so the file needs `rb`.

**20.** **A 1-mark question on modes:** read the verb. "Reads": `r` or `rb`; "adds": `a` or `ab`; "creates" or "overwrites": `w` or `wb`. A `+` adds the other of reading and writing, and `b` makes the file binary. `rb+` reads and writes and keeps the file; `wb+` empties it first.

## Questions with answers

**21.** **Assertion–Reason in four checks:** is A true? Is R true? If both are, does R give the reason for A? Only then is it (a).

**22.** "Display" in a question means `print()`; "return" means give the value back with `return`. Do the one asked: the marking schemes give ½ mark to returning.

**23.** A row from `csv.reader()` is a list: `row[0]`, `row[1]` … in the order of the question's fields.

**24.** *(Quick check)* Which mode? (1) "Append records to `STOCK.DAT`". (2) "Create `STOCK.DAT` and write records". (3) "Add a row to `Orders.csv`". (4) "Count the rows of `Sales.csv`". **Answer.** (1) `ab`. (2) `wb`. (3) `a`, with `newline=""`. (4) `r`, with `newline=""`.

**25.** **Read the file's form from the question.** "Records `[code, description, price]`" means one list for each record, one `dump()` each, and the reading loop to get them back. Then use the field's position: the price is `rec[2]`.

**26.** **One dictionary, or one for each record?** Read the question: "written by one `dump()`" (Q22) means one `load()` gives the whole file; "each record is a dictionary" (Q31) means the reading loop, one `load()` for each. The first is searched with `for key in d`, the second record by record.

**27.** "Write a program" needs no `def`; "write a function" needs `def` with the name the question gives.

## Summarise · Visualise · Remember

**28.** **The end of a file, three ways:** a text file's `read()` gives `''`, a loop over `csv.reader()` simply stops, and `pickle.load()` raises `EOFError`. Only the binary reading loop needs `try … except`.


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.
