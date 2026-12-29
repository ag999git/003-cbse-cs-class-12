# Chapter 11: SQL 1: flashcards

Click a card to turn it over. Say the command aloud first, with every word and the semicolon, then check. Download the same cards for Anki or Quizlet: [ch11.csv](../../flashcards/ch11.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}.md-typeset .fc code{background:#fff;color:#262626;white-space:normal;overflow-wrap:anywhere}</style>

## The commands: 29 cards

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Make a database School</div><div class="b"><code>CREATE DATABASE School;</code> (11.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">See the names of all the databases</div><div class="b"><code>SHOW DATABASES;</code> (11.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Go into the database School</div><div class="b"><code>USE School;</code> (11.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Remove the database School</div><div class="b"><code>DROP DATABASE School;</code> (11.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Make a table STUDENT: RollNo a whole number and the key, SName up to 20 characters</div><div class="b"><code>CREATE TABLE STUDENT (RollNo INT PRIMARY KEY, SName VARCHAR(20));</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">See the names of all the tables</div><div class="b"><code>SHOW TABLES;</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">See the columns of STUDENT</div><div class="b"><code>DESCRIBE STUDENT;</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Add a column DOB for a date to STUDENT</div><div class="b"><code>ALTER TABLE STUDENT ADD DOB DATE;</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Make the column SName hold up to 40 characters</div><div class="b"><code>ALTER TABLE STUDENT MODIFY SName VARCHAR(40);</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Take the column DOB out of STUDENT</div><div class="b"><code>ALTER TABLE STUDENT DROP DOB;</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Take the primary key away from STUDENT</div><div class="b"><code>ALTER TABLE STUDENT DROP PRIMARY KEY;</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Make RollNo the primary key of STUDENT</div><div class="b"><code>ALTER TABLE STUDENT ADD PRIMARY KEY (RollNo);</code> (11.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Add the student 12, Grace</div><div class="b"><code>INSERT INTO STUDENT VALUES (12, &#x27;Grace&#x27;);</code> (11.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Add only the roll number 13</div><div class="b"><code>INSERT INTO STUDENT (RollNo) VALUES (13);</code> (11.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show everything in PRODUCT</div><div class="b"><code>SELECT * FROM PRODUCT;</code> (11.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show the half price of every product, with the heading Half</div><div class="b"><code>SELECT Price / 2 AS Half FROM PRODUCT;</code> (11.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show each category only once</div><div class="b"><code>SELECT DISTINCT Category FROM PRODUCT;</code> (11.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show the names of the products above ₹1000</div><div class="b"><code>SELECT PName FROM PRODUCT WHERE Price &gt; 1000;</code> (11.7)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The condition: size L or XL, as a list</div><div class="b"><code>WHERE Size IN (&#x27;L&#x27;, &#x27;XL&#x27;)</code> (11.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The condition: price from 500 to 900, both included</div><div class="b"><code>WHERE Price BETWEEN 500 AND 900</code> (11.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The condition: the name begins with S</div><div class="b"><code>WHERE PName LIKE &#x27;S%&#x27;</code> (11.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The condition: the name has exactly four letters</div><div class="b"><code>WHERE PName LIKE &#x27;____&#x27;</code> (11.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The condition: the price is missing</div><div class="b"><code>WHERE Price IS NULL</code> (11.9)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The condition: the price is there</div><div class="b"><code>WHERE Price IS NOT NULL</code> (11.9)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show the products, the dearest first</div><div class="b"><code>SELECT * FROM PRODUCT ORDER BY Price DESC;</code> (11.10)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Change the name of student 12 to Heidi</div><div class="b"><code>UPDATE STUDENT SET SName = &#x27;Heidi&#x27; WHERE RollNo = 12;</code> (11.11)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Remove student 13</div><div class="b"><code>DELETE FROM STUDENT WHERE RollNo = 13;</code> (11.11)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Remove all the rows of STUDENT, keep the table</div><div class="b"><code>DELETE FROM STUDENT;</code> (11.11)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Remove the table STUDENT</div><div class="b"><code>DROP TABLE STUDENT;</code> (11.4)</div></div>
</div>

## The new words: 14 cards

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">SQL (Structured Query Language)</div><div class="b">the language used to make a database, change its data and ask it questions. (11.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Query</div><div class="b">a question put to the database in SQL. (11.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Client</div><div class="b">a program that sends requests to a server. (11.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Server</div><div class="b">a program that answers requests. (11.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">DDL (Data Definition Language)</div><div class="b">the commands that make or change the design of a table. (11.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">DML (Data Manipulation Language)</div><div class="b">the commands that work with the data in it. (11.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Data type</div><div class="b">the kind of value a column can hold, such as a whole number or a date. (11.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Constraint</div><div class="b">a rule for the values of a column, which the DBMS checks for every row. (11.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Clause</div><div class="b">a part of a statement that begins with its own word, such as FROM or WHERE. (11.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Alias</div><div class="b">another name for a column, used only in the result. (11.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">IN</div><div class="b">tests whether a value is one of the values in a list. (11.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">BETWEEN</div><div class="b">tests whether a value lies in a range. Both ends of the range are included. (11.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">LIKE</div><div class="b">tests whether a text fits a pattern. (11.8)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Wildcard</div><div class="b">a sign in a pattern that stands for other characters: % or _. (11.8)</div></div>
</div>

## The words in a list

| Word | Meaning | Section |
| --- | --- | :-: |
| **SQL (Structured Query Language)** | the language used to make a database, change its data and ask it questions | 11.1 |
| **Query** | a question put to the database in SQL | 11.1 |
| **Client** | a program that sends requests to a server | 11.1 |
| **Server** | a program that answers requests | 11.1 |
| **DDL (Data Definition Language)** | the commands that make or change the design of a table | 11.1 |
| **DML (Data Manipulation Language)** | the commands that work with the data in it | 11.1 |
| **Data type** | the kind of value a column can hold, such as a whole number or a date | 11.2 |
| **Constraint** | a rule for the values of a column, which the DBMS checks for every row | 11.2 |
| **Clause** | a part of a statement that begins with its own word, such as `FROM` or `WHERE` | 11.6 |
| **Alias** | another name for a column, used only in the result | 11.6 |
| **IN** | tests whether a value is one of the values in a list | 11.8 |
| **BETWEEN** | tests whether a value lies in a range. Both ends of the range are included | 11.8 |
| **LIKE** | tests whether a text fits a pattern | 11.8 |
| **Wildcard** | a sign in a pattern that stands for other characters: `%` or `_` | 11.8 |
