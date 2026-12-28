# Online for 2.5: dictionaries

*Chapter 2 · section 2.5. The book has the methods and one counting program; this page fills a dictionary turn by turn, and has thirty statements and outputs of the papers' kind*

## See it: the mapping explorer

The interactive page **[Dictionary lab: the mapping explorer](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/015-ch15-dictionaries/see-it-mapping-explorer/)** of the Class XI site shows each key mapped to its value, and what each method does to the dictionary. It opens in the Class XI book's website.

## See it: count as you go

The interactive page **[See it: count as you go](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/015-ch15-dictionaries/see-it-count-as-you-go/)** of the Class XI site fills a dictionary of counts one item at a time. It opens in the Class XI book's website.

![What each method gives back](../../assets/images/ch02/c02-dict-gives-back-v1.png){ width="680" }

*Figure 2.4 of the book, larger.*

## Explained: a dictionary filled in a loop

![A dictionary of counts](../../assets/images/ch02/c02-web-count-1.png){ width="680" }

*Counting `["M", "L", "M", "S", "M", "L"]`: the dictionary after each turn.*

![A dictionary of counts](../../assets/images/ch02/c02-web-count-2.png){ width="680" }

*Counting `"MISSISSIPPI"`: the dictionary after each turn.*

## Practice: Dictionaries

Fifteen "write a statement" tasks, each on the dictionaries below, then fifteen outputs. Each statement in an answer was run on these dictionaries, and its result checked.

```python
d = {"Shirt": 499, "Cap": 299, "Belt": 349}
d2 = {"Cap": 249, "Tie": 199}
```

**1.** Display the value of the key `"Cap"`.

??? success "Answer"

    `print(d["Cap"])`. It prints `299`. (Run on a fresh copy of the dictionaries above.)

**2.** Add the pair `"Tie": 199`.

??? success "Answer"

    `d["Tie"] = 199`. (Run on a fresh copy of the dictionaries above.)

**3.** Change the value of `"Cap"` to 249.

??? success "Answer"

    `d["Cap"] = 249`. (Run on a fresh copy of the dictionaries above.)

**4.** Remove the pair whose key is `"Belt"`.

??? success "Answer"

    `d.pop("Belt")`. (Run on a fresh copy of the dictionaries above.)

**5.** Display the number of pairs.

??? success "Answer"

    `print(len(d))`. It prints `3`. (Run on a fresh copy of the dictionaries above.)

**6.** Write an expression that is `True` if the key `"Bag"` is in `d`.

??? success "Answer"

    `print("Bag" in d)`. It prints `False`. (Run on a fresh copy of the dictionaries above.)

**7.** Write an expression that is `True` if any key has the value 299.

??? success "Answer"

    `print(299 in d.values())`. It prints `True`. (Run on a fresh copy of the dictionaries above.)

**8.** Display the value of `"Bag"`, or 0 if there is no such key, without an error.

??? success "Answer"

    `print(d.get("Bag", 0))`. It prints `0`. (Run on a fresh copy of the dictionaries above.)

**9.** Add the pair `"Bag": 599` only if the key `"Bag"` is not there, in one statement.

??? success "Answer"

    `d.setdefault("Bag", 599)`. (Run on a fresh copy of the dictionaries above.)

**10.** Copy the pairs of `d2` into `d`, so that the values of common keys are updated.

??? success "Answer"

    `d.update(d2)`. (Run on a fresh copy of the dictionaries above.)

**11.** Delete every pair of `d`.

??? success "Answer"

    `d.clear()`. (Run on a fresh copy of the dictionaries above.)

**12.** Display the keys in alphabetical order, as a list.

??? success "Answer"

    `print(sorted(d))`. It prints `['Belt', 'Cap', 'Shirt']`. (Run on a fresh copy of the dictionaries above.)

**13.** Make a new dictionary `stock` with the keys `"S"`, `"M"` and `"L"`, each with the value 0.

??? success "Answer"

    `stock = dict.fromkeys(["S", "M", "L"], 0)`. (Run on a fresh copy of the dictionaries above.)

**14.** Make `backup`, a copy of `d` that does not change when `d` changes.

??? success "Answer"

    `backup = d.copy()`. (Run on a fresh copy of the dictionaries above.)

**15.** Display the largest price.

??? success "Answer"

    `print(max(d.values()))`. It prints `499`. (Run on a fresh copy of the dictionaries above.)

**16.** What is printed?

```python
d = {"a": 1}
d["a"] = 2
d["b"] = 3
print(d)
```

