# Online for 1.7: precedence and evaluation

*Chapter 1 · section 1.7. The book works out twelve expressions one line below the other; this page gives fifty more to work out yourself, each answer in the same form, and the operator lab for your own*

## Explained: Evaluate it yourself

Fifty expressions of the papers' kind. For each: write it again after each operator, one line below the other, the highest step of the ladder first (the book's Figure 1.2); on one step, from the left, except `**`, which goes from the right. Then open the answer: it is set out as the book sets it out, with the part about to be worked out underlined. Every line was made by the operator lab and checked by Python.

**1.** `2 + 3 * 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;2 + <u class="c1u">3 * 4</u>
    = <u class="c1u">2 + 12</u>
    = <b>14</b></code></pre>

    The value is `14`, of type `int`.

**2.** `(2 + 3) * 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">(2 + 3)</u> * 4
    = <u class="c1u">5 * 4</u>
    = <b>20</b></code></pre>

    The value is `20`, of type `int`.

**3.** `10 - 4 - 3`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">10 - 4</u> - 3
    = <u class="c1u">6 - 3</u>
    = <b>3</b></code></pre>

    The value is `3`, of type `int`.

**4.** `2 ** 3 ** 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;2 ** <u class="c1u">3 ** 2</u>
    = <u class="c1u">2 ** 9</u>
    = <b>512</b></code></pre>

    The value is `512`, of type `int`.

**5.** `(2 ** 3) ** 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">(2 ** 3)</u> ** 2
    = <u class="c1u">8 ** 2</u>
    = <b>64</b></code></pre>

    The value is `64`, of type `int`.

**6.** `-3 ** 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;-<u class="c1u">3 ** 2</u>
    = <b>-9</b></code></pre>

    The value is `-9`, of type `int`.

**7.** `(-3) ** 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">(-3) ** 2</u>
    = <b>9</b></code></pre>

    The value is `9`, of type `int`.

**8.** `20 // 4 * 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">20 // 4</u> * 2
    = <u class="c1u">5 * 2</u>
    = <b>10</b></code></pre>

    The value is `10`, of type `int`.

**9.** `20 / 4 * 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">20 / 4</u> * 2
    = <u class="c1u">5.0 * 2</u>
    = <b>10.0</b></code></pre>

    The value is `10.0`, of type `float`.

**10.** `17 % 5 * 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">17 % 5</u> * 2
    = <u class="c1u">2 * 2</u>
    = <b>4</b></code></pre>

    The value is `4`, of type `int`.

**11.** `2 * 17 % 5`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">2 * 17</u> % 5
    = <u class="c1u">34 % 5</u>
    = <b>4</b></code></pre>

    The value is `4`, of type `int`.

**12.** `7 + 8 % 3 ** 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;7 + 8 % <u class="c1u">3 ** 2</u>
    = 7 + <u class="c1u">8 % 9</u>
    = <u class="c1u">7 + 8</u>
    = <b>15</b></code></pre>

    The value is `15`, of type `int`.

**13.** `100 / 10 ** 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;100 / <u class="c1u">10 ** 2</u>
    = <u class="c1u">100 / 100</u>
    = <b>1.0</b></code></pre>

    The value is `1.0`, of type `float`.

**14.** `9 // 2 ** 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;9 // <u class="c1u">2 ** 2</u>
    = <u class="c1u">9 // 4</u>
    = <b>2</b></code></pre>

    The value is `2`, of type `int`.

**15.** `18 % 4 + 3 * 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">18 % 4</u> + 3 * 2
    = 2 + <u class="c1u">3 * 2</u>
    = <u class="c1u">2 + 6</u>
    = <b>8</b></code></pre>

    The value is `8`, of type `int`.

**16.** `5 + 3 > 7`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">5 + 3</u> &gt; 7
    = <u class="c1u">8 &gt; 7</u>
    = <b>True</b></code></pre>

    The value is `True`, of type `bool`.

**17.** `5 + 3 > 7 and 2 < 1`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">5 + 3</u> &gt; 7 and 2 &lt; 1
    = <u class="c1u">8 &gt; 7</u> and 2 &lt; 1
    = <u class="c1u">True and 2 &lt; 1</u>
    = <u class="c1u">2 &lt; 1</u>
    = <b>False</b></code></pre>

    The value is `False`, of type `bool`.

**18.** `4 > 2 or 1 / 0`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">4 &gt; 2</u> or 1 / 0
    = <u class="c1u">True or 1 / 0</u>
    = <b>True</b></code></pre>

    The value is `True`, of type `bool`.

**19.** `not 3 > 5`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;not <u class="c1u">3 &gt; 5</u>
    = <u class="c1u">not False</u>
    = <b>True</b></code></pre>

    The value is `True`, of type `bool`.

**20.** `not 0 and 7`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">not 0</u> and 7
    = <u class="c1u">True and 7</u>
    = <b>7</b></code></pre>

    The value is `7`, of type `int`.

**21.** `not 7 or 0`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">not 7</u> or 0
    = <u class="c1u">False or 0</u>
    = <b>0</b></code></pre>

    The value is `0`, of type `int`.

**22.** `1 or 0 and 0`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">1 or (0 and 0)</u>
    = <b>1</b></code></pre>

    The value is `1`, of type `int`.

**23.** `(1 or 0) and 0`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">(1 or 0)</u> and 0
    = <u class="c1u">1 and 0</u>
    = <b>0</b></code></pre>

    The value is `0`, of type `int`.

**24.** `3 * 2 ** 2 // 5`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;3 * <u class="c1u">2 ** 2</u> // 5
    = <u class="c1u">3 * 4</u> // 5
    = <u class="c1u">12 // 5</u>
    = <b>2</b></code></pre>

    The value is `2`, of type `int`.

