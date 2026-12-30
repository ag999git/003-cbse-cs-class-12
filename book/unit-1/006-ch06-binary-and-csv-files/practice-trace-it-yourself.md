# Trace it yourself

*Chapter 6 · Practise and revise. Six binary-file and CSV functions on small files: the search with a flag, the copy with a count, the update, and three CSV loops. Fill in the turn table of each, cell by cell, and check it against what Python did, as the book's Table 6.5*

**First, the steps of the book** (Figure 6.7, the binary-file function):

1. Start: `def` and the name.
2. `import pickle`; open the file: `rb` to read, `ab` to add, `wb` to create or write back.
3. Does the task add a record?
4. If yes: `input()` the values, with `int()` or `float()`; `pickle.dump(rec, f)`.
5. If not: `try:` and a `while True` loop, once.
6. `rec = pickle.load(f)`: got a record? `EOFError` means no: go to step 8.
7. Test it; show, copy, count or change it. Back to step 6.
8. After the loop: write all back with `wb` (an update), give the count, or the "not found" message.
9. End.

**How to trace a file function.** The loop gives one record (or one row) on each turn: step 6 of the figure. For each turn, write that record as Python shows it, whether the test is `True` or `False`, and the names the function keeps **after** the turn: the flag, the count, the total, or the changed field. The **Start** row holds their values before the loop. When a turn prints, write what it prints.

Choose a function. Its program appears with its table, the turns numbered. Each function's file is shown below the table, with the rest of its working. Press **Check**: a right cell turns green and a wrong one red. **Show one row** fills in the first row that is not yet right.

Write a list with its brackets and quotes, as Python shows it: `[7, 'Kiran', 14]`. A row of a CSV file is a list of strings: `['T1', 'Agra', '450']`. Spaces are not compared.

