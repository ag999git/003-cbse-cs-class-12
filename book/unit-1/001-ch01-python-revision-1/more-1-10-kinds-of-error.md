# Online for 1.10: kinds of error

*Chapter 1 · section 1.10. The book shows three programs and a table of run-time errors; this page reads the message of ten errors line by line, and gives twenty programs to sort into the three kinds*

## Explained: Reading an error message

When a program stops, Python prints a message. Read it from the **bottom**: the last line names the error and says what went wrong; the line above it shows the line of the program, and the line number is in "line N". (A syntax error is found before anything runs, so it points at the line with a `^` under the place.) Ten programs, each with its full message as Python printed it.

### 1. A bracket missing

```python linenums="1"
# a bracket missing
a, b = 40, 60
print("Avg", (a + b) / 2
```

```text title="The message"
  File "program.py", line 3
    print("Avg", (a + b) / 2
         ^
SyntaxError: '(' was never closed
```

**Read it:** the last line, `SyntaxError: '(' was never closed`, names the error and the reason: the bracket opened on line 3 is never closed. "line 3" is the line to correct.

### 2. Divided by 0

```python linenums="1"
# divided by 0
a, b, n = 40, 60, 0
print("Ready")
print((a + b) / n)
```

```text title="Output"
Ready
```
```text title="The message"
Traceback (most recent call last):
  File "program.py", line 4, in <module>
    print((a + b) / n)
          ~~~~~~~~^~~
ZeroDivisionError: division by zero
```

**Read it:** the last line, `ZeroDivisionError: division by zero`, names the error and the reason: a division by zero. "line 4" is the line to correct.

### 3. A decimal string to int

```python linenums="1"
# a decimal string to int
qty = int("3.5")
```

```text title="The message"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    qty = int("3.5")
          ^^^^^^^^^^
ValueError: invalid literal for int() with base 10: '3.5'
```

**Read it:** the last line, `ValueError: invalid literal for int() with base 10: '3.5'`, names the error and the reason: the string holds no whole number. "line 2" is the line to correct.

### 4. A number plus a string

```python linenums="1"
# a number plus a string
print(7 + "-")
```

```text title="The message"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(7 + "-")
          ~~^~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

**Read it:** the last line, `TypeError: unsupported operand type(s) for +: 'int' and 'str'`, names the error and the reason: an `int` and a `str` cannot be added. "line 2" is the line to correct.

### 5. Change a letter of a string

```python linenums="1"
# change a letter of a string
size = "M"
size[0] = "L"
```

```text title="The message"
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    size[0] = "L"
    ~~~~^^^
TypeError: 'str' object does not support item assignment
```

**Read it:** the last line, `TypeError: 'str' object does not support item assignment`, names the error and the reason: a string cannot be changed in place. "line 3" is the line to correct.

### 6. A name with no value

```python linenums="1"
# a name with no value
total = 499
print(totl)
```

```text title="The message"
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    print(totl)
          ^^^^
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

**Read it:** the last line, `NameError: name 'totl' is not defined. Did you mean: 'total'?`, names the error and the reason: the name was spelled wrongly, so it has no value. "line 3" is the line to correct.

### 7. A position that does not exist

```python linenums="1"
# a position that does not exist
cart = ["Shirt", "Cap"]
print(cart[2])
```

```text title="The message"
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    print(cart[2])
          ~~~~^^^
IndexError: list index out of range
```

**Read it:** the last line, `IndexError: list index out of range`, names the error and the reason: the list has positions 0 and 1 only. "line 3" is the line to correct.

### 8. = where == is needed

```python linenums="1"
# = where == is needed
bill = 750
if bill = 750:
    print("yes")
```

```text title="The message"
  File "program.py", line 3
    if bill = 750:
       ^^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

**Read it:** the last line, `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`, names the error and the reason: `=` stores; a condition needs `==`. "line 3" is the line to correct.

### 9. A block not indented

```python linenums="1"
# a block not indented
bill = 750
if bill > 500:
print("big order")
```

```text title="The message"
  File "program.py", line 4
    print("big order")
    ^
IndentationError: expected an indented block after 'if' statement on line 3
```

**Read it:** the last line, `IndentationError: expected an indented block after 'if' statement on line 3`, names the error and the reason: the line after a header must be indented. "line 3" is the line to correct.

### 10. A missing colon

```python linenums="1"
# a missing colon
for n in range(3)
    print(n)
```

```text title="The message"
  File "program.py", line 2
    for n in range(3)
                     ^
SyntaxError: expected ':'
```

**Read it:** the last line, `SyntaxError: expected ':'`, names the error and the reason: a header ends with a colon. "line 2" is the line to correct.

## Explained: Which kind?

Twenty programs. For each, decide: a **syntax** error (the program does not start), a **run-time** error (it starts, and stops at one line), or a **logical** error (it runs to the end and gives a wrong answer). Then open the answer. Each was decided by Python: a syntax error fails to compile; a run-time error compiles and stops; a logical error runs without a message.

**1.**

```python linenums="1"
print("Total" 750)
```

??? success "Answer"

    **A syntax error.** The comma between the items is missing. Python prints:

    ```text
    SyntaxError: invalid syntax. Perhaps you forgot a comma?
    ```

**2.**

```python linenums="1"
price = 499
print(price / 0)
```

??? success "Answer"

    **A run-time error.** A division by zero, while the program runs. Python prints:

    ```text
    ZeroDivisionError: division by zero
    ```

**3.**

```python linenums="1"
a, b = 40, 60
print(a + b / 2)
```

??? success "Answer"

    **A logical error.** It prints 70.0, not the average 50.0: `/` comes before `+`. Python prints:

    ```text
    70.0
    ```

**4.**

```python linenums="1"
for i in range(1, 10):
    print(i, end=" ")
