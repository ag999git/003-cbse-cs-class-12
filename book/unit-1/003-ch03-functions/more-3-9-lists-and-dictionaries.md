# Online for 3.9: passing lists and dictionaries

*Chapter 3 · section 3.9. The book draws the sheet and the card for a list and a number; this page draws them for every program of the section, sorts ten lines into "change" and "assign", and shows copies and the words "call by value" and "call by reference".*

## Explained: The sheet and the card

A list or a dictionary is a **sheet**: it can be written on. A number, a string or a tuple is a laminated **card**: it cannot. Blue labels are Meera's (the caller's names), orange labels Dev's (the function's parameters).

### A number

```python linenums="1"
# a number passed to a function
def sale(amount):
    amount = amount * 90 // 100
    print("Inside:", amount)
    return amount
price = 1500
sale(price)
print("Not kept:", price)
price = sale(price)
print("Kept:", price)
```

```text title="Output"
Inside: 1350
Not kept: 1500
Inside: 1350
Kept: 1350
```

![A number passed, the result not kept](../../assets/images/ch03/c03-strip-number-1.png){ width="680" }

*Line 7: the new card comes back, but no label is put on it, so it is lost.*

![A number passed, the result kept](../../assets/images/ch03/c03-strip-number-2.png){ width="680" }

*Line 9: `=` puts Meera's label on the new card. The old card, 1500, now has no label.*

### A list

```python linenums="1"
# a list passed to a function
def add_item(cart, item):
    cart.append(item)
riya = ["T-shirt"]
add_item(riya, "Jeans")
add_item(riya, "Cap")
print(riya)
```

```text title="Output"
['T-shirt', 'Jeans', 'Cap']
```

![A list passed to a function](../../assets/images/ch03/c03-strip-list.png){ width="680" }

*Both calls write on Meera's own sheet: no `return` is needed for her to see the change.*

### Passing a copy

```python linenums="1"
# pass a copy to keep the list safe
def add_item(cart, item):
    cart.append(item)
riya = ["T-shirt"]
add_item(riya.copy(), "Cap")
print(riya)  # ['T-shirt']
```

```text title="Output"
['T-shirt']
```

![A copy passed to a function](../../assets/images/ch03/c03-strip-copy.png){ width="680" }

*Meera hands over a copy; her own sheet never reaches Dev.*

### Assignment or change

```python linenums="1"
# change in place, or assign anew
def change(L):
    L[0] = "Shirt"
    L = L + ["Belt"]
    print("Inside:", L)
items = ["Cap", "Jeans"]
change(items)
print("Outside:", items)
```

```text title="Output"
Inside: ['Shirt', 'Jeans', 'Belt']
Outside: ['Shirt', 'Jeans']
```

![A change and an assignment in one function](../../assets/images/ch03/c03-strip-assign.png){ width="680" }

*Line 3 writes on the shared sheet; line 4 starts a new sheet that only Dev's label is on.*

### A dictionary

```python linenums="1"
# add stock to a dictionary
def restock(stock, item, qty):
    if item in stock:
        stock[item] = stock[item] + qty
    else:
        stock[item] = qty
shop = {"Cap": 5}
restock(shop, "Cap", 10)
restock(shop, "Belt", 4)
print(shop)
```

```text title="Output"
{'Cap': 15, 'Belt': 4}
```

![A dictionary passed to a function](../../assets/images/ch03/c03-strip-dict.png){ width="680" }

*A dictionary is a sheet too: both calls write on Meera's own.*

## Explained: Change or assign?

![change(items) step by step](../../assets/images/ch03/c03-change-assign-v11.png){ width="680" }

*In the book, section 3.9: `L[0] = "Shirt"` writes on the shared sheet; `L = L + ["Belt"]` makes a new sheet, and only `L` moves to it.*

Each line below was the whole body of `def f(L):`, called as `f(M)` with `M = [3, 1, 2]`; the last column is what `print(M)` showed after the call.

