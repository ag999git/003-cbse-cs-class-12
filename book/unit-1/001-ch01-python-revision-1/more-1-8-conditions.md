# Online for 1.8: conditions

*Chapter 1 · section 1.8. The book has the shape of `if`–`elif`–`else` and the delivery program; this page draws the wrong and the right order of its conditions with the path of one bill, and tries twenty values as conditions*

## Explained: The order of `elif`

The delivery program, for a bill of ₹1200, written twice: with the strongest condition first, as in the book, and with the weaker one first. Python asks the conditions from the top and runs the block of the **first** that is true; the others are never asked. The path of the bill is in orange.

<div class="grid2" markdown="1">
<div markdown="1">

```python linenums="1" title="The right order"
# the right order: the strongest condition first
bill = 1200
if bill >= 1000:
    delivery = 0
elif bill >= 500:
    delivery = 49
else:
    delivery = 99
print("Pay", bill + delivery)
```

```text title="Output"
Pay 1200
```

![Flowchart of the right order](../../assets/images/ch01/c01-flow-elif-right.png){ width="330" }

*The right order: `bill >= 1000` is true, so delivery is 0.*


</div>
<div markdown="1">

```python linenums="1" title="The wrong order"
# the wrong order: the weaker condition first
bill = 1200
if bill >= 500:
    delivery = 49
elif bill >= 1000:
    delivery = 0
else:
    delivery = 99
print("Pay", bill + delivery)
```

```text title="Output"
Pay 1249
```

![Flowchart of the wrong order](../../assets/images/ch01/c01-flow-elif-wrong.png){ width="330" }

*The wrong order: `bill >= 500` is true first, so ₹1200 pays ₹49, and the test for ₹1000 is never reached.*


</div>
</div>

**The rule.** When the conditions overlap (every bill of ₹1000 or more is also ₹500 or more), put the **strongest** first. In the wrong order, the second condition can never be reached by any bill: the program runs without an error, but it is wrong for every bill of ₹1000 or more, a logical error (section 1.10).

## Explained: Truthy and falsy

![Which values count as false, and which count as true](../../assets/images/ch01/c01-falsy-v2.png){ width="680" }

*The book's figure of section 1.5: the values that count as false, and the traps that count as true.*

An `if`, a `while`, `and`, `or` and `not` all ask the same question of a value: does it **count as true**? Twenty values, each given to `bool()` and to an `if`; Python gave the same answer both ways for every one.

| Value | `bool()` gives | The `if` prints |
| --- | :-: | :-: |
| `0` | `False` | false |
| `0.0` | `False` | false |
| `""` | `False` | false |
| `[]` | `False` | false |
| `()` | `False` | false |
| `{}` | `False` | false |
| `None` | `False` | false |
| `False` | `False` | false |
| `1` | `True` | true |
| `-5` | `True` | true |
| `0.1` | `True` | true |
| `"0"` | `True` | true |
| `" "` | `True` | true |
| `"False"` | `True` | true |
| `[0]` | `True` | true |
| `[[]]` | `True` | true |
| `(0,)` | `True` | true |
| `{"": 0}` | `True` | true |
| `True` | `True` | true |
| `"None"` | `True` | true |

Exactly eight count as false: `False`, `None`, the zeros and the empty collections. Every other value, however it looks (`"0"`, `"False"`, `[0]`, `[[]]`), counts as true.

## Class XI: Chapter 9

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 9: Conditional statements](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/009-ch09-conditional-statements/)**. It teaches `if`, `if`–`else`, `elif` and nested `if` in full, with flowcharts for every program and the "which branch runs" page.

## From Class XI

**From the Class XI book:** [its 6 Exam Bytes](from-class-xi/exam-bytes.md#s1-8), [its 7 common mistakes](from-class-xi/common-mistakes.md#s1-8) and [its 6 figures](from-class-xi/figures.md#s1-8) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: which branch runs?](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/009-ch09-conditional-statements/see-it-which-branch-runs/)**: type the inputs and press Next step: the box that runs is framed on the flowchart.
- **[Online for 9.5: if–elif–else](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/009-ch09-conditional-statements/more-9-5-elif/)**: the first true condition, boundaries, and a ladder with shared boundaries fixed.
- **[Online for 9.7: conditions in practice](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/009-ch09-conditional-statements/more-9-7-conditions/)**: the truth-value table and its two traps.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
