# Program 27: Case: the sizes sold

*The practical workbook · Chapter 14 · Program 27. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k27" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
sizes = ["M", "L", "S", "M", "XL", "M", "L", "S", "M",
         "XXL", "L"]   # the sizes sold today, in order
```

1. Print the number of pieces sold today.
2. Count each size in a dictionary and print it.
3. Print the size sold most.
4. Print the sizes of the first sale and the last sale.
5. Print the sizes sold, each once, in the order S, M, L, XL, XXL.
6. Make a new list without the S sizes, and print it; the list sizes must not change.
7. Read a size and print how many were sold, or "Not sold today".

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 11
    2. {'M': 4, 'L': 3, 'S': 2, 'XL': 1, 'XXL': 1}
    3. M
    4. M L
    5. ['S', 'M', 'L', 'XL', 'XXL']
    6. ['M', 'L', 'M', 'XL', 'M', 'L', 'M', 'XXL', 'L']
    7. L gives 3; l gives Not sold today; XS gives Not sold today

**Before you start.** Count the sizes in a dictionary first: tasks 3 and 7 then need one line each. Task 5 has its own order of sizes, so go through that order, not through the list. Task 6 makes a new list, so `sizes` is not changed.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k27" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
