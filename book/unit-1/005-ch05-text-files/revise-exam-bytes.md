---
robots: noindex
---

# Chapter 5: Files and text files: the Exam Bytes

*Chapter 5 · Practise and revise. The 29 Exam Bytes and the 9 Quick checks of the chapter in one place, in the order of the book. Read them the evening before the paper; for a Quick check, answer before you read the answer. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.*

## 5.1 Why files

**1.** **A `.txt` name does not make a text file.** The name only tells other programs what to expect: a photo renamed `photo.txt` is still bytes, and a text editor shows it as odd characters.

## 5.2 Paths

**2.** **A path in `open()` is a string.** From `C:\Store`, `open(r"C:\Store\Orders\May.txt")` and `open("Orders/May.txt")` open the same file. A folder missing from the path gives `FileNotFoundError`, as a missing file does.

## 5.3 Opening and closing a file

**3.** **The mode is a string:** `open("Stock.txt", r)`, without the quotes, is a `NameError`.

**4.** **`open()` reads nothing.** It finds the file, gives a file object and puts the pointer at the start; nothing comes from the file until a method such as `read()` is called.

## 5.4 The six modes

**5.** *(Quick check)* Which modes make the file if it is not there? **Answer.** `w`, `w+`, `a` and `a+`; only `r` and `r+` need it.

**6.** **`r+` neither empties the file nor adds at its end:** it writes over the characters at the pointer, as the `XYllo` row of the table of six modes shows.

**7.** *(Quick check)* A program adds today's orders to `Orders.txt` and must never lose the old ones. Which mode? **Answer.** `a`: it keeps the file and writes at its end; `w` would empty it first.

## 5.5 Writing to a text file

**8.** **`writelines()` puts nothing between the strings.** `writelines(["Kurta", "Shirt"])` writes `KurtaShirt` on one line: it is the same as calling `write()` on each string in turn.

**9.** **`print()` adds; `write()` does not.** `print("Total", 50)` puts a space between its values and a line end after them; for the same line in a file, `f.write("Total " + str(50) + "\n")` is needed.

## 5.6 Reading

**10.** **One open file, one pointer.** All the reads share it: `read(5)` and then `readline()` give the first 5 characters and then the rest of the **same** line, not the next line.

**11.** *(Quick check)* What does `f.readline(20)` give just after `f = open("Stock.txt")`? **Answer.** `'Kurta M 12\n'`: the line ends before 20 characters.

**12.** *(Quick check)* What does `print(len(f.read()))` show for `Stock.txt`, just opened? **Answer.** `31`: lines of 11, 10 and 10 characters, each line end read as one `\n`. On the disk the file is 34 bytes (section 5.7).

## 5.7 `seek()` and `tell()`

**13.** **`seek(0)` is the way back to the start:** to read a file a second time, or to read what `w+` or `a+` has just written.

**14.** **`tell()` never moves the pointer.** It only reports where the pointer is, so it can be called between any two reads without changing what they give.

## 5.8 Working with the data in a text file

**15.** **Return or display?** Read the verb of the question: "returns" needs `return count` in the function and a `print()` of the call; "displays" needs `print()` inside the function.

**16.** **The lab test gives 8 marks for a Python program:** 60% for its logic, 20% for its documentation and 20% for the quality of its code. A comment at the top and names such as `count_letters` count towards the last two parts.

**17.** **Make the data file first.** Type its lines in a text editor and save the file, as `Motto.txt`, in the program's folder; a program run from IDLE then finds it by its name alone.

**18.** *(Quick check)* Which of the three practicals reads characters, which words, and which lines? **Answer.** Practical 2 characters (`read()`), Practical 1 words (`split()` on each line), Practical 3 lines (`readlines()`).

**19.** **`with` or `close()`: both get the marks.** The marking schemes accept `with open(...) as f:` and also `f = open(...)` with `f.close()` at the end. Do not mix them: a file opened by `with` needs no `close()`.

## The questions

**20.** *(Quick check)* True or false: (1) `readlines()` gives each line without its `\n`. (2) `r+` empties the file. **Answer.** (1) False: each line keeps its `\n`, except perhaps the last. (2) False: only `w` and `w+` empty a file; `r+` writes over the characters at the pointer.

**21.** **Write down the pointer's place after each call,** as in the table under Q2: the next read starts from there.

**22.** *(Quick check)* What does `f.tell()` give just after `f = open("Stock.txt")`, and just after `f = open("Stock.txt", "a")`? **Answer.** `0` and `34`: `r` puts the pointer at the start, `a` at the end.

**23.** **`w` makes the file.** `open("errorlog.txt", "w")` needs no file to be there: it makes `errorlog.txt` in the program's folder, or empties the one that is there.

**24.** **`seek(0)` and `seek(0, 0)` are the same:** 0 is the default `from`.

**25.** **Every string to `write()` ends with `\n`** when it is to be a line of its own.

**26.** *(Quick check)* A function loops over `f.read().split()`. Do its words keep their line ends? **Answer.** No: `split()` breaks at the line ends and leaves them out.

**27.** *(Quick check)* Why does Q14 read the file with `read()`, and not line by line? **Answer.** A sentence can go on into the next line; a loop over the lines would cut it at the line end.

**28.** **Count in the loop, print after it.** A `print(count)` inside the loop shows a running count on every turn, not the answer.

**29.** **`in` on a line finds part of a word; `in` on `line.split()` finds a whole word.**

**30.** **A word keeps its punctuation.** `split()` breaks only at white space (spaces, tabs and line ends), so `below.` and `here,` keep their full stop and comma.

**31.** **"Ignore trailing white spaces"** in a paper's hint means `rstrip()`: it takes the spaces and the line end off the right of the line.

**32.** **Read the question twice:** its nouns say what to read, its verbs what to do.

**33.** **"Case-sensitive" means the letters exactly as written:** `"ERROR"` is not `"Error"`. "Case-insensitive" means test on `lower()`, as Q25 does.

**34.** **A differentiate answer has two sides.** Say what each mode does to a file that is already there, and where it writes; a table of two columns, point against point, is the clearest form.

**35.** **A blank line has no words.** `line.split()` gives `[]`, and `[][0]` is an `IndexError`: test the length first, as Q26 does.

**36.** **`>` or `>=`?** "Longer than 5" and "more than 5" are `> 5`; "5 or more" and "at least 5" are `>= 5`; "fewer than 4" is `< 4`.

**37.** **`isdigit()` tests the whole word:** `"2021,".isdigit()` is `False`, so a year with a comma after it is missed; `word.strip(",.")` first takes the comma off.

**38.** **One line, one display.** When a word of the line passes the test, `break` ends the loop over its words, so the line is not shown twice.


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.
