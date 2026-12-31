# Program 30: Case: a customer’s e-mail ID

*The practical workbook · Chapter 14 · Program 30. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k30" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
email = "dia.kapoor09@shopmail.in"
```

1. Print the user name (before @) and the domain (after @).
2. Count the dots in the e-mail ID.
3. Say whether the domain ends with ".in".
4. Say whether the user name has a digit, with a loop and isdigit().
5. Print the e-mail ID with every letter of the user name after the first hidden by *.
6. Print the e-mail ID in capitals, and its length.
7. Write a function ok_email(e) that returns True when an ID has one @ and a dot after it. Test it on kabir@shopmail.in, kabir.shopmail.in and kabir@shop@mail.in.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. dia.kapoor09 shopmail.in
    2. 2
    3. True
    4. True
    5. d***********@shopmail.in
    6. DIA.KAPOOR09@SHOPMAIL.IN 24
    7. True, False, False

**Before you start.** `split("@")` gives the user name and the domain; most tasks use one of them. The hidden ID keeps the first letter and puts one `*` for each letter after it. Task 7 counts the `@` signs before it splits.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k30" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
