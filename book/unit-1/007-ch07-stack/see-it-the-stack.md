# See it: the stack

*Chapter 7 · See it, sections 7.2 and 7.3. Push, pop and peek with buttons and watch the stack, the Python list and the height of the stack change; every result is the one Python gives, and the page was tested against Python on 300 runs of presses*

The stack is drawn **standing up**, as in Figure 7.2: index 0 at the bottom, `[-1]` at the top. Beside it is the same stack as Python prints it. Under each press you see the line of Python it stands for and what that line gives.

**Before each press, say what will happen:** what the line gives, and what the stack looks like after it. Then press and check.

<div class="ch03-lab" markdown="0">
<p><label>Push: <select id="s07-amount"></select></label> <label>or type a number: <input id="s07-own" class="c07-own" size="7" maxlength="6" inputmode="numeric"></label></p>
<p><button type="button" id="s07-push">push</button><button type="button" id="s07-pop">pop</button><button type="button" id="s07-peek">peek</button><button type="button" id="s07-empty">is it empty?</button><button type="button" id="s07-size">size</button><button type="button" id="s07-reset">Start again</button></p>
<p><label>pop takes: <select id="s07-mode"><option value="top">the top: stack.pop()</option><option value="bottom">the bottom: stack.pop(0)</option></select></label></p>
<div class="c07-two"><div id="s07-stack"></div><div><div id="s07-list"></div><div id="s07-said"></div></div></div>
<p class="ch03-cap">The height of the stack after each press</p>
<div id="s07-graph"></div>
<p class="ch03-cap">Every press so far</p>
<div id="s07-log"></div>
</div>

<script id="s07-data" type="application/json">{"amounts": [2400, 3100, 1800, 2750, 900, 1500], "room": 10}</script>
<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse(document.getElementById("s07-data").textContent); Ch07.stackPage(d); });</script>

## Things to try

1. Push 2400, 3100 and 1800, then pop three times. In what order do they come off? Pop once more: that is **underflow**, and Python stops with `IndexError`.
2. Peek, then pop. Both give the same item; only one takes it off. Watch the height graph: the peek leaves the line level.
3. Push three amounts, switch **pop takes** to `pop(0)`, and pop. The item pushed **first** comes out, and every other item moves down one place: the list is now a **queue**, not a stack.
4. Ask **is it empty?** and **size** at any time: they only look, and the stack does not change.

*The picture has room for ten items; a Python list would go on growing (section 7.2, overflow).*

*Back to [Online for 7.2](more-7-2-the-operations.md) or [7.3](more-7-3-a-stack-with-a-list.md).*

---

*Every output on this page was made by running Python 3.12.0.*