```

??? success "Answer"

    **A logical error.** Meant to print 1 to 10, it stops at 9. Python prints:

    ```text
    1 2 3 4 5 6 7 8 9
    ```

**5.**

```python linenums="1"
if 5 > 3
    print("yes")
```

??? success "Answer"

    **A syntax error.** The colon after the condition is missing. Python prints:

    ```text
    SyntaxError: expected ':'
    ```

**6.**

```python linenums="1"
qty = int("two")
```

??? success "Answer"

    **A run-time error.** `int()` cannot read the word. Python prints:

    ```text
    ValueError: invalid literal for int() with base 10: 'two'
    ```

**7.**

```python linenums="1"
points = 24
points =+ 5
print(points)
```

??? success "Answer"

    **A logical error.** `=+ 5` stores +5: it prints 5, not 29. Python prints:

    ```text
    5
    ```

**8.**

```python linenums="1"
cart = ["Shirt"]
print(cart[1])
```

??? success "Answer"

    **A run-time error.** There is no position 1. Python prints:

    ```text
    IndexError: list index out of range
    ```

**9.**

```python linenums="1"
print("Cap')
```

??? success "Answer"

    **A syntax error.** The string is opened with `"` and never closed. Python prints:

    ```text
    SyntaxError: unterminated string literal (detected at line 1)
    ```

**10.**

```python linenums="1"
n = 10
while n > 0:
    print(n)
    n = n - 3
print("n is", n)
```

??? success "Answer"

    **A logical error.** Meant to stop at 0, it prints down to 1 and ends with n at −2: the check comes before the update. Python prints:

    ```text
    10
    7
    4
    1
    n is -2
    ```

**11.**

```python linenums="1"
Print("Hi")
```

??? success "Answer"

    **A run-time error.** `Print` with a capital is no name Python knows: a `NameError` when the line runs. Python prints:

    ```text
    NameError: name 'Print' is not defined. Did you mean: 'print'?
    ```

**12.**

```python linenums="1"
total = 0
for p in [499, 250]:
    total = p
print(total)
```

??? success "Answer"

    **A logical error.** It keeps only the last price, 250: the line should be `total += p`. Python prints:

    ```text
    250
    ```

**13.**

```python linenums="1"
else = 5
```

??? success "Answer"

    **A syntax error.** `else` is a keyword and cannot be a name. Python prints:

    ```text
    SyntaxError: invalid syntax
    ```

**14.**

```python linenums="1"
mark = "72"
if mark >= 60:
    print("pass")
```

??? success "Answer"

    **A run-time error.** A `str` cannot be compared with an `int` by `>=`. Python prints:

    ```text
    TypeError: '>=' not supported between instances of 'str' and 'int'
    ```

**15.**

```python linenums="1"
bill = 1200
if bill >= 500:
    d = 49
elif bill >= 1000:
    d = 0
print(d)
```

??? success "Answer"

    **A logical error.** It prints 49; a bill of ₹1200 should pay 0: the conditions are in the wrong order. Python prints:

    ```text
    49
    ```

**16.**

```python linenums="1"
x = 5
  y = 6
```

??? success "Answer"

    **A syntax error.** Line 2 is indented for no reason. Python prints:

    ```text
    IndentationError: unexpected indent
    ```

**17.**

```python linenums="1"
size = "M"
size[0] = "L"
```

??? success "Answer"

    **A run-time error.** A string cannot be changed in place. Python prints:

    ```text
    TypeError: 'str' object does not support item assignment
    ```

**18.**

```python linenums="1"
n = 482
s = 0
while n > 0:
    s = s + n // 10
    n = n // 10
print(s)
```

??? success "Answer"

    **A logical error.** Meant to add the digits (14), it adds `n // 10` instead of the last digit `n % 10`, and gives 52. Python prints:

    ```text
    52
    ```

**19.**

```python linenums="1"
for n in range(5):
print(n)
```

??? success "Answer"

    **A syntax error.** The body of the loop is not indented. Python prints:

    ```text
    IndentationError: expected an indented block after 'for' statement on line 1
    ```

**20.**

```python linenums="1"
prices = [499, 250]
print(prices[0] + prices[2])
```

??? success "Answer"

    **A run-time error.** Position 2 does not exist. Python prints:

    ```text
    IndexError: list index out of range
    ```

## Class XI: Chapter 11

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 11: Errors and debugging](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/)**. It teaches the three kinds, reading a message, debugging step by step and correcting code, with the "which kind of error" page.

## From Class XI

**From the Class XI book:** [its 7 Exam Bytes](from-class-xi/exam-bytes.md#s1-10), [its one common mistake](from-class-xi/common-mistakes.md#s1-10) and [its 4 figures](from-class-xi/figures.md#s1-10) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: which kind of error?](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/see-it-which-kind-of-error/)**: 42 programs: decide the kind, then see what Python really did.
- **[Online for 11.6: reading an error message](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/more-11-6-reading-errors/)**: a whole traceback, part by part.
- **[Online for 11.5: the three kinds together](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/more-11-5-three-kinds/)**: one program with all three kinds, corrected one at a time.
- **[Practice: break it on purpose](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/practice-break-it-on-purpose/)**: four working programs, each broken one way at a time.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
