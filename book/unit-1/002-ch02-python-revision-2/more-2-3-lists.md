# Online for 2.3: lists

*Chapter 2 · section 2.3. The book has three ways to add, four to take away and `sort()` beside `sorted()`; this page draws a list after every method, and has thirty outputs of the papers' kind*

## See it: List lab

The interactive page **[See it: the List lab](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/see-it-list-lab/)** of the Class XI site lets you change a list step by step and see it after every method. It opens in the Class XI book's website.

## See it: two names or a copy?

The interactive page **[See it: two names or a copy?](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/see-it-two-names-or-a-copy/)** of the Class XI site shows every name tied to a list while the list changes. It opens in the Class XI book's website.

## Explained: a list after each method

![A list after each method](../../assets/images/ch02/c02-web-list-1.png){ width="680" }

*Each line works on the list as the line above left it. The middle column is what the method gives back: only `pop()` gives an item; the others give `None`.*

![A list after each method](../../assets/images/ch02/c02-web-list-2.png){ width="680" }

*Each line works on the list as the line above left it. The middle column is what the method gives back: only `pop()` gives an item; the others give `None`.*

![sort and sorted](../../assets/images/ch02/c02-sort-sorted-v1.png){ width="680" }

*Figure 2.2 of the book, larger.*

## Practice: List methods

Thirty short programs. Write what each prints, then open the answer: the output, made by Python, and the rule it tests.

**1.**

```python
L = [1, 2]
L.append([3, 4])
print(len(L))
```

??? success "Answer"

    ```text title="Output"
    3
    ```

    `append()` adds one item, here a list.

**2.**

```python
L = [1, 2]
L.extend("34")
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 2, '3', '4']
    ```

    `extend()` adds each item of what it is given: a string gives its characters.

**3.**

```python
L = [1, 2]
L.append("34")
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 2, '34']
    ```

    `append()` adds the string as one item.

**4.**

```python
L = [10, 20, 30]
L.insert(1, 15)
print(L)
```

??? success "Answer"

    ```text title="Output"
    [10, 15, 20, 30]
    ```

    The new item goes **at** position 1; the rest move right.

**5.**

```python
L = [10, 20, 30]
L.insert(10, 40)
print(L)
```

??? success "Answer"

    ```text title="Output"
    [10, 20, 30, 40]
    ```

    A position past the end puts the item at the end, without an error.

**6.**

```python
L = [10, 20, 30]
L.insert(-1, 25)
print(L)
```

??? success "Answer"

    ```text title="Output"
    [10, 20, 25, 30]
    ```

    Position −1 is the last item, and the new one goes before it.

**7.**

```python
L = [5, 3, 5, 1]
L.remove(5)
print(L)
```

??? success "Answer"

    ```text title="Output"
    [3, 5, 1]
    ```

    `remove()` takes away the **first** item equal to 5 only.

**8.**

```python
L = [5, 3, 1]
print(L.remove(3))
```

??? success "Answer"

    ```text title="Output"
    None
    ```

    `remove()` gives back `None`.

**9.**

```python
L = [5, 3, 1]
print(L.pop(), L)
```

??? success "Answer"

    ```text title="Output"
    1 [5, 3]
    ```

    `pop()` gives back the item it takes, the last one.

**10.**

```python
L = [5, 3, 1]
print(L.pop(0), L)
```

??? success "Answer"

    ```text title="Output"
    5 [3, 1]
    ```

    `pop(0)` takes the first item.

**11.**

```python
L = [5, 3, 1]
x = L.pop(1)
print(x + L[1])
```

??? success "Answer"

    ```text title="Output"
    4
    ```

    After the pop, the list is `[5, 1]`, so `L[1]` is 1.

**12.**

```python
L = [4, 1, 3]
print(L.sort())
```

??? success "Answer"

    ```text title="Output"
    None
    ```

    `sort()` gives back `None`.

**13.**

```python
L = [4, 1, 3]
L.sort(reverse=True)
print(L)
```

??? success "Answer"

    ```text title="Output"
    [4, 3, 1]
    ```

    `reverse=True` puts the largest first.

**14.**

```python
L = ["Tee", "cap", "Bag"]
L.sort()
print(L)
```

