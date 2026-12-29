---
robots: noindex
---

# Chapter 4: Exception handling: flashcards

*Chapter 4 · Practise and revise. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 4.*

Click a card to turn it over. Say the meaning aloud first, then check. For each exception, also say a line that raises it. Download the same cards for Anki or Quizlet: [ch04.csv](../../flashcards/ch04.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Catch (handle) an exception</div><div class="b">receive a thrown exception in an <code>except</code> block and do something sensible, so that the program goes on. (4.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>else</code> block <small>(of a <code>try</code> statement)</small></div><div class="b">the lines that run only when no line of the <code>try</code> block failed. (4.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>EOFError</code> <small>(a built-in exception)</small></div><div class="b">raised when <code>input()</code> finds the end of the input, with nothing to read (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>except</code> block <small>(a <b>handler</b>)</small></div><div class="b">the lines that run when the <code>try</code> block throws the exception named after <code>except</code>. (4.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exception</div><div class="b">a run-time error: Python's signal that a line could not be carried out. (4.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exception handling</div><div class="b">writing the code that catches the exceptions a program can meet. (4.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>FileNotFoundError</code> <small>(a built-in exception)</small></div><div class="b">raised when a file that is opened for reading is not there (a kind of <code>OSError</code>) (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>finally</code> block</div><div class="b">the lines that run at the end of the <code>try</code> statement in every case: with an error, without one, when no <code>except</code> matches it, and even after <code>return</code>. (4.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>ImportError</code> <small>(a built-in exception)</small></div><div class="b">raised when a module, or a name in it, cannot be imported (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>IndentationError</code> <small>(a built-in exception)</small></div><div class="b">raised when a block is not indented as it should be (a kind of <code>SyntaxError</code>) (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>IndexError</code> <small>(a built-in exception)</small></div><div class="b">raised when a position is outside a list, tuple or string (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>IOError</code> <small>(a built-in exception)</small></div><div class="b">raised when a file cannot be read or written; Python 3 calls it <code>OSError</code> (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>KeyboardInterrupt</code> <small>(a built-in exception)</small></div><div class="b">raised when the user stops a running program with Ctrl+C (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>KeyError</code> <small>(a built-in exception)</small></div><div class="b">raised when a key is not in a dictionary (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>NameError</code> <small>(a built-in exception)</small></div><div class="b">raised when a name has no value yet, or is misspelt (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>OverflowError</code> <small>(a built-in exception)</small></div><div class="b">raised when a decimal result is too large to be stored (a whole number never is: <code>2 ** 10000</code>, 3011 digits, is printed in full) (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>SyntaxError</code> <small>(a built-in exception)</small></div><div class="b">raised when the code breaks a rule of Python (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Throw (raise) an exception</div><div class="b">what Python does at a line that fails: it stops the line and sends out an exception that names what went wrong. (4.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>try</code> block</div><div class="b">the lines that may throw an exception, written under <code>try:</code>. (4.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>TypeError</code> <small>(a built-in exception)</small></div><div class="b">raised when a value of the wrong type is used (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>ValueError</code> <small>(a built-in exception)</small></div><div class="b">raised when the type is right, but the value is not (4.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>ZeroDivisionError</code> <small>(a built-in exception)</small></div><div class="b">raised when a number is divided by 0 (with <code>/</code>, <code>//</code> or <code>%</code>) (4.2)</div></div>
</div>

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 4.
