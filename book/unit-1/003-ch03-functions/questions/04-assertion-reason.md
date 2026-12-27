# Chapter 3: Functions: Assertion and reason (8)

*Chapter 3 · Questions (online). One mark each. For each pair, choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** **Assertion (A):** A function defined with `def` does nothing until it is called. **Reason (R):** When Python runs a `def`, it only remembers the function; the body runs at a call. *(E · 3.3)*

**Answer.** (a). *Why:* R is exactly why.

**Q2.** **Assertion (A):** `def bill(rate=10, cart):` is not a correct header. **Reason (R):** In a header, a parameter without a default may not come after one with a default. *(E · 3.6)*

**Answer.** (a). *Why:* R states the rule that A breaks.

**Q3.** **Assertion (A):** `print(f())` prints `None` when `f()` has no `return`. **Reason (R):** A function that has no `return` gives back an empty string. *(E · 3.7)*

**Answer.** (c). *Why:* It gives back `None`, not an empty string.

**Q4.** **Assertion (A):** A local variable can be used after the call has ended. **Reason (R):** A local variable exists only during the call of its function. *(E · 3.8)*

**Answer.** (d). *Why:* A is false: the local name is gone when the call ends, which is what R says.

**Q5.** **Assertion (A):** `x = x + 1` inside a function, with a global `x` and no `global` statement, gives an `UnboundLocalError`. **Reason (R):** Python decides that a name is local if the body assigns to it anywhere. *(M · 3.8)*

**Answer.** (a). *Why:* Because `x` is local in the whole body, the right side reads a local `x` with no value.

**Q6.** **Assertion (A):** A function can change the caller's list without returning it. **Reason (R):** A list passed to a function is copied before the body runs. *(M · 3.9)*

**Answer.** (c). *Why:* Nothing is copied: the parameter is a second name for the same list.

**Q7.** **Assertion (A):** `return a, b` sends back one tuple. **Reason (R):** Values separated by commas make a tuple. *(E · 3.7)*

**Answer.** (a). *Why:* The commas after `return` make the tuple.

**Q8.** **Assertion (A):** Modules help to organise a large program. **Reason (R):** A user-defined function must have at least one parameter. *(E · 3.10)*

**Answer.** (c). *Why:* R is false: `def show_menu():` has none. A is true.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
