# Chapter 7: Stack: Predict the output (10)

*Chapter 7 · Questions (online). One or two marks each. Write the output before you open the answer. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** What is the output? *(E · 7.3)*

```python linenums="1"
S = [2, 4, 6]
S.append(S[0] + S[-1])
print(S.pop(), S)
```

??? success "Answer"

    ```text title="Output"
    8 [2, 4, 6]
    ```

    *Why:* 2 + 6 = 8 is pushed, then popped again before `S` is printed.

**Q2.** What is the output? *(H · 7.3)*

```python linenums="1"
S = []
for w in ["Kurta", "Cap", "Belt"]:
    S.append(len(w))
print(S, S.pop() + S.pop())
```

??? success "Answer"

    ```text title="Output"
    [5] 7
    ```

    *Why:* `print()` works out both arguments before it prints: the two pops (4, then 3) happen first, so `S` is printed as `[5]`.

**Q3.** What is the output? *(M · 7.4)*

```python linenums="1"
S = [10, 20, 30]
while len(S) > 0 and S[-1] > 15:
    print(S.pop(), end=" ")
print(S)
```

??? success "Answer"

    ```text title="Output"
    30 20 [10]
    ```

    *Why:* The loop pops while the top is above 15: 30, then 20; it stops at 10.

**Q4.** What is the output? *(M · 7.4)*

```python linenums="1"
A = [1, 2, 3]
B = A
B.pop()
print(A, len(B))
```

??? success "Answer"

    ```text title="Output"
    [1, 2] 2
    ```

    *Why:* `B = A` makes a second name for the same list, so the pop through `B` changes `A` too.

**Q5.** What is the output? *(M · 7.3)*

```python linenums="1"
S = []
for n in range(1, 6):
    if n % 2:
        S.append(n)
    else:
        S.pop()
print(S)
```

??? success "Answer"

    ```text title="Output"
    [5]
    ```

    *Why:* Odd numbers are pushed, even ones pop: 1 on, off; 3 on, off; 5 on.

**Q6.** What is the output? *(E · 7.5)*

```python linenums="1"
S = ["(", "("]
for ch in "))":
    S.pop()
print(len(S) == 0, S)
```

??? success "Answer"

    ```text title="Output"
    True []
    ```

    *Why:* Two `)` pop the two `(`: they match, and the stack is empty.

**Q7.** What is the output? *(M · 7.3)*

```python linenums="1"
S = [100, 200, 300]
top = S[-1]
S[-1] = top + 1
print(S.pop(), S)
```

??? success "Answer"

    ```text title="Output"
    301 [100, 200]
    ```

    *Why:* `S[-1] = top + 1` changes the top item in place; the pop then gives the new value.

**Q8.** What is the output? *(H · 7.4)*

```python linenums="1"
def push(st, x):
    st.append(x)
    return st

S = []
T = push(push(S, 1), 2)
print(S, T, len(S))
```

??? success "Answer"

    ```text title="Output"
    [1, 2] [1, 2] 2
    ```

    *Why:* Each call pushes onto the one list and returns it, so `T` and `S` are the same list.

**Q9.** What is the output? *(M · 7.4)*

```python linenums="1"
S = [5, 1, 4]
R = []
while S:
    R.append(S.pop())
print(R[-1], R)
```

??? success "Answer"

    ```text title="Output"
    5 [4, 1, 5]
    ```

    *Why:* Popping all of `S` onto `R` reverses it; the old bottom, 5, is the new top.

**Q10.** What is the output? *(E · 7.3)*

```python linenums="1"
S = [1, 2]
S.pop()
S.pop()
print(S[-1])
```

??? success "Answer"

    ```text title="Output and error"
    Error on line 4:
    IndexError: list index out of range
    ```

    *Why:* Two pops empty the stack; the peek then finds nothing.

---

*Every output on this page was made by running Python 3.12.0.*
