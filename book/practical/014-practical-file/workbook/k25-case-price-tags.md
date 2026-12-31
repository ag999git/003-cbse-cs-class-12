# Program 25: Case: the price tags

*The practical workbook · Chapter 14 · Program 25. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k25" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
names = ("Kurta", "Jeans", "Belt", "Jacket", "Cap", "Shirt")
prices = (899, 1499, 299, 2299, 249, 1299)   # in rupees
```

1. Print each item with its price, one item to a line, with one loop over the positions.
2. Print the total of all the prices, and their average to two decimal places.
3. Print the costliest item and the cheapest item, with their prices.
4. Count the items that cost more than ₹1000.
5. Print the prices of the first three items with one slice.
6. Try to change the price of the kurta to 949. Write down what Python says, and why.
7. Make a list of the prices with 5% GST added, each rounded with round(), and print it.
8. Read the name of an item and print its price, or "Not sold here".

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 6 lines, the first Kurta 899
    2. 6544 1090.67
    3. Jacket 2299 and Cap 249
    4. 3
    5. (899, 1499, 299)
    6. TypeError: 'tuple' object does not support item assignment
    7. [944, 1574, 314, 2414, 261, 1364]
    8. Belt gives 299; belt gives Not sold here; Socks gives Not sold here

**Before you start.** The two tuples go together: the item at a position belongs with the price at the same position, so one loop over `range(len(names))` serves both. Task 6 is meant to fail: write what Python says, and why.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k25" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
