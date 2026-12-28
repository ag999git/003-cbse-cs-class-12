---
robots: noindex
---

# From the Class XI book: the Exam Bytes

*Chapter 1 · From the Class XI book. The Exam Bytes of the Class XI chapters 6 to 11, which this chapter revises. These are the book's own words, from *Computer Science with Python, Class XI* (Trividya), the first book of this series. A few are lightly edited where the printed box points to a program beside it. A section or chapter number inside a box is one of the Class XI book. They are grouped by the section of this chapter that revises their topic.*

## Python, the shell and scripts {#s0}

**1.** **Speed: Python's one weak point.** Python is slower than C and C++, because it translates each statement while the program runs. For school programs the difference is too small to notice; for very heavy work, Python programs call ready-made modules written in C.

*Class XI, Chapter 6 (Getting started with Python), section 6.1: Meet Python.*

**2.** **Your Python may say it a little differently.** Every output in this book was made with Python 3.12. A later Python may word an error message slightly differently; the name of the error, such as `SyntaxError`, stays the same.

*Class XI, Chapter 6 (Getting started with Python), section 6.2: Your Python workshop.*

**3.** **Save, then run.** A script runs from its saved file. Press F5 on a new or changed file and IDLE first asks you to save it; the shell runs only what is saved, so save every change before you run again.

*Class XI, Chapter 6 (Getting started with Python), section 6.3: Your first program and the two modes.*

**4.** **Never type `>>>` yourself.** In the shell, `>>>` is Python's prompt: type only what comes after it. Copied into a script, `>>> print(1)` stops with `SyntaxError`.

*Class XI, Chapter 6 (Getting started with Python), section 6.3: Your first program and the two modes.*

**5.** **An unexpected indent stops everything.** `IndentationError` is a kind of `SyntaxError`: Python finds it while it reads the file, before it runs a single line, so not even line 1 prints.

*Class XI, Chapter 6 (Getting started with Python), section 6.3: Your first program and the two modes.*

## 1.2 Tokens {#s1-2}

**6.** **Count quotes and brackets right.** A string in quotes is **one** token, quotes included: `"Pass"` is one literal, not three. Each bracket, `(` and `)`, is a token of its own.

*Class XI, Chapter 6 (Getting started with Python), section 6.4: Python's alphabet: the character set and tokens.*

**7.** **Identifiers: where the marks are.** In "identify the valid identifiers", write the reason beside every invalid name ("begins with a digit", "a keyword"): the reason earns the mark, not the list. Two names that surprise: `_` alone is a valid name, and so is `NONE`, because only `None` is a keyword.

*Class XI, Chapter 6 (Getting started with Python), section 6.5: Keywords and identifiers.*

**8.** **Put `#` before a line to switch it off.** `# print(total)` is skipped, so the program runs as if the line were not there. Programmers do this to test a program without one line, and to find which line causes an error; delete the `#` to switch the line back on.

*Class XI, Chapter 6 (Getting started with Python), section 6.8: Comments.*

**9.** **A `#` inside quotes is not a comment.** `print("#5")  # 5` prints `#5`. The first `#` is inside a string, so it is text; only the second `#`, outside the quotes, starts a comment.

*Class XI, Chapter 6 (Getting started with Python), section 6.8: Comments.*

## 1.3 Data types, input and output {#s1-3}

**10.** **What `type()` shows.** The shell writes `<class 'float'>`. In an answer, write that, or simply `float`: the word `class` and the quotes belong to the way Python displays a type, not to the type's name.

*Class XI, Chapter 7 (Data types, input and output), section 7.2: Why data types? A store owner's questions.*

**11.** **Is it an `int` or a `float`? Look for three signs.** A point (`7.0`), an `e` (`1e3`) or a `/` (`10 / 5`) makes a `float`, even when the value is whole: `type(10 / 5)` is `float`, because the result is 2.0. Without any of the three, a whole number is an `int`. "Identify the type" is asked in 9 of the 20 recent papers.

