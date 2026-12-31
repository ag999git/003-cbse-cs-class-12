# Program 15: Case: the order ID

*The practical workbook · Chapter 14 · Program 15. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="t15" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
order_id = "APP-2026-DEL-0457-XL"
```

1. Print the length of the order ID.
2. Split the order ID at each "-" and print the list of parts.
3. Print the city code (the third part) and the size (the last part).
4. Print the order number (the fourth part) as a whole number, and the number of the next order.
5. Count the letters and the digits of the order ID with one loop.
6. Say whether the order came from the app: the ID starts with "APP".
7. Print the order ID with its size changed to L.
8. Write a function valid(oid) that returns True when an ID has five parts, a year of four digits and an order number of four digits. Test it on WEB-2027-BOM-0012-M, WEB-2027-BOM-12-M and hello.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 20
    2. ['APP', '2026', 'DEL', '0457', 'XL']
    3. DEL XL
    4. 457 458
    5. letters 8, digits 8
    6. True
    7. APP-2026-DEL-0457-L
    8. True, False, False

**Before you start.** Every task is one or two lines on the same string: `len()`, `split()`, an index, `int()`, a loop with `isalpha()` and `isdigit()`, `startswith()`. Write the number of each task in a comment above its lines. When your entry is finished, compare it with [Program 15 in full](../program-15-in-full.md).

## Your entry, parts A to H

<div class="wb-entry" data-wb="t15" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