<div class="c1tr" markdown="0">
<label>Function: <select id="c1tr-pick"><option value="0">1. Riders above 15 trips</option><option value="1">2. Copy the riders below 10 trips</option><option value="2">3. Add 5 trips to rider 8</option><option value="3">4. The fares to Agra</option><option value="4">5. The largest fare</option><option value="5">6. Copy the fares of 900 or more</option></select></label>
<pre id="c1tr-code" class="c1tr-code"></pre>
<div id="c1tr-table"></div>
<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>
<p id="c1tr-msg" aria-live="polite"></p>
<script type="application/json" id="c1tr-data">[{"title": "Riders above 15 trips", "src": "import pickle\n\ndef show_frequent(n):\n    found = False\n    with open(\"Riders.dat\", \"rb\") as f:\n        try:\n            while True:\n                rec = pickle.load(f)\n                if rec[2] > n:\n                    print(rec[1])\n                    found = True\n        except EOFError:\n            pass\n    if not found:\n        print(\"No rider above\", n)\n\nshow_frequent(15)\n", "names": ["rec", "rec[2] > n", "found"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "False"], "printed": ""}, {"line": "1", "vals": ["[7, 'Kiran', 14]", "False", "False"], "printed": ""}, {"line": "2", "vals": ["[8, 'Joy', 3]", "False", "False"], "printed": ""}, {"line": "3", "vals": ["[9, 'Lata', 22]", "True", "True"], "printed": "Lata"}, {"line": "4", "vals": ["[10, 'Neel', 9]", "False", "True"], "printed": ""}], "output": "Lata"}, {"title": "Copy the riders below 10 trips", "src": "import pickle\n\ndef copy_few(n):\n    count = 0\n    with open(\"Riders.dat\", \"rb\") as f1, open(\"Few.dat\", \"wb\") as f2:\n        try:\n            while True:\n                rec = pickle.load(f1)\n                if rec[2] < n:\n                    pickle.dump(rec, f2)\n                    count = count + 1\n        except EOFError:\n            pass\n    return count\n\nprint(copy_few(10), \"copied\")\n", "names": ["rec", "rec[2] < n", "count"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["[7, 'Kiran', 14]", "False", "0"], "printed": ""}, {"line": "2", "vals": ["[8, 'Joy', 3]", "True", "1"], "printed": ""}, {"line": "3", "vals": ["[9, 'Lata', 22]", "False", "1"], "printed": ""}, {"line": "4", "vals": ["[10, 'Neel', 9]", "True", "2"], "printed": ""}], "output": "2 copied"}, {"title": "Add 5 trips to rider 8", "src": "import pickle\n\ndef add_trips(rid, k):\n    riders = []\n    with open(\"Riders.dat\", \"rb\") as f:\n        try:\n            while True:\n                riders.append(pickle.load(f))\n        except EOFError:\n            pass\n    for rec in riders:\n        if rec[0] == rid:\n            rec[2] = rec[2] + k\n    with open(\"Riders.dat\", \"wb\") as f:\n        for rec in riders:\n            pickle.dump(rec, f)\n\nadd_trips(8, 5)\n", "names": ["rec", "rec[0] == rid", "rec[2]"], "head": "Turn", "frm": "new", "rows": [{"line": "1", "vals": ["[7, 'Kiran', 14]", "False", "14"], "printed": ""}, {"line": "2", "vals": ["[8, 'Joy', 3]", "True", "8"], "printed": ""}, {"line": "3", "vals": ["[9, 'Lata', 22]", "False", "22"], "printed": ""}, {"line": "4", "vals": ["[10, 'Neel', 9]", "False", "9"], "printed": ""}], "output": ""}, {"title": "The fares to Agra", "src": "import csv\n\ndef city_total(city):\n    total = 0\n    with open(\"Fares.csv\", newline=\"\") as f:\n        reader = csv.reader(f)\n        next(reader)\n        for row in reader:\n            if row[1] == city:\n                total = total + int(row[2])\n    return total\n\nprint(city_total(\"Agra\"))\n", "names": ["row", "row[1] == city", "total"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["['T1', 'Agra', '450']", "True", "450"], "printed": ""}, {"line": "2", "vals": ["['T2', 'Goa', '1200']", "False", "450"], "printed": ""}, {"line": "3", "vals": ["['T3', 'Agra', '380']", "True", "830"], "printed": ""}, {"line": "4", "vals": ["['T4', 'Ooty', '900']", "False", "830"], "printed": ""}], "output": "830"}, {"title": "The largest fare", "src": "import csv\n\ndef top_fare():\n    best = 0\n    with open(\"Fares.csv\", newline=\"\") as f:\n        reader = csv.reader(f)\n        next(reader)\n        for row in reader:\n            if int(row[2]) > best:\n                best = int(row[2])\n    return best\n\nprint(top_fare())\n", "names": ["row", "int(row[2]) > best", "best"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["['T1', 'Agra', '450']", "True", "450"], "printed": ""}, {"line": "2", "vals": ["['T2', 'Goa', '1200']", "True", "1200"], "printed": ""}, {"line": "3", "vals": ["['T3', 'Agra', '380']", "False", "1200"], "printed": ""}, {"line": "4", "vals": ["['T4', 'Ooty', '900']", "False", "1200"], "printed": ""}], "output": "1200"}, {"title": "Copy the fares of 900 or more", "src": "import csv\n\ndef copy_dear():\n    count = 0\n    with open(\"Fares.csv\", newline=\"\") as f1, open(\"Dear.csv\", \"w\", newline=\"\") as f2:\n        reader = csv.reader(f1)\n        writer = csv.writer(f2)\n        next(reader)\n        for row in reader:\n            if int(row[2]) >= 900:\n                writer.writerow(row)\n                count = count + 1\n    return count\n\nprint(copy_dear(), \"rows copied\")\n", "names": ["row", "int(row[2]) >= 900", "count"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "0"], "printed": ""}, {"line": "1", "vals": ["['T1', 'Agra', '450']", "False", "0"], "printed": ""}, {"line": "2", "vals": ["['T2', 'Goa', '1200']", "True", "1"], "printed": ""}, {"line": "3", "vals": ["['T3', 'Agra', '380']", "False", "1"], "printed": ""}, {"line": "4", "vals": ["['T4', 'Ooty', '900']", "True", "2"], "printed": ""}], "output": "2 rows copied"}]</script>
</div>

