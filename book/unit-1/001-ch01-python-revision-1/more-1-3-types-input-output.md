# Online for 1.3: data types, input and output

*Chapter 1 · section 1.3. The book has the table of types and one program for `sep` and `end`; this page tries every type with `type()` and four operations, and works out twenty `print()` lines*

## Explained: The types

Each type of the book's table, with what `type()` shows and what four common operations do with a value of that type. An entry `TypeError` means Python refuses: that type does not support the operation. Every cell was made by running Python.

| Value | `type()` | value `+` value | value `* 2` | `len()` |
| --- | --- | --- | --- | --- |
| `499` | `<class 'int'>` | `998` | `998` | `TypeError` |
| `9.5` | `<class 'float'>` | `19.0` | `19.0` | `TypeError` |
| `3+2j` | `<class 'complex'>` | `(6+4j)` | `(3+4j)` | `TypeError` |
| `True` | `<class 'bool'>` | `2` | `2` | `TypeError` |
| `"M"` | `<class 'str'>` | `'MM'` | `'MM'` | `1` |
| `["Shirt", "Cap"]` | `<class 'list'>` | `['Shirt', 'Cap', 'Shirt', 'Cap']` | `['Shirt', 'Cap', 'Shirt', 'Cap']` | `2` |
| `(38, 40)` | `<class 'tuple'>` | `(38, 40, 38, 40)` | `(38, 40, 38, 40)` | `2` |
| `{"Cap": 5}` | `<class 'dict'>` | `TypeError` | `TypeError` | `1` |
| `None` | `<class 'NoneType'>` | `TypeError` | `TypeError` | `TypeError` |

**What to notice.** `+` and `* 2` mean different things for different types: they add numbers, but join and repeat strings, lists and tuples. `len()` works only on a collection or a string. `True + True` is 2: a `bool` is a kind of `int`. `None` supports none of the four: it is a value that means "no value".

## Explained: `sep` and `end`

Twenty `print()` lines. Work out each screen first, writing ␣ for a space and ↵ for a new line, as the book's figure does; then open the answer. A `print()` puts `sep` (a space, unless you say otherwise) **between** the items and `end` (a new line, unless you say otherwise) **after** the last.

**1.**

```python
print("Shirt", 499)
```

??? success "Answer"

    ```text title="Output"
    Shirt 499
    ```

    With the spaces and new lines shown: `Shirt␣499↵`

**2.**

```python
print("Shirt", 499, sep="")
```

??? success "Answer"

    ```text title="Output"
    Shirt499
    ```

    With the spaces and new lines shown: `Shirt499↵`

**3.**

```python
print("Shirt", 499, sep="-")
```

??? success "Answer"

    ```text title="Output"
    Shirt-499
    ```

    With the spaces and new lines shown: `Shirt-499↵`

**4.**

```python
print("Shirt", 499, sep=" | ")
```

??? success "Answer"

    ```text title="Output"
    Shirt | 499
    ```

    With the spaces and new lines shown: `Shirt␣|␣499↵`

**5.**

```python
print("Total", end=": ")
print(698)
```

??? success "Answer"

    ```text title="Output"
    Total: 698
    ```

    With the spaces and new lines shown: `Total:␣698↵`

**6.**

```python
print("A", "B", "C", sep="")
```

??? success "Answer"

    ```text title="Output"
    ABC
    ```

    With the spaces and new lines shown: `ABC↵`

**7.**

```python
print("A", "B", "C", sep=", ")
```

??? success "Answer"

    ```text title="Output"
    A, B, C
    ```

    With the spaces and new lines shown: `A,␣B,␣C↵`

**8.**

```python
print("Cap", end="")
print("!")
```

??? success "Answer"

    ```text title="Output"
    Cap!
    ```

    With the spaces and new lines shown: `Cap!↵`

**9.**

```python
print(1, 2, 3, sep="\n")
```

??? success "Answer"

    ```text title="Output"
    1
    2
    3
    ```

    With the spaces and new lines shown: `1↵2↵3↵`

**10.**

```python
print()
```

??? success "Answer"

    ```text title="Output"
    (an empty line)
    ```

    With the spaces and new lines shown: `↵`

**11.**

```python
print("Ab" * 2, "C", sep="#", end="!")
print()
```

??? success "Answer"

    ```text title="Output"
    AbAb#C!
    ```

    With the spaces and new lines shown: `AbAb#C!↵`

**12.**

```python
print("x", end="\n\n")
print("y")
```

??? success "Answer"

    ```text title="Output"
    x

    y
    ```

    With the spaces and new lines shown: `x↵↵y↵`

**13.**

```python
print("Price:", 499, "Qty:", 2)
```

??? success "Answer"

    ```text title="Output"
    Price: 499 Qty: 2
    ```

    With the spaces and new lines shown: `Price:␣499␣Qty:␣2↵`

**14.**

```python
print("Price:" + str(499))
```

??? success "Answer"

    ```text title="Output"
    Price:499
    ```

    With the spaces and new lines shown: `Price:499↵`

**15.**

```python
print(10, 20, sep="", end="0")
print()
```

??? success "Answer"

    ```text title="Output"
    10200
    ```

    With the spaces and new lines shown: `10200↵`

**16.**

```python
print("M", "L", end="-", sep="+")
print("XL")
```

??? success "Answer"

    ```text title="Output"
    M+L-XL
    ```

    With the spaces and new lines shown: `M+L-XL↵`

**17.**

```python
print(*["S", "M", "L"])
```

??? success "Answer"

    ```text title="Output"
    S M L
    ```

    With the spaces and new lines shown: `S␣M␣L↵`

**18.**

```python
print(*["S", "M", "L"], sep="/")
```

??? success "Answer"

    ```text title="Output"
    S/M/L
    ```

    With the spaces and new lines shown: `S/M/L↵`

**19.**

```python
print("Hi", "Riya", sep="")
```

??? success "Answer"

    ```text title="Output"
    HiRiya
    ```

    With the spaces and new lines shown: `HiRiya↵`

**20.**

```python
print("", "a")
```

??? success "Answer"

    ```text title="Output"
     a
    ```

    With the spaces and new lines shown: `␣a↵`

## Class XI: Chapter 7

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 7: Data types, input and output](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/)**. It teaches every type, `print()` with `sep` and `end`, `input()` and the conversions, with the type detective to try your own values.

## From Class XI

**From the Class XI book:** [its 5 Exam Bytes](from-class-xi/exam-bytes.md#s1-3), [its 8 common mistakes](from-class-xi/common-mistakes.md#s1-3) and [its 5 figures](from-class-xi/figures.md#s1-3) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: Type detective](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/see-it-type-detective/)**: type a value and see its type, its truth value and what each conversion makes of it.
- **[Online for 7.7: output with print()](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/more-7-7-print/)**: `sep` and `end`, and ten `print()` lines to predict.
- **[Online for 7.8: input with input()](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/more-7-8-input/)**: what `input()` returns for twelve typed answers.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
