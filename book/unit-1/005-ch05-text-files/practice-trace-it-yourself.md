# Trace it yourself

*Chapter 5 · Practise and revise. Six text-file functions on small files: fill in the turn table of each, cell by cell, and check it against what Python did, as the book's table of `count_low_stock()` in 5.8*

**First, the method of the book** (the box before the chapter's questions):

- **Underline the last words of the question:** characters, words or lines. They choose the loop (Table 5.9).
- **Write the five steps:** open with `with`; read; loop; test; count or display. Then display or return the count.
- **Write the test from the question's words,** and check it on the example file: a line keeps its `\n`, a word from `split()` does not.
- **"Write and call"** means a call after the function, too.

**How to trace a text-file function.** The loop gives one piece of the file on each turn: a character, a word or a line, as the loop says. For each turn, write that piece, whether the test is `True` or `False`, and what the count (or the best so far) is **after** the turn; the **Start** row holds its value before the loop. When the function displays, write what the turn prints.

Choose a function. Its program appears with its table, the turns numbered. Each function's file is shown below the table, with the rest of its working. Press **Check**: a right cell turns green and a wrong one red. **Show one row** fills in the first row that is not yet right.

Write a string with its quotes, as Python shows it: `'red'`, and a line end as `'\n'`. A line is shown as `line.strip()`, without its line end, so that it is easy to type. Spaces are not compared.

<div class="c1tr" markdown="0">
<label>Function: <select id="c1tr-pick"><option value="0">1. Short words</option><option value="1">2. Lines that end with a number</option><option value="2">3. Punctuation marks</option><option value="3">4. Lines of more than two words</option><option value="4">5. Prices above 500</option><option value="5">6. The longest word</option></select></label>
<pre id="c1tr-code" class="c1tr-code"></pre>
<div id="c1tr-table"></div>
<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>
<p id="c1tr-msg" aria-live="polite"></p>
<script type="application/json" id="c1tr-data">[{"title": "Short words", "src": "def count_short():\n    count = 0\n    with open(\"Tees.txt\") as f:\n        for word in f.read().split():\n            if len(word) <= 3:\n                count = count + 1\n    return count\n\nprint(count_short())\n", "names": ["word", "len(word) <= 3", "count"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["'Tees'", "False", "0"], "printed": ""}, {"line": "2", "vals": ["'in'", "True", "1"], "printed": ""}, {"line": "3", "vals": ["'red'", "True", "2"], "printed": ""}, {"line": "4", "vals": ["'and'", "True", "3"], "printed": ""}, {"line": "5", "vals": ["'blue'", "False", "3"], "printed": ""}], "output": "3"}, {"title": "Lines that end with a number", "src": "def count_stock_lines():\n    count = 0\n    with open(\"Shelf.txt\") as f:\n        for line in f:\n            if line.split()[-1].isdigit():\n                count = count + 1\n    return count\n\nprint(count_stock_lines())\n", "names": ["line.strip()", "line.split()[-1].isdigit()", "count"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["'Kurta M 12'", "True", "1"], "printed": ""}, {"line": "2", "vals": ["'Sale today'", "False", "1"], "printed": ""}, {"line": "3", "vals": ["'Jeans L 5'", "True", "2"], "printed": ""}], "output": "2"}, {"title": "Punctuation marks", "src": "def count_marks():\n    count = 0\n    with open(\"Sign.txt\") as f:\n        for ch in f.read():\n            if ch in \",.!?\":\n                count = count + 1\n    return count\n\nprint(count_marks())\n", "names": ["ch", "ch in \",.!?\"", "count"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["'H'", "False", "0"], "printed": ""}, {"line": "2", "vals": ["'i'", "False", "0"], "printed": ""}, {"line": "3", "vals": ["','", "True", "1"], "printed": ""}, {"line": "4", "vals": ["' '", "False", "1"], "printed": ""}, {"line": "5", "vals": ["'o'", "False", "1"], "printed": ""}, {"line": "6", "vals": ["'k'", "False", "1"], "printed": ""}, {"line": "7", "vals": ["'!'", "True", "2"], "printed": ""}, {"line": "8", "vals": ["'\\n'", "False", "2"], "printed": ""}], "output": "2"}, {"title": "Lines of more than two words", "src": "def show_long_lines():\n    with open(\"Racks.txt\") as f:\n        for line in f:\n            if len(line.split()) > 2:\n                print(line, end=\"\")\n\nshow_long_lines()\n", "names": ["line.strip()", "len(line.split()) > 2"], "head": "Turn", "frm": "new", "rows": [{"line": "1", "vals": ["'Linen shirts'", "False"], "printed": ""}, {"line": "2", "vals": ["'Cotton kurtas for all'", "True"], "printed": "Cotton kurtas for all"}, {"line": "3", "vals": ["'New'", "False"], "printed": ""}], "output": "Cotton kurtas for all"}, {"title": "Prices above 500", "src": "def count_big_prices():\n    count = 0\n    with open(\"Prices.txt\") as f:\n        for word in f.read().split():\n            if word.isdigit() and int(word) > 500:\n                count = count + 1\n    return count\n\nprint(count_big_prices())\n", "names": ["word", "word.isdigit() and int(word) > 500", "count"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["'Kurta'", "False", "0"], "printed": ""}, {"line": "2", "vals": ["'499'", "False", "0"], "printed": ""}, {"line": "3", "vals": ["'Jeans'", "False", "0"], "printed": ""}, {"line": "4", "vals": ["'1299'", "True", "1"], "printed": ""}, {"line": "5", "vals": ["'and'", "False", "1"], "printed": ""}, {"line": "6", "vals": ["'2'", "False", "1"], "printed": ""}, {"line": "7", "vals": ["'caps'", "False", "1"], "printed": ""}], "output": "1"}, {"title": "The longest word", "src": "def longest_word():\n    best = \"\"\n    with open(\"Bags.txt\") as f:\n        for word in f.read().split():\n            if len(word) > len(best):\n                best = word\n    return best\n\nprint(longest_word())\n", "names": ["word", "len(word) > len(best)", "best"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "''"], "printed": ""}, {"line": "1", "vals": ["'Tote'", "True", "'Tote'"], "printed": ""}, {"line": "2", "vals": ["'bag'", "False", "'Tote'"], "printed": ""}, {"line": "3", "vals": ["'Sling'", "True", "'Sling'"], "printed": ""}], "output": "Sling"}]</script>
</div>

