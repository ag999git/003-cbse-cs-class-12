# Chapter 5: Files and text files: the Colab notebook

*Chapter 5 · Try it. The programs of the chapter in a notebook you can run in your browser: 47 programs, from section 5.2 to the questions, with every file they read.*

**[Open "Notebook 5: Files and text files" in Colab](https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/ch05-text-files.ipynb)**

Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each program into IDLE, with the files from the [data-files page](data-files.md).

**How to use it.** Run the first cell: it makes the 25 files of the chapter. Then run a program and compare its output with the book; open the file it wrote with the folder icon on the left. Then change it: another mode, another read call, another test. 7 programs change a file of the first cell; a note after each says to run the first cell again. 4 programs stop with Python's message on purpose, as the book shows.

**Colab is Linux.** A line end is one byte there and two on Windows, so 1 programs print other numbers for `tell()` or `seek()` than the book; the notebook gives both, beside each one.

| Section | Programs |
| --- | --- |
| 5.2 | A path in a string |
| 5.3 | Open read close, No such file, with closes it |
| 5.4 | r+ writes over, a+ reads after seek, Read in mode a, Write after close |
| 5.5 | write adds no line end, A number for write, Turned into a string, writelines, Append a line |
| 5.6 | The whole file at once, A few characters, one line, Every line in a list, A loop over the file |
| 5.7 | Moving the pointer |
| 5.8 | The steps in a program, Practical 1, Practical 2, Practical 3 |
| Questions | EC4, Q7, Q8 answer, Q12 answer, Q14 answer, Q15 answer, Q16 answer, Q17 answer, Q18 answer, Q19 answer, Q20 answer, Q21 answer, Q22 answer, Q23 answer, Q24 answer, Q25 answer, Q26 answer, Q27 answer, Q28 answer, Q29 answer, Q30 answer, Q31 answer, Q32 answer, Q33 answer, Q34 answer |
