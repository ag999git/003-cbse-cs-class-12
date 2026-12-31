---
robots: noindex
---

# Chapter 7: Stack: flashcards

*Chapter 7 · Practise and revise. The words and the table are the book's own, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 7; the memory lines are new.*

22 cards: the 10 new words, the 6 operations of a stack kept in a list (Table 7.4), and 6 memory lines, each one short sentence to carry into the paper. Click a card to turn it over. Say the answer aloud first, then check. Download the same cards for Anki or Quizlet: [ch07.csv](../../flashcards/ch07.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Data structure</div><div class="b">a way of keeping data together so that a program can use it well: a list, a dictionary, a stack. (7.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">LIFO <small>(last in, first out)</small></div><div class="b">the rule of a stack: the item added last is the first to come out. (7.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Linear</div><div class="b">a data structure whose items stand in one line, one after another. (7.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Overflow</div><div class="b">a push on a stack that is full: there is no room. (7.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Peek</div><div class="b">give the top item without taking it off. (7.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Pop</div><div class="b">take the top item off the stack and give it back. (7.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Push</div><div class="b">put an item on the top of the stack. (7.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Stack</div><div class="b">a linear data structure in which items are added and removed at one end only. (7.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Top</div><div class="b">the end of a stack where items are added and removed; the item there is the top item. (7.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Underflow</div><div class="b">a pop or a peek on an empty stack: there is nothing to give. (7.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Push <code>x</code> (with a list)</div><div class="b"><code>stack.append(x)</code>: <code>None</code>; <code>x</code> is the new top (7.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Pop (with a list)</div><div class="b"><code>stack.pop()</code>: the top item, which is taken off (<code>IndexError</code> on <code>[]</code>) (7.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Peek (with a list)</div><div class="b"><code>stack[-1]</code>: the top item, which stays (<code>IndexError</code> on <code>[]</code>) (7.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Is it empty? (with a list)</div><div class="b"><code>len(stack) == 0</code>: <code>True</code> or <code>False</code> (7.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Size (with a list)</div><div class="b"><code>len(stack)</code>: the number of items (7.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Display from the top (with a list)</div><div class="b"><code>stack[::-1]</code>: a new list, top first; <code>stack</code> is not changed (7.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Memory line: before a pop or a peek?</div><div class="b">Test, then pop: <code>len(stack) == 0</code> first, or the empty list stops the program with <code>IndexError</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Memory line: where does "Stack Empty" go?</div><div class="b">After the loop, once: at the level of <code>while</code>, not inside it.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Memory line: one end or two?</div><div class="b">One end, a stack: <code>append()</code> with <code>pop()</code>. Two ends, a queue: <code>append()</code> with <code>pop(0)</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Memory line: <code>S = S.append(x)</code>?</div><div class="b">It loses the stack: <code>append()</code> gives <code>None</code>, and <code>S</code> becomes <code>None</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Memory line: show it without deleting?</div><div class="b">Read a copy from the top: <code>for item in stack[::-1]:</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Memory line: brackets?</div><div class="b"><code>(</code> pushes, <code>)</code> pops one; a <code>)</code> with nothing to pop, or a <code>(</code> left at the end, means they do not match.</div></div>
</div>

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 7.
