# Chapter 3: Functions: Multiple-choice questions (12)

*Chapter 3 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** For `def tax(amount, rate=5): return amount * rate // 100`, the value of `tax(1000, 18)` is: (a) `50` (b) `180` (c) `230` (d) `Error` *(E · 3.6)*

**Answer.** (b) `180`. *Why:* 18 replaces the default 5: 1000 × 18 // 100.

**Q2.** For the same function, `tax(rate=12, amount=500)` is: (a) `60` (b) `25` (c) `0` (d) `Error` *(E · 3.6)*

**Answer.** (a) `60`. *Why:* Keyword arguments are matched by name, so the order does not matter: 500 × 12 // 100.

**Q3.** Which header is correct? (a) `def bill(rate=10, cart):` (b) `def bill(cart, rate=10):` (c) `def bill(cart, rate=10)` (d) `def bill[cart]:` *(E · 3.6)*

**Answer.** (b) `def bill(cart, rate=10):`. *Why:* Defaults come after the positional parameters, and a header ends with a colon.

**Q4.** What does this print? `def show(): print("Menu")`, then `x = show()` and `print(x)` (a) `Menu` (b) `None` (c) `Menu` and then `None` (d) An error *(E · 3.7)*

**Answer.** (c) `Menu` and then `None`. *Why:* The call prints `Menu`; `show()` has no `return`, so `x` is `None`, which line 4 prints.

**Q5.** For `def two(): return 4, 5`, `type(two())` is: (a) `<class 'int'>` (b) `<class 'list'>` (c) `<class 'tuple'>` (d) `Error` *(E · 3.7)*

**Answer.** (c) `<class 'tuple'>`. *Why:* The commas after `return` make one tuple.

**Q6.** A name assigned inside a function, without `global`, is: (a) global (b) local to the function (c) built-in (d) a parameter of the caller *(E · 3.8)*

**Answer.** (b) local to the function. *Why:* An assignment in a body makes the name local to that function.

**Q7.** `n = 7`, then `def f(): n = 2`, then `f()` and `print(n)`. The output is: (a) `2` (b) `7` (c) `None` (d) An error *(M · 3.8)*

**Answer.** (b) `7`. *Why:* `n = 2` makes a new local `n`; the global `n` is untouched.

**Q8.** `total = 0`, then `def add(p): total = total + p`, then `add(5)`. What happens? (a) `total` becomes 5 (b) `NameError` (c) `UnboundLocalError` (d) nothing happens *(M · 3.8)*

**Answer.** (c) `UnboundLocalError`. *Why:* The assignment makes `total` local in the whole body; the right side reads it before it has a value.

**Q9.** `def f(L): L.append(1)`, then `M = []`, `f(M)`, `f(M)`, `print(M)`. The output is: (a) `[]` (b) `[1]` (c) `[1, 1]` (d) `None` *(M · 3.9)*

**Answer.** (c) `[1, 1]`. *Why:* `L` and `M` name one list; each call appends to it.

**Q10.** `math.floor()` is a function of which type? (a) built-in (b) defined in a module (c) user-defined (d) none of these *(E · 3.2)*

**Answer.** (b) defined in a module. *Why:* It is in the module `math`, which must be imported first.

**Q11.** The values written in a function call are called: (a) formal parameters (b) actual parameters (arguments) (c) local variables (d) return values *(E · 3.5)*

**Answer.** (b) actual parameters (arguments). *Why:* The names in the header are formal parameters; the values in the call are actual parameters.

**Q12.** `def f(a, b): return a - b`. What does `print(f(b=2, a=9))` print? (a) `-7` (b) `7` (c) `11` (d) An error *(M · 3.6)*

**Answer.** (b) `7`. *Why:* By name: `a` is 9 and `b` is 2, so 9 − 2.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
