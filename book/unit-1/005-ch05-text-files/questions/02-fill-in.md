# Chapter 5: Files and text files: Fill in the blanks (6)

*Chapter 5 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

**Q1.** `f.______()` gives the place of the file pointer, counted in bytes from the start of the file. *(E · 5.7)*

**Answer.** `tell`. *Why:* After one `readline()` of `Stock.txt`, it gives `12` on Windows.

**Q2.** To add lines at the end of a file and keep the lines already in it, the file is opened in mode ______. *(E · 5.4)*

**Answer.** `"a"` (or `"a+"`, to read as well). *Why:* `w` would empty the file first.

**Q3.** In `print(line, end="")`, the `end=""` stops `print()` from adding ______. *(E · 5.6)*

**Answer.** a second line end. *Why:* `line` has its own `\n`; without `end=""` there is a blank line after each line.

**Q4.** `f.readlines()` gives a ______ of strings, one for each line left in the file. *(E · 5.6)*

**Answer.** list. *Why:* For the four lines of `Sizes.txt` it gives a `list` of 4 strings.

**Q5.** A path that begins at the drive, such as `D:\Shop\Bills.txt`, is called a(n) ______ path. *(E · 5.2)*

**Answer.** absolute. *Why:* It names the same file from any working folder.

**Q6.** A file opened by a `with` statement is closed ______ at the end of the block, even when an error stops the block. *(M · 5.3)*

**Answer.** by itself (no `close()` is needed). *Why:* A program that wrote `x` and then divided by 0 still left `x` in the file.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
