# Program 29: Case: the festival coupon

*The practical workbook · Chapter 14 · Program 29. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k29" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
coupon = "FEST25-KURTA-DEC2026"
```

1. Print the three parts of the coupon, with split().
2. Print the discount: the number after FEST, as a whole number.
3. Print the price of a kurta of ₹1200 after the discount.
4. Find the position of "KURTA" in the coupon with find(), and print it.
5. Count the vowels of the coupon.
6. Print the coupon in small letters, and whether it is all in capitals.
7. Print the three parts that partition("-") gives.
8. Write a function ok_coupon(c) that returns True when a coupon has three parts and its first part is FEST and a number. Test it on FEST10-JEANS-JAN2027, SALE10-JEANS-JAN2027 and FEST-JEANS.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. ['FEST25', 'KURTA', 'DEC2026']
    2. 25
    3. 900.0
    4. 7
    5. 4
    6. fest25-kurta-dec2026 True
    7. ('FEST25', '-', 'KURTA-DEC2026')
    8. True, False, False

**Before you start.** Split the coupon first and give the three parts names; most tasks then use one part. The discount is the part after `FEST`: a slice, then `int()`. Task 8 tests the shape of a coupon, not this one coupon.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k29" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
