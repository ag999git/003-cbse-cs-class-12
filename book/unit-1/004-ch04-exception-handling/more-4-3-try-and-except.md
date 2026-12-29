# Online for 4.3: `try` and `except`

*Chapter 4 · section 4.3. The book has the app that catches 0 and the loop that asks again; this page steps through both, line by line, runs the loop with more inputs, and has fifteen short `try` statements to work out*

## Explained: Step through `try`

Each table below was made by running the program and recording every line Python carried out, in order. Two things to watch: the line that throws is the last line of `try` to run, and Python **visits the `except` line** to check whether it names the exception, before it runs the handler.

### The app catches 0, with `0` typed

```python linenums="1"
# split a bill: catch a count of 0 friends
bill = 1200
try:
    friends = int(input("Friends: "))
    share = bill / friends
    print("Each pays", share)
except ZeroDivisionError:
    print("At least one friend, please")
print("Thank you")
```

| Step | Line | What happens | Printed |
| :-: | :-: | --- | --- |
| 1 | 2 | `bill` is 1200 |  |
| 2 | 3 | into the `try` block |  |
| 3 | 4 | `input()` reads `0`, and `int("0")` gives 0: `friends` is 0 | `Friends: 0` |
| 4 | 5 | `1200 / 0` cannot be done: Python **throws** `ZeroDivisionError`; line 6, the rest of `try`, is skipped |  |
| 5 | 7 | Python checks this `except`: it names `ZeroDivisionError`, the exception thrown, so it matches |  |
| 6 | 8 | the handler runs | `At least one friend, please` |
| 7 | 9 | the program goes on after the `try` statement | `Thank you` |

![Step 1](../../assets/images/ch04/c04-step-1.png){ width="620" }

*The program at line 5, with `0` typed. Line 5 throws: line 6 is skipped.*

![Step 2](../../assets/images/ch04/c04-step-2.png){ width="620" }

*The program at line 8, with `0` typed. The handler that names the exception runs.*

![Step 3](../../assets/images/ch04/c04-step-3.png){ width="620" }

*The program at line 9, with `0` typed. The program goes on.*

### The same app, with `4` typed

| Step | Line | What happens | Printed |
| :-: | :-: | --- | --- |
| 1 | 2 | `bill` is 1200 |  |
| 2 | 3 | into the `try` block |  |
| 3 | 4 | `input()` reads `4`: `friends` is 4 | `Friends: 4` |
| 4 | 5 | `1200 / 4` is 300.0 |  |
| 5 | 6 | the share is printed: the last line of `try` | `Each pays 300.0` |
| 6 | 9 | nothing was thrown, so the `except` block is skipped; the program goes on | `Thank you` |

Line 7 does not appear: nothing was thrown, so Python had no reason to look at the `except` line. It jumps from the end of `try` to the line after the whole statement.

### Ask again, with `four`, `4.5` and `4` typed

```python linenums="1"
# ask until a whole number is typed
bill = 1200
while True:
    try:
        friends = int(input("Friends: "))
        break
    except ValueError:
        print("Type a whole number, such as 4")
print("Each pays", bill / friends)
```

| Step | Line | What happens | Printed |
| :-: | :-: | --- | --- |
| 1 | 2 | `bill` is 1200 |  |
| 2 | 3 | `while True:` starts the loop |  |
| 3 | 4 | into the `try` block |  |
| 4 | 5 | `input()` reads `four`; `int("four")` throws `ValueError`, so line 6 is skipped | `Friends: four` |
| 5 | 7 | this `except` names `ValueError`: it matches |  |
| 6 | 8 | the hint is printed | `Type a whole number, such as 4` |
| 7 | 3 | back to the top of the loop |  |
| 8 | 4 | into the `try` block |  |
| 9 | 5 | `input()` reads `4.5`; `int("4.5")` throws `ValueError`, so line 6 is skipped | `Friends: 4.5` |
| 10 | 7 | this `except` names `ValueError`: it matches |  |
| 11 | 8 | the hint is printed | `Type a whole number, such as 4` |
| 12 | 3 | back to the top of the loop |  |
| 13 | 4 | into the `try` block |  |
| 14 | 5 | `input()` reads `4`; `int("4")` gives 4 | `Friends: 4` |
| 15 | 6 | `break`: the loop ends |  |
| 16 | 9 | after the loop: the share is printed | `Each pays 300.0` |