*Class XI, Chapter 7 (Data types, input and output), section 7.3: Numbers: int, float and complex.*

**12.** **`True`, `False`, `None`: capitals and no quotes.** In a "find the error" question, `true`, `false` and `none` are names, not values: the error is a `NameError`, and the correction is the capital letter. In quotes, `"True"` is a string of four letters, and `bool("False")` is `True`.

*Class XI, Chapter 7 (Data types, input and output), section 7.4: True, False and None.*

**13.** **Empty is not `None`.** `""` is a `str` of length 0, so `len("")` is 0. `None` has no length at all: `len(None)` stops with `TypeError: object of type 'NoneType' has no len()`.

*Class XI, Chapter 7 (Data types, input and output), section 7.4: True, False and None.*

**14.** **Mutable or immutable: the answer that scores.** "Differentiate between mutable and immutable types" is asked in 8 of the 20 recent papers. Give the basis first (can the object be changed in place, keeping its identity?), then two examples on each side: mutable `list`, `dict`; immutable `int`, `str`, `tuple`. A "string of digits" such as `"123"` is still a `str`, so it is immutable.

*Class XI, Chapter 7 (Data types, input and output), section 7.7: Output: print().*

## 1.4 Names and objects {#s1-4}

**15.** **`type()` asks the object, not the name.** After `x = 5`, `type(x)` gives `<class 'int'>`; after `x = "5"`, the same call gives `<class 'str'>`. The name has no type of its own: it tells you the type of the object it is tied to now.

*Class XI, Chapter 6 (Getting started with Python), section 6.7: Variables, L-value and R-value.*

**16.** **Which error comes first?** A `SyntaxError` means Python cannot read a line, so it stops **before running anything**: not even line 1 prints. A `NameError` or `TypeError` comes only when the faulty line runs, so every line before it has already printed. In a "find the errors" question, name the syntax errors first.

*Class XI, Chapter 6 (Getting started with Python), section 6.7: Variables, L-value and R-value.*

**17.** **Item or name? Look left of the `=`.** `alice_list[3] = False` has brackets on the left: it changes one item inside the same list, so `id()` stays the same. `alice_list = [...]` has only a name on the left: it ties the name to a new list, with a new identity.

*Class XI, Chapter 7 (Data types, input and output), section 7.6: Mutable and immutable types.*

**18.** **`len()` counts items.** For a list it counts the items, not their letters: `len(["Riya", "Arjun"])` is 2, although the two names have nine letters; for a string it counts the characters: `len("Riya")` is 4.

*Class XI, Chapter 7 (Data types, input and output), section 7.6: Mutable and immutable types.*

**19.** **`==` compares values; `id()` tells objects apart.** Two lists made separately, `[1]` and `[1]`, are equal (`==` gives `True`) but are two objects, with two identity numbers.

*Class XI, Chapter 7 (Data types, input and output), section 7.6: Mutable and immutable types.*

**20.** **The empty string is in every string.** `"" in "Riya"` is `True`: a piece of no characters can be found anywhere, even in `""` itself. For a list it is different: `"" in ["S", "M"]` is `False`, because no item is equal to `""`.

*Class XI, Chapter 8 (Operators and expressions), section 8.6: Identity and membership.*

## 1.6 Operators {#s1-6}

**21.** **`not` is weaker than `==`.** `not 3 == 4` means `not (3 == 4)`, which is `True`. But `3 == not 4` stops with a `SyntaxError`: `not` cannot follow `==` without brackets. Write `3 == (not 4)`, which is `False`.

*Class XI, Chapter 8 (Operators and expressions), section 8.4: Logical operators.*

**22.** **`and` before `or`, always.** `True or False and False` is `True`: Python reads it as `True or (False and False)`. A student who works from the left gets `(True or False) and False`, which is `False`. When a question mixes `and` and `or`, put brackets around each `and` first, then work out the `or`.

