# Chapter 3: Functions: Long-answer and case-based questions (4)

*Chapter 3 · Questions (online). Four marks each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** **Case study.** An online clothing store wants its checkout written with functions. Write `line_total(price, qty)`, `discount(amount, rate=10)` and `order_total(cart, rate=10)`, which returns the subtotal, the saving and the amount to pay of a cart of (price, quantity) tuples. Show the result for two shirts at ₹799 and three pairs of socks at ₹349, with the usual rate and with a 25% coupon. [4] *(M · 3.7)*

**Answer.** Three small functions, each with one job; `order_total()` calls the other two and returns one tuple.

```python linenums="1"
# the order total of an online store, with three functions
def line_total(price, qty):
    """Price times quantity."""
    return price * qty
def discount(amount, rate=10):
    """The saving, in whole rupees."""
    return amount * rate // 100
def order_total(cart, rate=10):
    """Subtotal, saving and amount to pay of a cart."""
    subtotal = 0
    for price, qty in cart:
        subtotal = subtotal + line_total(price, qty)
    saving = discount(subtotal, rate)
    return subtotal, saving, subtotal - saving
cart = [(799, 2), (349, 3)]
print(order_total(cart))
print(order_total(cart, 25))
```

```text title="Output"
(2645, 264, 2381)
(2645, 661, 1984)
```

*Why:* The subtotal is 2 × 799 + 3 × 349 = 2645. 10% in whole rupees is 264; 25% is 661. The second call gives the rate, so the default is replaced.

**Q2.** Explain local and global variables with a program in which a function makes a local variable with the same name as a global one, and another function changes the global one. [4] *(M · 3.8)*

**Answer.** A local variable is made inside a function and exists only during its call; a global variable is made outside every function and can be read everywhere. An assignment in a body makes a local name, unless the function says `global` first.

```python linenums="1"
# local and global names
bonus = 100
def pay(salary):
    bonus = 50
    total = salary + bonus
    return total
def pay_global(salary):
    global bonus
    bonus = bonus + 10
    return salary + bonus
print(pay(1000), bonus)
print(pay_global(1000), bonus)
```

```text title="Output"
1050 100
1110 110
```

*Why:* `pay()` has its own `bonus` (50); the global `bonus` is still 100 after the call. `pay_global()` uses the global `bonus` and changes it to 110, so the second line shows 1110 and 110.

**Q3.** **Case study.** The store gives 1 loyalty point for every ₹100 of a bill, and double points on a festival day. Write `points(amount, festival=False)` and `add_points(cards, name, amount, festival=False)`, which adds the points to the customer's entry in the dictionary `cards` (starting a new entry if needed). [4] *(M · 3.9)*

**Answer.** A default parameter for the usual day; a dictionary changed in place, so `add_points()` needs no `return`.

```python linenums="1"
# loyalty points: 1 point for every 100 rupees, doubled on a festival day
def points(amount, festival=False):
    """Loyalty points for one bill."""
    p = amount // 100
    if festival:
        p = p * 2
    return p
def add_points(cards, name, amount, festival=False):
    """Add the points of a bill to the customer's card (a dictionary)."""
    cards[name] = cards.get(name, 0) + points(amount, festival)
cards = {"Riya": 40}
add_points(cards, "Riya", 2350)
add_points(cards, "Aman", 999, True)
print(cards)
```

```text title="Output"
{'Riya': 63, 'Aman': 18}
```

*Why:* Riya: 2350 // 100 = 23 points, added to her 40: 63. Aman: 999 // 100 = 9, doubled: 18, in a new entry. `cards.get(name, 0)` gives 0 for a new customer.

**Q4.** Explain positional, default and keyword arguments with one function called in four ways. [4] *(E · 3.6)*

**Answer.** Positional arguments are matched by place; a default parameter takes the header's value when the call leaves it out; a keyword argument is matched by the parameter's name.

```python linenums="1"
# the four ways to pass arguments
def delivery_date(day, days=3, express=False):
    if express:
        days = 1
    return day + days
print(delivery_date(10))
print(delivery_date(10, 5))
print(delivery_date(10, express=True))
print(delivery_date(days=2, day=20))
```

```text title="Output"
13
15
11
22
```

*Why:* Line 6 uses both defaults (10 + 3). Line 7 gives `days` by place. Line 8 names `express` and skips `days`. Line 9 names both, in another order.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
