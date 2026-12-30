# Chapter 6: Binary files and CSV files: True or false (8)

*Chapter 6 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** State whether the following statement is True or False: `open("None.dat", "rb")` makes the file when it is not there. *(E · 6.1)*

**Answer.** False. *Why:* Every mode with `r` needs the file: `FileNotFoundError`.

**Q2.** State whether the following statement is True or False: After `pickle.dump([5, 6], f)`, `pickle.load()` gives the string `"[5, 6]"`. *(E · 6.2)*

**Answer.** False. *Why:* It gives a `list`, equal to the one dumped.

**Q3.** State whether the following statement is True or False: `writerow()` puts the line end after the row by itself. *(E · 6.6)*

**Answer.** True. *Why:* The file held `Cap,2` and the two bytes `\r\n`.

**Q4.** State whether the following statement is True or False: A binary file opened in `ab` has its pointer at the end of the file. *(E · 6.3)*

**Answer.** True. *Why:* `tell()` gave 82, the size of `Customers.dat`.

**Q5.** State whether the following statement is True or False: The number of records in a binary file is its size in bytes divided by the size of one record. *(M · 6.2)*

**Answer.** False. *Why:* Records differ in size: 27, 27 and 28 bytes here. Only reading them all counts them.

**Q6.** State whether the following statement is True or False: `next(reader)` after the last row of a CSV file raises `EOFError`. *(M · 6.7)*

**Answer.** False. *Why:* It raises `StopIteration`; `EOFError` belongs to `pickle.load()`.

**Q7.** State whether the following statement is True or False: Opening `Sales.csv` in `"w"` keeps its rows, so that new rows can follow them. *(E · 6.6)*

**Answer.** False. *Why:* The file was empty after it: that is `"a"`, not `"w"`.

**Q8.** State whether the following statement is True or False: `csv.reader()` can read a CSV file opened in `"rb"`. *(M · 6.7)*

**Answer.** False. *Why:* The reader needs strings, and stopped with `_csv.Error`.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
