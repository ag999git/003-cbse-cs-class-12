# Chapter 6: Binary files and CSV files: Fill in the blanks (6)

*Chapter 6 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** `pickle.______(record, f)` writes one record to a binary file. *(E · 6.2)*

**Answer.** `dump`. *Why:* Its pair `load(f)` reads one back.

**Q2.** A fourth `pickle.load()` on a file of three records raises ______. *(E · 6.2)*

**Answer.** `EOFError`. *Why:* The reading loop catches it to stop.

**Q3.** Every field that `csv.reader()` gives is of the type ______. *(E · 6.7)*

**Answer.** `str`. *Why:* Even the amount: `type(row[3])` is `str`.

**Q4.** The module that writes and reads CSV files is ______. *(E · 6.6)*

**Answer.** `csv`. *Why:* It has `writer()` and `reader()`.

**Q5.** To read and write a binary file without emptying it, it is opened in mode ______. *(M · 6.5)*

**Answer.** `"rb+"`. *Why:* It needs the file and keeps every record; `wb+` would empty it first.

**Q6.** `______(reader)` before the loop throws away the header row. *(E · 6.7)*

**Answer.** `next`. *Why:* It takes one row from the reader.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
