# Chapter 5: Files and text files: True or false (8)

*Chapter 5 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

**Q1.** State whether the following statement is True or False: `open("New.txt", "w")` makes the file when it is not there. *(E · 5.4)*

**Answer.** True. *Why:* It made an empty file of 0 bytes.

**Q2.** State whether the following statement is True or False: Two calls of `f.read(3)`, one after the other, give the same three characters. *(E · 5.6)*

**Answer.** False. *Why:* The second goes on from the pointer: the two give `Kur` and `ta`.

**Q3.** State whether the following statement is True or False: `readlines()` straight after one `readline()` gives every line of the file. *(E · 5.6)*

**Answer.** False. *Why:* It gives the lines that are left: 2 of the 3 lines of `Stock.txt`.

**Q4.** State whether the following statement is True or False: `f.write()` can be used on a file opened with `open("Stock.txt")`. *(E · 5.5)*

**Answer.** False. *Why:* The default mode is `r`, which only reads: `io.UnsupportedOperation: not writable`.

**Q5.** State whether the following statement is True or False: `f.seek(0)` empties the file. *(E · 5.7)*

**Answer.** False. *Why:* `seek()` only moves the pointer; the file was unchanged.

**Q6.** State whether the following statement is True or False: On Windows, `tell()` at the end of `Stock.txt` gives more than the number of characters `read()` gives. *(M · 5.7)*

**Answer.** True. *Why:* `tell()` gives 34 bytes, `read()` 31 characters: each line end is two bytes on the disk.

**Q7.** State whether the following statement is True or False: The `close()` call is not needed for a file opened by `with`. *(E · 5.3)*

**Answer.** True. *Why:* After the block, `f.closed` is `True`.

**Q8.** State whether the following statement is True or False: `open("Stock.txt")` looks for the file in the folder of the Python program, wherever it is run from. *(M · 5.2)*

**Answer.** False. *Why:* It looks in the working folder. Run from another folder, the same program stopped with `FileNotFoundError`.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
