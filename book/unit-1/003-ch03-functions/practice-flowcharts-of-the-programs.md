# Chapter 3: Functions: flowcharts of the programs

*Chapter 3 · Practise. The flowchart of every program of the book that has an `if` or a loop: the four programs of section 3.11, the questions Q23 to Q29, Q34, Q35, Q37 and Q38, and the 7 programs of the chapter text, 22 in all. Each was drawn by a program from the code itself and checked: walking the chart gives the same output as running the code. The path of the example in the book is drawn in orange.*

Read a function's chart from its **Start** box, which shows its header, to its **Return** box or its **End**. Try drawing one yourself before you look.

## Program 1: add up the positives

The store records each day's change in stock of a shirt: a positive number for shirts received, a negative number for shirts sold. Write a function `total_received(changes)` that takes the list and **prints** the total of the positive numbers. For `[10, -5, 20, -3, 7]` it prints 37.

![Flowchart of Program 1: add up the positives](../../assets/images/ch03/c03-flow-p1.png){ width="420" }

*Program 1: its flowchart.*

## Program 2: capital first letters

Write a function `capital_words(words)` that takes a list of strings and **returns** a new list in which each word starts with a capital letter. For `["shirt", "denim jeans", "cap"]` it returns `["Shirt", "Denim jeans", "Cap"]`.

![Flowchart of Program 2: capital first letters](../../assets/images/ch03/c03-flow-p2.png){ width="420" }

*Program 2: its flowchart.*

## Program 3: the average length of words

Write a function `avg_len(words)` that adds up the lengths of all the words in a list and **returns** the average length. Call it for `["shirt", "jeans", "cap", "belt"]` and print the result.

![Flowchart of Program 3: the average length of words](../../assets/images/ch03/c03-flow-p3.png){ width="420" }

*Program 3: its flowchart.*

## Program 4: search a dictionary of prices

The store keeps its prices in a dictionary. Write a function `price_of(prices, item)` that **returns** the price of the item, or −1 if the item is not in the dictionary; then a program that asks for an item and displays its price or "Not sold here".

![Flowchart of Program 4: search a dictionary of prices](../../assets/images/ch03/c03-flow-p4.png){ width="420" }

*Program 4: its flowchart.*

## Q23

Write a function `hide(word, n)` that **returns** the word with every nth letter replaced by `_`.

![Flowchart of Q23](../../assets/images/ch03/c03-flow-q23.png){ width="420" }

*Q23: its flowchart.*

## Q24

Write a function `find_name(names, name)` that displays each position at which `name` is found in the list `names`, ignoring capitals and small letters.

![Flowchart of Q24](../../assets/images/ch03/c03-flow-q24.png){ width="420" }

*Q24: its flowchart.*

## Q25

Write a function `primes_only(lst)` that **returns** a new list of the prime numbers in `lst`.

![Flowchart of Q25](../../assets/images/ch03/c03-flow-q25.png){ width="420" }

*Q25: its flowchart.*

## Q26

Write a function `word_lengths(text)` that **returns** a tuple of the lengths of the words of a string.

![Flowchart of Q26](../../assets/images/ch03/c03-flow-q26.png){ width="420" }

*Q26: its flowchart.*

## Q27

Write a function `remove_size(L, n)` that removes the number `n` from the list `L` if it is there, and otherwise displays "Size not found".

![Flowchart of Q27](../../assets/images/ch03/c03-flow-q27.png){ width="420" }

*Q27: its flowchart.*

## Q28

Write a function `add_item(stock, item, qty)` that adds the item and its quantity to the dictionary `stock`; if the item is already there, it displays "Item already exists" and changes nothing.

![Flowchart of Q28](../../assets/images/ch03/c03-flow-q28.png){ width="420" }

*Q28: its flowchart.*

## Q29

Write a function `count_even_pairs(pairs)` that **returns** the number of pairs `(a, b)` of a tuple of pairs in which both numbers are even.

![Flowchart of Q29](../../assets/images/ch03/c03-flow-q29.png){ width="420" }

*Q29: its flowchart.*

## Q34

The function below should return the **highest** price above the limit.

![Flowchart of Q34](../../assets/images/ch03/c03-flow-q34.png){ width="420" }

*Q34: its flowchart.*

## Q35

The function below should return a product code without its first and last characters:

![Flowchart of Q35](../../assets/images/ch03/c03-flow-q35.png){ width="420" }

*Q35: its flowchart.*

## Q37

A dictionary `marks` holds each student's name as the key and a list of three marks as the value.

![Flowchart of Q37](../../assets/images/ch03/c03-flow-q37.png){ width="420" }

*Q37: its flowchart.*

## Q38

Write a program with two functions for the store's checkout:

![Flowchart of Q38](../../assets/images/ch03/c03-flow-q38.png){ width="420" }

*Q38: its flowchart.*

## The programs of the chapter text

The programs of the sections that have an `if` or a loop. Each is also on its section's page, beside the explanation.

### Section 3.1: two bills without functions

![Flowchart of Section 3.1: two bills without functions](../../assets/images/ch03/c03-flow-t31a.png){ width="420" }

*Section 3.1: two bills without functions: its flowchart.*

### Section 3.1: delivery(amount)

![Flowchart of Section 3.1: delivery(amount)](../../assets/images/ch03/c03-flow-t31b.png){ width="420" }

*Section 3.1: delivery(amount): its flowchart.*

### Section 3.6: delivery(amt, limit=999, fee=49)

![Flowchart of Section 3.6: delivery(amt, limit=999, fee=49)](../../assets/images/ch03/c03-flow-t36.png){ width="420" }

*Section 3.6: delivery(amt, limit=999, fee=49): its flowchart.*

### Section 3.7: first_costly(prices, limit)

![Flowchart of Section 3.7: first_costly(prices, limit)](../../assets/images/ch03/c03-flow-t37a.png){ width="420" }

*Section 3.7: first_costly(prices, limit): its flowchart.*

### Section 3.7: bill(cart, rate=10)

![Flowchart of Section 3.7: bill(cart, rate=10)](../../assets/images/ch03/c03-flow-t37b.png){ width="420" }

*Section 3.7: bill(cart, rate=10): its flowchart.*

### Section 3.9: restock(stock, item, qty)

![Flowchart of Section 3.9: restock(stock, item, qty)](../../assets/images/ch03/c03-flow-t39.png){ width="420" }

*Section 3.9: restock(stock, item, qty): its flowchart.*

### Section 3.10: delivery(amount, free_above=999) of store.py

![Flowchart of Section 3.10: delivery(amount, free_above=999) of store.py](../../assets/images/ch03/c03-flow-t310.png){ width="420" }

*Section 3.10: delivery(amount, free_above=999) of store.py: its flowchart.*

## More flowcharts, beside their solutions

The programs written for the online pages have their flowcharts inside their folded answers: 19 of the [twenty papers' functions](more-3-11-programs.md) and 7 of the [Write the function](questions/10-write-the-function.md) answers (every one with an `if` or a loop).
