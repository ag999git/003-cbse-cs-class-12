# Chapter 5: Files and text files: Assertion and reason (6)

*Chapter 5 · Questions (online). One mark each. For each pair, choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

**Q1.** **Assertion (A):** `open("Notes.txt", "w")` leaves a file of 20 lines empty. **Reason (R):** Mode `w` writes from the start, and first removes what the file holds. *(E · 5.4)*

**Answer.** (a). *Why:* R is the reason: the program wrote nothing, and the file was left with 0 bytes.

**Q2.** **Assertion (A):** On Windows, `len(f.read())` is 31 for `Stock.txt`, but `f.tell()` then gives 34. **Reason (R):** Each line end is two bytes on the disk, and one character, `\n`, when Python reads it. *(M · 5.7)*

**Answer.** (a). *Why:* The program printed `31 34`: three line ends, one byte more each.

**Q3.** **Assertion (A):** A file opened in `w+` can be read straight away, and it gives its old text. **Reason (R):** `w+` both reads and writes. *(M · 5.4)*

**Answer.** (d). *Why:* A is false: `w+` empties the file first, so `read()` gave `''`. R is true.

**Q4.** **Assertion (A):** `readline()` gives an empty string at the end of the file. **Reason (R):** A blank line of the file is read as an empty string too. *(M · 5.6)*

**Answer.** (c). *Why:* R is false: a blank line is read as `"\n"`. For `Cap`, a blank line and `Belt`, the first two calls gave 'Cap\n' and '\n'. Only the end of the file gives `""`.

**Q5.** **Assertion (A):** `open("Orders\May.txt")` finds the file only when the working folder holds the folder `Orders`. **Reason (R):** A relative path is counted from the top folder of the drive. *(M · 5.2)*

**Answer.** (c). *Why:* R is false: a relative path is counted from the working folder. Run from inside `Orders`, the same line stopped with `FileNotFoundError`.

**Q6.** **Assertion (A):** Programs usually open files with `with`. **Reason (R):** `with` can open a file in any of the six modes. *(E · 5.3)*

**Answer.** (b). *Why:* Both are true, but the reason for `with` is that it closes the file by itself, even after an error; the modes are the same with or without it.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