*Class XI, Chapter 8 (Operators and expressions), section 8.4: Logical operators.*

**23.** **Convert before you calculate.** `input()` always gives a `str` (section 7.8), so without `int()` or `float()` the arithmetic goes wrong without any error: if the user types 5, `input() * 2` is `"55"`, not 10. In a "write a program" answer, the conversion is often worth a mark of its own.

*Class XI, Chapter 8 (Operators and expressions), section 8.8: Input, process, output: complete programs.*

**24.** **Write a run under every program you write.** Under the program, copy what the screen shows for one input: the prompt with the value you typed, then the result. A run shows that the program works and that you know its output; many papers ask for one, and it costs only two lines.

*Class XI, Chapter 8 (Operators and expressions), questions with answers.*

## 1.8 Conditions {#s1-8}

**25.** **Give the name a value in every branch.** If only the `if` block sets `pay`, then when the condition is false, `print(pay)` stops with `NameError: name 'pay' is not defined`. Set it in the `else` block too, or before the `if`.

*Class XI, Chapter 9 (Conditional statements), section 9.5: `if`–`elif`–`else`: one of many ways.*

**26.** **`int()` refuses a decimal point.** `int(input())` stops with `ValueError` when the user types `12.5`. For a price or a percentage, read it with `float(input())`.

*Class XI, Chapter 9 (Conditional statements), section 9.5: `if`–`elif`–`else`: one of many ways.*

**27.** **`else if` is not `elif`.** In C and Java you write `else if`; in Python, `else if x < 0:` stops with `SyntaxError: expected ':'`, because `else` must be followed at once by its colon. Write `elif`, one word, and give it its own condition and colon.

*Class XI, Chapter 9 (Conditional statements), section 9.5: `if`–`elif`–`else`: one of many ways.*

**28.** **`== True` is not needed.** `if member == True:` and `if member:` do the same thing when `member` is `True` or `False`: the condition is already a truth value. Both are correct; the short form is the one Python programmers write.

*Class XI, Chapter 9 (Conditional statements), section 9.5: `if`–`elif`–`else`: one of many ways.*

**29.** **Check every colon before you hand in.** Each `if`, `elif` and `else` line ends with `:`. A missing colon is the commonest slip in written programs, and Python stops at once with `SyntaxError: expected ':'`: not one line of the program runs.

*Class XI, Chapter 9 (Conditional statements), questions with answers.*

**30.** **In a flowchart, label both exits of every diamond.** A decision box has two arrows out, one marked Yes and one marked No; an unlabelled arrow can lose a mark, because the reader cannot tell which way a true condition goes.

*Class XI, Chapter 9 (Conditional statements), questions with answers.*

## 1.9 Loops {#s1-9}

**31.** **A `while` line ends with a colon.** `while i <= 5` without its `:` stops with `SyntaxError: expected ':'` before anything runs. A missing colon is the commonest fault in "find the error" questions.

*Class XI, Chapter 10 (Loops), section 10.2: The `while` loop.*

**32.** **A `while` test is asked once more than its body runs.** In the program below, `spam < 3` is asked four times: three times the answer is Yes and the body runs, and the fourth time it is No and the loop ends. A "how many times" question means the body, unless it says the test.

```python
spam = 0
while spam < 3:
    print("Hello")
    spam = spam + 1
# Prints Hello 3 times
```

*Class XI, Chapter 10 (Loops), section 10.2: The `while` loop.*

**33.** **A `for` and its `while` can leave different values.** After `for i in range(5):`, `i` is 4; after the `while i < 5:` that does the same work, `i` is 5, the value that made the test false.

*Class XI, Chapter 10 (Loops), section 10.6: `for` or `while`?.*

