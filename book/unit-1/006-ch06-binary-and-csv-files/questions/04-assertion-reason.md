# Chapter 6: Binary files and CSV files: Assertion and reason (6)

*Chapter 6 · Questions (online). One mark each. For each pair, choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** **Assertion (A):** The reading loop of a binary file has `except EOFError:`. **Reason (R):** `pickle.load()` raises `EOFError` when no object is left to read. *(E · 6.2)*

**Answer.** (a). *Why:* R is why A is needed: the loop has no other way to stop.

**Q2.** **Assertion (A):** The amounts read from a CSV file are turned into numbers with `int()` before they are added. **Reason (R):** `csv.reader()` gives every field as a string. *(E · 6.7)*

**Answer.** (a). *Why:* Without `int()`, `+` would join the strings.

**Q3.** **Assertion (A):** Changing a record in place with `rb+` is always safe. **Reason (R):** `rb+` opens the file without emptying it. *(M · 6.5)*

**Answer.** (d). *Why:* A is false: a record that grows or shrinks breaks the next one. R is true.

**Q4.** **Assertion (A):** A binary file opened in `wb` keeps the records already in it. **Reason (R):** `wb` writes bytes, not text. *(E · 6.3)*

**Answer.** (d). *Why:* A is false: the file was empty after `wb`. R is true, but about something else.

**Q5.** **Assertion (A):** `next(reader)` before the loop keeps the header out of a count. **Reason (R):** `next(reader)` gives the last row of the file. *(E · 6.7)*

**Answer.** (c). *Why:* R is false: it gives the next row, here the first, `order_id,…`.

**Q6.** **Assertion (A):** `pickle` can keep a dictionary in a binary file. **Reason (R):** `pickle` comes with Python and needs no installing. *(E · 6.1)*

**Answer.** (b). *Why:* Both are true, but A is true because `pickle` keeps any Python object, not because it comes with Python.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
