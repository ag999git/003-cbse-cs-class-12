# Online for 3.8: scope, local and global

*Chapter 3 · section 3.8. The book has one scope figure, `global` and the `UnboundLocalError`; this page draws the scopes of every program of the section, tries six bodies that read or change a global name, and goes on to LEGB and closures.*

## Explained: Scopes

![The same name before, during and after the call](../../assets/images/ch03/c03-scope-time-v11.png){ width="680" }

*In the book, section 3.8: the local `rate` of `festival_sale()` is made by the call and gone when the call ends; the global `rate` stays 10.*

For each program of the section: the program at the left; at the right the outer scope with the global names (their values when the program ends), and one box for each call with its local names (their values when the call ended).

### A local name

![Scopes of A local name](../../assets/images/ch03/c03-scope-local.png){ width="680" }

*`saving` lives only in the scope of the call; when line 6 asks for it, it is gone: `NameError`.*

### Reading a global

![Scopes of Reading a global](../../assets/images/ch03/c03-scope-reading.png){ width="680" }

*Two calls, two scopes, each with its own `amount`. Neither has a `rate`: both read the global one, 10 at the first call and 20 at the second.*

### Same name, two variables

![Scopes of Same name, two variables](../../assets/images/ch03/c03-scope-same.png){ width="680" }

*Two `rate`s: the local one (30) in the scope of the call, the global one (10) outside, untouched.*

### global

![Scopes of global](../../assets/images/ch03/c03-scope-global.png){ width="680" }

*With `global rate`, the function has no local names: its `rate` is the outer one, which becomes 30.*

### UnboundLocalError

![Scopes of UnboundLocalError](../../assets/images/ch03/c03-scope-unbound.png){ width="680" }

*The scope of the call has a local `count` with no value yet; the right side of line 3 needs it, and the call fails.*

## Explained: `UnboundLocalError`, step by step

Each row is the body of `add_visit()` in the program `count = 0`, `def add_visit(): …`, `add_visit()`, `print("after the call:", count)`, run by Python.

| The body | What it does with `count` | The screen |
| --- | --- | --- |
| `print(count)` | reads only | 0<br>after the call: 0 |
| `count = 5` | assigns only | after the call: 0 |
| `count = count + 1` | reads, then assigns | `UnboundLocalError` in line 3 |
| `count += 1` | the same, written short | `UnboundLocalError` in line 3 |
| `print(count)`<br>`count = 5` | reads in line 3, assigns only in line 4 | `UnboundLocalError` in line 3 |
| `global count`<br>`count = count + 1` | says `global` first | after the call: 1 |

Row 5 is the proof that Python decides **before** the call. Its line 3 only reads `count`, exactly like row 1, and yet it fails. The reason is line 4: when Python reads the `def`, it sees that the body assigns to `count` somewhere, and so `count` is local in **the whole body**, even in the lines above the assignment. When line 3 runs, that local `count` has no value yet. Rows 3 and 4 fail for the same reason in one line: the right side, `count + 1`, is worked out before `=` stores anything. Only `global count` (row 6) tells Python that the name is the outer one.

## Explained: `global`, and why it is used rarely

Both programs count two visits.

```python linenums="1"
# a visit counter with global
visits = 0
def add_visit():
    global visits
    visits = visits + 1
add_visit()
add_visit()
print(visits)
```

```text title="Output"
2
```

```python linenums="1"
# the same counter: the value goes in and comes back
def add_visit(visits):
    return visits + 1
visits = 0
visits = add_visit(visits)
visits = add_visit(visits)
print(visits)
```

```text title="Output"
2
```

The first `add_visit()` works only in a program that has a global `visits`, and it changes that name without the caller saying so: to know what any line of the program does to `visits`, you must read every function. The second takes the value in and hands the new one back; the caller can see in line 5 that `visits` changes, and the function can be tested alone: `add_visit(41)` must be 42. That is why programs use `global` rarely. Papers still ask about it, so know what it does, and use `return` in your own programs.

## Know more: LEGB

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

When a function uses a name, Python looks for it in four places, in this order, and takes the first it finds: **L**ocal (the function's own names), **E**nclosing (the names of a function around it, when one function is written inside another), **G**lobal (the program's names), **B**uilt-in (`len`, `print`).

```python linenums="1"
rate = 10                       # G: the global scope
def checkout():
    rate = 20                   # E: the enclosing function
    def coupon():
        print(rate, len("Cap"))  # rate from E, len from B
    coupon()
checkout()
print(rate)
```

```text title="Output"
20 3
10
```

`coupon()` has no `rate` of its own, so Python looks in the function around it, `checkout()`, and finds 20. It has no `len` either, and nobody around it has one, so it finds the built-in. The global `rate` is still 10. Give `coupon()` its own `rate`, and **L** wins:

```python linenums="1"
rate = 10
def checkout():
    rate = 20
    def coupon():
        rate = 30               # L: local to coupon()
        print(rate)
    coupon()
checkout()
```

```text title="Output"
30
```

The syllabus asks only for local and global scope; the four letters explain why a local name hides a global name of the same spelling.

</div>

## Beyond the syllabus: Namespaces, nested functions and closures

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

A **namespace** is the table of names Python keeps for one scope. `locals()` and `globals()` show them; here, the names starting with `__` that Python adds for itself are left out.

```python linenums="1"
# the names of a program
rate = 10
def discount(amount):
    saving = amount * rate // 100
    print("inside:", sorted(locals()))
    return saving
discount(1500)
print("outside:", sorted(n for n in globals() if not n.startswith("__")))
```

```text title="Output"
inside: ['amount', 'saving']
outside: ['discount', 'rate']
```

A function may be written **inside** another, and an outer function may even **return** the inner one. The inner function keeps the names of the call that made it, even after that call has ended: such a function is a **closure**.

```python linenums="1"
# a function that makes functions
def make_discount(rate):
    def discount(amount):
        return amount * rate // 100  # rate: from the enclosing call
    return discount
festival = make_discount(30)
usual = make_discount(10)
print(festival(1500), usual(1500))
```

```text title="Output"
450 150
```

`festival` and `usual` are two functions made by two calls; each remembers its own `rate`. The statement `nonlocal` is to the enclosing scope what `global` is to the global one:

```python linenums="1"
# nonlocal: an inner function changes a name of the enclosing one
def make_counter():
    count = 0
    def add_visit():
        nonlocal count
        count = count + 1
        return count
    return add_visit
shop_visits = make_counter()
shop_visits()
print(shop_visits())
```

```text title="Output"
2
```

None of this is in the CBSE syllabus. It is the way Python's own tools, such as decorators, are built, and you will meet it in college.

</div>

---

*Every output and every error message on this page was made by running Python 3.12.0.*
