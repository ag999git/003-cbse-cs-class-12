# Online for 3.4: flow of execution

*Chapter 3 · section 3.4. The book traces two programs; this page links the step-through, solves five flow-of-execution questions in the papers' style, and draws the flowchart of a function call.*

## Explained: Step through a program

The interactive page [Step through a program](see-it-step-through.md) runs the two programs of this section, `flow.py` and "Two levels", and three more programs of the chapter, one step at a time: press **Next**, and the line that runs lights up, with the value of every name at that moment, in the main program and inside each call that is running.

Here is the second program of the section drawn in the form of the book's figure: the step numbers in orange discs beside the lines, a calling line in full orange.

![Two levels, with the order of the steps](../../assets/images/ch03/c03-flow-two-levels.png){ width="680" }

*Two levels: line 7 calls `to_pay()`, whose line 4 calls `discount()`. Steps 7 and 9 are the two comebacks.*

## Explained: Flow-of-execution questions

The papers ask: "Write the flow of execution (the line numbers in the order they run) and the output." Use the method of the book: number the lines, skip the definitions, start at the main program, and at each call write the calling line, the header, the body, and the calling line again.

### Question 1: A function called twice

```python linenums="1"
def greet(name):
    print("Hello,", name)
greet("Riya")
greet("Aman")
print("Done")
```
**Answer.** Flow of execution: **3, 1, 2, 3, 4, 1, 2, 4, 5**.

```text title="Output"
Hello, Riya
Hello, Aman
Done
```

*Why:* Lines 1 and 2 are read. Each call runs the header and the body, then comes back to its own line: 3, 1, 2, 3, then 4, 1, 2, 4, then 5.

![Question 1 with its steps](../../assets/images/ch03/c03-flow-q1.png){ width="680" }

*Question 1: each disc is a step; a full orange disc is a calling line.*

### Question 2: A call inside a loop

```python linenums="1"
def with_tax(price):
    return price + price * 5 // 100
for price in [100, 400]:
    print(with_tax(price))
```
**Answer.** Flow of execution: **3, 4, 1, 2, 4, 3, 4, 1, 2, 4, 3**.

```text title="Output"
105
420
```

*Why:* Line 3 runs three times: twice it gives the loop a price, and the third time it finds no more prices, so the loop ends. Each time round, line 4 calls the function and comes back to print.

![Question 2 with its steps](../../assets/images/ch03/c03-flow-q2.png){ width="680" }

*Question 2: each disc is a step; a full orange disc is a calling line.*

### Question 3: A default parameter

```python linenums="1"
def delivery(amount, fee=49):
    if amount > 999:
        return 0
    return fee
print(delivery(800))
print(delivery(1500, 29))
```
**Answer.** Flow of execution: **5, 1, 2, 4, 5, 6, 1, 2, 3, 6**.

```text title="Output"
49
0
```

*Why:* In the first call 800 is not above 999, so line 3 is skipped and line 4 returns the default fee. In the second call line 3 returns 0, so line 4 is not reached.

![Question 3 with its steps](../../assets/images/ch03/c03-flow-q3.png){ width="680" }

*Question 3: each disc is a step; a full orange disc is a calling line.*

### Question 4: A function that calls another

```python linenums="1"
def line_total(price, qty):
    return price * qty
def bill(p1, q1, p2, q2):
    total = line_total(p1, q1) + line_total(p2, q2)
    return total
print(bill(499, 2, 299, 1))
```
**Answer.** Flow of execution: **6, 3, 4, 1, 2, 4, 1, 2, 4, 5, 6**.

```text title="Output"
1297
```

*Why:* Line 4 calls `line_total()` twice, one after the other; after each call the flow comes back to line 4. Only then can the sum be stored and returned.

![Question 4 with its steps](../../assets/images/ch03/c03-flow-q4.png){ width="680" }

*Question 4: each disc is a step; a full orange disc is a calling line.*

### Question 5: A call in a condition

```python linenums="1"
def is_costly(price):
    return price > 999
def label(price):
    if is_costly(price):
        return "Premium"
    return "Regular"
print(label(1299))
print(label(499))
```
**Answer.** Flow of execution: **7, 3, 4, 1, 2, 4, 5, 7, 8, 3, 4, 1, 2, 4, 6, 8**.

```text title="Output"
Premium
Regular
```

*Why:* The `if` in line 4 needs the value of `is_costly(price)` first, so it calls it. For 1299 the value is `True` and line 5 returns; for 499 it is `False`, and line 6 returns.

![Question 5 with its steps](../../assets/images/ch03/c03-flow-q5.png){ width="680" }

*Question 5: each disc is a step; a full orange disc is a calling line.*

## Explained: The flowchart of a function call

A flowchart shows a call with a box with **double sides**, the flowchart sign of a process that is described somewhere else. The function then has a flowchart of its own: it starts at its header, with the values of its parameters, and ends with Return. The call jumps across, and the value comes back to the box that made the call.

![The flowchart of a function call](../../assets/images/ch03/c03-callchart.png){ width="680" }

*The main program of `flow.py` at the left, the function at the right.*

The flowcharts of every program of the chapter, drawn in this way, are on the page [Flowcharts of the programs](practice-flowcharts-of-the-programs.md).

---

*Every output and every error message on this page was made by running Python 3.12.0.*
