# Chapter 6: Binary files and CSV files: the Colab notebook

*Chapter 6 · Try it. The programs of the chapter in a notebook you can run in your browser: 48 programs, from section 6.1 to the questions, with every file they read.*

**[Open "Notebook 6: Binary files and CSV files" in Colab](https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/ch06-binary-and-csv-files.ipynb)**

Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each program into IDLE, with the files from the [data-files page](data-files.md).

**How to use it.** Run the first cell: it makes the 21 files of the chapter, the `.dat` files with `pickle`. Then run a program and compare its output with the book; open a CSV file it wrote with the folder icon on the left (a `.dat` file shows only odd signs: read it back with the reading loop). Then change it: another mode, another test. 15 programs change a file of the first cell; a note after each says to run the first cell again. 4 programs stop with Python's message on purpose, as the book shows.

**Colab is Linux, and the outputs are the same.** A pickled file has the same bytes on any computer, so every `tell()` gives the book's number. Only a CSV file written without `newline=""` differs: the blank rows of Figure 6.6 come on Windows only.

| Section | Programs |
| --- | --- |
| 6.1 | A list into a text file |
| 6.2 | Writing three records, load() four times, The reading loop |
| 6.3 | Add customers, Show all customers, One dump for the whole file |
| 6.4 | Search with a test, Copy and count, The practical |
| 6.5 | Add 50 points, The practical, In place: the file breaks |
| 6.6 | Writing the day's orders, The header only once |
| 6.7 | Every row as a list, Count and total, Strings and numbers, Copy the big orders, The practical |
| Questions | Four mistakes, Q7 answer, Q9 answer, Q10 answer, Q11 answer, Q12 answer, Q13 answer, Q14 answer, Q15 answer, Q16 answer, Q17 answer, Q18 answer, Q19 answer, Q20 answer, Q21 answer, Q22 answer, Q23 answer, Q24 answer, Q25 answer, Q26 answer, Q27 answer, Q28 answer, Q29 answer, Q30 answer, Q31 answer, Q32 answer, Q33 answer, Q34 answer |
