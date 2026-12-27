# Chapter 3: Functions: Short-answer questions (8)

*Chapter 3 · Questions (online). Two marks each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** Why should a function return its result rather than print it? [2] *(E · 3.7)*

**Answer.** A returned value can be stored, printed, compared or passed to another function by the caller; a printed value can only be seen. So a function that returns is useful in more programs, and can be tested.

**Q2.** Explain a default parameter with an example. [2] *(E · 3.6)*

**Answer.** A default parameter has a value in the header, used when the call gives no argument for it:

```python linenums="1"
def welcome(name="Guest"):
    print("Welcome,", name)
welcome()
welcome("Riya")
```

```text title="Output"
Welcome, Guest
Welcome, Riya
```

**Q3.** How does a function return two values? Show with an example. [2] *(E · 3.7)*

**Answer.** It writes them after `return` with a comma; one tuple goes back, and the caller can unpack it:

```python linenums="1"
def min_max(prices):
    return min(prices), max(prices)
low, high = min_max([799, 299, 1599])
print(low, high)
```

```text title="Output"
299 1599
```

**Q4.** What is the scope of a variable? Name the two scopes of the syllabus. [2] *(E · 3.8)*

**Answer.** The scope of a name is the part of the program where it can be used. **Local scope**: inside the function that made the name, during its call. **Global scope**: the whole program, for a name made outside every function.

**Q5.** Write the use of the `global` statement with an example. [2] *(M · 3.8)*

**Answer.** `global` lets a function assign to a global variable instead of making a local one:

```python linenums="1"
count = 0
def visit():
    global count
    count = count + 1
visit()
visit()
print(count)
```

```text title="Output"
2
```

**Q6.** Give two differences between a parameter and a local variable made in the body. [2] *(M · 3.5)*

**Answer.** A parameter gets its value from the call's argument; a local variable gets its value from an assignment in the body. A parameter is written in the header; a local variable in the body. (Both are local, and both are gone when the call ends.)

**Q7.** What happens to a list passed to a function, and to a number? [2] *(M · 3.9)*

**Answer.** Both are handed over as the objects themselves. A list can be changed in place, so a change such as `append()` is seen by the caller. A number cannot be changed; the function can only make a new number, which the caller gets only if it is returned and stored.

**Q8.** What is a module? How is a function of a module of your own used? [2] *(E · 3.10)*

**Answer.** A module is a `.py` file of functions (and other names). Another program in the same folder writes `import store`, then calls `store.discount(800)`; or `from store import discount`, then `discount(800)`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
