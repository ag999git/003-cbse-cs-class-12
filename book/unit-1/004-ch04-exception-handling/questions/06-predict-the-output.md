# Chapter 4: Exception handling: Predict the output (12)

*Chapter 4 · Questions (online). One to three marks each. Write the output before you open the answer. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the book.*

**Q1.** What is the output? *(M · 4.6 · Based on: CBSE sample paper 2026–27)*

```python linenums="1"
def log(n):
    try:
        return 120 / (24 - n)
    except ZeroDivisionError:
        f = open("log.txt", "w")
        f.write("n was 24")
        f.close()
log(24)
print(open("log.txt").read())
```

??? success "Answer"

    ```text title="Output"
    n was 24
    ```

    *Why:* `24 - 24` is 0, so line 3 throws; the handler writes `n was 24` into the file; line 9 reads it back. (The paper asks what the file holds: the same line.)

**Q2.** What is the output? *(H · 4.5)*

```python linenums="1"
def safe(a, b):
    try:
        return a // b
    except ZeroDivisionError:
        return -1
    finally:
        print("end", a)
print(safe(9, 2))
print(safe(5, 0))
```

??? success "Answer"

    ```text title="Output"
    end 9
    4
    end 5
    -1
    ```

    *Why:* Each call works out its value, then `finally` prints before the value is handed back and printed.

**Q3.** What is the output? *(M · 4.4)*

```python linenums="1"
for t in ["3", "x", "0", "5"]:
    try:
        n = int(t)
        print(12 // n)
    except ValueError:
        print("word")
    except ZeroDivisionError:
        print("zero")
```

??? success "Answer"

    ```text title="Output"
    4
    word
    zero
    2
    ```

    *Why:* Each item runs the `try` once: `"x"` fails on line 3, `"0"` on line 4.

**Q4.** What is the output? *(M · 4.3)*

```python linenums="1"
items = []
try:
    items.append("tee")
    items.append(int("cap"))
    items.append("bag")
except ValueError:
    items.append("error")
print(items)
```

??? success "Answer"

    ```text title="Output"
    ['tee', 'error']
    ```

    *Why:* Line 3 has already added `"tee"` when line 4 fails; line 5 is skipped; the handler adds `"error"`.

**Q5.** What is the output? *(M · 4.5)*

```python linenums="1"
prices = {"tee": 499, "cap": 299}
total = 0
for item in ["tee", "bag", "cap"]:
    try:
        total += prices[item]
    except KeyError:
        print("no", item)
    else:
        print("added", item)
print("total", total)
```

??? success "Answer"

    ```text title="Output"
    added tee
    no bag
    added cap
    total 798
    ```

    *Why:* `"bag"` is not a key: its handler runs and the total is not changed; `else` runs for the other two.

**Q6.** What is the output? *(H · 4.3)*

```python linenums="1"
def share(bill, n):
    return bill / n
try:
    print(share(900, 3))
    print(share(900, 0))
    print(share(900, 9))
except ZeroDivisionError:
    print("caught outside")
```

??? success "Answer"

    ```text title="Output"
    300.0
    caught outside
    ```

    *Why:* The exception is thrown inside `share()` but caught by the `try` around the call; line 6 never runs.

**Q7.** What is the output? *(M · 4.5)*

```python linenums="1"
count = 0
for x in [1, 0, 2, 0]:
    try:
        y = 6 / x
    except ZeroDivisionError:
        count += 1
    finally:
        count += 10
print(count)
```

??? success "Answer"

    ```text title="Output"
    42
    ```

    *Why:* `finally` adds 10 four times; the handler adds 1 twice.

**Q8.** What is the output? *(H · 4.3)*

```python linenums="1"
typed = ["a", "-1", "3"]
for t in typed:
    try:
        n = int(t)
    except ValueError:
        print("not a number")
        continue
    if n > 0:
        print("ok", n)
        break
    print("must be above 0")
```

??? success "Answer"

    ```text title="Output"
    not a number
    must be above 0
    ok 3
    ```

    *Why:* `continue` goes to the next item; `-1` is a number, so the `if` refuses it; `3` ends the loop.

**Q9.** What is the output? *(H · 4.5)*

```python linenums="1"
try:
    try:
        print(1 / 0)
    except ValueError:
        print("inner")
    finally:
        print("inner end")
except ZeroDivisionError:
    print("outer")
```

??? success "Answer"

    ```text title="Output"
    inner end
    outer
    ```

    *Why:* The inner handler does not match, so the inner `finally` runs and the exception goes out to the outer `try`.

**Q10.** What is the output? *(E · 4.5)*

```python linenums="1"
try:
    marks = [60, 70]
    print(sum(marks) / len(marks))
except ZeroDivisionError:
    print("no marks")
else:
    print("average shown")
finally:
    print("bye")
```

??? success "Answer"

    ```text title="Output"
    65.0
    average shown
    bye
    ```

    *Why:* Nothing fails: `try`, then `else`, then `finally`.

**Q11.** What is the output? *(M · 4.2)*

```python linenums="1"
sizes = ["S", "M", "L"]
for i in [0, 3, -1]:
    try:
        print(sizes[i])
    except IndexError:
        print("none at", i)
```

??? success "Answer"

    ```text title="Output"
    S
    none at 3
    L
    ```

    *Why:* Position 3 does not exist; position -1 is the last item, `"L"`.

**Q12.** What is the output? *(M · 4.3)*

```python linenums="1"
def check(age):
    try:
        age = int(age)
    except ValueError:
        return "type digits"
    if age < 18:
        return "too young"
    return "welcome"
print(check("21"))
print(check("twelve"))
print(check("12"))
```

??? success "Answer"

    ```text title="Output"
    welcome
    type digits
    too young
    ```

    *Why:* Only `"twelve"` fails in `int()`; `"12"` is read and refused by the `if`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
