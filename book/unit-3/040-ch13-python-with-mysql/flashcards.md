# Chapter 13: Python with MySQL: flashcards

Click a card to turn it over. Say your answer aloud first, then check. Download the same cards for Anki or Quizlet: [ch13.csv](../../flashcards/ch13.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}.md-typeset .fc code{background:#fff;color:#262626;white-space:normal;overflow-wrap:anywhere}</style>

## The lines of a program: 15 cards

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Step 1: import the connector</div><div class="b"><code>import mysql.connector</code> (13.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What do you type to install the connector?</div><div class="b"><code>pip install mysql-connector-python</code> (13.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Step 2: connect to the database Store</div><div class="b"><code>con = mysql.connector.connect(host=&quot;localhost&quot;, user=&quot;root&quot;, password=&quot;your_password&quot;, database=&quot;Store&quot;)</code> (13.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Step 3: make the cursor</div><div class="b"><code>cur = con.cursor()</code> (13.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Step 8: end the connection</div><div class="b"><code>con.close()</code> (13.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Send the query to MySQL</div><div class="b"><code>cur.execute(query)</code> (13.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Bring all the rows</div><div class="b"><code>rows = cur.fetchall()</code> (13.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Bring one row</div><div class="b"><code>row = cur.fetchone()</code> (13.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">No row is left: what do fetchone() and fetchall() give?</div><div class="b">fetchone() gives None; fetchall() gives an empty list, []. (13.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Make the changes permanent</div><div class="b"><code>con.commit()</code> (13.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many rows did my UPDATE change?</div><div class="b"><code>cur.rowcount</code> (13.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Send a query with one %s; the value is in city</div><div class="b"><code>cur.execute(query, (city,))</code> (13.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Send a query with one {}; the value is in city</div><div class="b"><code>cur.execute(query.format(city))</code> (13.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Quotes round the mark of a text: with %s? With {}?</div><div class="b">With %s never; with {} always. (13.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Catch what MySQL refuses</div><div class="b"><code>except mysql.connector.Error:</code> (13.6)</div></div>
</div>

## The new words: 10 cards

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Connector</div><div class="b">a module that lets a program in one language work with one kind of database. (13.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Cursor</div><div class="b">the object that sends your queries to MySQL and brings the rows back. (13.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Connection object</div><div class="b">what connect() gives back; this book calls it con. (13.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">localhost</div><div class="b">&quot;this computer&quot;: the place of the server when it runs on your own computer. (13.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Query</div><div class="b">here, the SQL statement, kept in a Python string. (13.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Fetch</div><div class="b">to bring the rows that a SELECT has found into your Python program. (13.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Commit</div><div class="b">to make the changes of a program permanent. (13.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">con.commit()</div><div class="b">the call that does it. It belongs to the connection, not to the cursor. (13.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Placeholder</div><div class="b">a mark in a query that keeps a place for a value. (13.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">%s</div><div class="b">the placeholder of the connector (its other name is format specifier). (13.5)</div></div>
</div>

## The words in a list

| Word | Meaning | Section |
| --- | --- | :-: |
| **Connector** | a module that lets a program in one language work with one kind of database | 13.1 |
| **Cursor** | the object that sends your queries to MySQL and brings the rows back | 13.1 |
| **Connection object** | what `connect()` gives back; this book calls it `con` | 13.2 |
| **localhost** | "this computer": the place of the server when it runs on your own computer | 13.2 |
| **Query** | here, the SQL statement, kept in a Python string | 13.3 |
| **Fetch** | to bring the rows that a `SELECT` has found into your Python program | 13.3 |
| **Commit** | to make the changes of a program permanent | 13.4 |
| **con.commit()** | the call that does it. It belongs to the connection, not to the cursor | 13.4 |
| **Placeholder** | a mark in a query that keeps a place for a value | 13.5 |
| **%s** | the placeholder of the connector (its other name is format specifier) | 13.5 |
