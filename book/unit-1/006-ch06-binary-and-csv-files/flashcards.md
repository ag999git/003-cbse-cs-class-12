---
robots: noindex
---

# Chapter 6: Binary files and CSV files: flashcards

*Chapter 6 · Practise and revise. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.*

24 cards: the 18 new words, then the six binary modes. Click a card to turn it over. Say the meaning aloud first, then check. For each mode, also say a task it is the right mode for. Download the same cards for Anki or Quizlet: [ch06.csv](../../flashcards/ch06.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Append</div><div class="b">add records at the end of a file, with <code>ab</code>; the records already in it stay. (6.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Binary mode</div><div class="b">a mode with <code>b</code>, such as <code>rb</code> or <code>wb</code>: the file is read and written as bytes, not as characters. (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Create</div><div class="b">make a new file of records, with <code>wb</code>; a file of that name that was there is emptied first. (6.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Delimiter</div><div class="b">the character between the fields: in a CSV file, the comma. (6.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>EOFError</code></div><div class="b">the error <code>load()</code> raises when no object is left to read (EOF: end of file). (6.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Field</div><div class="b">one value of a row, such as the item of an order. (6.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Flag</div><div class="b">a variable, such as <code>found</code>, that starts <code>False</code> and becomes <code>True</code> when something happens; tested after the loop. (6.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Header row</div><div class="b">the first row, with the names of the columns, such as <code>order_id,item,qty,amount</code>. (6.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">In place</div><div class="b">written over the old bytes, at the same place in the file. (6.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>next(reader)</code></div><div class="b">takes the next row from the reader; used once before the loop, it skips the header row. (6.7)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>pickle</code> module</div><div class="b">Python's module that pickles and unpickles; <code>import pickle</code> comes before its use. (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Pickling <small>(serialization)</small></div><div class="b">turning a Python object, such as a list, into a stream of bytes that can be written to a file. (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Reader object</div><div class="b">what <code>csv.reader(f)</code> gives; a loop over it gives the rows of <code>f</code>, one list each. (6.7)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Record</div><div class="b">the data of one thing, kept together: here one customer, as the list <code>[cust_id, name, points]</code>. (6.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Search</div><div class="b">read every record and work only on those that pass a test, such as "points above 100". (6.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Unpickling <small>(deserialization)</small></div><div class="b">turning those bytes back into a Python object equal to the first. (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Update</div><div class="b">to change a record that is already in a file, keeping the others as they are. (6.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Writer object</div><div class="b">what <code>csv.writer(f)</code> gives; its <code>writerow()</code> and <code>writerows()</code> write rows to the file <code>f</code>. (6.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>rb</code></div><div class="b">like <code>r</code>; reads only; if the file is not there: <code>FileNotFoundError</code>; the pointer starts at the start (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>wb</code></div><div class="b">like <code>w</code>; writes only; empties a file that is there; if the file is not there: makes it; the pointer starts at the start (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>ab</code></div><div class="b">like <code>a</code>; writes only, at the end; keeps the records; if the file is not there: makes it; the pointer starts at the end (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>rb+</code></div><div class="b">like <code>r+</code>; reads and writes; keeps the records; if the file is not there: <code>FileNotFoundError</code>; the pointer starts at the start (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>wb+</code></div><div class="b">like <code>w+</code>; writes and reads; empties the file; if the file is not there: makes it; the pointer starts at the start (6.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>ab+</code></div><div class="b">like <code>a+</code>; reads, and writes at the end; if the file is not there: makes it; the pointer starts at the end (6.1)</div></div>
</div>

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.