The `try` statement ran 3 times, once for each answer typed. Only the third reached line 6, the `break`, because only then did line 5 finish without throwing.

![Ask again: the flowchart](../../assets/images/ch04/c04-ask-again-flow.png){ width="520" }

*Ask again as a flowchart, the boxes numbered as the lines of the program.*

## Explained: Ask again

The loop keeps asking until `int()` can read what was typed. Here it is with five more answers. Each was typed first, and, if the loop asked again, `4` after it.

| Typed | `int()` gives | What happens |
| --- | --- | --- |
| just Enter (an empty string) | `ValueError` | asks again; then `4` gives `Each pays 300.0` |
| ` 4 ` (spaces round it) | `4` | `break`: `Each pays 300.0` |
| `4.0` | `ValueError` | asks again; then `4` gives `Each pays 300.0` |
| `-2` | `-2` | `break`: `Each pays -600.0`, a share that makes no sense, but no exception |
| `0` | `0` | `break`; then line 9 throws `ZeroDivisionError`, outside the `try`, and the program stops |

The last two rows show what the loop does **not** check. `int()` reads `-2` and `0` without complaint, so the loop ends, and the trouble comes later. A version that also refuses 0, and any count below 1:

```python linenums="1"
# ask until a whole number above 0 is typed
bill = 1200
while True:
    try:
        friends = int(input("Friends: "))
        if friends > 0:
            break
        print("At least one friend, please")
    except ValueError:
        print("Type a whole number, such as 4")
print("Each pays", bill / friends)
```

```text title="What the screen shows"
Friends: four
Type a whole number, such as 4
Friends: 0
At least one friend, please
Friends: -2
At least one friend, please
Friends: 4
Each pays 300.0
```

**Check with `if`, catch with `try`.** "Is the count above 0?" can be asked with an `if` before anything goes wrong, so it is asked with an `if` (line 6). "Can `int()` read this text?" cannot be asked so easily, so the program simply tries, and catches the `ValueError` if it comes.

## Practice: What is printed?

Fifteen short `try` statements of the papers' kind. Write down what each prints, line by line; if the program stops, write the error it stops with. Then open the answer.

**1.** What is printed?

```python linenums="1"
try:
    print("A")
    x = 5 / 0
    print("B")
except ZeroDivisionError:
    print("C")
print("D")
```

??? success "Answer"

    ```text title="Output"
    A
    C
    D
    ```

    **Why.** Line 2 prints `A`; line 3 throws, so line 4 is skipped; the handler prints `C`; the program goes on to `D`.

**2.** What is printed?

```python linenums="1"
try:
    x = int("5")
    print(x * 2)
except ValueError:
    print("Bad")
```

??? success "Answer"

    ```text title="Output"
    10
    ```

    **Why.** Nothing fails, so the handler is skipped.

**3.** What is printed?

```python linenums="1"
try:
    x = int("5a")
    print(x * 2)
except ValueError:
    print("Bad")
```

??? success "Answer"

    ```text title="Output"
    Bad
    ```

    **Why.** `int("5a")` throws `ValueError` at line 2, so line 3 never runs.

**4.** What is printed?

```python linenums="1"
try:
    print("Bill", end="#")
    print(1200 / 0, end="#")
except ZeroDivisionError:
    print("Zero", end="#")
print("Done")
```

??? success "Answer"

    ```text title="Output"
    Bill#Zero#Done
    ```

    **Why.** Line 3 throws before it prints anything; every `print()` but the last ends with `#` instead of a new line.

**5.** What is printed?

```python linenums="1"
L = [1, 2]
try:
    print(L[2])
except ValueError:
    print("V")
print("End")
```

??? success "Answer"

    ```text title="Output"
    Error on line 3:
    IndexError: list index out of range
    ```

    **Why.** Line 3 throws `IndexError`; the only handler names `ValueError`, so nothing catches it and the program stops: `End` is never printed.

