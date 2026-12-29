---
robots: noindex
---

# Chapter 4: Exception handling: the Exam Bytes

*Chapter 4 · Practise and revise. The 10 Exam Bytes and the 3 Quick checks of the chapter in one place, in the order of the book. Read them the evening before the paper; for a Quick check, answer before you read the answer. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 4.*

**1.** *(section 4.1)* **The message names the line.** The line number in Python's message is the line that failed: every line above it has already run, and none below it.

**2.** *(section 4.3)* **`input()` always gives a string.** `int()` turns it into a number, and that is where the `ValueError` comes from: `int("four")` and `int("4.5")` cannot be turned.

**3.** *(section 4.3, Quick check)* **What does `int(" 4 ")` give?** **Answer.** `4`: `int()` ignores spaces at both ends, so only letters or a decimal point give `ValueError`.

**4.** *(section 4.4)* **Brackets for two names.** `except (ValueError, ZeroDivisionError):` catches either. Without the brackets, `except ValueError, ZeroDivisionError:` is a `SyntaxError`: "multiple exception types must be parenthesized".

**5.** *(section 4.5)* **Many `except` blocks, one `else`, one `finally`.** A `try` statement may have as many `except` blocks as it needs, but at most one `else` and one `finally`. And `try` cannot stand alone: it needs at least one `except` or a `finally`, or it is a `SyntaxError`.

**6.** *(section 4.5, Quick check)* **In what order are the four blocks written?** **Answer.** `try`, then `except` (one or more), then `else`, then `finally`; any other order is a `SyntaxError`.

**7.** *(section 4.5)* **Answer an output question block by block.** Write the blocks in the order they ran, such as `try` → `except ZeroDivisionError` → `finally`, and then copy out what each of them printed.

**8.** *(section 4.5)* **`finally` runs even when the `except` block itself throws an error.**

**9.** *(section 4.5)* **`else` needs an `except`.** A `try` with `else` but no `except` is a `SyntaxError`: `else` means "if no `except` ran", so there must be one. `finally` needs nothing: `try` with only `finally` is allowed.

**10.** *(the questions)* **Work out the output before you read the options.** The wrong options are built from the usual mistakes: half of a failing line printed, `else` run after an `except`, `finally` left out.

**11.** *(the questions, Quick check)* **What is printed?** In `try`: `print("A", end="")`, then `print("B" + 1)`; in `except TypeError:` `print("|caught")`. **Answer.** `A|caught`: the first line ran before the second failed.

**12.** *(the questions)* **Correct the code: ½ mark for each correction.** Find all four, write the whole program again, and underline only what you changed, as Q11's answer does.

**13.** *(the questions)* **Keywords are in small letters:** `try`, `except`, `else`, `finally`. `Try` or `Except` is a `SyntaxError`.


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 4.