**34.** **The stop of `range()` is never reached.** `while i <= 9:` becomes `range(1, 10)`, one past the limit; `while i < 10:` becomes `range(1, 10)` too, the limit itself. Check the last value before you write the range.

*Class XI, Chapter 10 (Loops), section 10.6: `for` or `while`?.*

**35.** **A prime number has exactly two factors: 1 and itself.** So 1 is not prime (it has only one factor), and 2 is the only even prime. A prime program must give the right answer for 0, 1 and 2 as well.

*Class XI, Chapter 10 (Loops), section 10.9: Complete programs.*

**36.** **An inner `while` must start again by itself.** A `for` inner loop takes its range from the start at every outer iteration, but a `while` does not: write its `j = 0` inside the outer loop, just above the inner `while`. Written before the outer loop, the inner loop runs only in the first outer iteration.

*Class XI, Chapter 10 (Loops), section 10.9: Complete programs.*

**37.** **A trace table checks a loop program before the examiner does.** Under a program you wrote, a short table with one row for each iteration and one column for each name (as Table 10.12 of the Class XI book does) shows the values going round. It catches a wrong start value or a missing last iteration, and it shows the examiner how the loop works.

*Class XI, Chapter 10 (Loops), section 10.9: Complete programs.*

**38.** **A negative number gives 0 here.** For −4721 the test `m > 0` is false at once: the loop runs 0 times, and the sum and the reversed number are both 0. Make the number positive first (`if n < 0: n = -n`).

*Class XI, Chapter 10 (Loops), section 10.9: Complete programs.*

**39.** **Convert the input before it goes into `range()`.** `range(input("n: "))` stops with `TypeError: 'str' object cannot be interpreted as an integer`: write `n = int(input("n: "))` first.

*Class XI, Chapter 10 (Loops), questions with answers.*

**40.** **A sentinel ends the input.** A loop that reads until a negative number (or 0) is typed uses that value only as a stop signal: test it first, and do not count it or add it.

*Class XI, Chapter 10 (Loops), questions with answers.*

## 1.10 Kinds of error {#s1-10}

**41.** **How many kinds of error?** Three: syntax, run-time and logical (a logical error is also called a semantic error). Learn them in the order Python meets them: syntax before the program runs, run-time while it runs, logical after it ends.

*Class XI, Chapter 11 (Errors and debugging), section 11.1: Errors and debugging.*

**42.** **"An illegal operation during execution"** is the papers' phrase for a run-time error: a line that is written correctly but cannot be carried out when it runs.

*Class XI, Chapter 11 (Errors and debugging), section 11.4: Logical errors.*

**43.** **`int("17.5")` is a `ValueError`,** because the text is not a whole number; `float("17.5")` gives 17.5, and `int(17.5)` (a number, not text) gives 17.

*Class XI, Chapter 11 (Errors and debugging), section 11.4: Logical errors.*

**44.** **When are logical errors detected?** During testing, when the output is compared with the right answer: not before the program runs, and not by a message.

*Class XI, Chapter 11 (Errors and debugging), section 11.4: Logical errors.*

**45.** **A syntax error hides every other error.** While one syntax error is left, no line runs, so no run-time or logical error can show itself: correct the syntax errors first.

*Class XI, Chapter 11 (Errors and debugging), section 11.6: Reading an error message.*

**46.** **Testing or debugging?** Testing runs a program with inputs whose answers you know, to show *that* something is wrong; debugging finds *where and why*, and corrects it.

*Class XI, Chapter 11 (Errors and debugging), section 11.7: Debugging a program.*

**47.** **In a "rewrite" answer, write every line,** the lines without errors too, and underline only what you changed: the examiner checks each correction in its place.

*Class XI, Chapter 11 (Errors and debugging), questions with answers.*


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, Class XI* (Trividya).

---

*Copied from the Class XI book. Every program on this page was run again in Python 3.12.0, and each value written beside a `print()` is what it printed; where a box says what an expression gives, Python worked it out again.*
