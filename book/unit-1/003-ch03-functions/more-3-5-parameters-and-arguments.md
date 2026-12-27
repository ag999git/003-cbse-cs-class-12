# Online for 3.5: parameters and arguments

*Chapter 3 · section 3.5. The book has one call matched to its header, Dev's labels, and the two `TypeError`s of a wrong number; this page draws three more calls, lists every message, and explains "formal" and "actual".*

## Explained: Parameters and arguments

The parameters are in the **header**, the arguments in the **call**. Each line joins a parameter to the argument in the same place.

![Parameters and arguments of restock(shop, "Cap", 10)](../../assets/images/ch03/c03-pa-1.png){ width="680" }

*`def restock(stock, item, qty):` called as `restock(shop, "Cap", 10)`.*

Three parameters, three arguments. The first argument is a name, `shop`: the parameter `stock` gets the dictionary that `shop` refers to.

![Parameters and arguments of delivery(800, 499)](../../assets/images/ch03/c03-pa-2.png){ width="680" }

*`def delivery(amt, limit=999, fee=49):` called as `delivery(800, 499)`.*

Three parameters, two arguments: 800 goes to `amt`, 499 to `limit`, and `fee` keeps its default, 49.

![Parameters and arguments of line_total(price + 100, count)](../../assets/images/ch03/c03-pa-3.png){ width="680" }

*`def line_total(price, qty):` called as `line_total(price + 100, count)`.*

An argument can be an expression. Python works it out first, with the caller's names: the caller's `price` is 499, so the parameter `price` gets 599, and `qty` gets the value of `count`, 2. The two `price`s are different names (section 3.8).

Printing the parameters inside the functions shows what each one received:

```python linenums="1"
def delivery(amt, limit=999, fee=49):
    print("amt =", amt, "| limit =", limit, "| fee =", fee)
delivery(800, 499)
price = 499
count = 2
def line_total(price, qty):
    print("price =", price, "| qty =", qty)
line_total(price + 100, count)
```

```text title="Output"
amt = 800 | limit = 499 | fee = 49
price = 599 | qty = 2
```

## Explained: The `TypeError` messages

For `def line_total(price, qty):` and `def show_menu():`, Python gave these messages:

| Call | What Python says | What it means |
| --- | --- | --- |
| `line_total(499)` | `TypeError: line_total() missing 1 required positional argument: 'qty'` | one argument is missing; the message names it |
| `line_total()` | `TypeError: line_total() missing 2 required positional arguments: 'price' and 'qty'` | both are missing |
| `line_total(499, 2, 10)` | `TypeError: line_total() takes 2 positional arguments but 3 were given` | one argument too many |
| `show_menu("Riya")` | `TypeError: show_menu() takes 0 positional arguments but 1 was given` | a function with no parameters was given one |
| `line_total(499, qtty=2)` | `TypeError: line_total() got an unexpected keyword argument 'qtty'` | a keyword argument with a name the header does not have (section 3.6) |
| `line_total(499, price=2)` | `TypeError: line_total() got multiple values for argument 'price'` | 499 already went to `price` by its place, and then `price=2` named it again |
| `line_total("Cap", "2")` | `TypeError: can't multiply sequence by non-int of type 'str'` | the call is right, but the body cannot multiply two strings |

The first six messages name the function and come from the **call**: the arguments do not fit the header. The last one comes from **inside** the body: the call fitted, but the values were of the wrong type. All seven are `TypeError`s, but only the first six are about parameters and arguments.

## Explained: Dev's labels

Meera hands Dev the values; Dev sticks the labels of the header on them, in order. Here is the job of the book, `line_total(499, 2)`:

![Meera hands Dev the values 499 and 2; Dev's labels price and qty go on them, in order](../../assets/images/ch03/colour-meera-dev-labels.jpg){ width="680" }

*The call `line_total(499, 2)`: Meera hands over the values, ₹499 first and 2 second, and Dev ties his labels on them in the same order: `price` on the first, `qty` on the second. The labels are the parameters; the values are the arguments.*

Three more jobs:

![Dev's labels for delivery(1200, 999)](../../assets/images/ch03/c03-labels-1.png){ width="680" }

*`delivery(1200, 999)`: Two values, two labels, in order.*

![Dev's labels for greet("Riya")](../../assets/images/ch03/c03-labels-2.png){ width="680" }

*`greet("Riya")`: One value, a string, and one label.*

![Dev's labels for restock(shop, "Cap", 10)](../../assets/images/ch03/c03-labels-3.png){ width="680" }

*`restock(shop, "Cap", 10)`: Three labels. The first value is the dictionary that Meera calls `shop`: Dev's label `stock` goes on the same dictionary (section 3.9 shows what follows from that).*

## Explained: Formal and actual

Books and marking schemes use two pairs of words for the same two things. Both are correct in an answer.

| In the header | In the call |
| --- | --- |
| parameter | argument |
| formal parameter | actual parameter |
| formal argument | actual argument |
| a **name**, waiting for a value | a **value** (or an expression that gives one) |

**A 2-mark question.** Name the formal and the actual parameters in this program.

```python linenums="1"
def discount(amount, rate=10):
    return amount * rate // 100
price = 1500
print(discount(price, 20))
```

**Answer.** Formal parameters (line 1): `amount` and `rate`. Actual parameters (line 4): `price` and `20`. The program prints 300: `amount` gets 1500, the value of `price`, and `rate` gets 20.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
