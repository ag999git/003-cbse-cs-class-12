# Chapter 3: Functions: trace it yourself

*Chapter 3 · Questions (online). Ten output programs to trace, none printed in the book. The book's method and its own ten tables are on the page [Online for 3.4](../more-3-4-flow-of-execution.md#explained-trace-it-yourself).*

For each program, the line numbers of the table are given, in the order Python runs them, and the first rows are filled in. Fill in the rest: the value of each name after the line runs, what is printed, and what happens at a call or a return. Then open the full table and check yours. A cell is empty when the name does not exist at that moment: before it is first given a value, or after its function has returned.

**T1. A default and a given value.** Trace the program in a table, and write its output. *(E · 3.6)*

```python linenums="1"
def price_after(mrp, off=10):
    cut = mrp * off // 100
    return mrp - cut
a = price_after(500)
b = price_after(500, 20)
print(a, b)
```

| Line | `a` | `b` | `mrp` in `price_after()` | `off` in `price_after()` | `cut` in `price_after()` | Printed | What happens |
|:-:|---|---|---|---|---|---|---|
| 4 |  |  | **`500`** | **`10`** |  |  | calls `price_after()` |
| 2 |  |  | `500` | `10` | **`50`** |  |  |
| 4 | **`450`** |  |  |  |  |  | `price_after()` returns `450` |
| 5 | | | | | | | |
| 2 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |

??? success "The full table, and the output"

    | Line | `a` | `b` | `mrp` in `price_after()` | `off` in `price_after()` | `cut` in `price_after()` | Printed | What happens |
    |:-:|---|---|---|---|---|---|---|
    | 4 |  |  | **`500`** | **`10`** |  |  | calls `price_after()` |
    | 2 |  |  | `500` | `10` | **`50`** |  |  |
    | 4 | **`450`** |  |  |  |  |  | `price_after()` returns `450` |
    | 5 | `450` |  | **`500`** | **`20`** |  |  | calls `price_after()` |
    | 2 | `450` |  | `500` | `20` | **`100`** |  |  |
    | 5 | `450` | **`400`** |  |  |  |  | `price_after()` returns `400` |
    | 6 | `450` | `400` |  |  |  | `450 400` |  |

    ```text title="Output"
    450 400
    ```

**T2. `global` and a default.** Trace the program in a table, and write its output. *(M · 3.8)*

```python linenums="1"
visits = 0
def visit(n=1):
    global visits
    visits = visits + n
    print(visits, end=" ")
visit()
visit(3)
print(visits)
```

| Line | `visits` | `n` in `visit()` | Printed | What happens |
|:-:|---|---|---|---|
| 1 | **`0`** |  |  |  |
| 6 | `0` | **`1`** |  | calls `visit()` |
| 4 | **`1`** | `1` |  |  |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 4 | | | | |
| 5 | | | | |
| 7 | | | | |
| 8 | | | | |

??? success "The full table, and the output"

    | Line | `visits` | `n` in `visit()` | Printed | What happens |
    |:-:|---|---|---|---|
    | 1 | **`0`** |  |  |  |
    | 6 | `0` | **`1`** |  | calls `visit()` |
    | 4 | **`1`** | `1` |  |  |
    | 5 | `1` | `1` | `1` |  |
    | 6 | `1` |  |  | `visit()` returns `None` |
    | 7 | `1` | **`3`** |  | calls `visit()` |
    | 4 | **`4`** | `3` |  |  |
    | 5 | `4` | `3` | `4` |  |
    | 7 | `4` |  |  | `visit()` returns `None` |
    | 8 | `4` |  | `4` |  |

    ```text title="Output"
    1 4 4
    ```

**T3. The same name inside and outside.** Trace the program in a table, and write its output. *(E · 3.8)*

```python linenums="1"
size = "M"
def pick():
    size = "L"
    print(size, end="-")
pick()
print(size)
```

| Line | `size` | `size` in `pick()` | Printed | What happens |
|:-:|---|---|---|---|
| 1 | **`'M'`** |  |  |  |
| 5 | `'M'` |  |  | calls `pick()` |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

??? success "The full table, and the output"

    | Line | `size` | `size` in `pick()` | Printed | What happens |
    |:-:|---|---|---|---|
    | 1 | **`'M'`** |  |  |  |
    | 5 | `'M'` |  |  | calls `pick()` |
    | 3 | `'M'` | **`'L'`** |  |  |
    | 4 | `'M'` | `'L'` | `L-` |  |
    | 5 | `'M'` |  |  | `pick()` returns `None` |
    | 6 | `'M'` |  | `M` |  |

    ```text title="Output"
    L-M
    ```

**T4. A list changed in place.** Trace the program in a table, and write its output. *(M · 3.9)*

