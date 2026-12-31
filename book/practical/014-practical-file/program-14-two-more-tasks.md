# Program 14 with two more tasks

*Chapter 14 · Section 14.2 · Program 14 of the book, the store's product dictionary, with two more functions: one adds a product, one changes a price. The four functions of the book, the dictionary and their comments are not printed again: they are the same as in section 14.2, and the runs below join them to the new code. Every output was made by running the program with Python 3.12.*

**The two tasks.** 5: add a product, but never over a code that is already used. 6: change the price of a product, but only of a product that is there, and only to a price more than 0. Each function gives a message when the code is not right, the same way `show_one()` does.

**Before you read on,** write the two functions yourself, and add the steps to part D: (6) add a product if its code is new; (7) change a price if the code is there and the price is more than 0.

## The two functions

Put them after `stock_value()`, before the main part.

```python
def add_product(items, code, name, price, stock):   # task 5
    if code in items:
        print("Code", code, "is already used")     # never overwrite
    else:
        items[code] = [name, price, stock]         # a new key
        print("Added", code)

def change_price(items, code, price):               # task 6
    if code not in items:
        print("No product", code)
    elif price <= 0:
        print("A price must be more than 0")
    else:
        items[code][1] = price                     # place 1: price
        print("New price of", code, "is", price)
```

## The main part

It takes the place of the book's four last lines: it reads a product to add and a price to change, then shows the dictionary and the value of the stock again.

```python
print("Add a product")
code = input("Code: ").upper()
name = input("Name: ")
price = int(input("Price: "))
stock = int(input("Number in stock: "))
add_product(products, code, name, price, stock)
print("Change a price")
code = input("Code: ").upper()
change_price(products, code, int(input("New price: ")))
show_all(products)                     # the dictionary after both
print("Value of the stock:", stock_value(products))
```

## Three runs

Run 1, a new product, and a new price for the kurta:

```text
Add a product
Code: C450
Name: Cap
Price: 299
Number in stock: 15
Added C450
Change a price
Code: k101
New price: 949
New price of K101 is 949
K101 Kurta 949 12
J204 Jeans 1499 5
S310 Sneakers 2299 0
T112 T-shirt 499 20
C450 Cap 299 15
Value of the stock: 33348
```

Run 2, a code that is already used, and a code that is not there:

```text
Add a product
Code: K101
Name: Kurta
Price: 999
Number in stock: 3
Code K101 is already used
Change a price
Code: X999
New price: 500
No product X999
K101 Kurta 899 12
J204 Jeans 1499 5
S310 Sneakers 2299 0
T112 T-shirt 499 20
Value of the stock: 28263
```

Run 3, a price of 0:

```text
Add a product
Code: B120
Name: Belt
Price: 349
Number in stock: 8
Added B120
Change a price
Code: T112
New price: 0
A price must be more than 0
K101 Kurta 899 12
J204 Jeans 1499 5
S310 Sneakers 2299 0
T112 T-shirt 499 20
B120 Belt 349 8
Value of the stock: 31055
```

## What the two functions teach

- **`items[code] = [...]` adds a key, or replaces its value.** A dictionary does not warn: that is why `add_product()` tests `code in items` first. Without the test, run 2 would have replaced the kurta.
- **`items[code][1] = price` changes the list inside the dictionary.** The list is the value; place 1 is the price, as in `stock_value()`.
- **The function changes the caller's dictionary.** `items` and `products` name the same dictionary, so `show_all(products)` shows the change; nothing is returned (Chapter 3, section 3.9 of the book).
- **`if`, `elif`, `else` in `change_price()`:** the tests go in order, so a code that is not there is refused before its price is looked at.