## The six functions and their files

Work each table on paper too, then open the answer. A `.dat` file is shown by its records, one `dump()` each.

### 1. Riders above 15 trips

*The shape: search with a flag.*

```text title="Riders.dat · the file: the records in it"
[7, 'Kiran', 14]
[8, 'Joy', 3]
[9, 'Lata', 22]
[10, 'Neel', 9]
```

```python linenums="1"
import pickle

def show_frequent(n):
    found = False
    with open("Riders.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > n:
                    print(rec[1])
                    found = True
        except EOFError:
            pass
    if not found:
        print("No rider above", n)

show_frequent(15)
```

??? success "Answer"

    | Turn | `rec` | `rec[2] > n` | `found` | Printed |
    | :-: | :-: | :-: | :-: | :-: |
    | Start |  |  | `False` |  |
    | 1 | `[7, 'Kiran', 14]` | `False` | `False` |  |
    | 2 | `[8, 'Joy', 3]` | `False` | `False` |  |
    | 3 | `[9, 'Lata', 22]` | `True` | `True` | `Lata` |
    | 4 | `[10, 'Neel', 9]` | `False` | `True` |  |

    ```text title="Output"
    Lata
    ```

### 2. Copy the riders below 10 trips

*The shape: copy with a count.*

```text title="Riders.dat · the file: the records in it"
[7, 'Kiran', 14]
[8, 'Joy', 3]
[9, 'Lata', 22]
[10, 'Neel', 9]
```

```python linenums="1"
import pickle

def copy_few(n):
    count = 0
    with open("Riders.dat", "rb") as f1, open("Few.dat", "wb") as f2:
        try:
            while True:
                rec = pickle.load(f1)
                if rec[2] < n:
                    pickle.dump(rec, f2)
                    count = count + 1
        except EOFError:
            pass
    return count

print(copy_few(10), "copied")
```

??? success "Answer"

    | Turn | `rec` | `rec[2] < n` | `count` | Printed |
    | :-: | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |  |
    | 1 | `[7, 'Kiran', 14]` | `False` | `0` |  |
    | 2 | `[8, 'Joy', 3]` | `True` | `1` |  |
    | 3 | `[9, 'Lata', 22]` | `False` | `1` |  |
    | 4 | `[10, 'Neel', 9]` | `True` | `2` |  |

    ```text title="Output"
    2 copied
    ```

    ```text title="Few.dat · after the run: the records in it"
    [8, 'Joy', 3]
    [10, 'Neel', 9]
    ```

### 3. Add 5 trips to rider 8

*The shape: update: read all, change, write all back.*

```text title="Riders.dat · the file: the records in it"
[7, 'Kiran', 14]
[8, 'Joy', 3]
[9, 'Lata', 22]
[10, 'Neel', 9]
```

```python linenums="1"
import pickle

def add_trips(rid, k):
    riders = []
    with open("Riders.dat", "rb") as f:
        try:
            while True:
                riders.append(pickle.load(f))
        except EOFError:
            pass
    for rec in riders:
        if rec[0] == rid:
            rec[2] = rec[2] + k
    with open("Riders.dat", "wb") as f:
        for rec in riders:
            pickle.dump(rec, f)

add_trips(8, 5)
```