```python linenums="1"
def add_item(cart, item):
    cart.append(item)
    return len(cart)
bag = ["Shirt"]
n = add_item(bag, "Cap")
print(bag, n)
```

| Line | `bag`, and `cart` in `add_item()` | `item` in `add_item()` | `n` | Printed | What happens |
|:-:|---|---|---|---|---|
| 4 | **`['Shirt']`** |  |  |  |  |
| 5 | `['Shirt']` | **`'Cap'`** |  |  | calls `add_item()` |
| 2 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

??? success "The full table, and the output"

    | Line | `bag`, and `cart` in `add_item()` | `item` in `add_item()` | `n` | Printed | What happens |
    |:-:|---|---|---|---|---|
    | 4 | **`['Shirt']`** |  |  |  |  |
    | 5 | `['Shirt']` | **`'Cap'`** |  |  | calls `add_item()` |
    | 2 | **`['Shirt', 'Cap']`** | `'Cap'` |  |  |  |
    | 5 | `['Shirt', 'Cap']` |  | **`2`** |  | `add_item()` returns `2` |
    | 6 | `['Shirt', 'Cap']` |  | `2` | `['Shirt', 'Cap'] 2` |  |

    ```text title="Output"
    ['Shirt', 'Cap'] 2
    ```

**T5. A new list for the parameter.** Trace the program in a table, and write its output. *(M · 3.9)*

```python linenums="1"
def clear(L):
    L = []
    L.append("Belt")
    return L
old = ["Cap"]
new = clear(old)
print(old, new)
```

| Line | `old` | `L` in `clear()`, then `new` | Printed | What happens |
|:-:|---|---|---|---|
| 5 | **`['Cap']`** |  |  |  |
| 6 | `['Cap']` | **`['Cap']`** |  | calls `clear()` |
| 2 | | | | |
| 3 | | | | |
| 6 | | | | |
| 7 | | | | |

??? success "The full table, and the output"

    | Line | `old` | `L` in `clear()`, then `new` | Printed | What happens |
    |:-:|---|---|---|---|
    | 5 | **`['Cap']`** |  |  |  |
    | 6 | `['Cap']` | **`['Cap']`** |  | calls `clear()` |
    | 2 | `['Cap']` | **`[]`** |  |  |
    | 3 | `['Cap']` | **`['Belt']`** |  |  |
    | 6 | `['Cap']` | `['Belt']` |  | `clear()` returns `['Belt']` |
    | 7 | `['Cap']` | `['Belt']` | `['Cap'] ['Belt']` |  |

    ```text title="Output"
    ['Cap'] ['Belt']
    ```

**T6. A dictionary changed in place.** Trace the program in a table, and write its output. *(M · 3.9)*

```python linenums="1"
def restock(stock, item, qty):
    stock[item] = stock.get(item, 0) + qty
shop = {"Cap": 2}
restock(shop, "Cap", 3)
restock(shop, "Belt", 1)
print(shop)
```

| Line | `shop`, and `stock` in `restock()` | `item` in `restock()` | `qty` in `restock()` | Printed | What happens |
|:-:|---|---|---|---|---|
| 3 | **`{'Cap': 2}`** |  |  |  |  |
| 4 | `{'Cap': 2}` | **`'Cap'`** | **`3`** |  | calls `restock()` |
| 2 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 2 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

??? success "The full table, and the output"

    | Line | `shop`, and `stock` in `restock()` | `item` in `restock()` | `qty` in `restock()` | Printed | What happens |
    |:-:|---|---|---|---|---|
    | 3 | **`{'Cap': 2}`** |  |  |  |  |
    | 4 | `{'Cap': 2}` | **`'Cap'`** | **`3`** |  | calls `restock()` |
    | 2 | **`{'Cap': 5}`** | `'Cap'` | `3` |  |  |
    | 4 | `{'Cap': 5}` |  |  |  | `restock()` returns `None` |
    | 5 | `{'Cap': 5}` | **`'Belt'`** | **`1`** |  | calls `restock()` |
    | 2 | **`{'Cap': 5, 'Belt': 1}`** | `'Belt'` | `1` |  |  |
    | 5 | `{'Cap': 5, 'Belt': 1}` |  |  |  | `restock()` returns `None` |
    | 6 | `{'Cap': 5, 'Belt': 1}` |  |  | `{'Cap': 5, 'Belt': 1}` |  |

    ```text title="Output"
    {'Cap': 5, 'Belt': 1}
    ```

**T7. `return` inside a loop.** Trace the program in a table, and write its output. *(M · 3.7)*

```python linenums="1"
def first_big(sizes, limit):
    for s in sizes:
        if s > limit:
            return s
    return -1
print(first_big([28, 32, 36], 30), first_big([28], 30))
```