**6.** What is printed?

```python linenums="1"
d = {"tee": 499}
try:
    print(d["cap"])
except:
    print("No such item")
```

??? success "Answer"

    ```text title="Output"
    No such item
    ```

    **Why.** A bare `except:` catches every exception, the `KeyError` too.

**7.** What is printed?

```python linenums="1"
for v in ["4", "x", "2"]:
    try:
        print(10 // int(v))
    except ValueError:
        print("skip")
```

??? success "Answer"

    ```text title="Output"
    2
    skip
    5
    ```

    **Why.** The `try` runs once for each item: `10 // 4` is 2, `"x"` throws `ValueError`, `10 // 2` is 5.

**8.** What is printed?

```python linenums="1"
for n in [5, 0, 2]:
    try:
        print(10 / n, end=" ")
    except ZeroDivisionError:
        print("zero", end=" ")
```

??? success "Answer"

    ```text title="Output"
    2.0 zero 5.0
    ```

    **Why.** `/` always gives a float, so 2.0 and 5.0; the 0 is caught. Each print ends with a space.

**9.** What is printed?

```python linenums="1"
x = int("a")
try:
    print(x)
except ValueError:
    print("Bad")
```

??? success "Answer"

    ```text title="Output"
    Error on line 1:
    ValueError: invalid literal for int() with base 10: 'a'
    ```

    **Why.** Line 1 is **outside** the `try`, so its `ValueError` is not caught: the program stops before the `try` begins.

**10.** What is printed?

```python linenums="1"
def f(a):
    try:
        return 10 / a
    except ZeroDivisionError:
        return -1

print(f(2), f(0))
```

??? success "Answer"

    ```text title="Output"
    5.0 -1
    ```

    **Why.** `f(2)` gives 5.0; in `f(0)` line 3 throws, and the handler gives back -1.

**11.** What is printed?

```python linenums="1"
count = 0
for s in ["3", "three", "30", ""]:
    try:
        count += int(s)
    except ValueError:
        count -= 1
print(count)
```

??? success "Answer"

    ```text title="Output"
    31
    ```

    **Why.** 3, then 1 taken off for `"three"`, then 30, then 1 taken off for the empty string: 3 − 1 + 30 − 1 = 31.

**12.** What is printed?

```python linenums="1"
try:
    print(1 / 0)
except ZeroDivisionError:
    print(int("x"))
print("End")
```

??? success "Answer"

    ```text title="Output"
    Error on line 4:
    ValueError: invalid literal for int() with base 10: 'x'
    ```

    **Why.** The handler runs, but its own line throws `ValueError`, and no `try` is around it: the program stops.

**13.** What is printed?

```python linenums="1"
s = "Sale"
try:
    print(s + 50)
except TypeError:
    print(s + "50")
```

??? success "Answer"

    ```text title="Output"
    Sale50
    ```

    **Why.** `s + 50` cannot join a string and a number; the handler joins two strings.

**14.** What is printed?

```python linenums="1"
item = "Kurta"
try:
    n = len(item)
    print(item[n])
except IndexError:
    print(item[n - 1])
```

??? success "Answer"

    ```text title="Output"
    a
    ```

    **Why.** `n` is 5, and position 5 is past the end; the handler prints the last letter, position 4.

**15.** What is printed?

```python linenums="1"
n = 3
while n >= 0:
    try:
        print(6 // n, end=",")
    except ZeroDivisionError:
        print("stop")
    n -= 1
```

??? success "Answer"

    ```text title="Output"
    2,3,6,stop
    ```

    **Why.** 6 // 3, 6 // 2 and 6 // 1 are 2, 3 and 6; when `n` is 0 the handler prints `stop`.

## From Class XI

The Class XI pages on the topics of this section, to go deeper:

- **[try and except](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/beyond-try-except/)**: the Class XI book's first look at `try` and `except`.
- **[Online for 11.7: debugging a program](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/more-11-7-debugging/)**: how to find a logical error, which `try` cannot catch.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
