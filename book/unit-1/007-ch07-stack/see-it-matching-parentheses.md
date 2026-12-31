# See it: matching parentheses

*Chapter 7 · See it, section 7.5. Run `brackets_match()` of section 7.5 a character at a time, on the book's expressions or one you type, and watch the stack and the step of Figure 7.5 that each character takes; tested against the printed program on 205 expressions*

Choose an expression, or type your own and press **Use it**. Then press **Next character**. The character just read is lit; under it are the stack, what the program has printed so far, and Figure 7.5 with that character's steps in orange.

**Before each press, say which way the character will go:** pushed, popped, passed over, or the end of the run.

<div class="ch03-lab" markdown="0">
<p><label>Expression: <select id="s75-expr"></select></label> <label>or type one: <input id="s75-own" class="c07-own" size="18" maxlength="30"></label><button type="button" id="s75-use">Use it</button></p>
<p><button type="button" id="s75-next">Next character ▶</button><button type="button" id="s75-reset">Start again</button></p>
<div id="s75-chars"></div>
<p id="s75-say" class="ch03-step"></p>
<div class="c07-two"><div id="s75-stack"></div><div id="s75-screen"></div></div>
</div>

<div class="c07-pic" id="s75-pic-start" markdown="1">

![Figure 7.5 with the path of start in orange](../../assets/images/ch07/c07-brackets-path-start.png){ width="720" }

*Figure 7.5: the start: steps 1 and 2 make the empty stack.*

</div>

<div class="c07-pic" id="s75-pic-open" markdown="1">

![Figure 7.5 with the path of open in orange](../../assets/images/ch07/c07-brackets-path-open.png){ width="720" }

*Figure 7.5: a `(`: steps 3, 4 and 5 push it, then back to step 3.*

</div>

<div class="c07-pic" id="s75-pic-other" markdown="1">

![Figure 7.5 with the path of other in orange](../../assets/images/ch07/c07-brackets-path-other.png){ width="720" }

*Figure 7.5: any other character: steps 3, 4 and 6, then back to step 3.*

</div>

<div class="c07-pic" id="s75-pic-close" markdown="1">

![Figure 7.5 with the path of close in orange](../../assets/images/ch07/c07-brackets-path-close.png){ width="720" }

*Figure 7.5: a `)` with a `(` to match: steps 3, 4, 6, 7 and 9 pop it, then back to step 3.*

</div>

<div class="c07-pic" id="s75-pic-empty" markdown="1">

![Figure 7.5 with the path of empty in orange](../../assets/images/ch07/c07-brackets-path-empty.png){ width="720" }

*Figure 7.5: a `)` on an empty stack: steps 3, 4, 6, 7 and 8 return False at once.*

</div>

<div class="c07-pic" id="s75-pic-end" markdown="1">

![Figure 7.5 with the path of end in orange](../../assets/images/ch07/c07-brackets-path-end.png){ width="720" }

*Figure 7.5: no character left: steps 3, 10 and 11 return True if the stack is empty.*

</div>

<script id="s75-data" type="application/json">{"presets": [{"expr": "((2+3)*(4/2))+2", "steps": [{"case": "start", "at": -1, "stack": [], "screen": ""}, {"case": "open", "at": 0, "stack": ["("], "screen": "( push ['(']"}, {"case": "open", "at": 1, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']"}, {"case": "other", "at": 2, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']"}, {"case": "other", "at": 3, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']"}, {"case": "other", "at": 4, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']"}, {"case": "close", "at": 5, "stack": ["("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']"}, {"case": "other", "at": 6, "stack": ["("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']"}, {"case": "open", "at": 7, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']"}, {"case": "other", "at": 8, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']"}, {"case": "other", "at": 9, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']"}, {"case": "other", "at": 10, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']"}, {"case": "close", "at": 11, "stack": ["("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']\n) pop  ['(']"}, {"case": "close", "at": 12, "stack": [], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']\n) pop  ['(']\n) pop  []"}, {"case": "other", "at": 13, "stack": [], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']\n) pop  ['(']\n) pop  []"}, {"case": "other", "at": 14, "stack": [], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']\n) pop  ['(']\n) pop  []"}, {"case": "end", "at": 15, "stack": [], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\n( push ['(', '(']\n) pop  ['(']\n) pop  []\nTrue", "result": true}]}, {"expr": "(2+3))", "steps": [{"case": "start", "at": -1, "stack": [], "screen": ""}, {"case": "open", "at": 0, "stack": ["("], "screen": "( push ['(']"}, {"case": "other", "at": 1, "stack": ["("], "screen": "( push ['(']"}, {"case": "other", "at": 2, "stack": ["("], "screen": "( push ['(']"}, {"case": "other", "at": 3, "stack": ["("], "screen": "( push ['(']"}, {"case": "close", "at": 4, "stack": [], "screen": "( push ['(']\n) pop  []"}, {"case": "empty", "at": 5, "stack": [], "screen": "( push ['(']\n) pop  []\n) nothing to pop\nFalse", "result": false}]}, {"expr": "(()", "steps": [{"case": "start", "at": -1, "stack": [], "screen": ""}, {"case": "open", "at": 0, "stack": ["("], "screen": "( push ['(']"}, {"case": "open", "at": 1, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']"}, {"case": "close", "at": 2, "stack": ["("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']"}, {"case": "end", "at": 3, "stack": ["("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\nFalse", "result": false}]}, {"expr": ")(", "steps": [{"case": "start", "at": -1, "stack": [], "screen": ""}, {"case": "empty", "at": 0, "stack": [], "screen": ") nothing to pop\nFalse", "result": false}]}, {"expr": "(a(b)", "steps": [{"case": "start", "at": -1, "stack": [], "screen": ""}, {"case": "open", "at": 0, "stack": ["("], "screen": "( push ['(']"}, {"case": "other", "at": 1, "stack": ["("], "screen": "( push ['(']"}, {"case": "open", "at": 2, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']"}, {"case": "other", "at": 3, "stack": ["(", "("], "screen": "( push ['(']\n( push ['(', '(']"}, {"case": "close", "at": 4, "stack": ["("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']"}, {"case": "end", "at": 5, "stack": ["("], "screen": "( push ['(']\n( push ['(', '(']\n) pop  ['(']\nFalse", "result": false}]}]}</script>
<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse(document.getElementById("s75-data").textContent); Ch07.bracketsPage(d); });</script>

## Things to try

1. `((2+3)*(4/2))+2`: how many `(` are on the stack at most? (The height graph of [Online for 7.5](more-7-5-the-papers-programs.md) draws it.)
2. `(2+3))`: which character ends the run, and at which step?
3. `(()` and `)(`: both give `False`. Which one ends at step 8, and which at step 10?
4. Type an expression of your own that has as many `(` as `)` but still gives `False`.

*Back to [Online for 7.5](more-7-5-the-papers-programs.md).*

---

*Every output on this page was made by running Python 3.12.0.*
