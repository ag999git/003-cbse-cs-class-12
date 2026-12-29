---
robots: noindex
---

# Chapter 5: Files and text files: flashcards

*Chapter 5 · Practise and revise. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.*

28 cards: the 22 new words, then the six modes. Click a card to turn it over. Say the meaning aloud first, then check. For each mode, also say a task it is the right mode for. Download the same cards for Anki or Quizlet: [ch05.csv](../../flashcards/ch05.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Absolute path</div><div class="b">a path from the drive, the top of the tree: it finds the file from any folder. (5.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Append</div><div class="b">to add at the end, after what is already there, as <code>a</code> and <code>a+</code> do. (5.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Binary file</div><div class="b">a file of bytes in a form that only a program understands, such as a photo, a song or Python data saved by <code>pickle</code> (Chapter 6). (5.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Buffer</div><div class="b">a part of memory where written data waits before it is sent to the disk, a block at a time. (5.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">CSV file</div><div class="b">a text file whose lines are rows of values split by commas: comma-separated values (Chapter 6). (5.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">End of the file</div><div class="b">the place after the last character. A read there finds nothing and gives an empty result. (5.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>endswith(s)</code></div><div class="b">gives <code>True</code> if the string ends with <code>s</code>. Both tell capital letters from small ones. (5.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">File</div><div class="b">a named collection of data kept on a disk, a pen drive or a phone's storage. It stays after the program and the computer stop. (5.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">File object</div><div class="b">what <code>open()</code> gives: the program's handle on the open file. Its methods read, write and close the file. (5.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">File pointer</div><div class="b">the place in an open file where the next read or write starts. Every read moves it on. (5.7)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Line end <small>(<code>\n</code>)</small></div><div class="b">the character that ends each line of a text file. It is part of the line, and reading keeps it. (5.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Mode</div><div class="b">a short string given to <code>open()</code> that says what the program will do with the file: read it, write it, or add to it. (5.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Offset</div><div class="b">a distance in bytes, counted from a starting point: the start of the file, the pointer, or the end. (5.7)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Parent folder <small>(<code>..</code>)</small></div><div class="b">the folder one level up. (5.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Path</div><div class="b">the folders that lead to a file, then its name, split by <code>\</code> on Windows (and by <code>/</code> on Colab and Linux). (5.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Relative path</div><div class="b">a path from the <b>working folder</b>, the folder the program is run from: it is shorter, and it works only from there. (5.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>startswith(s)</code></div><div class="b">a string method that gives <code>True</code> if the string begins with <code>s</code>: <code>"ERROR: late".startswith("ERROR")</code> is <code>True</code>. (5.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Text file</div><div class="b">a file of characters, in lines. Each line but perhaps the last ends with a line end, <code>\n</code>. A person can read it in any text editor. (5.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>with</code> statement</div><div class="b">a statement that opens a file for the block under it and closes it when the block ends. (5.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Write over</div><div class="b">to put new characters in the place of old ones, as <code>r+</code> does at the start of a file. (5.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>write(string)</code></div><div class="b">writes one string at the pointer and gives the number of characters written. (5.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f"><code>writelines(list)</code></div><div class="b">writes every string of a list, one after another, and gives <code>None</code>. (5.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>r</code></div><div class="b">the file must exist? yes: else <code>FileNotFoundError</code>; its contents: kept; the pointer starts at the start; reads: yes; writes: no (5.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>r+</code></div><div class="b">the file must exist? yes: else <code>FileNotFoundError</code>; its contents: kept; writing replaces from the pointer; the pointer starts at the start; reads: yes; writes: yes (5.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>w</code></div><div class="b">the file must exist? no: it is made; its contents: emptied; the pointer starts at the start; reads: no; writes: yes (5.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>w+</code></div><div class="b">the file must exist? no: it is made; its contents: emptied; the pointer starts at the start; reads: yes; writes: yes (5.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>a</code></div><div class="b">the file must exist? no: it is made; its contents: kept; the pointer starts at the end; reads: no; writes: yes, at the end (5.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">mode <code>a+</code></div><div class="b">the file must exist? no: it is made; its contents: kept; the pointer starts at the end; reads: yes; writes: yes, at the end (5.4)</div></div>
</div>

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.
