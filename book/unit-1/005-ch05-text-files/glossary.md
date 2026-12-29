---
robots: noindex
---

# Chapter 5: Files and text files: glossary

*Chapter 5 · Practise and revise. The 22 words of the "New words" lists, in alphabetical order, with the section that teaches each. The six modes are in the table of the [one-page summary](revise-one-page-summary.md) and on the [flashcards](flashcards.md). These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.*

| Word | Meaning | Section |
| --- | --- | :-: |
| **Absolute path** | a path from the drive, the top of the tree: it finds the file from any folder. | 5.2 |
| **Append** | to add at the end, after what is already there, as `a` and `a+` do. | 5.4 |
| **Binary file** | a file of bytes in a form that only a program understands, such as a photo, a song or Python data saved by `pickle` (Chapter 6). | 5.1 |
| **Buffer** | a part of memory where written data waits before it is sent to the disk, a block at a time. | 5.3 |
| **CSV file** | a text file whose lines are rows of values split by commas: comma-separated values (Chapter 6). | 5.1 |
| **End of the file** | the place after the last character. A read there finds nothing and gives an empty result. | 5.6 |
| **`endswith(s)`** | gives `True` if the string ends with `s`. Both tell capital letters from small ones. | 5.8 |
| **File** | a named collection of data kept on a disk, a pen drive or a phone's storage. It stays after the program and the computer stop. | 5.1 |
| **File object** | what `open()` gives: the program's handle on the open file. Its methods read, write and close the file. | 5.3 |
| **File pointer** | the place in an open file where the next read or write starts. Every read moves it on. | 5.7 |
| **Line end** (`\n`) | the character that ends each line of a text file. It is part of the line, and reading keeps it. | 5.6 |
| **Mode** | a short string given to `open()` that says what the program will do with the file: read it, write it, or add to it. | 5.3 |
| **Offset** | a distance in bytes, counted from a starting point: the start of the file, the pointer, or the end. | 5.7 |
| **Parent folder** (`..`) | the folder one level up. | 5.2 |
| **Path** | the folders that lead to a file, then its name, split by `\` on Windows (and by `/` on Colab and Linux). | 5.2 |
| **Relative path** | a path from the **working folder**, the folder the program is run from: it is shorter, and it works only from there. | 5.2 |
| **`startswith(s)`** | a string method that gives `True` if the string begins with `s`: `"ERROR: late".startswith("ERROR")` is `True`. | 5.8 |
| **Text file** | a file of characters, in lines. Each line but perhaps the last ends with a line end, `\n`. A person can read it in any text editor. | 5.1 |
| **`with` statement** | a statement that opens a file for the block under it and closes it when the block ends. | 5.3 |
| **Write over** | to put new characters in the place of old ones, as `r+` does at the start of a file. | 5.4 |
| **`write(string)`** | writes one string at the pointer and gives the number of characters written. | 5.5 |
| **`writelines(list)`** | writes every string of a list, one after another, and gives `None`. | 5.5 |


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.