??? success "Answer"

    | Turn | `rec` | `rec[0] == rid` | `rec[2]` | Printed |
    | :-: | :-: | :-: | :-: | :-: |
    | 1 | `[7, 'Kiran', 14]` | `False` | `14` |  |
    | 2 | `[8, 'Joy', 3]` | `True` | `8` |  |
    | 3 | `[9, 'Lata', 22]` | `False` | `22` |  |
    | 4 | `[10, 'Neel', 9]` | `False` | `9` |  |

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Riders.dat · after the run: the records in it"
    [7, 'Kiran', 14]
    [8, 'Joy', 8]
    [9, 'Lata', 22]
    [10, 'Neel', 9]
    ```

### 4. The fares to Agra

*The shape: CSV total, with a header.*

```text title="Fares.csv · the file"
trip_id,city,fare
T1,Agra,450
T2,Goa,1200
T3,Agra,380
T4,Ooty,900
```

```python linenums="1"
import csv

def city_total(city):
    total = 0
    with open("Fares.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[1] == city:
                total = total + int(row[2])
    return total

print(city_total("Agra"))
```

??? success "Answer"

    | Turn | `row` | `row[1] == city` | `total` | Printed |
    | :-: | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |  |
    | 1 | `['T1', 'Agra', '450']` | `True` | `450` |  |
    | 2 | `['T2', 'Goa', '1200']` | `False` | `450` |  |
    | 3 | `['T3', 'Agra', '380']` | `True` | `830` |  |
    | 4 | `['T4', 'Ooty', '900']` | `False` | `830` |  |

    ```text title="Output"
    830
    ```

### 5. The largest fare

*The shape: CSV largest, converting before comparing.*

```text title="Fares.csv · the file"
trip_id,city,fare
T1,Agra,450
T2,Goa,1200
T3,Agra,380
T4,Ooty,900
```

```python linenums="1"
import csv

def top_fare():
    best = 0
    with open("Fares.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if int(row[2]) > best:
                best = int(row[2])
    return best

print(top_fare())
```

??? success "Answer"

    | Turn | `row` | `int(row[2]) > best` | `best` | Printed |
    | :-: | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |  |
    | 1 | `['T1', 'Agra', '450']` | `True` | `450` |  |
    | 2 | `['T2', 'Goa', '1200']` | `True` | `1200` |  |
    | 3 | `['T3', 'Agra', '380']` | `False` | `1200` |  |
    | 4 | `['T4', 'Ooty', '900']` | `False` | `1200` |  |

    ```text title="Output"
    1200
    ```

### 6. Copy the fares of 900 or more

*The shape: CSV copy with a count.*

```text title="Fares.csv · the file"
trip_id,city,fare
T1,Agra,450
T2,Goa,1200
T3,Agra,380
T4,Ooty,900
```

```python linenums="1"
import csv

def copy_dear():
    count = 0
    with open("Fares.csv", newline="") as f1, open("Dear.csv", "w", newline="") as f2:
        reader = csv.reader(f1)
        writer = csv.writer(f2)
        next(reader)
        for row in reader:
            if int(row[2]) >= 900:
                writer.writerow(row)
                count = count + 1
    return count

print(copy_dear(), "rows copied")
```

??? success "Answer"

    | Turn | `row` | `int(row[2]) >= 900` | `count` | Printed |
    | :-: | :-: | :-: | :-: | :-: |
    | Start |  |  | `0` |  |
    | 1 | `['T1', 'Agra', '450']` | `False` | `0` |  |
    | 2 | `['T2', 'Goa', '1200']` | `True` | `1` |  |
    | 3 | `['T3', 'Agra', '380']` | `False` | `1` |  |
    | 4 | `['T4', 'Ooty', '900']` | `True` | `2` |  |

    ```text title="Output"
    2 rows copied
    ```

    ```text title="Dear.csv · after the run"
    T2,Goa,1200
    T4,Ooty,900
    ```

**Where the right values come from.** Every table was made when this page was built, by running the function on its file with Python's line tracing, and worked out a second time straight from the file's records; the two had to agree, so the page can never disagree with Python.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
