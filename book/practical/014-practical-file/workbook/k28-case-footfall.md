# Program 28: Case: two weeks of footfall

*The practical workbook · Chapter 14 · Program 28. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k28" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
footfall = [132, 98, 145, 120, 160, 214, 190,
            125, 110, 150, 140, 175, 230, 205]
# the customers each day for two weeks, day 1 first
```

1. Print the footfall of each week, with two slices and sum().
2. Print the average footfall a day, to two decimal places.
3. Print the numbers of the days (1 to 14) whose footfall was above the average.
4. Print the busiest day's number and its footfall.
5. Print the biggest rise from one day to the next, and the day it came on.
6. Print the three busiest footfalls, largest first, without changing the list.
7. Read a day's number and print its footfall, or "No such day" for a number outside 1 to 14.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 1059 1135
    2. 156.71
    3. [5, 6, 7, 12, 13, 14]
    4. 13 230
    5. 55 on day 13
    6. [230, 214, 205]
    7. 3 gives 145; 14 gives 205; 0 gives No such day; 15 gives No such day

**Before you start.** Day 1 is at position 0: every day's number is its position plus 1. Two slices give the two weeks. A rise is the footfall of a day less that of the day before, so the loop starts at the second day.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k28" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
