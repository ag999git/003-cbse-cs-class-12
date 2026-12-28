# Online for 1.9: loops

*Chapter 1 · section 1.9. The book traces eight loops and draws the flowcharts of `break` and `continue`; this page lets you fill in the trace tables yourself, draws each turn of the two loops with its path, and adds the loop `else`*

## Explained: Trace it yourself

The trace tables of the chapter's questions, and ten more loops to trace, are on the page [Trace it yourself](see-it-trace-it-yourself.md). Choose a loop; its trace table appears with the cells empty; fill them in row by row and press **Check**. Every right value was made by Python's own tracer when the page was built.

| Loop | From |
| --- | --- |
| The sum of the digits of 482 | the book, section 1.9 |
| Q18: the digits of 2745 | the book, Q18 |
| Q19: continue and break | the book, Q19 |
| Q20: points by the price | the book, Q20 |
| Q21: a while that counts down | the book, Q21 |
| Q22: a swap without a third name | the book, Q22 |
| Q25: break before the print | the book, Q25 |
| Q26: a nested loop | the book, Q26 |
| Count the big orders | new |
| The largest price | new |
| Reverse a number | new |
| A factorial | new |
| Steps of 3, down | new |
| Halve until small | new |
| Even or odd | new |
| A running total with continue | new |
| Count the digits | new |
| A nested loop of products | new |

## Explained: `break` and `continue`

The two programs of the book, drawn as flowcharts. The first picture of each has the path of the whole run; then one picture for each different way through the loop, and which values take it.

### `break`: stop at the first 4

```python linenums="1" title="break"
# stop at the first 4
for n in range(1, 11):
    if n == 4:
        break
    print(n)
print("after")
```

```text title="Output"
1
2
3
after
```

![Flowchart of the break program](../../assets/images/ch01/c01-flow-break.png){ width="340" }

*The break program: the path of the whole run.*

![A turn of the break loop](../../assets/images/ch01/c01-flow-break-turn1.png){ width="300" }

*`n` is 1, 2, 3: boxes 3, 4, 5, 6.*

![A turn of the break loop](../../assets/images/ch01/c01-flow-break-turn2.png){ width="300" }

*`n` is 4: `break`, boxes 3, 4, 7, 8; 5 to 10 are never reached.*

### `continue`: skip the multiples of 3

```python linenums="1" title="continue"
# skip the multiples of 3
for n in range(1, 8):
    if n % 3 == 0:
        continue
    print(n)
```

```text title="Output"
1
2
4
5
7
```

![Flowchart of the continue program](../../assets/images/ch01/c01-flow-continue.png){ width="340" }

*The continue program: the path of the whole run.*

![A turn of the continue loop](../../assets/images/ch01/c01-flow-continue-turn1.png){ width="300" }

*`n` is 1, 2, 4, 5, 7: boxes 3, 4, 5, 6.*

![A turn of the continue loop](../../assets/images/ch01/c01-flow-continue-turn2.png){ width="300" }

*`n` is 3, 6: boxes 3, 4, 6.*

![A turn of the continue loop](../../assets/images/ch01/c01-flow-continue-turn3.png){ width="300" }

*the loop ends: boxes 3, 7.*

**Read the pictures.** `break` (box 4, Yes) leaves the loop at once and goes on after it, though values are left. `continue` (box 4, Yes) skips only the rest of **this** turn, and goes back to ask for the next value.

## Know more: The loop `else`

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

The syllabus does not name it, and the recent papers have not asked it. A `for` or a `while` may have an `else`: it runs once, after the loop, **only if the loop was not ended by `break`**. It suits a search: the `else` says "not found".

```python linenums="1"
# the loop else: runs only if the loop was not ended by break
for n in [3, 5, 7]:
    if n % 2 == 0:
        print("even:", n)
        break
else:
    print("no even number")
```

```text title="Output"
no even number
```

With `[3, 4, 7]` the loop would print `even: 4` and end by `break`, and the `else` would not run.

</div>

## Class XI: Chapter 10

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 10: Loops](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/010-ch10-loops/)**. It teaches `while`, `range()`, `for`, `break` and `continue`, the loop patterns and the nested loops in full, with the "watch the loop" page.

## From Class XI

**From the Class XI book:** [its 10 Exam Bytes](from-class-xi/exam-bytes.md#s1-9), [its 6 common mistakes](from-class-xi/common-mistakes.md#s1-9) and [its 5 figures](from-class-xi/figures.md#s1-9) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: watch the loop](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/010-ch10-loops/see-it-watch-the-loop/)**: press Next step: the trace table grows by one row each time the loop asks its test.
- **[Online for 10.4: range() in full](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/010-ch10-loops/more-10-4-range/)**: the three forms, the negative step, empty ranges, and drills.
- **[Online for 10.7: break and continue](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/010-ch10-loops/more-10-7-break-continue/)**: drills, and dead code after `break`.
- **[Online for 10.8: nested loops, patterns, sep and end](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/010-ch10-loops/more-10-8-patterns/)**: how to plan any pattern, and seven more patterns.
- **[Practice: the commonest loop faults](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/010-ch10-loops/practice-loop-faults/)**: six faults that make a loop run for ever, never, once too often or once too few.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