??? success "Answer"

    ```text title="Output"
    {'a': 2, 'b': 3}
    ```

    An existing key gets a new value; a new key adds a pair.

**17.** What is printed?

```python
d = {1: "x"}
print(d.get(2), d.get(2, "-"))
```

??? success "Answer"

    ```text title="Output"
    None -
    ```

    `get()` of a missing key: `None`, or the second argument.

**18.** What is printed?

```python
d = {"S": 2, "M": 5}
print(max(d), max(d.values()))
```

??? success "Answer"

    ```text title="Output"
    S 5
    ```

    `max()` of a dictionary works on the keys.

**19.** What is printed?

```python
d = {"S": 2, "M": 5}
print(list(d.items()))
```

??? success "Answer"

    ```text title="Output"
    [('S', 2), ('M', 5)]
    ```

    The pairs, as tuples, in the order they were added.

**20.** What is printed?

```python
d = {}
for ch in "MISS":
    d[ch] = d.get(ch, 0) + 1
print(d)
```

??? success "Answer"

    ```text title="Output"
    {'M': 1, 'I': 1, 'S': 2}
    ```

    Counting with `get()`: the first time, `get()` gives 0.

**21.** What is printed?

```python
d = {"S": 2, "M": 5}
for k in d:
    print(k, end=" ")
```

??? success "Answer"

    ```text title="Output"
    S M
    ```

    A loop over a dictionary gives its keys.

**22.** What is printed?

```python
d = {"S": 2}
print(d["s"])
```

??? success "Answer"

    ```text title="Output"
    Error on line 2:
    KeyError: 's'
    ```

    Keys must match exactly: `"s"` is not `"S"`.

**23.** What is printed?

```python
d = {"S": 2}
print(d.setdefault("S", 9), d.setdefault("L", 9), d)
```

??? success "Answer"

    ```text title="Output"
    2 9 {'S': 2, 'L': 9}
    ```

    `setdefault()` changes nothing for an existing key.

**24.** What is printed?

```python
d = {"S": 2, "M": 5}
print(d.pop("S"), d)
```

??? success "Answer"

    ```text title="Output"
    2 {'M': 5}
    ```

    `pop()` gives back the value it takes away.

**25.** What is printed?

```python
d = {"S": 2, "M": 5}
d.update({"M": 1, "L": 4})
print(d)
```

??? success "Answer"

    ```text title="Output"
    {'S': 2, 'M': 1, 'L': 4}
    ```

    `update()` changes `M` and adds `L`.

**26.** What is printed?

```python
d = dict.fromkeys("AB", 0)
d["A"] += 1
print(d)
```

??? success "Answer"

    ```text title="Output"
    {'A': 1, 'B': 0}
    ```

    The keys of `fromkeys()` can come from a string.

**27.** What is printed?

```python
d = {"S": 2}
print("S" in d, 2 in d)
```

??? success "Answer"

    ```text title="Output"
    True False
    ```

    `in` looks at the keys only.

**28.** What is printed?

```python
d = {1: "a", 2: "b"}
for k, v in d.items():
    print(v * k, end="")
```

??? success "Answer"

    ```text title="Output"
    abb
    ```

    A string times a number repeats it.

**29.** What is printed?

```python
emp = {"Ira": [52, 60], "Om": [48, 50]}
for n in emp:
    print(n, sum(emp[n]))
```

??? success "Answer"

    ```text title="Output"
    Ira 112
    Om 98
    ```

    Each value is a list, so `sum()` works on it.

**30.** What is printed?

```python
d = {"S": 2, "M": 5, "L": 3}
print(sorted(d.values()))
```

??? success "Answer"

    ```text title="Output"
    [2, 3, 5]
    ```

    `sorted()` of the values gives a list of them.

## Bridge to Class XII

The Class XI book ends its dictionaries with the Class XII question that joins a dictionary to a stack: **[Bridge to Class XII: a stack from a dictionary](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/015-ch15-dictionaries/bridge-to-class-xii/)**. Chapter 7 of this book asks it with functions.

## From Class XI

**From the Class XI book:** [its 13 Exam Bytes](from-class-xi/exam-bytes.md#s2-5), [its 4 common mistakes](from-class-xi/common-mistakes.md#s2-5) and [its 8 figures](from-class-xi/figures.md#s2-5) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 15.4: changing a dictionary](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/015-ch15-dictionaries/more-15-4-changing/)**: adding, changing and taking away pairs.
- **[Online for 15.6: functions on a dictionary](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/015-ch15-dictionaries/more-15-6-functions/)**: every function on a dictionary.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
