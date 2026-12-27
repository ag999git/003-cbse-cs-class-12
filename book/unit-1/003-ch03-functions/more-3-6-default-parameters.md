# Online for 3.6: default parameters

*Chapter 3 · section 3.6. The book has defaults, keyword arguments and the rule that defaults come last; this page runs every call of the section, sorts the keyword calls that work from those that fail, shows the matching step by step, and the list default.*

## Explained: The four ways to call

The table of the book, with every call run by Python, for `def discount(amount, rate=10):`. The middle two columns say how each parameter got its value.

| Call | `amount` gets its value | `rate` gets its value | Python gives |
| --- | --- | --- | --- |
| `discount(1500)` | by place | default 10 | 150 |
| `discount(1500, 20)` | by place | by place: 20 | 300 |
| `discount(1500, rate=20)` | by place | by name: 20 | 300 |
| `discount(rate=20, amount=1500)` | by name | by name: 20 | 300 |
| `discount()` | nothing | default 10 | `TypeError: discount() missing 1 required positional argument: 'amount'` |

A function that prints its parameters shows the same for the four calls that work:

```python linenums="1"
def discount(amount, rate=10):
    print("amount =", amount, "| rate =", rate)
    return amount * rate // 100
discount(1500)
discount(1500, 20)
discount(1500, rate=20)
discount(rate=20, amount=1500)
```

```text title="Output"
amount = 1500 | rate = 10
amount = 1500 | rate = 20
amount = 1500 | rate = 20
amount = 1500 | rate = 20
```

Three calls give `rate` the value 20, in three ways; the result is the same. The fifth call fails before the body runs: `amount` has no default, so a call must give it.

## Explained: Keyword arguments

A keyword argument names its parameter: `fee=29`. Three rules decide whether a call works: (1) every name must be a parameter of the header; (2) the positional arguments come first, the keyword arguments after them; (3) no parameter may get two values. For `def delivery(amt, limit=999, fee=49):`:

| Call | Result | Python gives | Why |
| --- | --- | --- | --- |
| `delivery(800, fee=29)` | works | `29` | only `fee` is named: `limit` keeps 999 |
| `delivery(amt=800, limit=499)` | works | `0` | all named; `fee` keeps 49 |
| `delivery(fee=0, amt=500)` | works | `0` | named, in any order |
| `delivery(amt=800, 29)` | fails | `SyntaxError: positional argument follows keyword argument` | a positional argument after a keyword argument |
| `delivery(800, amt=800)` | fails | `TypeError: delivery() got multiple values for argument 'amt'` | 800 went to `amt` by place, then `amt` was named again |
| `delivery(800, fees=29)` | fails | `TypeError: delivery() got an unexpected keyword argument 'fees'` | the header has no parameter `fees` |
| `delivery(limit=499)` | fails | `TypeError: delivery() missing 1 required positional argument: 'amt'` | `amt` has no default and was not given |

The fourth call breaks rule 2, and Python finds it before the program runs, so it is a `SyntaxError`. The fifth breaks rule 3 and the sixth rule 1; the last one leaves out the parameter that has no default. These three are found only when the call runs: `TypeError`s.

## Explained: Why defaults come last

Python matches the arguments of a call in three steps: first the positional ones, **from the left**; then the keyword ones, by name; then every parameter still empty takes its default. For `delivery(800, fee=29)`:

| Step | Parameter | Gets | From |
| :-: | --- | --- | --- |
| 1 | `amt` | 800 | the first positional argument |
| 2 | `fee` | 29 | the keyword argument `fee=29` |
| 3 | `limit` | 999 | its default: nothing else gave it a value |

Now imagine the header `def discount(rate=10, amount):`, with the default first, and the call `discount(1500)`. Step 1 gives the first positional argument to the **first** parameter: `rate` gets 1500. Step 3 then finds `amount` empty, with no default. Every call with one argument would fail this way, and the default could never be used. So Python refuses such a header at once:

```python linenums="1"
def discount(rate=10, amount):
    return amount * rate // 100
print(discount(1500))
```

```text title="Output"
Error on line 1:
SyntaxError: parameter without a default follows parameter with a default
```

When **every** parameter has a default, there is no problem, because no parameter can be left without a value:

```python linenums="1"
def area(length=10, width=5):
    return length * width
print(area(), area(20), area(20, 3))
```

```text title="Output"
50 100 60
```

## Know more: The list default

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

The Exam Byte of the book says a default is worked out **once**, when the `def` line runs, not at each call. For a number that never matters. For a list it does: every call that leaves out `cart` gets **the same list**, which keeps what earlier calls put in it.

```python linenums="1"
# a list as a default value
def add_item(item, cart=[]):
    cart.append(item)
    return cart
print(add_item("Cap"))
print(add_item("Belt"))
print(add_item("Socks", ["Shirt"]))
print(add_item("Tie"))
```

```text title="Output"
['Cap']
['Cap', 'Belt']
['Shirt', 'Socks']
['Cap', 'Belt', 'Tie']
```

The second call printed `['Cap', 'Belt']`, not `['Belt']`: the cap of the first call was still in the shared list. The third call gave a list of its own, so it was not affected; the fourth used the shared list again.

**The fix:** make `None` the default, and make a new list inside the body, on every call that needs one:

```python linenums="1"
# None as the default, and a new list made inside
def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
print(add_item("Cap"))
print(add_item("Belt"))
print(add_item("Socks", ["Shirt"]))
print(add_item("Tie"))
```

```text title="Output"
['Cap']
['Belt']
['Shirt', 'Socks']
['Tie']
```

</div>

## Explained: Default or positional?

**Question.** What is the difference between default parameters and positional parameters? Give an example of a function header that uses both. [2] *(Based on: CBSE 2026)*

**Answer.** A **positional** parameter has no value in the header; every call must give it an argument, which is matched to it by its position. A **default** parameter has a value in the header, which is used when the call gives no argument for it. In a header, the default parameters come after all the positional ones. Example: `def bill(amount, rate=10):` here `amount` is positional and `rate` is a default parameter.

```python linenums="1"
def bill(amount, rate=10):  # amount: positional, rate: default
    return amount - amount * rate // 100
print(bill(1500))      # rate takes its default
print(bill(1500, 20))  # 20 replaces it
```

```text title="Output"
1350
1200
```

**How the marks are given.** The marking scheme gives 1 mark for one correct difference and 1 mark for a correct header that uses both kinds; one difference is enough. Write the example as a header with a comment that names which parameter is which, as above: the marks are for the header, and two calls that show the default at work make the answer certain.
## Explained: Flowcharts of this section's programs

The programs of this section that have an `if` or a loop, as flowcharts. Each box has a number; the arrows show the order in which Python runs the boxes, and the path of the example call is drawn in orange. Every chart was drawn by a program from the code itself, and checked: walking it box by box gives exactly what Python gives.

### delivery(amt, limit=999, fee=49)

![Flowchart of Section 3.6: delivery(amt, limit=999, fee=49)](../../assets/images/ch03/c03-flow-t36.png){ width="420" }

*Section 3.6: delivery(amt, limit=999, fee=49): its flowchart.*

---

*Every output and every error message on this page was made by running Python 3.12.0.*
