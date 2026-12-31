# Trace it yourself

*Chapter 7 · Practise and revise. Five loops of the book's own programs: the push loop and the pop-all loop of the global stack, reversing a string, matching parentheses, and the push loop of Q29. Fill in the turn table of each, cell by cell, and check it against what Python did*

**How to trace a stack loop.** Each turn of the loop is one row. Write the names of the table as they are **after** the turn: the stack, the item the turn worked on, and the test, `True` or `False`. The **Start** row holds the stack before the loop. When a turn prints, write what it prints.

Choose a loop. Its program appears with its table, the turns numbered. Press **Check**: a right cell turns green and a wrong one red. **Show one row** fills in the first row that is not yet right.

Write a list with its brackets, and a string with its quotes, as Python shows them: `[2400, 3100]`, `'S'`, `['S', 'T']`. Spaces are not compared.

<div class="c1tr" markdown="0">
<label>Loop: <select id="c1tr-pick"><option value="0">1. The push loop of the global stack</option><option value="1">2. The pop-all loop</option><option value="2">3. Reverse a string with a stack</option><option value="3">4. Matching parentheses</option><option value="4">5. The push loop of Q29, the largest odd number</option></select></label>
<pre id="c1tr-code" class="c1tr-code"></pre>
<div id="c1tr-table"></div>
<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>
<p id="c1tr-msg" aria-live="polite"></p>
<script type="application/json" id="c1tr-data">[{"title": "The push loop of the global stack", "src": "# push the orders above 2000, then pop them all\namounts = [1500, 2400, 900, 3100, 2750]\nbig_orders = []           # the stack\n\ndef push_big():           # uses the global list\n    for amount in amounts:\n        if amount > 2000:  # the test\n            big_orders.append(amount)  # push\n\ndef pop_big():            # pop until empty\n    while big_orders:     # while it has an item\n        print(big_orders.pop())\n    print(\"Stack Empty\")  # once, after the loop\n\npush_big()\nprint(big_orders)\npop_big()\n", "names": ["amount", "amount > 2000", "big_orders"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "[]"], "printed": ""}, {"line": "1", "vals": ["1500", "False", "[]"], "printed": ""}, {"line": "2", "vals": ["2400", "True", "[2400]"], "printed": ""}, {"line": "3", "vals": ["900", "False", "[2400]"], "printed": ""}, {"line": "4", "vals": ["3100", "True", "[2400, 3100]"], "printed": ""}, {"line": "5", "vals": ["2750", "True", "[2400, 3100, 2750]"], "printed": ""}], "output": "[2400, 3100, 2750]\n2750\n3100\n2400\nStack Empty"}, {"title": "The pop-all loop", "src": "# push the orders above 2000, then pop them all\namounts = [1500, 2400, 900, 3100, 2750]\nbig_orders = []           # the stack\n\ndef push_big():           # uses the global list\n    for amount in amounts:\n        if amount > 2000:  # the test\n            big_orders.append(amount)  # push\n\ndef pop_big():            # pop until empty\n    while big_orders:     # while it has an item\n        print(big_orders.pop())\n    print(\"Stack Empty\")  # once, after the loop\n\npush_big()\nprint(big_orders)\npop_big()\n", "names": ["big_orders"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["[2400, 3100, 2750]"], "printed": ""}, {"line": "1", "vals": ["[2400, 3100]"], "printed": "2750"}, {"line": "2", "vals": ["[2400]"], "printed": "3100"}, {"line": "3", "vals": ["[]"], "printed": "2400"}], "output": "[2400, 3100, 2750]\n2750\n3100\n2400\nStack Empty"}, {"title": "Reverse a string with a stack", "src": "def reverse_text(text):\n    stack = []                # an empty stack\n    for letter in text:\n        stack.append(letter)  # push each letter\n    backwards = \"\"\n    while stack:              # until empty\n        backwards = backwards + stack.pop()\n    return backwards          # last first\n\nprint(reverse_text(\"STACK\"))\nprint(reverse_text(\"Kurta\"))\n", "names": ["stack", "backwards"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["['S', 'T', 'A', 'C', 'K']", "''"], "printed": ""}, {"line": "1", "vals": ["['S', 'T', 'A', 'C']", "'K'"], "printed": ""}, {"line": "2", "vals": ["['S', 'T', 'A']", "'KC'"], "printed": ""}, {"line": "3", "vals": ["['S', 'T']", "'KCA'"], "printed": ""}, {"line": "4", "vals": ["['S']", "'KCAT'"], "printed": ""}, {"line": "5", "vals": ["[]", "'KCATS'"], "printed": ""}], "output": "KCATS\natruK"}, {"title": "Matching parentheses", "src": "def brackets_match(expression):\n    stack = []\n    for ch in expression:\n        if ch == \"(\":\n            stack.append(ch)  # push every (\n            print(ch, \"push\", stack)\n        elif ch == \")\":\n            if len(stack) == 0:  # no ( to match\n                print(ch, \"nothing to pop\")\n                return False  # stop at once\n            stack.pop()      # pop its (\n            print(ch, \"pop \", stack)\n    return len(stack) == 0   # True if none left\n\nprint(brackets_match(\"((2+3)*(4/2))+2\"))\nprint(brackets_match(\"(2+3))\"))\n", "names": ["ch", "stack"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "[]"], "printed": ""}, {"line": "1", "vals": ["'('", "['(']"], "printed": "( push ['(']"}, {"line": "2", "vals": ["'2'", "['(']"], "printed": ""}, {"line": "3", "vals": ["'+'", "['(']"], "printed": ""}, {"line": "4", "vals": ["'3'", "['(']"], "printed": ""}, {"line": "5", "vals": ["')'", "[]"], "printed": ") pop  []"}, {"line": "6", "vals": ["')'", "[]"], "printed": ") nothing to pop"}], "output": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']\n) pop  ['(']\n) pop  []\nTrue\n( push ['(']\n) pop  []\n) nothing to pop\nFalse"}, {"title": "The push loop of Q29, the largest odd number", "src": "odd = []\nfor count in range(6):   # six numbers\n    n = int(input(\"Number: \"))\n    if n % 2 == 1:       # odd?\n        odd.append(n)    # push it\nprint(\"Stack:\", odd)\nif len(odd) == 0:        # none typed\n    print(\"No odd number\")\nelse:\n    largest = odd.pop()  # the first pop\n    while odd:           # pop the rest\n        n = odd.pop()\n        if n > largest:  # a larger one?\n            largest = n\n    print(\"Largest odd number:\", largest)\n", "names": ["count", "n", "n % 2 == 1", "odd"], "head": "Turn", "frm": "new", "rows": [{"line": "Start", "vals": ["", "", "", "[]"], "printed": ""}, {"line": "1", "vals": ["0", "12", "False", "[]"], "printed": ""}, {"line": "2", "vals": ["1", "7", "True", "[7]"], "printed": ""}, {"line": "3", "vals": ["2", "25", "True", "[7, 25]"], "printed": ""}, {"line": "4", "vals": ["3", "8", "False", "[7, 25]"], "printed": ""}, {"line": "5", "vals": ["4", "19", "True", "[7, 25, 19]"], "printed": ""}, {"line": "6", "vals": ["5", "3", "True", "[7, 25, 19, 3]"], "printed": ""}], "output": "Number: 12\nNumber: 7\nNumber: 25\nNumber: 8\nNumber: 19\nNumber: 3\nStack: [7, 25, 19, 3]\nLargest odd number: 25"}]</script>
</div>

## The five loops

Work each table on paper too, then open the answer.

### 1. The push loop of the global stack

*Traced: the `for` loop of `push_big()`.*

```python linenums="1"
# push the orders above 2000, then pop them all
amounts = [1500, 2400, 900, 3100, 2750]
big_orders = []                        # the stack

def push_big():                        # uses the global list
    for amount in amounts:
        if amount > 2000:              # the test
            big_orders.append(amount)  # push

def pop_big():                         # pop until empty
    while big_orders:                  # while it has an item
        print(big_orders.pop())
    print("Stack Empty")               # once, after the loop

push_big()
print(big_orders)
pop_big()
```

??? success "Answer"

    | Turn | `amount` | `amount > 2000` | `big_orders` | Printed |
    | :-: | :-: | :-: | :-: | :-: |
    | Start |  |  | `[]` |  |
    | 1 | `1500` | `False` | `[]` |  |
    | 2 | `2400` | `True` | `[2400]` |  |
    | 3 | `900` | `False` | `[2400]` |  |
    | 4 | `3100` | `True` | `[2400, 3100]` |  |
    | 5 | `2750` | `True` | `[2400, 3100, 2750]` |  |

    ```text title="Output"
    [2400, 3100, 2750]
    2750
    3100
    2400
    Stack Empty
    ```

### 2. The pop-all loop

*Traced: the `while` loop of `pop_big()`.*

```python linenums="1"
# push the orders above 2000, then pop them all
amounts = [1500, 2400, 900, 3100, 2750]
big_orders = []                        # the stack

def push_big():                        # uses the global list
    for amount in amounts:
        if amount > 2000:              # the test
            big_orders.append(amount)  # push

def pop_big():                         # pop until empty
    while big_orders:                  # while it has an item
        print(big_orders.pop())
    print("Stack Empty")               # once, after the loop

push_big()
print(big_orders)
pop_big()
```

??? success "Answer"

    | Turn | `big_orders` | Printed |
    | :-: | :-: | :-: |
    | Start | `[2400, 3100, 2750]` |  |
    | 1 | `[2400, 3100]` | `2750` |
    | 2 | `[2400]` | `3100` |
    | 3 | `[]` | `2400` |

    ```text title="Output"
    [2400, 3100, 2750]
    2750
    3100
    2400
    Stack Empty
    ```

### 3. Reverse a string with a stack

*Traced: the `while` loop, in the first call, `reverse_text("STACK")`.*

```python linenums="1"
def reverse_text(text):
    stack = []                # an empty stack
    for letter in text:
        stack.append(letter)  # push each letter
    backwards = ""
    while stack:              # until empty
        backwards = backwards + stack.pop()
    return backwards          # last first

print(reverse_text("STACK"))
print(reverse_text("Kurta"))
```

??? success "Answer"

    | Turn | `stack` | `backwards` | Printed |
    | :-: | :-: | :-: | :-: |
    | Start | `['S', 'T', 'A', 'C', 'K']` | `''` |  |
    | 1 | `['S', 'T', 'A', 'C']` | `'K'` |  |
    | 2 | `['S', 'T', 'A']` | `'KC'` |  |
    | 3 | `['S', 'T']` | `'KCA'` |  |
    | 4 | `['S']` | `'KCAT'` |  |
    | 5 | `[]` | `'KCATS'` |  |

    ```text title="Output"
    KCATS
    atruK
    ```

### 4. Matching parentheses

*Traced: the `for` loop, in the second call, `brackets_match("(2+3))")`.*

```python linenums="1"
def brackets_match(expression):
    stack = []
    for ch in expression:
        if ch == "(":
            stack.append(ch)     # push every (
            print(ch, "push", stack)
        elif ch == ")":
            if len(stack) == 0:  # no ( to match
                print(ch, "nothing to pop")
                return False     # stop at once
            stack.pop()          # pop its (
            print(ch, "pop ", stack)
    return len(stack) == 0       # True if none left

print(brackets_match("((2+3)*(4/2))+2"))
print(brackets_match("(2+3))"))
```

??? success "Answer"

    | Turn | `ch` | `stack` | Printed |
    | :-: | :-: | :-: | :-: |
    | Start |  | `[]` |  |
    | 1 | `'('` | `['(']` | `( push ['(']` |
    | 2 | `'2'` | `['(']` |  |
    | 3 | `'+'` | `['(']` |  |
    | 4 | `'3'` | `['(']` |  |
    | 5 | `')'` | `[]` | `) pop  []` |
    | 6 | `')'` | `[]` | `) nothing to pop` |

    ```text title="Output"
    ( push ['(']
    ( push ['(', '(']
    ) pop  ['(']
    ( push ['(', '(']
    ) pop  ['(']
    ) pop  []
    True
    ( push ['(']
    ) pop  []
    ) nothing to pop
    False
    ```

### 5. The push loop of Q29, the largest odd number

*Traced: the `for` loop that reads the six numbers (the book typed 12, 7, 25, 8, 19 and 3; its pops are traced in print, in Table 7.15).*

```python linenums="1"
odd = []
for count in range(6):   # six numbers
    n = int(input("Number: "))
    if n % 2 == 1:       # odd?
        odd.append(n)    # push it
print("Stack:", odd)
if len(odd) == 0:        # none typed
    print("No odd number")
else:
    largest = odd.pop()  # the first pop
    while odd:           # pop the rest
        n = odd.pop()
        if n > largest:  # a larger one?
            largest = n
    print("Largest odd number:", largest)
```

??? success "Answer"

    | Turn | `count` | `n` | `n % 2 == 1` | `odd` | Printed |
    | :-: | :-: | :-: | :-: | :-: | :-: |
    | Start |  |  |  | `[]` |  |
    | 1 | `0` | `12` | `False` | `[]` |  |
    | 2 | `1` | `7` | `True` | `[7]` |  |
    | 3 | `2` | `25` | `True` | `[7, 25]` |  |
    | 4 | `3` | `8` | `False` | `[7, 25]` |  |
    | 5 | `4` | `19` | `True` | `[7, 25, 19]` |  |
    | 6 | `5` | `3` | `True` | `[7, 25, 19, 3]` |  |

    ```text title="Output"
    Number: 12
    Number: 7
    Number: 25
    Number: 8
    Number: 19
    Number: 3
    Stack: [7, 25, 19, 3]
    Largest odd number: 25
    ```

**Where the right values come from.** Every table was made when this page was built, by running the program with Python's line tracing, and worked out a second time by a few lines of Python written for it; the two had to agree, so the page can never disagree with Python.

---

*Every output on this page was made by running Python 3.12.0.*