**25.** `30 - 2 ** 3 * 3`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;30 - <u class="c1u">2 ** 3</u> * 3
    = 30 - <u class="c1u">8 * 3</u>
    = <u class="c1u">30 - 24</u>
    = <b>6</b></code></pre>

    The value is `6`, of type `int`.

**26.** `15 // 4 + 15 % 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">15 // 4</u> + 15 % 4
    = 3 + <u class="c1u">15 % 4</u>
    = <u class="c1u">3 + 3</u>
    = <b>6</b></code></pre>

    The value is `6`, of type `int`.

**27.** `-15 // 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">-15 // 4</u>
    = <b>-4</b></code></pre>

    The value is `-4`, of type `int`.

**28.** `-15 % 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">-15 % 4</u>
    = <b>1</b></code></pre>

    The value is `1`, of type `int`.

**29.** `2 * 3 + 4 * 5`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">2 * 3</u> + 4 * 5
    = 6 + <u class="c1u">4 * 5</u>
    = <u class="c1u">6 + 20</u>
    = <b>26</b></code></pre>

    The value is `26`, of type `int`.

**30.** `24 / 4 / 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">24 / 4</u> / 2
    = <u class="c1u">6.0 / 2</u>
    = <b>3.0</b></code></pre>

    The value is `3.0`, of type `float`.

**31.** `2 ** -2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">2 ** (-2)</u>
    = <b>0.25</b></code></pre>

    The value is `0.25`, of type `float`.

**32.** `6 + 3 / 3 * 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;6 + <u class="c1u">3 / 3</u> * 2
    = 6 + <u class="c1u">1.0 * 2</u>
    = <u class="c1u">6 + 2.0</u>
    = <b>8.0</b></code></pre>

    The value is `8.0`, of type `float`.

**33.** `(6 + 3) / (3 * 2)`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;(6 + 3) / <u class="c1u">(3 * 2)</u>
    = <u class="c1u">(6 + 3)</u> / 6
    = <u class="c1u">9 / 6</u>
    = <b>1.5</b></code></pre>

    The value is `1.5`, of type `float`.

**34.** `10 > 5 > 1`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">10 &gt; 5 &gt; 1</u>
    = <b>True</b></code></pre>

    The value is `True`, of type `bool`.

**35.** `5 == 5.0 and 5 is not None`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">5 == 5.0</u> and 5 is not None
    = <u class="c1u">True and 5 is not None</u>
    = <u class="c1u">5 is not None</u>
    = <b>True</b></code></pre>

    The value is `True`, of type `bool`.

**36.** `7 // 2 * 2 + 7 % 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">7 // 2</u> * 2 + 7 % 2
    = <u class="c1u">3 * 2</u> + 7 % 2
    = 6 + <u class="c1u">7 % 2</u>
    = <u class="c1u">6 + 1</u>
    = <b>7</b></code></pre>

    The value is `7`, of type `int`.

**37.** `1 + 2 * 3 - 4 / 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;1 + <u class="c1u">2 * 3</u> - 4 / 2
    = 1 + 6 - <u class="c1u">4 / 2</u>
    = <u class="c1u">1 + 6</u> - 2.0
    = <u class="c1u">7 - 2.0</u>
    = <b>5.0</b></code></pre>

    The value is `5.0`, of type `float`.

