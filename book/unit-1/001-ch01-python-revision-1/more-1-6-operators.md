# Online for 1.6: operators

*Chapter 1 · section 1.6. The book has the operator table, the number line of one division and the short-circuit table; this page draws the number line for eight divisions and works out forty `and` and `or` expressions*

## Explained: `//` and `%` with negative numbers

`a // b` goes **down** the number line to the whole number at or below `a / b`; `a % b` is what is left, so that `(a // b) * b + a % b` gives back `a`. `int(a / b)` goes **towards 0** instead. The three agree when the answer is positive and differ when it is negative. Each line below was drawn from what Python gives.

### `17 // 5` and `17 % 5`

![17 // 5 on the number line](../../assets/images/ch01/c01-floor-17_5.png){ width="680" }

*17 / 5 = 3.4: `//` gives 3, `%` gives 2, `int()` gives 3.*

### `-17 // 5` and `-17 % 5`

![-17 // 5 on the number line](../../assets/images/ch01/c01-floor-m17_5.png){ width="680" }

*-17 / 5 = -3.4: `//` gives -4, `%` gives 3, `int()` gives -3.*

### `17 // -5` and `17 % -5`

![17 // -5 on the number line](../../assets/images/ch01/c01-floor-17_m5.png){ width="680" }

*17 / -5 = -3.4: `//` gives -4, `%` gives -3, `int()` gives -3.*

### `-17 // -5` and `-17 % -5`

![-17 // -5 on the number line](../../assets/images/ch01/c01-floor-m17_m5.png){ width="680" }

*-17 / -5 = 3.4: `//` gives 3, `%` gives -2, `int()` gives 3.*

### `7 // 2` and `7 % 2`

![7 // 2 on the number line](../../assets/images/ch01/c01-floor-7_2.png){ width="680" }

*7 / 2 = 3.5: `//` gives 3, `%` gives 1, `int()` gives 3.*

### `-7 // 2` and `-7 % 2`

![-7 // 2 on the number line](../../assets/images/ch01/c01-floor-m7_2.png){ width="680" }

*-7 / 2 = -3.5: `//` gives -4, `%` gives 1, `int()` gives -3.*

### `7.5 // 2` and `7.5 % 2`

![7.5 // 2 on the number line](../../assets/images/ch01/c01-floor-7p5_2.png){ width="680" }

*7.5 / 2 = 3.75: `//` gives 3.0, `%` gives 1.5, `int()` gives 3.*

### `-7.5 // 2` and `-7.5 % 2`

![-7.5 // 2 on the number line](../../assets/images/ch01/c01-floor-m7p5_2.png){ width="680" }

*-7.5 / 2 = -3.75: `//` gives -4.0, `%` gives 0.5, `int()` gives -3.*

### The eight in one table

| Division | `/` | `//` | `%` | `int(a / b)` |
| --- | --- | --- | --- | --- |
| `17 / 5` | `3.4` | `3` | `2` | `3` |
| `-17 / 5` | `-3.4` | `-4` | `3` | `-3` |
| `17 / -5` | `-3.4` | `-4` | `-3` | `-3` |
| `-17 / -5` | `3.4` | `3` | `-2` | `3` |
| `7 / 2` | `3.5` | `3` | `1` | `3` |
| `-7 / 2` | `-3.5` | `-4` | `1` | `-3` |
| `7.5 / 2` | `3.75` | `3.0` | `1.5` | `3` |
| `-7.5 / 2` | `-3.75` | `-4.0` | `0.5` | `-3` |

**Two rules to remember.** `//` goes down, never towards 0. The remainder `%` has the sign of the **divisor** (the number after `%`), or is 0. With a `float` anywhere, both give a `float`.

## Explained: What `and` and `or` give back

`and` and `or` do not always give `True` or `False`: they give back one of their **operands**. `A and B` gives A if A counts as false, otherwise B; `A or B` gives A if A counts as true, otherwise B. When A decides, B is **not worked out at all** (the short-circuit). Forty expressions, each worked out by Python; cover the last column and say the answer first.

| Expression | A counts as | B worked out? | Gives |
| --- | :-: | :-: | --- |
| `0 and 8` | false | no: A decides | `0` |
| `0 or 0` | false | yes | `0` |
| `5 and 0` | true | yes | `0` |
| `5 or "Riya"` | true | no: A decides | `5` |
| `"" and "Riya"` | false | no: A decides | `''` |
| `"" or []` | false | yes | `[]` |
| `"Guest" and []` | true | yes | `[]` |
| `"Guest" or 8` | true | no: A decides | `'Guest'` |
| `[] and 8` | false | no: A decides | `[]` |
| `[] or 0` | false | yes | `0` |
| `[1] and 0` | true | yes | `0` |
| `[1] or "Riya"` | true | no: A decides | `[1]` |
| `None and "Riya"` | false | no: A decides | `None` |
| `None or []` | false | yes | `[]` |
| `True and []` | true | yes | `[]` |
| `True or 8` | true | no: A decides | `True` |
| `False and 8` | false | no: A decides | `False` |
| `False or 0` | false | yes | `0` |
| `0.0 and 0` | false | no: A decides | `0.0` |
| `0.0 or "Riya"` | false | yes | `'Riya'` |

And twenty more, where the short-circuit or the order of `not`, `and`, `or` is the trap:

| Expression | Why | Gives |
| --- | --- | --- |
| `0 and 10 / 0` | A is false: B, the division by zero, is never worked out | `0` |
| `5 or 10 / 0` | A is true: B is never worked out | `5` |
| `5 and 10 / 2` | A is true: B is worked out and is the answer | `5.0` |
| `"" or 0` | both count as false: the last is the answer | `0` |
| `[] and 7` | an empty list counts as false | `[]` |
| `[0] and 7` | a list with one item counts as true, even if the item is 0 | `7` |
| `"0" or 9` | the string "0" is not empty: true | `'0'` |
| `" " and "X"` | a space is a character: true | `'X'` |
| `0 or "" or "Guest"` | `or` goes on to the first true operand | `'Guest'` |
| `5 and 8 and 0` | `and` goes on to the first false operand | `0` |
| `1 and 2 and 3` | no operand is false: the last is the answer | `3` |
| `0 or 0.0 or None` | no operand is true: the last is the answer | `None` |
| `not 0 and 5` | `not 0` is `True`; `True and 5` gives 5 | `5` |
| `not (0 and 5)` | `0 and 5` is 0; `not 0` is `True` | `True` |
| `5 or 0 and 1 / 0` | `and` first: `5 or (0 and 1 / 0)`; 5 is true, so nothing else is worked out | `5` |
| `0 and 5 or 7` | `(0 and 5) or 7`: 0, then 0 or 7 | `7` |
| `3 > 2 and "yes"` | the comparison is `True`, so B is the answer | `'yes'` |
| `3 > 5 or "no"` | the comparison is `False`, so B is the answer | `'no'` |
| `None or [] or {}` | all three count as false: the last | `{}` |
| `"Cap" and ""` | A is true: B is the answer, the empty string | `''` |

## Know more: Bitwise operators

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

The syllabus does not name these, and the recent papers have not asked them; they are here because a student meets them by mistake: `&` for `and`, `|` for `or`. They work on the **bits** of whole numbers, one place at a time: `&` gives 1 where both bits are 1, `|` where either is, `^` where exactly one is.

| Expression | Gives | In bits |
| --- | --- | --- |
| `6 & 3` | `2` | 110 & 011 = 010 |
| `6 \| 3` | `7` | 110 | 011 = 111 |
| `6 ^ 3` | `5` | 110 ^ 011 = 101 |
| `5 & 1` | `1` | 101 & 001 = 001: 1 for an odd number |
| `True & False` | `False` | on `bool`s, like `and` but without the short-circuit |

A trap: `&` comes **before** the comparisons, so `x > 1 & y > 1` is not `(x > 1) and (y > 1)`. Use `and`.

</div>

## Class XI: Chapter 8

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 8: Operators and expressions](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/)**. It teaches every operator of the syllabus, the short-circuit and the order of evaluation, with the expression stepper.

## From Class XI

**From the Class XI book:** [its 4 Exam Bytes](from-class-xi/exam-bytes.md#s1-6), [its 4 common mistakes](from-class-xi/common-mistakes.md#s1-6) and [its 3 figures](from-class-xi/figures.md#s1-6) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 8.2: arithmetic operators](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/more-8-2-arithmetic/)**: `//` and `%` with floats and with a negative divisor.
- **[Online for 8.4: logical operators](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/more-8-4-logical/)**: `and` and `or` with any values, and short-circuit drills.
- **[Online for 8.6: identity and membership](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/more-8-6-identity/)**: `is`, `==` and `in` with each collection.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
