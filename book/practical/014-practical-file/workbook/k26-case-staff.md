# Program 26: Case: the staff

*The practical workbook · Chapter 14 · Program 26. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k26" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
staff = {"E01": ["Riya", "Sales", 32000],
         "E02": ["Kabir", "Stores", 28000],
         "E03": ["Meera", "Sales", 35000],
         "E04": ["Dev", "Accounts", 41000],
         "E05": ["Sana", "Stores", 26500]}
# code: [name, department, monthly pay in rupees]
```

1. Print each code with the name and department, one member to a line.
2. Print the number of members in each department, as a dictionary.
3. Print the name and pay of the member paid the most.
4. Print the total monthly pay of the store.
5. Give everyone in Sales a rise of 10% in whole rupees (pay * 10 // 100), then print the new pay of each member of Sales.
6. Add the member E06, Arjun, Accounts, 30000, and print the number of members.
7. Read a code and print the member, or "No such code".
8. Remove E02 with pop() and print the name it gave back.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 5 lines, the first E01 Riya Sales
    2. {'Sales': 2, 'Stores': 2, 'Accounts': 1}
    3. Dev 41000
    4. 162500
    5. E01 35200, E03 38500
    6. 6
    7. E03 gives Meera Sales; e03 gives No such code; E09 gives No such code
    8. Kabir

**Before you start.** The value of each code is a list: position 0 the name, 1 the department, 2 the pay. Write that down before you start. A dictionary of counters, filled with `get(…, 0) + 1`, counts the departments.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k26" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
