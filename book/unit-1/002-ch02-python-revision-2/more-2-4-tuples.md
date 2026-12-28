# Online for 2.4: tuples

*Chapter 2 · section 2.4. The book has the comma, `+=` on a tuple and the swap; this page draws `+=` on a list beside `+=` on a tuple, and has twenty outputs and true-or-false lines*

## See it: pack and unpack

The interactive page **[See it: pack and unpack](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/014-ch14-tuples/see-it-pack-and-unpack/)** of the Class XI site shows values packed into one tuple and unpacked into names, one step at a time. It opens in the Class XI book's website.

## See it: changed or new?

The interactive page **[See it: changed or new?](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/014-ch14-tuples/see-it-changed-or-new/)** of the Class XI site shows, for each operation, whether the object is changed or a new one is made. It opens in the Class XI book's website.

## Explained: `+=` on a list and on a tuple

![plus-equals on a list and on a tuple](../../assets/images/ch02/c02-web-tuple-1.png){ width="680" }

*On a list, `+=` changes the one list, and both names see it. On a tuple, it makes a new tuple, and only `t` moves to it.*

![Packing and unpacking](../../assets/images/ch02/c02-pack-unpack-v1.png){ width="680" }

*Figure 2.3 of the book, larger.*

## Practice: Tuples

Fourteen outputs, then six true-or-false lines. Decide, then open the answer.

**1.**

```python
t = (5)
print(type(t))
```

??? success "Answer"

    ```text title="Output"
    <class 'int'>
    ```

    Brackets alone only group: `(5)` is the number 5.

**2.**

```python
t = 5,
print(type(t), len(t))
```

??? success "Answer"

    ```text title="Output"
    <class 'tuple'> 1
    ```

    The comma makes the tuple.

**3.**

```python
t = (1, 2) + (3,)
print(t)
```

??? success "Answer"

    ```text title="Output"
    (1, 2, 3)
    ```

    A tuple joins a tuple.

**4.**

```python
t = (1, 2) * 2
print(t)
```

??? success "Answer"

    ```text title="Output"
    (1, 2, 1, 2)
    ```

    `*` repeats the items.

**5.**

```python
t = tuple("SML")
print(t, t.index("M"))
```

??? success "Answer"

    ```text title="Output"
    ('S', 'M', 'L') 1
    ```

    `tuple()` of a string gives its characters.

**6.**

```python
t = (3, 1, 2)
print(sorted(t))
```

??? success "Answer"

    ```text title="Output"
    [1, 2, 3]
    ```

    `sorted()` always gives back a **list**.

**7.**

```python
t = (3, 1, 2)
print(tuple(sorted(t)))
```

??? success "Answer"

    ```text title="Output"
    (1, 2, 3)
    ```

    `tuple()` turns the sorted list back into a tuple.

**8.**

```python
t = (1, [2, 3])
t[1].append(4)
print(t)
```

??? success "Answer"

    ```text title="Output"
    (1, [2, 3, 4])
    ```

    The tuple cannot change, but a list inside it can.

**9.**

```python
a, b, c = "SML"
print(b)
```

??? success "Answer"

    ```text title="Output"
    M
    ```

    Any sequence can be unpacked, a string too.

**10.**

```python
a, b = 1, 2
a, b = b, a + b
print(a, b)
```

??? success "Answer"

    ```text title="Output"
    2 3
    ```

    The right side is worked out first, from the old values.

**11.**

```python
t = (10, 20, 30, 40)
print(t[1:3], t[-1])
```

??? success "Answer"

    ```text title="Output"
    (20, 30) 40
    ```

    A slice of a tuple is a tuple.

**12.**

```python
t = (1, 2, 2, 3, 2)
print(t.count(2), t.index(2))
```

??? success "Answer"

    ```text title="Output"
    3 1
    ```

    A tuple has these two methods only.

**13.**

```python
t = (4, 5)
u = t
t += (6,)
print(u, t)
```

??? success "Answer"

    ```text title="Output"
    (4, 5) (4, 5, 6)
    ```

    `+=` makes a new tuple and moves only `t` to it.

**14.**

```python
order = ("Cap", 299)
item, price = order
print(price * 2)
```

??? success "Answer"

    ```text title="Output"
    598
    ```

    Unpacking: one name for each item.

**15.** True or false: "`t = (1, 2)` then `t[0] = 5` is a `TypeError`."

??? success "Answer"

    **True.** An item of a tuple cannot be assigned.

**16.** True or false: "`(1)` is a tuple of one item."

??? success "Answer"

    **False.** `(1)` is the `int` 1; `(1,)` is a tuple.

**17.** True or false: "A tuple can hold a list."

??? success "Answer"

    **True.** The items of a tuple can be of any type.

**18.** True or false: "`tuple([1, 2])` gives `(1, 2)`."

??? success "Answer"

    **True.** `tuple()` makes a tuple of the list's items.

**19.** True or false: "`(1, 2) + [3]` gives `(1, 2, 3)`."

??? success "Answer"

    **False.** `+` joins a tuple only with a tuple: a `TypeError`.

**20.** True or false: "`a, b = 1, 2, 3` is a `ValueError`."

??? success "Answer"

    **True.** Three values cannot be unpacked into two names.

## From Class XI

**From the Class XI book:** [its 5 Exam Bytes](from-class-xi/exam-bytes.md#s2-4), [its 4 common mistakes](from-class-xi/common-mistakes.md#s2-4) and [its 5 figures](from-class-xi/figures.md#s2-4) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 14.6: tuple assignment](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/014-ch14-tuples/more-14-6-tuple-assignment/)**: packing, unpacking and the swap in full.
- **[Online for 14.10: list or tuple?](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/014-ch14-tuples/more-14-10-list-or-tuple/)**: when to choose a list, and when a tuple.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