| Line | `s` in `first_big()` | `limit` in `first_big()` | Printed | What happens |
|:-:|---|---|---|---|
| 6 |  | **`30`** |  | calls `first_big()` |
| 2 | **`28`** | `30` |  |  |
| 2 | **`32`** | `30` |  |  |
| 6 | | | | |
| 2 | | | | |
| 6 | | | | |

??? success "The full table, and the output"

    | Line | `s` in `first_big()` | `limit` in `first_big()` | Printed | What happens |
    |:-:|---|---|---|---|
    | 6 |  | **`30`** |  | calls `first_big()` |
    | 2 | **`28`** | `30` |  |  |
    | 2 | **`32`** | `30` |  |  |
    | 6 |  | `30` |  | `first_big()` returns `32`; calls `first_big()` |
    | 2 | **`28`** | `30` |  |  |
    | 6 |  |  | `32 -1` | `first_big()` returns `-1` |

    ```text title="Output"
    32 -1
    ```

**T8. A call inside a call.** Trace the program in a table, and write its output. *(M · 3.4)*

```python linenums="1"
def gst(amount):
    return amount * 5 // 100
def bill(amount):
    return amount + gst(amount)
total = bill(400)
print(total)
```

| Line | `amount` in `bill()` | `amount` in `gst()` | `total` | Printed | What happens |
|:-:|---|---|---|---|---|
| 5 | **`400`** |  |  |  | calls `bill()` |
| 4 | `400` | **`400`** |  |  | calls `gst()` |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

??? success "The full table, and the output"

    | Line | `amount` in `bill()` | `amount` in `gst()` | `total` | Printed | What happens |
    |:-:|---|---|---|---|---|
    | 5 | **`400`** |  |  |  | calls `bill()` |
    | 4 | `400` | **`400`** |  |  | calls `gst()` |
    | 4 | `400` |  |  |  | `gst()` returns `20` |
    | 5 |  |  | **`420`** |  | `bill()` returns `420` |
    | 6 |  |  | `420` | `420` |  |

    ```text title="Output"
    420
    ```

**T9. A string built in a loop.** Trace the program in a table, and write its output. *(M · 3.7)*

```python linenums="1"
def mask(code):
    out = ""
    for ch in code:
        if ch.isdigit():
            out = out + "*"
        else:
            out = out + ch
    return out
print(mask("TS42"))
```

| Line | `ch` in `mask()` | `out` in `mask()` | Printed | What happens |
|:-:|---|---|---|---|
| 9 |  |  |  | calls `mask()` |
| 3 | **`'T'`** |  |  |  |
| 7 | `'T'` | **`'T'`** |  |  |
| 3 | | | | |
| 7 | | | | |
| 3 | | | | |
| 5 | | | | |
| 3 | | | | |
| 5 | | | | |
| 9 | | | | |

??? success "The full table, and the output"

    | Line | `ch` in `mask()` | `out` in `mask()` | Printed | What happens |
    |:-:|---|---|---|---|
    | 9 |  |  |  | calls `mask()` |
    | 3 | **`'T'`** |  |  |  |
    | 7 | `'T'` | **`'T'`** |  |  |
    | 3 | **`'S'`** | `'T'` |  |  |
    | 7 | `'S'` | **`'TS'`** |  |  |
    | 3 | **`'4'`** | `'TS'` |  |  |
    | 5 | `'4'` | **`'TS*'`** |  |  |
    | 3 | **`'2'`** | `'TS*'` |  |  |
    | 5 | `'2'` | **`'TS**'`** |  |  |
    | 9 |  |  | `TS**` | `mask()` returns `'TS**'` |

    ```text title="Output"
    TS**
    ```

**T10. Two values returned.** Trace the program in a table, and write its output. *(E · 3.7)*

```python linenums="1"
def split_bill(amount, people):
    share = amount // people
    left = amount % people
    return share, left
s, r = split_bill(1000, 3)
print(s, r)
```

| Line | `share` in `split_bill()` | `left` in `split_bill()` | `s` | `r` | Printed | What happens |
|:-:|---|---|---|---|---|---|
| 5 |  |  |  |  |  | calls `split_bill()` |
| 2 | **`333`** |  |  |  |  |  |
| 3 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |

??? success "The full table, and the output"

    | Line | `share` in `split_bill()` | `left` in `split_bill()` | `s` | `r` | Printed | What happens |
    |:-:|---|---|---|---|---|---|
    | 5 |  |  |  |  |  | calls `split_bill()` |
    | 2 | **`333`** |  |  |  |  |  |
    | 3 | `333` | **`1`** |  |  |  |  |
    | 5 |  |  | **`333`** | **`1`** |  | `split_bill()` returns `(333, 1)` |
    | 6 |  |  | `333` | `1` | `333 1` |  |

    ```text title="Output"
    333 1
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
