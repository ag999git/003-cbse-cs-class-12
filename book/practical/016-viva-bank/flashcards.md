---
robots: noindex
---

# The viva bank: flashcards

*Chapter 16 · 214 cards. The first 67 are the book's own, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 16; the other 147 are those of [the viva bank](viva-bank.md).*

Click a card to turn it over. Say the answer aloud first, then check. Download the same cards for Anki or Quizlet: [ch16.csv](../../flashcards/ch16.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}.fc small{color:#8a4a1c}</style>

## The book's questions on your file and project (16.1)

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Explain your program, line by line.</div><div class="b">Say what each part does, not only what it is: "Line 14 tests <code>code in items</code> first, so a code that is not there gives a message, not a <code>KeyError</code>."</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens if the user types 0, a negative number, or a word?</div><div class="b">Run it in your head before the examination. A word in <code>int(input())</code> raises a <code>ValueError</code>; say whether your program catches it with <code>try</code> and <code>except</code> (Chapter 4), and if not, how you would.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why did you open this file in <code>a</code> and not in <code>w</code>?</div><div class="b"><code>w</code> empties the file before the first line is written; <code>a</code> adds at the end and keeps what is there.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why did you choose a text, a binary or a CSV file?</div><div class="b">Text for lines of words; binary with <code>pickle</code> for Python records such as lists and dictionaries; CSV for rows that a spreadsheet can open too (Chapter 6, section 6.8).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Push 10, push 20, pop, push 30. What is on your stack, from the top?</div><div class="b">30, then 10: the pop took 20, the last one pushed.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What was in the table before your <code>UPDATE</code>, and after it?</div><div class="b">Show the <code>SELECT *</code> before and after, as your file does; say which rows the <code>WHERE</code> matched.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why does your connectivity program call <code>commit()</code>?</div><div class="b">Without it, an <code>INSERT</code>, <code>UPDATE</code> or <code>DELETE</code> is not kept: the change is lost when the connection closes.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why is your password not printed in the program?</div><div class="b">A printed password can be read by anyone; the file shows <code>your_password</code> in its place.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does your project do, in one sentence?</div><div class="b">For the project of Chapter 15: "It keeps every line of the store's orders in a CSV file and prints an invoice that adds the GST of each category."</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which part of the project did you write yourself?</div><div class="b">Name it, and be ready to explain every line of it; also say what the others wrote.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What would you add to your project with more time?</div><div class="b">One real improvement, such as changing or deleting a line, or keeping the date of each order.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Did you use code or ideas from a book or a website?</div><div class="b">Say where, as your report does: giving credit is honest; presenting it as your own is plagiarism.</div></div>
</div>

## The book's questions on Python (16.2)

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is the difference between a mutable and an immutable type?</div><div class="b">A mutable object can be changed in place, such as a list or a dictionary; an immutable one cannot, such as a string, a tuple or a number.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>"STACK"[::-1]</code> give?</div><div class="b"><code>'KCATS'</code>: a step of −1 walks the string from the end.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do <code>7 // 2</code> and <code>-7 // 2</code> give?</div><div class="b"><code>3</code> and <code>-4</code>: <code>//</code> rounds down, towards minus infinity, not towards 0.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How are <code>=</code> and <code>==</code> different?</div><div class="b"><code>=</code> gives a name a value; <code>==</code> compares two values and gives <code>True</code> or <code>False</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which values can be the keys of a dictionary?</div><div class="b">Values of an immutable type, each key once: a string, a number or a tuple, never a list.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>randint(1, 6)</code> different from <code>randrange(1, 6)</code>?</div><div class="b"><code>randint(1, 6)</code> can give 6; <code>randrange(1, 6)</code> stops before 6, so it gives 1 to 5.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why do we write functions?</div><div class="b">To write a task once and use it many times, to test each part by itself, and to make a long program easy to read.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is the difference between a parameter and an argument?</div><div class="b">A parameter is the name in the <code>def</code> line; an argument is the value given in the call.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a default parameter, and where must it stand?</div><div class="b">A parameter with a value in the <code>def</code> line, used when the call gives none. Default parameters come after all the others: <code>def bill(amount, rate=5):</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does a function give back if it has no <code>return</code>?</div><div class="b"><code>None</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a local variable different from a global one?</div><div class="b">A local variable is made inside a function and exists only while it runs; a global one is made outside every function. To change a global inside a function, write <code>global</code> before it.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">When does the body of a function run?</div><div class="b">Only when the function is called; the <code>def</code> line only makes the function.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a syntax error different from an exception?</div><div class="b">A syntax error stops the program before it starts; an exception happens while it runs, and can be caught with <code>try</code> and <code>except</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Name three built-in exceptions.</div><div class="b"><code>ValueError</code> (<code>int("abc")</code>), <code>ZeroDivisionError</code> (<code>5 / 0</code>) and <code>FileNotFoundError</code> (opening a file that is not there); also <code>IndexError</code>, <code>KeyError</code>, <code>NameError</code>, <code>TypeError</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">When do <code>else</code> and <code>finally</code> run?</div><div class="b"><code>else</code> runs only if the <code>try</code> block raised no exception; <code>finally</code> runs always, after everything else.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a text file different from a binary file?</div><div class="b">A text file holds characters that any editor can show; a binary file holds bytes, such as Python objects written by <code>pickle</code>, which only a program can read.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is the difference between a relative and an absolute path?</div><div class="b">An absolute path starts from the drive, such as <code>C:\Store\Stock.txt</code>; a relative path starts from the folder the program runs in, such as <code>Stock.txt</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why do we open files with <code>with</code>?</div><div class="b"><code>with</code> closes the file by itself at the end of the block, even if an error happens inside it.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How are <code>read()</code>, <code>readline()</code> and <code>readlines()</code> different?</div><div class="b"><code>read()</code> gives the whole file as one string; <code>readline()</code> one line; <code>readlines()</code> a list of all the lines.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do <code>seek()</code> and <code>tell()</code> do?</div><div class="b"><code>tell()</code> gives the position of the file pointer in bytes; <code>seek(n)</code> moves it to byte <code>n</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do <code>dump()</code> and <code>load()</code> do?</div><div class="b"><code>pickle.dump()</code> writes a Python object to a binary file; <code>pickle.load()</code> reads one back, and raises <code>EOFError</code> at the end of the file.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why is a CSV file opened with <code>newline=""</code>?</div><div class="b">So that the <code>csv</code> module writes the line ends itself; without it, Windows shows a blank line after every row.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>writerow()</code> different from <code>writerows()</code>?</div><div class="b"><code>writerow()</code> writes one row from a list; <code>writerows()</code> writes many rows from a list of lists.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a stack?</div><div class="b">A data structure in which items are added and taken away at one end only, the top: last in, first out (LIFO).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is underflow?</div><div class="b">A pop from an empty stack. With a list, <code>pop()</code> on an empty list raises <code>IndexError</code>, so test <code>len(stack) == 0</code> first.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why does our stack push and pop at the end of the list?</div><div class="b"><code>append()</code> and <code>pop()</code> work at the end, so the end of the list is the top of the stack.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Give two uses of a stack.</div><div class="b">The Back button of an app or a browser, Undo in an editor, reversing a string, and checking that brackets match.</div></div>
</div>

## The book's questions on networks (16.3)

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What was ARPANET?</div><div class="b">The Advanced Research Projects Agency Network: the first large network of computers, begun in the USA in 1969. NSFNET (1986) joined universities, and TCP/IP joined such networks into one, the Internet.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is bandwidth different from the data transfer rate?</div><div class="b">Bandwidth is the range of frequencies a medium can carry, in hertz; the data transfer rate is the number of bits sent in one second, in bits per second.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How long is an IPv4 address?</div><div class="b">32 bits: four numbers from 0 to 255, such as <code>192.168.1.5</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is circuit switching different from packet switching?</div><div class="b">In circuit switching one path is reserved before the communication starts; in packet switching the data is cut into packets, which may take different routes.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a hub different from a switch?</div><div class="b">Both join the computers of a LAN; a hub sends data to all of them, a switch only to the computer it is meant for.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do a repeater, a router and a gateway do?</div><div class="b">A repeater makes a weak signal strong again; a router joins different networks and chooses the way for each packet; a gateway is the entry and exit point of a network.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does a modem do?</div><div class="b">It changes digital signals to analog and back (modulator–demodulator).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Name the four types of network by size.</div><div class="b">PAN (one person, about 10 metres), LAN (one building or campus), MAN (a city), WAN (a country or the world).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a star topology, and one advantage of it?</div><div class="b">Every device has its own cable to a central device, a switch or a hub; if one cable fails, only that device is cut off.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is HTTPS different from HTTP?</div><div class="b">Both bring web pages from the web server to the browser; HTTPS encrypts the data on the way.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How are SMTP and POP3 different?</div><div class="b">SMTP sends e-mail; POP3 fetches it from the mail server to your computer.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do TELNET and VoIP do?</div><div class="b">TELNET lets you log in to a far-away computer and work on it; VoIP carries phone calls over the Internet.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a URL, and what is a domain name?</div><div class="b">A URL is the unique address of a page or file on the web; a domain name is the name of a website, such as <code>example.com</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is HTML different from XML?</div><div class="b">HTML is the language in which web pages are written, to show them; XML is a language to store and transport data.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a web server different from a web browser?</div><div class="b">The web server stores web pages and sends them; the browser asks for them and shows them. Web hosting is the service that keeps a website on such servers.</div></div>
</div>

## The book's questions on databases and SQL (16.4)

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What are the degree and the cardinality of a table?</div><div class="b">The degree is the number of attributes (columns); the cardinality is the number of tuples (rows).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What are the candidate, primary and alternate keys?</div><div class="b">A candidate key can identify every row: never repeated, never NULL. The primary key is the candidate key chosen; the other candidate keys are alternate keys.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a foreign key?</div><div class="b">An attribute whose values are taken from the primary key of another table.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How are DDL and DML different?</div><div class="b">DDL commands make or change the design of a table (<code>CREATE</code>, <code>ALTER</code>, <code>DROP</code>); DML commands work with the data in it (<code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code>, <code>SELECT</code>).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>CHAR</code> different from <code>VARCHAR</code>?</div><div class="b"><code>CHAR(n)</code> always keeps n characters, filling a short value with spaces; <code>VARCHAR(n)</code> keeps only the characters given, at most n.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>DELETE</code> different from <code>DROP TABLE</code>?</div><div class="b"><code>DELETE</code> removes rows and keeps the table; <code>DROP TABLE</code> removes the table itself, with all its rows.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>WHERE</code> different from <code>HAVING</code>?</div><div class="b"><code>WHERE</code> chooses rows before the groups are made; <code>HAVING</code> chooses groups after <code>GROUP BY</code>, and may use aggregate functions.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why do we write <code>IS NULL</code> and not <code>= NULL</code>?</div><div class="b">NULL is not a value that can be compared: <code>= NULL</code> is never true, so it finds no row.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which rows does <code>COUNT(Phone)</code> leave out?</div><div class="b">The rows whose <code>Phone</code> is NULL. <code>COUNT(*)</code> counts every row.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Two tables have 4 and 3 rows, and 3 and 2 columns. What is their cartesian product?</div><div class="b">4 × 3 = 12 rows and 3 + 2 = 5 columns: every row of one with every row of the other.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is an equi-join different from a natural join?</div><div class="b">An equi-join keeps the rows whose common column is equal, and shows that column twice; a natural join shows it once.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>fetchone()</code> different from <code>fetchall()</code>?</div><div class="b"><code>fetchone()</code> gives the next row as a tuple (or <code>None</code>); <code>fetchall()</code> gives all the remaining rows as a list of tuples. <code>rowcount</code> gives the number of rows a query gave or changed.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why use <code>%s</code> in a query, and not join the strings?</div><div class="b">The connector puts each value in safely, with the right quotes; it also keeps a user's input from changing the query.</div></div>
</div>

## Chapter 1: Python revision 1

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a token? Name its kinds.</div><div class="b">The smallest unit of a program that Python understands. The kinds are keywords, identifiers, literals, operators and punctuators.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Is <code>print</code> a keyword of Python?</div><div class="b">No. It is the name of a built-in function. Keywords are words such as <code>if</code>, <code>for</code>, <code>True</code> and <code>None</code>, which cannot be used as names.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which of these are valid names: <code>total_1</code>, <code>1total</code>, <code>my-name</code>?</div><div class="b">Only <code>total_1</code>. A name cannot start with a digit, and <code>-</code> is the minus operator, not a letter.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What type of value does <code>input()</code> give?</div><div class="b">Always a string, even when the user types digits. To use it as a number, convert it with <code>int()</code> or <code>float()</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do <code>int("12") + 3</code> and <code>"12" + "3"</code> give?</div><div class="b"><code>15</code> and <code>"123"</code>: the first adds two numbers, the second joins two strings.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>2 <b> 3 </b> 2</code> give, and why?</div><div class="b"><code>512</code>. The power operator works from right to left, so <code>3 <b> 2</code> is worked out first, and <code>2 </b> 9</code> is 512.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do <code>7 / 2</code> and <code>10 % 3</code> give?</div><div class="b"><code>3.5</code> and <code>1</code>. <code>/</code> always gives a float; <code>%</code> gives the remainder, which is why <code>n % 2 == 0</code> tests for an even number.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why does <code>x != 0 and 10 / x &gt; 1</code> never divide by zero?</div><div class="b">Because <code>and</code> stops at the first false part. When <code>x</code> is 0, <code>x != 0</code> is <code>False</code>, so <code>10 / x</code> is never worked out.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>break</code> different from <code>continue</code>?</div><div class="b"><code>break</code> leaves the loop at once; <code>continue</code> skips the rest of this turn and goes on with the next one.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What numbers does <code>range(2, 10, 3)</code> give?</div><div class="b">2, 5 and 8: it starts at 2, adds 3 each time, and stops before 10.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a logical error? Give an example.</div><div class="b">The program runs but gives a wrong answer. For example, <code>average = a + b / 2</code> divides only <code>b</code> by 2; it should be <code>(a + b) / 2</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>is</code> different from <code>==</code>?</div><div class="b"><code>==</code> asks whether two values are equal; <code>is</code> asks whether two names refer to the very same object. Use <code>==</code> to compare values.</div></div>
</div>

## Chapter 2: Python revision 2

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>"Kurta"[1:4]</code> give?</div><div class="b"><code>"urt"</code>: the characters at places 1, 2 and 3. A slice stops before its end.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>"Kurta"[-1]</code> give?</div><div class="b"><code>"a"</code>: a negative index counts from the end, and -1 is the last character.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why does <code>s[0] = "k"</code> fail when <code>s</code> is a string?</div><div class="b">A string is immutable: it cannot be changed in place, so Python raises a <code>TypeError</code>. Make a new string instead, such as <code>"k" + s[1:]</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>split()</code> different from <code>join()</code>?</div><div class="b"><code>split()</code> cuts a string into a list of words; <code>join()</code> puts a list of strings together into one string, with the string before the dot between them.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>find()</code> different from <code>index()</code> when the text is not there?</div><div class="b"><code>find()</code> gives -1; <code>index()</code> raises a <code>ValueError</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>append()</code> different from <code>extend()</code>?</div><div class="b"><code>append()</code> adds one item, even a whole list, at the end; <code>extend()</code> adds each item of a list one by one.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>pop()</code> different from <code>remove()</code>?</div><div class="b"><code>pop()</code> takes away an item by its place (the last one if no place is given) and gives it back; <code>remove()</code> takes away the first item equal to a value.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>sort()</code> different from <code>sorted()</code>?</div><div class="b"><code>sort()</code> changes the list itself and gives <code>None</code>; <code>sorted()</code> gives a new sorted list and leaves the old one as it was.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How do you write a tuple of one item?</div><div class="b">With a comma: <code>(5,)</code>. Without the comma, <code>(5)</code> is only the number 5 in brackets.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>d.get("x", 0)</code> give when <code>"x"</code> is not a key?</div><div class="b"><code>0</code>, the second value given. <code>d["x"]</code> would raise a <code>KeyError</code> instead.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>[1, 2] * 3</code> give?</div><div class="b"><code>[1, 2, 1, 2, 1, 2]</code>: the list repeated three times.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What are the mean, median and mode of 2, 3, 3 and 8?</div><div class="b">The mean is 4 (16 ÷ 4), the median 3.0 (the middle of 3 and 3), and the mode 3 (it comes most often).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do <code>math.ceil(4.2)</code> and <code>math.floor(4.8)</code> give?</div><div class="b"><code>5</code> and <code>4</code>: <code>ceil()</code> goes up to the next whole number, <code>floor()</code> down.</div></div>
</div>

## Chapter 3: Functions

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Name the three kinds of function, with an example of each.</div><div class="b">Built-in functions such as <code>len()</code>; functions of a module such as <code>math.sqrt()</code>; and user-defined functions, which we write with <code>def</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens when a function is called?</div><div class="b">Python jumps to the body of the function, runs it with the arguments in its parameters, and then comes back to the line of the call, with the value the function returned.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What are positional arguments?</div><div class="b">Arguments matched to the parameters by their order: in <code>area(5, 2)</code> for <code>def area(length, width)</code>, 5 goes to <code>length</code> and 2 to <code>width</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Can a function return two values?</div><div class="b">Yes: <code>return a, b</code> gives them back together as a tuple, and the caller can take them apart with <code>x, y = f()</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is the scope of a name?</div><div class="b">The part of the program in which the name can be used: a local name only inside its function, a global name anywhere in the file.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">A function changes a list passed to it. Does the caller see the change?</div><div class="b">Yes. The parameter and the caller's name refer to the same list, because a list is mutable.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens if a function is called before its <code>def</code> line has run?</div><div class="b">Python stops with a <code>NameError</code>: the function does not exist yet.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a docstring?</div><div class="b">A string written as the first line of a function's body, to say what the function does; <code>help()</code> shows it.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>print()</code> inside a function different from <code>return</code>?</div><div class="b"><code>print()</code> only shows a value on the screen; <code>return</code> gives the value back to the caller, which can store it or use it again.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why are global variables best avoided?</div><div class="b">Any function can change them, so when one has a wrong value it is hard to find which function changed it. Parameters and <code>return</code> keep each function to itself.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a module, and how do you use one of your own?</div><div class="b">A module is a <code>.py</code> file of functions. Save it, write <code>import</code> and its name in another program, then call <code>name.function()</code>.</div></div>
</div>

## Chapter 4: Exception handling

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is an exception?</div><div class="b">An error that happens while the program runs, such as dividing by zero. Unless it is handled, it stops the program.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>int("12.5")</code> raise?</div><div class="b">A <code>ValueError</code>: <code>int()</code> takes only the digits of a whole number. <code>int(float("12.5"))</code> gives 12.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>[1, 2][5]</code> raise?</div><div class="b">An <code>IndexError</code>: the list has no place 5.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>"5" + 5</code> raise?</div><div class="b">A <code>TypeError</code>: a string and a number cannot be added. Write <code>int("5") + 5</code> or <code>"5" + str(5)</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Can one <code>try</code> have several <code>except</code> blocks?</div><div class="b">Yes, one for each kind of error, such as <code>ValueError</code> and <code>ZeroDivisionError</code>. Only the first that matches runs.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why is an <code>except:</code> with no name risky?</div><div class="b">It catches every exception, even a mistake in your own code, such as a misspelt name, so the real error is hidden.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why put only the risky lines inside <code>try</code>?</div><div class="b">So that you know which line raised the error, and so that other mistakes are not caught and hidden by the same <code>except</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens if no <code>except</code> block matches the exception?</div><div class="b">The <code>finally</code> block still runs, and then the program stops with that exception, as if there were no <code>try</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">In what order are <code>try</code>, <code>except</code>, <code>else</code> and <code>finally</code> written?</div><div class="b"><code>try</code> first, then one or more <code>except</code> blocks, then <code>else</code>, and <code>finally</code> last.</div></div>
</div>

## Chapter 5: Files and text files

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens if a file opened in mode <code>"r"</code> is not there?</div><div class="b">Python raises a <code>FileNotFoundError</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does mode <code>"r+"</code> allow?</div><div class="b">Reading and writing the same file. The file must already be there, and nothing in it is removed when it is opened.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>write()</code> give back?</div><div class="b">The number of characters it wrote.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Does <code>write()</code> add a new line at the end?</div><div class="b">No. Write <code>"\n"</code> yourself where a line should end; <code>writelines()</code> adds no <code>"\n"</code> either.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>readline()</code> give at the end of a file?</div><div class="b">An empty string, <code>""</code>: that is how a loop knows to stop.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>read(5)</code> give?</div><div class="b">The next five characters of the file. The next <code>read()</code> goes on from there, because the file pointer has moved.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why does <code>print(line)</code> in a loop over a file leave a blank line after each line?</div><div class="b">Each line read ends with <code>"\n"</code>, and <code>print()</code> adds one more. Write <code>print(line, end="")</code> or <code>line.rstrip("\n")</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is the file pointer?</div><div class="b">The place in the file where the next read or write happens. It moves forward with each read; in mode <code>"a"</code> it starts at the end.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why would you call <code>seek(0)</code>?</div><div class="b">To go back to the start of the file, to read it again.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why must a file be closed?</div><div class="b">What was written may wait in memory until the file is closed, and an open file cannot be used by other programs. <code>with</code> closes it by itself.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How can you count the lines of a text file?</div><div class="b"><code>len(f.readlines())</code>, or a counter that adds 1 in <code>for line in f</code>.</div></div>
</div>

## Chapter 6: Binary files and CSV files

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why is a file for <code>pickle</code> opened in <code>"wb"</code> or <code>"rb"</code>?</div><div class="b">Because <code>pickle</code> writes and reads bytes, not characters: <code>b</code> opens the file in binary mode.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is pickling?</div><div class="b">Turning a Python object, a list of a customer's details for example, into bytes that can be written to a file. Unpickling turns the bytes back into the object.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens if <code>pickle.load()</code> is given a file opened in <code>"r"</code>?</div><div class="b">It stops with an error: <code>load()</code> needs bytes, and a file in <code>"r"</code> gives strings. On most Windows computers the error is a <code>TypeError</code>; where the bytes cannot even be read as text, a <code>UnicodeDecodeError</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How do you add records to the end of a binary file?</div><div class="b">Open it in mode <code>"ab"</code> and <code>dump()</code> each new record: the old records stay.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How do you search a binary file for a record?</div><div class="b">Read the records one by one with <code>load()</code> until <code>EOFError</code>, compare the field you want, and keep a flag such as <code>found</code> to say if none matched.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How do you change one record of a binary file?</div><div class="b">Read every record into a list, change the one that matches, and write the whole list back in mode <code>"wb"</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>csv.reader()</code> give for each row?</div><div class="b">A list of strings, one for each value of the row: even the numbers are strings.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How do you skip the header row of a CSV file?</div><div class="b">Call <code>next(reader)</code> once before the loop: it reads the first row and throws it away.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which kind of file would you choose for records that only a program reads?</div><div class="b">A binary file with <code>pickle</code>: it keeps lists and dictionaries as they are, with their numbers as numbers.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>writerows()</code> take?</div><div class="b">A list of rows, each row a list: it writes them all at once.</div></div>
</div>

## Chapter 7: Stack

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a peek?</div><div class="b">Looking at the top item without taking it off: <code>stack[-1]</code> with a list.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Is a stack a linear data structure?</div><div class="b">Yes: its items stand in one line, one after another, from the bottom to the top.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>stack[::-1]</code> show, and does it change the stack?</div><div class="b">The items from the top down, as a new list; the stack itself is not changed.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Can a stack kept in a Python list overflow?</div><div class="b">Only when the computer runs out of memory: a list grows as items are pushed, so it has no fixed size.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How do you test whether a stack is empty?</div><div class="b"><code>len(stack) == 0</code>, or <code>stack == []</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens with <code>stack[-1]</code> on an empty list?</div><div class="b">An <code>IndexError</code>: there is no top item.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How would you reverse a word with a stack?</div><div class="b">Push each letter in turn, then pop them all: they come out last first.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why are push and pop called operations of the stack?</div><div class="b">They are the only ways to change it: push adds at the top, pop takes from the top. Nothing goes in or out in the middle.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">After push 5, push 8, push 2 and two pops, what is the size of the stack?</div><div class="b">1: only 5 is left.</div></div>
</div>

## Chapter 8: Computer networks 1

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a computer network?</div><div class="b">Two or more devices joined together, by cables or waves, to share data and resources such as a printer or the Internet.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Name the five components of data communication.</div><div class="b">The sender, the receiver, the message, the communication medium and the protocols.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a protocol?</div><div class="b">A set of rules that the sender and the receiver both follow, so that each understands the other.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a node?</div><div class="b">Any device on a network, such as a phone, a laptop, a printer or a switch.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a MAC address different from an IP address?</div><div class="b">A MAC address is given to the network card by its maker and never changes (48 bits); an IP address is given by the network the device joins, and changes when it joins another.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How long is an IPv6 address, and why was it made?</div><div class="b">128 bits. With the 32 bits of IPv4 there are only about 4.3 billion addresses, too few for every device.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">In what unit is a data transfer rate measured?</div><div class="b">In bits per second: Kbps, Mbps and Gbps.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is an optical fibre different from a twisted pair cable?</div><div class="b">An optical fibre carries light, so it is faster, goes farther and is not disturbed by electrical noise; a twisted pair carries electric signals and costs less.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How are radio waves different from microwaves?</div><div class="b">Radio waves go out in all directions and pass through walls; microwaves go in one direction and need a line of sight between the two towers.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Where are infrared waves used?</div><div class="b">For very short distances in one room, such as a TV remote: they need a line of sight and do not pass through walls.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is an Ethernet card different from a Wi-Fi card?</div><div class="b">Both join a computer to a network. An Ethernet card takes a cable with an RJ45 plug; a Wi-Fi card uses radio waves.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is RJ45?</div><div class="b">Registered Jack 45: the plug at the end of an Ethernet cable, which goes into the Ethernet card.</div></div>
</div>

## Chapter 9: Computer networks 2

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Give an example of a PAN.</div><div class="b">A phone joined to wireless earphones by Bluetooth, within a few metres.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a LAN different from a WAN?</div><div class="b">A LAN covers one building or campus and is fast and owned by one organisation; a WAN covers a country or the world, joining many LANs.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a bus topology, and one disadvantage of it?</div><div class="b">Every device is joined to one main cable, the backbone. If the backbone breaks, the whole network stops.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a tree topology?</div><div class="b">It puts bus and star together: groups of devices, each joined as a star, are joined to one main cable, the backbone.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does FTP do?</div><div class="b">It moves files between two computers on a network, up or down.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is PPP used for?</div><div class="b">Joining two devices directly to each other, point to point.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do TCP and IP each do?</div><div class="b">TCP cuts the data into packets and puts them back together in order at the other end; IP gives each packet its address and finds its way.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does DNS do?</div><div class="b">It turns a domain name, which people remember, into the IP address of the server, which the network needs.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is a website different from a web page?</div><div class="b">A web page is one page; a website is all the pages under one domain name, linked together.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Name the parts of the URL <code>https://www.example.com/shop/index.html</code>.</div><div class="b">The protocol <code>https</code>, the domain name <code>www.example.com</code>, and the path <code>/shop/index.html</code> of the page on the server.</div></div>
</div>

## Chapter 10: Database concepts

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a database?</div><div class="b">An organised collection of data that belong together, kept so that it is easy to find, change and share.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a DBMS? Give an example.</div><div class="b">Software that makes a database and lets us store, change and ask for its data: MySQL is one.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why use a database and not separate files?</div><div class="b">Data is kept once, not repeated in many files, so it does not disagree with itself; many users can share it safely.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a relation?</div><div class="b">A table of the relational model: rows and columns, each row a tuple, each column an attribute.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a domain?</div><div class="b">The set of values an attribute may take: for Qty, the whole numbers.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Can a primary key be NULL?</div><div class="b">No: a primary key must identify every row, so it is never NULL and never repeated.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Can a foreign key be NULL?</div><div class="b">Yes, unless the table forbids it. In the store, an order placed without an account has a NULL CustID.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What happens if an order names a product code that is not in PRODUCT?</div><div class="b">MySQL refuses the row: a foreign key value must be in the primary key of the other table.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many attributes and how many tuples has the store's PRODUCT table?</div><div class="b">Degree 5 (PCode, PName, Category, Size, Price) and cardinality 6 (six products).</div></div>
</div>

## Chapter 11: SQL 1

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is SQL?</div><div class="b">Structured Query Language: the language used to make tables and to ask a relational database for its data.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How do you see the tables of a database, and the structure of one?</div><div class="b"><code>SHOW TABLES;</code> lists them; <code>DESC PRODUCT;</code> shows the columns of one.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is UNIQUE different from PRIMARY KEY?</div><div class="b">Both forbid two rows with the same value. A primary key is also never NULL, and a table has only one.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>DISTINCT</code> do?</div><div class="b">It shows each value once: <code>SELECT DISTINCT Category FROM PRODUCT;</code> gives three categories, not six rows.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which names does <code>LIKE '_a%'</code> match?</div><div class="b">Names whose second letter is a: <code>_</code> is exactly one character, <code>%</code> any number.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Are both ends included in <code>BETWEEN 499 AND 699</code>?</div><div class="b">Yes: 499 and 699 are both in.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">In which order does <code>ORDER BY</code> sort if you do not say?</div><div class="b">Ascending, the smallest first; <code>DESC</code> gives the largest first.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a column alias?</div><div class="b">A name for a column in the result: <code>SELECT PName AS Product FROM PRODUCT;</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How is <code>ALTER TABLE</code> different from <code>UPDATE</code>?</div><div class="b"><code>ALTER TABLE</code> changes the design of the table, such as adding a column; <code>UPDATE</code> changes the values in its rows.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>UPDATE PRODUCT SET Price = Price + 100;</code> do?</div><div class="b">It raises the price of every product by 100: without a WHERE, every row is changed.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Can a SELECT work out a value?</div><div class="b">Yes: <code>SELECT PName, Price * 2 FROM PRODUCT;</code> shows each price doubled; the table is not changed.</div></div>
</div>

## Chapter 12: SQL 2

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Name the five aggregate functions.</div><div class="b"><code>SUM()</code>, <code>AVG()</code>, <code>MIN()</code>, <code>MAX()</code> and <code>COUNT()</code>: each gives one value for many rows.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many cities does <code>COUNT(DISTINCT City)</code> give for the store's customers?</div><div class="b">Four: Pune comes twice but is counted once.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>GROUP BY</code> do?</div><div class="b">It puts the rows with the same value in a column into one group, so that an aggregate gives one answer for each group.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">In what order are WHERE, GROUP BY, HAVING and ORDER BY written?</div><div class="b">WHERE, then GROUP BY, then HAVING, then ORDER BY.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>MAX()</code> give for a column of text?</div><div class="b">The value that comes last in alphabetical order.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why write <code>ORDERS.PCode</code> in a join, and not only <code>PCode</code>?</div><div class="b">Both tables have a column PCode; without the table's name MySQL does not know which one is meant, and stops with an error.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many rows does the equi-join of ORDERS and PRODUCT on PCode give?</div><div class="b">Six: each of the six orders matches exactly one product.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why is the cartesian product rarely the answer you want?</div><div class="b">It pairs every row with every row, even rows that do not belong together; a join condition keeps only the pairs that match.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Does <code>AVG()</code> count a NULL as 0?</div><div class="b">No: it leaves the NULL out, both from the total and from the count.</div></div>
</div>

## Chapter 13: Python with MySQL

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which module joins Python to MySQL?</div><div class="b"><code>mysql.connector</code>, installed with <code>pip install mysql-connector-python</code>.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What four values does <code>connect()</code> need?</div><div class="b">The host, the user, the password and the database.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a cursor?</div><div class="b">The object that sends a query to MySQL with <code>execute()</code> and holds the rows of the result.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>execute()</code> do?</div><div class="b">It sends one SQL statement to MySQL through the cursor.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does <code>rowcount</code> give after an UPDATE?</div><div class="b">The number of rows the UPDATE changed.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What type of value does <code>fetchall()</code> give?</div><div class="b">A list of tuples: one tuple for each row.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How does a program get the number from <code>SELECT COUNT(*) FROM PRODUCT</code>?</div><div class="b"><code>cur.fetchone()[0]</code>: the only row, and the first value of it.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why close the connection at the end?</div><div class="b">To free the connection on the server, which can serve only so many at a time.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which statements need <code>commit()</code>?</div><div class="b">Those that change the data: INSERT, UPDATE and DELETE. A SELECT does not.</div></div>
</div>

## Chapter 14: The practical file and the lab test

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What must the report file hold?</div><div class="b">At least 15 Python programs, at least 5 sets of SQL queries and at least 4 programs of Python with MySQL.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Name the eight parts of an entry of the file.</div><div class="b">The number and title, the aim, the input and output, the steps, the program, the output, what I learnt, and the teacher's remark.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">With which three kinds of input do you test a program?</div><div class="b">A normal one, a boundary one and a wrong one.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a boundary input? Give an example.</div><div class="b">An input at the very edge of what is allowed: 0 or 100 for marks, an empty file, an empty stack.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How are the 8 marks of the program in the lab test shared?</div><div class="b">60% for the logic, 20% for the documentation and 20% for the code quality.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why write the steps before the program?</div><div class="b">The steps are the logic, the largest part of the marks; with them on paper, the program is only typed.</div></div>
</div>

## Chapter 15: The project

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many students make one project?</div><div class="b">Two or three, as a group.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">When should the project be started?</div><div class="b">At least six months before it must be handed in.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What does "tangible and useful" mean for a project?</div><div class="b">A program that a real person could use for a real problem, keeping its data in files or MySQL.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What is a test table?</div><div class="b">A table of each input tried, what was expected and what the program gave: it goes into the report.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why are the GST rates of the worked project kept in a dictionary?</div><div class="b">So that when a rate changes, one line changes, and every invoice uses the new rate.</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Why does the MySQL version of the project call <code>commit()</code> in <code>add_line()</code>?</div><div class="b">Without it the new line of the order would be lost when the program ends.</div></div>
</div>

---

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 16.
