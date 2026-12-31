# The flowcharts of the 15 programs

*Chapter 14 · Section 14.2 · The flowchart of every program of Table 14.2 of the book, for part D of each entry (the steps). Each was drawn by a program from the code the book prints, and checked: walking the chart box by box, on the book's own data files and inputs, prints what the program prints and leaves the same files. The path of the book's own run is drawn in orange.*

**How to use them.** Write the steps of your entry first, in your own words, then compare them with the chart: each step below names the boxes it is made of. A chart is not the program: the examiner wants your own steps and your own code.

**Two shapes of the file programs.** A `with` block is drawn as what it does: a box that opens the file, the lines inside the block, and a box that closes it. The reading loop of a binary file, `pickle.load()` inside `while True` until `EOFError` (section 6.2 of the book), is drawn as a loop over the records: *Take the records of f*, *A record left?*, *rec = the next record*.

## 1. Each word of a text file separated by #

The book prints it in Chapter 5, section 5.8, Practical 1; [its online page](../../unit-1/005-ch05-text-files/more-5-8-the-text-file-function.md).

**Steps.**

1. Open the file (boxes 2 and 11).
2. Take its lines one by one (boxes 3 to 5).
3. Print each word of the line, each followed by # (boxes 6 to 9).
4. End the line on the screen (box 10).