**38.** `50 - 5 * 2 ** 2 // 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;50 - 5 * <u class="c1u">2 ** 2</u> // 4
    = 50 - <u class="c1u">5 * 4</u> // 4
    = 50 - <u class="c1u">20 // 4</u>
    = <u class="c1u">50 - 5</u>
    = <b>45</b></code></pre>

    The value is `45`, of type `int`.

**39.** `3 + 3.00`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">3 + 3.0</u>
    = <b>6.0</b></code></pre>

    The value is `6.0`, of type `float`.

**40.** `8 % 3 ** 2 // 2`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;8 % <u class="c1u">3 ** 2</u> // 2
    = <u class="c1u">8 % 9</u> // 2
    = <u class="c1u">8 // 2</u>
    = <b>4</b></code></pre>

    The value is `4`, of type `int`.

**41.** `12 / 4 == 12 // 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">12 / 4</u> == 12 // 4
    = 3.0 == <u class="c1u">12 // 4</u>
    = <u class="c1u">3.0 == 3</u>
    = <b>True</b></code></pre>

    The value is `True`, of type `bool`.

**42.** `0 or 9 and 0`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">0 or (9 and 0)</u>
    = <u class="c1u">9 and 0</u>
    = <b>0</b></code></pre>

    The value is `0`, of type `int`.

**43.** `2 < 3 < 1`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">2 &lt; 3 &lt; 1</u>
    = <b>False</b></code></pre>

    The value is `False`, of type `bool`.

**44.** `"Ab" * 2 + "C"`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">&#x27;Ab&#x27; * 2</u> + &#x27;C&#x27;
    = <u class="c1u">&#x27;AbAb&#x27; + &#x27;C&#x27;</u>
    = <b>&#x27;AbAbC&#x27;</b></code></pre>

    The value is `'AbAbC'`, of type `str`.

**45.** `"a" + "b" * 3`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;&#x27;a&#x27; + <u class="c1u">&#x27;b&#x27; * 3</u>
    = <u class="c1u">&#x27;a&#x27; + &#x27;bbb&#x27;</u>
    = <b>&#x27;abbb&#x27;</b></code></pre>

    The value is `'abbb'`, of type `str`.

**46.** `4 + 4 // 4 - 4 % 4`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;4 + <u class="c1u">4 // 4</u> - 4 % 4
    = 4 + 1 - <u class="c1u">4 % 4</u>
    = <u class="c1u">4 + 1</u> - 0
    = <u class="c1u">5 - 0</u>
    = <b>5</b></code></pre>

    The value is `5`, of type `int`.

**47.** `(4 + 4) // (4 - 4 % 4)`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;(4 + 4) // (4 - <u class="c1u">4 % 4</u>)
    = <u class="c1u">(4 + 4)</u> // (4 - 0)
    = 8 // <u class="c1u">(4 - 0)</u>
    = <u class="c1u">8 // 4</u>
    = <b>2</b></code></pre>

    The value is `2`, of type `int`.

**48.** `2 ** 2 * 3 + 1`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;<u class="c1u">2 ** 2</u> * 3 + 1
    = <u class="c1u">4 * 3</u> + 1
    = <u class="c1u">12 + 1</u>
    = <b>13</b></code></pre>

    The value is `13`, of type `int`.

**49.** `not (2 > 1 and 3 > 4)`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;not (<u class="c1u">2 &gt; 1</u> and 3 &gt; 4)
    = not <u class="c1u">(True and 3 &gt; 4)</u>
    = not <u class="c1u">3 &gt; 4</u>
    = <u class="c1u">not False</u>
    = <b>True</b></code></pre>

    The value is `True`, of type `bool`.

**50.** `6 - 2 - 2 * 2 ** 0`

??? success "Answer"

    <pre class="c1stair"><code>&nbsp;&nbsp;6 - 2 - 2 * <u class="c1u">2 ** 0</u>
    = 6 - 2 - <u class="c1u">2 * 1</u>
    = <u class="c1u">6 - 2</u> - 2
    = <u class="c1u">4 - 2</u>
    = <b>2</b></code></pre>

    The value is `2`, of type `int`.

## Explained: The operator lab

The page [The operator lab](see-it-operator-lab.md) lets you type any expression of numbers, strings, `True`, `False`, `None` and lists, and shows each step in the same form, the part being worked out underlined, with the reason for the operator chosen. Use it to check an expression of your own, or one from a paper.

## Class XI: Chapter 8, section 8.7

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 8, section 8.7: Precedence](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/more-8-7-precedence/)**. The whole of section 8.7: the precedence table, associativity and the step lists, with the questions of that chapter.

## From Class XI

**From the Class XI book:** [its one common mistake](from-class-xi/common-mistakes.md#s1-7) and [its one figure](from-class-xi/figures.md#s1-7) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: the Expression stepper](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/see-it-expression-stepper/)**: the Class XI page of the operator lab.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
