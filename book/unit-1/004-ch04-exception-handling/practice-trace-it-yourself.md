# Trace it yourself

*Chapter 4 · Practise and revise. Six loops around a `try` statement: fill in the trace table, cell by cell, and check it against what Python did; then check which blocks ran*

**First, the method of the book** ("Which blocks run?", the box before the chapter's questions), for every output question:

- **Find the first line of `try` that fails**, and what it throws. Write down what the lines above it printed: it stays printed.
- **Skip the rest of `try`.**
- **Find the first `except`, from the top, that names the exception** (or `Exception`, or a bare `except:`). Run it. If none matches, remember that the program will stop.
- **Then `else`** (only if nothing failed) **and `finally`** (always); then go on after the statement, or stop with Python's message.

Choose a loop. Its program appears with its trace table: the **Line** column is filled in, in the order Python runs the lines, **every** line: the line that fails has its own row (its name keeps the value it had, because the line was not carried out), and so has the `except` line that Python checks. For each row, write the value of each name **after** that line, and what the line prints. Then press **Check**: a right cell turns green and a wrong one red. **Show one row** fills in the first row that is not yet right.

Write a string with its quotes, as Python shows it (`'x'`), and a printed space or new line simply as nothing: the page compares the printed text without its spaces.

<div class="c1tr" markdown="0">
<label>Loop: <select id="c1tr-pick"><option value="0">1. Add up the quantities</option><option value="1">2. Ten shared out</option><option value="2">3. A bill from a price list</option><option value="3">4. Sizes by position</option><option value="4">5. The first good count</option><option value="5">6. Two kinds of failure</option></select></label>
<pre id="c1tr-code" class="c1tr-code"></pre>
<div id="c1tr-table"></div>
<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>
<p id="c1tr-msg" aria-live="polite"></p>
<script type="application/json" id="c1tr-data">[{"title": "Add up the quantities", "src": "# add the quantities; a word counts as 0\ntotal = 0\nfor t in [\"4\", \"x\", \"6\"]:\n    try:\n        n = int(t)\n    except ValueError:\n        n = 0\n    total += n\nprint(total)\n", "names": ["t", "n", "total"], "frm": "new", "rows": [{"line": 2, "vals": ["", "", "0"], "printed": ""}, {"line": 3, "vals": ["'4'", "", "0"], "printed": ""}, {"line": 4, "vals": ["'4'", "", "0"], "printed": ""}, {"line": 5, "vals": ["'4'", "4", "0"], "printed": ""}, {"line": 8, "vals": ["'4'", "4", "4"], "printed": ""}, {"line": 3, "vals": ["'x'", "4", "4"], "printed": ""}, {"line": 4, "vals": ["'x'", "4", "4"], "printed": ""}, {"line": 5, "vals": ["'x'", "4", "4"], "printed": ""}, {"line": 6, "vals": ["'x'", "4", "4"], "printed": ""}, {"line": 7, "vals": ["'x'", "0", "4"], "printed": ""}, {"line": 8, "vals": ["'x'", "0", "4"], "printed": ""}, {"line": 3, "vals": ["'6'", "0", "4"], "printed": ""}, {"line": 4, "vals": ["'6'", "0", "4"], "printed": ""}, {"line": 5, "vals": ["'6'", "6", "4"], "printed": ""}, {"line": 8, "vals": ["'6'", "6", "10"], "printed": ""}, {"line": 3, "vals": ["'6'", "6", "10"], "printed": ""}, {"line": 9, "vals": ["'6'", "6", "10"], "printed": "10\n"}], "output": "10\n"}, {"title": "Ten shared out", "src": "# share 10 among d people; 0 people gives -1\nfor d in [5, 0, 2]:\n    try:\n        r = 10 // d\n    except ZeroDivisionError:\n        r = -1\n    finally:\n        print(r)\n", "names": ["d", "r"], "frm": "new", "rows": [{"line": 2, "vals": ["5", ""], "printed": ""}, {"line": 3, "vals": ["5", ""], "printed": ""}, {"line": 4, "vals": ["5", "2"], "printed": ""}, {"line": 8, "vals": ["5", "2"], "printed": "2\n"}, {"line": 2, "vals": ["0", "2"], "printed": ""}, {"line": 3, "vals": ["0", "2"], "printed": ""}, {"line": 4, "vals": ["0", "2"], "printed": ""}, {"line": 5, "vals": ["0", "2"], "printed": ""}, {"line": 6, "vals": ["0", "-1"], "printed": ""}, {"line": 8, "vals": ["0", "-1"], "printed": "-1\n"}, {"line": 2, "vals": ["2", "-1"], "printed": ""}, {"line": 3, "vals": ["2", "-1"], "printed": ""}, {"line": 4, "vals": ["2", "5"], "printed": ""}, {"line": 8, "vals": ["2", "5"], "printed": "5\n"}, {"line": 2, "vals": ["2", "5"], "printed": ""}], "output": "2\n-1\n5\n"}, {"title": "A bill from a price list", "src": "# add the prices of the items that are sold\nprices = {\"tee\": 499, \"cap\": 299}\nbill = 0\nfor item in [\"cap\", \"bag\", \"tee\"]:\n    try:\n        p = prices[item]\n    except KeyError:\n        print(\"no\", item)\n    else:\n        bill += p\nprint(bill)\n", "names": ["item", "p", "bill"], "frm": "new", "rows": [{"line": 2, "vals": ["", "", ""], "printed": ""}, {"line": 3, "vals": ["", "", "0"], "printed": ""}, {"line": 4, "vals": ["'cap'", "", "0"], "printed": ""}, {"line": 5, "vals": ["'cap'", "", "0"], "printed": ""}, {"line": 6, "vals": ["'cap'", "299", "0"], "printed": ""}, {"line": 10, "vals": ["'cap'", "299", "299"], "printed": ""}, {"line": 4, "vals": ["'bag'", "299", "299"], "printed": ""}, {"line": 5, "vals": ["'bag'", "299", "299"], "printed": ""}, {"line": 6, "vals": ["'bag'", "299", "299"], "printed": ""}, {"line": 7, "vals": ["'bag'", "299", "299"], "printed": ""}, {"line": 8, "vals": ["'bag'", "299", "299"], "printed": "no bag\n"}, {"line": 4, "vals": ["'tee'", "299", "299"], "printed": ""}, {"line": 5, "vals": ["'tee'", "299", "299"], "printed": ""}, {"line": 6, "vals": ["'tee'", "499", "299"], "printed": ""}, {"line": 10, "vals": ["'tee'", "499", "798"], "printed": ""}, {"line": 4, "vals": ["'tee'", "499", "798"], "printed": ""}, {"line": 11, "vals": ["'tee'", "499", "798"], "printed": "798\n"}], "output": "no bag\n798\n"}, {"title": "Sizes by position", "src": "# the size at each position, or \"none\"\nsizes = [\"S\", \"M\", \"L\"]\nfor i in [2, 5, 0]:\n    try:\n        s = sizes[i]\n    except IndexError:\n        s = \"none\"\n    print(i, s)\n", "names": ["i", "s"], "frm": "new", "rows": [{"line": 2, "vals": ["", ""], "printed": ""}, {"line": 3, "vals": ["2", ""], "printed": ""}, {"line": 4, "vals": ["2", ""], "printed": ""}, {"line": 5, "vals": ["2", "'L'"], "printed": ""}, {"line": 8, "vals": ["2", "'L'"], "printed": "2 L\n"}, {"line": 3, "vals": ["5", "'L'"], "printed": ""}, {"line": 4, "vals": ["5", "'L'"], "printed": ""}, {"line": 5, "vals": ["5", "'L'"], "printed": ""}, {"line": 6, "vals": ["5", "'L'"], "printed": ""}, {"line": 7, "vals": ["5", "'none'"], "printed": ""}, {"line": 8, "vals": ["5", "'none'"], "printed": "5 none\n"}, {"line": 3, "vals": ["0", "'none'"], "printed": ""}, {"line": 4, "vals": ["0", "'none'"], "printed": ""}, {"line": 5, "vals": ["0", "'S'"], "printed": ""}, {"line": 8, "vals": ["0", "'S'"], "printed": "0 S\n"}, {"line": 3, "vals": ["0", "'S'"], "printed": ""}], "output": "2 L\n5 none\n0 S\n"}, {"title": "The first good count", "src": "# the first entry that is a whole number above 0\nfriends = 0\nfor t in [\"two\", \"0\", \"3\", \"5\"]:\n    try:\n        friends = int(t)\n    except ValueError:\n        continue\n    if friends > 0:\n        break\nprint(\"friends:\", friends)\n", "names": ["t", "friends"], "frm": "new", "rows": [{"line": 2, "vals": ["", "0"], "printed": ""}, {"line": 3, "vals": ["'two'", "0"], "printed": ""}, {"line": 4, "vals": ["'two'", "0"], "printed": ""}, {"line": 5, "vals": ["'two'", "0"], "printed": ""}, {"line": 6, "vals": ["'two'", "0"], "printed": ""}, {"line": 7, "vals": ["'two'", "0"], "printed": ""}, {"line": 3, "vals": ["'0'", "0"], "printed": ""}, {"line": 4, "vals": ["'0'", "0"], "printed": ""}, {"line": 5, "vals": ["'0'", "0"], "printed": ""}, {"line": 8, "vals": ["'0'", "0"], "printed": ""}, {"line": 3, "vals": ["'3'", "0"], "printed": ""}, {"line": 4, "vals": ["'3'", "0"], "printed": ""}, {"line": 5, "vals": ["'3'", "3"], "printed": ""}, {"line": 8, "vals": ["'3'", "3"], "printed": ""}, {"line": 9, "vals": ["'3'", "3"], "printed": ""}, {"line": 10, "vals": ["'3'", "3"], "printed": "friends: 3\n"}], "output": "friends: 3\n"}, {"title": "Two kinds of failure", "src": "# 100 divided by each value\nfor v in [4, \"5\", 0]:\n    try:\n        x = 100 / v\n    except ZeroDivisionError:\n        x = 0\n    except TypeError:\n        x = -1\n    print(x)\n", "names": ["v", "x"], "frm": "new", "rows": [{"line": 2, "vals": ["4", ""], "printed": ""}, {"line": 3, "vals": ["4", ""], "printed": ""}, {"line": 4, "vals": ["4", "25.0"], "printed": ""}, {"line": 9, "vals": ["4", "25.0"], "printed": "25.0\n"}, {"line": 2, "vals": ["'5'", "25.0"], "printed": ""}, {"line": 3, "vals": ["'5'", "25.0"], "printed": ""}, {"line": 4, "vals": ["'5'", "25.0"], "printed": ""}, {"line": 5, "vals": ["'5'", "25.0"], "printed": ""}, {"line": 7, "vals": ["'5'", "25.0"], "printed": ""}, {"line": 8, "vals": ["'5'", "-1"], "printed": ""}, {"line": 9, "vals": ["'5'", "-1"], "printed": "-1\n"}, {"line": 2, "vals": ["0", "-1"], "printed": ""}, {"line": 3, "vals": ["0", "-1"], "printed": ""}, {"line": 4, "vals": ["0", "-1"], "printed": ""}, {"line": 5, "vals": ["0", "-1"], "printed": ""}, {"line": 6, "vals": ["0", "0"], "printed": ""}, {"line": 9, "vals": ["0", "0"], "printed": "0\n"}, {"line": 2, "vals": ["0", "0"], "printed": ""}], "output": "25.0\n-1\n0\n"}]</script>
</div>

## Which blocks ran: check each loop

The `try` statement runs once for each item of the loop. Write the blocks of each run in a table, as the book does for `split()`, then open the answer.

### 1. Add up the quantities

```python linenums="1"
# add the quantities; a word counts as 0
total = 0
for t in ["4", "x", "6"]:
    try:
        n = int(t)
    except ValueError:
        n = 0
    total += n
print(total)
```

??? success "Answer"

    | Run | In `try` | `except ValueError` | Then |
    | --- | --- | :-: | --- |
    | 1 | nothing fails | — | goes on |
    | 2 | line 5 throws `ValueError` | runs | goes on |
    | 3 | nothing fails | — | goes on |


    ```text title="Output"
    10
    ```

### 2. Ten shared out

```python linenums="1"
# share 10 among d people; 0 people gives -1
for d in [5, 0, 2]:
    try:
        r = 10 // d
    except ZeroDivisionError:
        r = -1
    finally:
        print(r)
```

??? success "Answer"

    | Run | In `try` | `except ZeroDivisionError` | `finally` | Then |
    | --- | --- | :-: | :-: | --- |
    | 1 | nothing fails | — | runs | goes on |
    | 2 | line 4 throws `ZeroDivisionError` | runs | runs | goes on |
    | 3 | nothing fails | — | runs | goes on |


    ```text title="Output"
    2
    -1
    5
    ```

### 3. A bill from a price list

```python linenums="1"
# add the prices of the items that are sold
prices = {"tee": 499, "cap": 299}
bill = 0
for item in ["cap", "bag", "tee"]:
    try:
        p = prices[item]
    except KeyError:
        print("no", item)
    else:
        bill += p
print(bill)
```

??? success "Answer"

    | Run | In `try` | `except KeyError` | `else` | Then |
    | --- | --- | :-: | :-: | --- |
    | 1 | nothing fails | — | runs | goes on |
    | 2 | line 6 throws `KeyError` | runs | — | goes on |
    | 3 | nothing fails | — | runs | goes on |


    ```text title="Output"
    no bag
    798
    ```

### 4. Sizes by position

```python linenums="1"
# the size at each position, or "none"
sizes = ["S", "M", "L"]
for i in [2, 5, 0]:
    try:
        s = sizes[i]
    except IndexError:
        s = "none"
    print(i, s)
```

??? success "Answer"

    | Run | In `try` | `except IndexError` | Then |
    | --- | --- | :-: | --- |
    | 1 | nothing fails | — | goes on |
    | 2 | line 5 throws `IndexError` | runs | goes on |
    | 3 | nothing fails | — | goes on |


    ```text title="Output"
    2 L
    5 none
    0 S
    ```

### 5. The first good count

```python linenums="1"
# the first entry that is a whole number above 0
friends = 0
for t in ["two", "0", "3", "5"]:
    try:
        friends = int(t)
    except ValueError:
        continue
    if friends > 0:
        break
print("friends:", friends)
```

??? success "Answer"

    | Run | In `try` | `except ValueError` | Then |
    | --- | --- | :-: | --- |
    | 1 | line 5 throws `ValueError` | runs | goes on |
    | 2 | nothing fails | — | goes on |
    | 3 | nothing fails | — | goes on |


    ```text title="Output"
    friends: 3
    ```

### 6. Two kinds of failure

```python linenums="1"
# 100 divided by each value
for v in [4, "5", 0]:
    try:
        x = 100 / v
    except ZeroDivisionError:
        x = 0
    except TypeError:
        x = -1
    print(x)
```

??? success "Answer"

    | Run | In `try` | `except ZeroDivisionError` | `except TypeError` | Then |
    | --- | --- | :-: | :-: | --- |
    | 1 | nothing fails | — | — | goes on |
    | 2 | line 4 throws `TypeError` | — | runs | goes on |
    | 3 | line 4 throws `ZeroDivisionError` | runs | — | goes on |


    ```text title="Output"
    25.0
    -1
    0
    ```

**Where the right values come from.** Every table was made when this page was built, by running the program with Python's line tracing (the same tracer that made the book's trace tables), so the page can never disagree with Python.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