| The line in the body | What it does | `M` after the call |
| --- | --- | --- |
| `L.append(4)` | changes the list | `[3, 1, 2, 4]` |
| `L[0] = 9` | changes the list | `[9, 1, 2]` |
| `L = L + [4]` | assigns a new list to `L` | `[3, 1, 2]` |
| `L += [4]` | changes the list | `[3, 1, 2, 4]` |
| `L.extend([4])` | changes the list | `[3, 1, 2, 4]` |
| `L.sort()` | changes the list | `[1, 2, 3]` |
| `L = sorted(L)` | assigns a new list to `L` | `[3, 1, 2]` |
| `del L[0]` | changes the list | `[1, 2]` |
| `L = []` | assigns a new list to `L` | `[3, 1, 2]` |
| `L.clear()` | changes the list | `[]` |

Two pairs of lines catch almost everyone. `L += [4]` **changes** the list, although it looks like an assignment: for a list, `+=` means "extend this list in place". But `L = L + [4]` makes a new list. And `L = sorted(L)` makes a new sorted list, while `L.sort()` sorts the shared one. Ask of every line: is there a method or a position (`L.`, `L[...] =`, `del L[...]`), or `+=` on a list? Then the caller sees it. Is it `L = …`? Then only the function sees it.

## Know more: Passing a copy

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

`f(M[:])`, `f(M.copy())` and `f(list(M))` all hand the function a **new** list with the same items. A dictionary has `copy()` too.

```python linenums="1"
# three ways to copy a list, and a dictionary
riya = ["T-shirt"]
copy1 = riya[:]
copy2 = riya.copy()
copy3 = list(riya)
copy1.append("Cap")
copy2.append("Belt")
print(riya, copy1, copy2, copy3)
stock = {"Cap": 5}
kept = stock.copy()
kept["Cap"] = 0
print(stock, kept)
```

```text title="Output"
['T-shirt'] ['T-shirt', 'Cap'] ['T-shirt', 'Belt'] ['T-shirt']
{'Cap': 5} {'Cap': 0}
```

A copy is **one level deep**. If the items are lists themselves, the copy is a new outer sheet with the **same** inner sheets on it, and a change to an inner list is seen by both:

```python linenums="1"
# a cart of [item, quantity] lists, copied
def double_first(cart):
    cart[0][1] = cart[0][1] * 2
riya = [["Cap", 1], ["Belt", 2]]
double_first(riya.copy())
print(riya)
```

```text title="Output"
[['Cap', 2], ['Belt', 2]]
```

The copy protected the outer list, but not the inner `["Cap", 1]`. This is not in the syllabus; it is here so that the result does not surprise you in your project.

</div>

## Know more: Call by value and call by reference

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

Other languages have two ways of passing an argument. **Call by value**: the function gets a copy of the value, and nothing it does can reach the caller's variable; C passes numbers this way. **Call by reference**: the parameter is a second name for the caller's variable itself, so even an assignment to it changes the caller's variable; C++ does this for a parameter written with `&`.

Python does neither exactly. It hands the function **the object itself**, always, for a number as for a list. `is` asks whether two names refer to the same object:

```python linenums="1"
# does the function get the object itself, or a copy?
def check_cart(cart):
    print("the same list:", cart is riya)
def check_price(amount):
    print("the same number:", amount is price)
riya = ["T-shirt"]
price = 1500
check_cart(riya)
check_cart(riya.copy())
check_price(price)
```

```text title="Output"
the same list: True
the same list: False
the same number: True
```

So the number was not copied either. The difference you see comes from the object: a list can be changed in place, so the caller sees the change; a number cannot, so the function can only make a new number and move its own name to it. An assignment to a parameter never reaches the caller, which is unlike call by reference. Some books call Python's way **call by object reference**. If an answer must use the old words: a list or dictionary *behaves like* call by reference, and a number, string or tuple *behaves like* call by value.

</div>

## Explained: Flowcharts of this section's programs

The programs of this section that have an `if` or a loop, as flowcharts. Each box has a number; the arrows show the order in which Python runs the boxes, and the path of the example call is drawn in orange. Every chart was drawn by a program from the code itself, and checked: walking it box by box gives exactly what Python gives.

### restock(stock, item, qty)

![Flowchart of Section 3.9: restock(stock, item, qty)](../../assets/images/ch03/c03-flow-t39.png){ width="420" }

*Section 3.9: restock(stock, item, qty): its flowchart.*

---

*Every output and every error message on this page was made by running Python 3.12.0.*