## The six functions and their files

Work each table on paper too, then open the answer.

### 1. Short words

```text title="Tees.txt · the file"
Tees in red
and blue
```

```python linenums="1"
def count_short():
    count = 0
    with open("Tees.txt") as f:
        for word in f.read().split():
            if len(word) <= 3:
                count = count + 1
    return count

print(count_short())
```

??? success "Answer"

    | Turn | `word` | `len(word) <= 3` | `count` |
    | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |
    | 1 | `'Tees'` | `False` | `0` |
    | 2 | `'in'` | `True` | `1` |
    | 3 | `'red'` | `True` | `2` |
    | 4 | `'and'` | `True` | `3` |
    | 5 | `'blue'` | `False` | `3` |

    ```text title="Output"
    3
    ```

### 2. Lines that end with a number

```text title="Shelf.txt · the file"
Kurta M 12
Sale today
Jeans L 5
```

```python linenums="1"
def count_stock_lines():
    count = 0
    with open("Shelf.txt") as f:
        for line in f:
            if line.split()[-1].isdigit():
                count = count + 1
    return count

print(count_stock_lines())
```

??? success "Answer"

    | Turn | `line.strip()` | `line.split()[-1].isdigit()` | `count` |
    | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |
    | 1 | `'Kurta M 12'` | `True` | `1` |
    | 2 | `'Sale today'` | `False` | `1` |
    | 3 | `'Jeans L 5'` | `True` | `2` |

    ```text title="Output"
    2
    ```

### 3. Punctuation marks

```text title="Sign.txt · the file"
Hi, ok!
```

```python linenums="1"
def count_marks():
    count = 0
    with open("Sign.txt") as f:
        for ch in f.read():
            if ch in ",.!?":
                count = count + 1
    return count

print(count_marks())
```

??? success "Answer"

    | Turn | `ch` | `ch in ",.!?"` | `count` |
    | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |
    | 1 | `'H'` | `False` | `0` |
    | 2 | `'i'` | `False` | `0` |
    | 3 | `','` | `True` | `1` |
    | 4 | `' '` | `False` | `1` |
    | 5 | `'o'` | `False` | `1` |
    | 6 | `'k'` | `False` | `1` |
    | 7 | `'!'` | `True` | `2` |
    | 8 | `'\n'` | `False` | `2` |

    ```text title="Output"
    2
    ```

### 4. Lines of more than two words

```text title="Racks.txt · the file"
Linen shirts
Cotton kurtas for all
New
```

```python linenums="1"
def show_long_lines():
    with open("Racks.txt") as f:
        for line in f:
            if len(line.split()) > 2:
                print(line, end="")

show_long_lines()
```

??? success "Answer"

    | Turn | `line.strip()` | `len(line.split()) > 2` | Printed |
    | :-: | :-: | :-: | :-: |
    | 1 | `'Linen shirts'` | `False` |  |
    | 2 | `'Cotton kurtas for all'` | `True` | `Cotton kurtas for all` |
    | 3 | `'New'` | `False` |  |

    ```text title="Output"
    Cotton kurtas for all
    ```

### 5. Prices above 500

```text title="Prices.txt · the file"
Kurta 499
Jeans 1299 and 2 caps
```

```python linenums="1"
def count_big_prices():
    count = 0
    with open("Prices.txt") as f:
        for word in f.read().split():
            if word.isdigit() and int(word) > 500:
                count = count + 1
    return count

print(count_big_prices())
```

??? success "Answer"

    | Turn | `word` | `word.isdigit() and int(word) > 500` | `count` |
    | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |
    | 1 | `'Kurta'` | `False` | `0` |
    | 2 | `'499'` | `False` | `0` |
    | 3 | `'Jeans'` | `False` | `0` |
    | 4 | `'1299'` | `True` | `1` |
    | 5 | `'and'` | `False` | `1` |
    | 6 | `'2'` | `False` | `1` |
    | 7 | `'caps'` | `False` | `1` |

    ```text title="Output"
    1
    ```

### 6. The longest word

```text title="Bags.txt · the file"
Tote bag
Sling
```

```python linenums="1"
def longest_word():
    best = ""
    with open("Bags.txt") as f:
        for word in f.read().split():
            if len(word) > len(best):
                best = word
    return best

print(longest_word())
```

??? success "Answer"

    | Turn | `word` | `len(word) > len(best)` | `best` |
    | :-: | :-: | :-: | :-: |
    | Start |  |  | `''` |
    | 1 | `'Tote'` | `True` | `'Tote'` |
    | 2 | `'bag'` | `False` | `'Tote'` |
    | 3 | `'Sling'` | `True` | `'Sling'` |

    ```text title="Output"
    Sling
    ```

**Where the right values come from.** Every table was made when this page was built, by running the function on its file with Python's line tracing, and worked out a second time straight from the file's text; the two had to agree, so the page can never disagree with Python.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