![Flowchart: Each word of a text file separated by #](../../assets/images/ch14/c14-flow-01.png){ width="420" }

## 2. Vowels, consonants, capital and small letters of a text file

The book prints it in Chapter 5, section 5.8, Practical 2; [its online page](../../unit-1/005-ch05-text-files/more-5-8-the-text-file-function.md).

**Steps.**

1. Set the four counters to 0 (box 2).
2. Read the whole file into one string (boxes 2 and 3).
3. Take its characters one by one (boxes 4 to 6).
4. Is it a letter at all? (box 7).
5. A vowel or a consonant? (boxes 8 to 10).
6. A capital or a small letter? (boxes 11 to 13).
7. Print the four counts (boxes 14 to 17).

![Flowchart: Vowels, consonants, capital and small letters of a text file](../../assets/images/ch14/c14-flow-02.png){ width="420" }

## 3. Copy the lines without the letter a to another file

The book prints it in Chapter 5, section 5.8, Practical 3; [its online page](../../unit-1/005-ch05-text-files/more-5-8-the-text-file-function.md).

**Steps.**

1. Read every line of the first file into a list (box 2).
2. Open the second file to write (boxes 3 and 9).
3. Take the lines one by one; write a line only if it has no a (boxes 4 to 8).
4. Say how many lines were read (box 10).

![Flowchart: Copy the lines without the letter a to another file](../../assets/images/ch14/c14-flow-03.png){ width="420" }

## 4. A binary file of roll numbers and names: search a roll number

The book prints it in Chapter 6, section 6.4, the practical; [its online page](../../unit-1/006-ch06-binary-and-csv-files/more-6-4-search.md). The chart draws search_roll(), the half of the program that searches; create_file() writes the file first, as the book shows.

**Steps.**

1. Read the roll number to find; nothing found yet (boxes 2 and 3).
2. Open the file and take its records one by one (boxes 3 to 6 and 10).
3. If the record's roll number matches, print its name (boxes 7 to 9).
4. If none matched, say so (boxes 11 and 12).

![Flowchart: A binary file of roll numbers and names: search a roll number](../../assets/images/ch14/c14-flow-04.png){ width="420" }

## 5. A binary file of roll numbers, names and marks: update the marks

The book prints it in Chapter 6, section 6.5, the practical; [its online page](../../unit-1/006-ch06-binary-and-csv-files/more-6-5-update.md).

**Steps.**

1. Read every record of the file into a list (boxes 2 to 7).
2. Read the roll number; nothing found yet (boxes 8 and 9).
3. Change the marks of the record that matches, in the list (boxes 10 to 14 and 17 to 19).
4. If one was found, write the whole list back with "wb" (boxes 15, 16 and 20 to 22).
5. If not, say so: the file is not changed (box 23).

![Flowchart: A binary file of roll numbers, names and marks: update the marks](../../assets/images/ch14/c14-flow-05.png){ width="420" }

## 6. A dice: random numbers from 1 to 6

The book prints the program and this chart in Chapter 14, section 14.3, the dice: throw, count, print, ask; the loop runs while `again` is `"y"`, and the totals come after it.

![Flowchart: the dice](../../assets/images/ch14/c14-dice.png){ width="460" }

## 7. A stack using a list, with a menu

The book prints the program and this chart in Chapter 7, section 7.4, the practical; [its online page](../../unit-1/007-ch07-stack/more-7-4-the-stack-as-functions.md). The chart draws the menu loop; each choice calls one of the functions of the stack, which Chapter 7 draws on its own.

![Flowchart: the stack menu](../../assets/images/ch14/c14-menu.png){ width="560" }

## 8. A CSV file of user ids and passwords: search a password

The book prints it in Chapter 6, section 6.7, the practical; [its online page](../../unit-1/006-ch06-binary-and-csv-files/more-6-7-csv-reader.md). The chart draws find_password(), the half that searches; create_users() writes the file first.

**Steps.**

1. Read the user id to find; nothing found yet (boxes 2 and 3).
2. Open the file and take its rows one by one (boxes 3 to 6 and 10).
3. If a row's first value is the user id, print its password (boxes 7 to 9).
4. If none matched, say so (boxes 11 and 12).

![Flowchart: A CSV file of user ids and passwords: search a password](../../assets/images/ch14/c14-flow-08.png){ width="420" }

## 9. Push the keys whose value passes a test: push_reorder()

The book prints it in Chapter 7, section 7.5, and Q16; [its online page](../../unit-1/007-ch07-stack/more-7-5-the-papers-programs.md).

**Steps.**

1. Take the keys of the dictionary one by one (boxes 2 to 4).
2. Push a key if its value is under 5 (boxes 5 and 6).

![Flowchart: Push the keys whose value passes a test: push_reorder()](../../assets/images/ch14/c14-flow-09a.png){ width="420" }

## 9. Pop until the stack is empty: pop_reorder()

The book prints it in Chapter 7, section 7.5, and Q16; [its online page](../../unit-1/007-ch07-stack/more-7-5-the-papers-programs.md).

**Steps.**

1. While the stack has an item, pop it and print it (boxes 2 and 3).
2. Then say it is empty, once (box 4).

![Flowchart: Pop until the stack is empty: pop_reorder()](../../assets/images/ch14/c14-flow-09b.png){ width="420" }

## 10. Count and total the rows of a CSV file

The book prints it in Chapter 6, section 6.7, "Count and total"; [its online page](../../unit-1/006-ch06-binary-and-csv-files/more-6-7-csv-reader.md).

**Steps.**

1. Set the count and the total to 0 (box 2).
2. Open the file; skip its header row (boxes 2, 3 and 8).
3. Take the rows one by one: add 1 to the count, the amount to the total (boxes 4 to 7).
4. Print both (box 9).

![Flowchart: Count and total the rows of a CSV file](../../assets/images/ch14/c14-flow-10.png){ width="420" }

## 11. Show the records of a binary file that pass a test

The book prints it in Chapter 6, section 6.4, "Search with a test"; [its online page](../../unit-1/006-ch06-binary-and-csv-files/more-6-4-search.md).

**Steps.**

1. Nothing found yet (box 2).
2. Open the file and take its records one by one (boxes 2 to 5 and 9).
3. Print a record whose points are above the limit (boxes 6 to 8).
4. If none passed, say so (boxes 10 and 11).

![Flowchart: Show the records of a binary file that pass a test](../../assets/images/ch14/c14-flow-11.png){ width="420" }

## 12. A function that takes a list and adds up its positive numbers

The book prints it in Chapter 3, section 3.11, Program 1; [its online page](../../unit-1/003-ch03-functions/more-3-11-programs.md).

**Steps.**

1. Start the total at 0 (box 2).
2. Take the numbers one by one (boxes 3 to 5).
3. Add a number only if it is positive (boxes 6 and 7).
4. Print the total (box 8).

![Flowchart: A function that takes a list and adds up its positive numbers](../../assets/images/ch14/c14-flow-12.png){ width="420" }

## 13. The bill-split app: try, except, else and finally

The book prints it in Chapter 4, section 4.6; [its online page](../../unit-1/004-ch04-exception-handling/more-4-6-putting-it-together.md). The program is one `try` statement, so this chart is drawn by hand: each box is named by the block it stands for. An error in either `input()` line, or in the division, sends the run to its `except` block; `else` runs only when there was none, and `finally` runs on every path.

**Steps.**

1. Read the bill and the number of friends (box 2).
2. Both typed as numbers? If not, the ValueError block says so (boxes 3 and 8).
3. No friends? Then the ZeroDivisionError block says so (boxes 4 and 5).
4. Otherwise work out the share, and the else block prints it (boxes 6 and 7).
5. On every path the finally block prints its line (box 9).

![Flowchart: the bill-split app](../../assets/images/ch14/c14-flow-13.png){ width="420" }

## 14. The case program on the store's product dictionary

The book prints the program and this chart in Chapter 14, section 14.2, as the model entry. The numbers in brackets are the steps of its part D; the four functions of step (2) do the work of steps (3) to (5).

![Flowchart: Program 14](../../assets/images/ch14/c14-products.png){ width="460" }

## 15. Program 15, task 8: is an order ID valid?

Table 14.2 of the book gives the task; the whole program, with its runs, is on the page [Program 15 in full](program-15-in-full.md). The chart draws `valid()`, the function of task 8.

**Steps.**

1. Split the ID at each - (box 2).
2. Return True only if there are five parts, a year of four digits and an order number of four digits (box 3).

![Flowchart: Program 15, task 8: is an order ID valid?](../../assets/images/ch14/c14-flow-15.png){ width="420" }
