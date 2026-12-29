# Online for 4.1: when a program stops

*Chapter 4 · section 4.1. The book has the bill-split app stopped by a 0, and a syntax error set beside an exception; this page has the three kinds of error again with everything Python prints, the two words *error* and *exception*, and the one place where a syntax error can be caught*

## Explained: The three kinds of error

Chapter 1 (section 1.10) worked out the average of 40 and 60 three times, and each time something different went wrong. Here are the same three programs again, with **everything** Python prints, not only the last line. Read a message from the bottom up: the last line names the error; the lines above it say where it happened.

### 1. A syntax error: a bracket that is never closed

```python linenums="1"
# a bracket missing
a, b = 40, 60
print("Avg", (a + b) / 2
```

```text title="What the screen shows"
  File "program.py", line 3
    print("Avg", (a + b) / 2
         ^
SyntaxError: '(' was never closed
```

Look at what is **missing**: there is no line `Traceback (most recent call last):`. That line means "the program was running, and this is how it reached the line that failed". A syntax error is found while Python **reads** the program, before line 1 runs, so there is nothing to trace back. Python shows the file and the line, the line itself, a caret `^` under the place where it gave up, and the name of the error. Here the caret is under the bracket that was opened and never closed.

### 2. A run-time error: dividing by 0

```python linenums="1"
# divided by 0
a, b, n = 40, 60, 0
print("Ready")
print((a + b) / n)
```

```text title="What the screen shows"
Ready
Traceback (most recent call last):
  File "program.py", line 4, in <module>
    print((a + b) / n)
          ~~~~~~~~^~~
ZeroDivisionError: division by zero
```

`Ready` was printed: lines 2 and 3 ran. Then line 4 could not be carried out. This time the message has five lines:

| The line of the message | What it tells you |
| --- | --- |
| `Traceback (most recent call last):` | the program **was running**; what follows is the path to the line that failed, the most recent step last |
| `File "program.py", line 4, in <module>` | the file, the line number, and `<module>`: the main program, not inside a function |
| `print((a + b) / n)` | the line that failed, copied from the program |
| `~~~~~~~~^~~` | the part of the line that could not be done: `^` under the operator, `~` under its two sides |
| `ZeroDivisionError: division by zero` | the **name** of the exception and what went wrong: the line to read first |

### 3. A logical error: the wrong order

```python linenums="1"
# the wrong order
a, b = 40, 60
print(a + b / 2)
```

```text title="Output"
70.0
```

No message at all. Every line is correct Python, so Python is satisfied, and it prints 70.0. But the average of 40 and 60 is 50: `/` is done before `+`, so the line works out `40 + 30`. With brackets, `print((a + b) / 2)`, it prints 50.0. Nothing was thrown, so **no `try` statement could notice**; only a test with numbers whose answer you know finds a logical error.

| The program | Printed before it went wrong | Python's message | Can `try` catch it? |
| --- | --- | --- | --- |
| 1. Syntax error | nothing: no line ran | `SyntaxError`, with no `Traceback` line | no: the program never started |
| 2. Run-time error | `Ready` | `Traceback`, then `ZeroDivisionError` | yes: it is an exception |
| 3. Logical error | `70.0`, the wrong answer | none | no: nothing is thrown |

## Explained: Error and exception

In everyday speech the two words mean the same. The books use them more carefully, and a "differentiate" question expects you to as well.

| Word | What it means | An example |
| --- | --- | --- |
| **Error** | any fault in a program, of any of the three kinds: syntax, run-time or logical | all three programs above |
| **Syntax error** (NCERT also calls it a *parsing error*) | a rule of Python is broken; found while Python reads the program, before any line runs | `SyntaxError: '(' was never closed` |
| **Exception** | what Python throws when a line cannot be carried out while the program runs; NCERT calls it "a Python object that represents an error": it carries the name and the message | `ZeroDivisionError: division by zero` |
| **Logical error** | the program runs and gives a wrong answer; nothing is thrown | the 70.0 above |

**Where the two words meet.** Python reports a syntax error with an exception too: `SyntaxError` is one of its built-in exceptions (section 4.2), and `issubclass(SyntaxError, Exception)` is `True`. That is why NCERT says that syntax errors are "also handled as exceptions", and why the book says that every syntax error is an exception. The difference is **when** it is thrown: a `SyntaxError` while the program is being read, before your `try` exists; every other exception while a line runs, when a `try` around that line can catch it.

**A model answer.** *Differentiate between a syntax error and an exception.* [2]

- A syntax error breaks a rule of the language, such as a missing colon; it is found before the program runs, so no line runs, and it cannot be handled by the program: the code must be corrected.
- An exception is an error that occurs while a correctly written program runs, when a value is wrong for a line, such as a division by 0; the lines before it have run, and it can be handled with `try` and `except`.

## Know more: Catching a syntax error

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

**Your own program can never catch its own syntax error.** Here is the proof: a missing colon inside `try`, and an `except SyntaxError:` ready for it.

```python linenums="1"
print("Start")
try:
    if 5 > 3
        print("yes")
except SyntaxError:
    print("Caught it")
```

```text title="What the screen shows"
  File "program.py", line 3
    if 5 > 3
            ^
SyntaxError: expected ':'
```

Not even `Start` is printed. Python read the whole program first, found line 3, and refused to run any of it, so the `try` never began.

**The one case where it can be done.** A program can be given *another* piece of code, as a string, and asked to run it with `exec()`. That code is read only when `exec()` runs, which is while the first program is running; so its syntax error is thrown at that moment, as an exception that `try` can catch.

```python linenums="1"
answer = 'if 5 > 3\n    print("yes")'
print("Checking the answer")
try:
    exec(answer)
except SyntaxError:
    print("The answer has a syntax error")
print("Next answer")
```

```text title="Output"
Checking the answer
The answer has a syntax error
Next answer
```

This is how a quiz app that runs students' answers can say "syntax error" and go on to the next answer instead of stopping. `exec()` is not in the syllabus. In the examination the answer stays: a syntax error in a program cannot be handled; it is corrected by changing the code.

</div>

## From Class XI

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 11.3: run-time errors](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/more-11-3-run-time/)**: the common run-time errors, each with a program that throws it.
- **[Online for 11.6: reading an error message](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/more-11-6-reading-errors/)**: a whole message, read part by part.
- **[Online for 11.5: the three kinds together](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/more-11-5-three-kinds/)**: one program with all three kinds, corrected one at a time.
- **[See it: which kind of error?](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/see-it-which-kind-of-error/)**: decide the kind of error for 42 programs, then see what Python did.
- **[Practice: break it on purpose](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/practice-break-it-on-purpose/)**: four working programs, each broken one way at a time.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