??? success "Answer"

    ```text title="Output"
    ['Bag', 'Tee', 'cap']
    ```

    Strings sort by their characters' codes: every capital comes before every small letter.

**15.**

```python
L = [4, 1, 3]
M = sorted(L)
print(L, M)
```

??? success "Answer"

    ```text title="Output"
    [4, 1, 3] [1, 3, 4]
    ```

    `sorted()` makes a new list and leaves `L` as it was.

**16.**

```python
L = [1, 2, 3]
L.reverse()
print(L)
```

??? success "Answer"

    ```text title="Output"
    [3, 2, 1]
    ```

    `reverse()` turns the list itself round.

**17.**

```python
L = [1, 2, 3]
print(L[::-1], L)
```

??? success "Answer"

    ```text title="Output"
    [3, 2, 1] [1, 2, 3]
    ```

    A slice is a new list; `L` does not change.

**18.**

```python
L = [3, 1, 3, 3]
print(L.count(3), L.index(3))
```

??? success "Answer"

    ```text title="Output"
    3 0
    ```

    `index()` gives the **first** position.

**19.**

```python
L = [1, 2]
M = L
M.append(3)
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 2, 3]
    ```

    `M = L` gives the list a second name; there is one list.

**20.**

```python
L = [1, 2]
M = L.copy()
M.append(3)
print(L, M)
```

??? success "Answer"

    ```text title="Output"
    [1, 2] [1, 2, 3]
    ```

    `copy()` makes a second list.

**21.**

```python
L = [1, 2]
M = L[:]
print(M is L, M == L)
```

??? success "Answer"

    ```text title="Output"
    False True
    ```

    A full slice is a copy: equal values, two lists.

**22.**

```python
L = [[1, 2], [3, 4]]
print(L[1][0] + L[0][1])
```

??? success "Answer"

    ```text title="Output"
    5
    ```

    `L[1][0]` is 3 and `L[0][1]` is 2.

**23.**

```python
L = [[1, 2], [3, 4]]
print(len(L), len(L[0] + L[1]))
```

??? success "Answer"

    ```text title="Output"
    2 4
    ```

    Two inner lists; joined, four numbers.

**24.**

```python
L = [1, 2, 3, 4, 5]
del L[1:3]
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 4, 5]
    ```

    `del` with a slice takes away positions 1 and 2.

**25.**

```python
L = [1, 2, 3]
L[1:2] = [7, 8]
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 7, 8, 3]
    ```

    A slice can be replaced by more items than it had.

**26.**

```python
L = [1, 2, 3]
L.clear()
print(L, len(L))
```

??? success "Answer"

    ```text title="Output"
    [] 0
    ```

    `clear()` empties the list; it still exists.

**27.**

```python
L = [2, 4]
L += [6]
L *= 2
print(L)
```

??? success "Answer"

    ```text title="Output"
    [2, 4, 6, 2, 4, 6]
    ```

    `+=` and `*=` change the list in place.

**28.**

```python
L = [3, 8, 1]
print(max(L) - min(L), sum(L))
```

??? success "Answer"

    ```text title="Output"
    7 12
    ```

    The functions take the whole list.

**29.**

```python
L = list("cap")
L[0] = "C"
print("".join(L))
```

??? success "Answer"

    ```text title="Output"
    Cap
    ```

    A list of characters can be changed, then joined back.

**30.**

```python
L = [1, 2]
for x in L:
    x = x * 10
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 2]
    ```

    `x` names each item in turn; tying `x` to a new value does not change the list.

## Class XI: Chapter 13

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 13: Lists](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/)**. The sections named in the book: [Online for 13.4: two names and copies](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/more-13-4-names-and-copies/), [Online for 13.7: functions and methods for lists](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/more-13-7-functions-and-methods/). Two names and the three ways to copy, and every function and method of a list.

## From Class XI

**From the Class XI book:** [its 13 Exam Bytes](from-class-xi/exam-bytes.md#s2-3), [its 6 common mistakes](from-class-xi/common-mistakes.md#s2-3) and [its 6 figures](from-class-xi/figures.md#s2-3) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 13.8: nested lists](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/more-13-8-nested-lists/)**: lists of lists, row by row.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
