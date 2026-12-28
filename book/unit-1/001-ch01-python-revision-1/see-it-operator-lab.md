# See it: the operator lab

*Chapter 1 · See it, section 1.7. Type an expression and watch Python work it out, one operator at a time, set out as the book sets it out*

Type an expression made of numbers, strings, `True`, `False`, `None`, lists and the operators of the chapter, then press **Work it out**. Each line works out **one** operator, the one underlined: among the operators whose operands are already values, the one highest on the ladder (on a tie, the leftmost; `**` from the right). The right side of `and` and `or` is worked out only if it is needed. The buttons below the box are the twelve expressions of the chapter.

<div class="c1lab-box" markdown="0">
<input id="c1lab-input" type="text" value="14 % 3 ** 2 * 4" aria-label="An expression" spellcheck="false" autocomplete="off">
<button id="c1lab-go" type="button">Work it out</button>
<div>The chapter's twelve: <button class="c1lab-ex" type="button" data-expr="14 % 3 ** 2 * 4">14 % 3 ** 2 * 4</button> <button class="c1lab-ex" type="button" data-expr="3 - 2 ** 2 ** 3 + 99 / 11">3 - 2 ** 2 ** 3 + 99 / 11</button> <button class="c1lab-ex" type="button" data-expr="19 < 11 and 29 > 19 or not 75 > 30">19 &lt; 11 and 29 > 19 or not 75 > 30</button> <button class="c1lab-ex" type="button" data-expr="18*4/6*2/3-8">18*4/6*2/3-8</button> <button class="c1lab-ex" type="button" data-expr="7+6/4**2//3+5">7+6/4**2//3+5</button> <button class="c1lab-ex" type="button" data-expr="17%2**3*3">17%2**3*3</button> <button class="c1lab-ex" type="button" data-expr="4-2**2**2+81/9">4-2**2**2+81/9</button> <button class="c1lab-ex" type="button" data-expr="12-2**3**2+120/10">12-2**3**2+120/10</button> <button class="c1lab-ex" type="button" data-expr="30+64**1**2/8">30+64**1**2/8</button> <button class="c1lab-ex" type="button" data-expr="20/4 == 20//4">20/4 == 20//4</button> <button class="c1lab-ex" type="button" data-expr="15<9 and 30>15 or not 60>40">15&lt;9 and 30>15 or not 60>40</button> <button class="c1lab-ex" type="button" data-expr="not 0 or 5 and 0">not 0 or 5 and 0</button> </div>
<div id="c1lab-out" aria-live="polite"></div>
</div>

**The ladder** (the book's Figure 1.2): 1 brackets · 2 `**` · 3 unary `-` `+` · 4 `*` `/` `//` `%` · 5 `+` `-` · 6 comparisons, `is`, `in` · 7 `not` · 8 `and` · 9 `or`.

**What it does not do:** names (type values, not `price`), tuples, dictionaries, `%` on strings, the bitwise operators, and `is` with anything but `None`, `True` and `False` (compare values with `==`).

**How it was checked.** This is the expression stepper of the Class XI book, Chapter 8, with the underlining added. Before this page was published it was run on the chapter's 62 expressions and on five thousand random ones, and every line, value and type matched Python 3.12 (and, where Python stops with an error, the same error). It is the one page of the chapter where the working is done in your browser: an expression you type cannot be worked out in advance.
