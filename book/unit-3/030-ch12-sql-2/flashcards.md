# Chapter 12: SQL 2: flashcards

Click a card to turn it over. Say your answer aloud first, then check. Download the same cards for Anki or Quizlet: [ch12.csv](../../flashcards/ch12.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}.md-typeset .fc code{background:#fff;color:#262626;white-space:normal;overflow-wrap:anywhere}</style>

## The queries: 15 cards

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show the highest price in PRODUCT</div><div class="b"><code>SELECT MAX(Price) FROM PRODUCT;</code> (12.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many rows has CUSTOMER?</div><div class="b"><code>SELECT COUNT(*) FROM CUSTOMER;</code> (12.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many customers have given an e-mail address?</div><div class="b"><code>SELECT COUNT(Email) FROM CUSTOMER;</code> (12.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">In how many different cities do the customers live?</div><div class="b"><code>SELECT COUNT(DISTINCT City) FROM CUSTOMER;</code> (12.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show the number of products in each category</div><div class="b"><code>SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category;</code> (12.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show how many pieces of each product code were ordered</div><div class="b"><code>SELECT PCode, SUM(Qty) FROM ORDERS GROUP BY PCode;</code> (12.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Keep only the groups with more than one row</div><div class="b"><code>HAVING COUNT(*) &gt; 1</code> (12.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The order of the six clauses</div><div class="b">SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY. (12.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Show the cartesian product of CUSTOMER and ORDERS</div><div class="b"><code>SELECT * FROM CUSTOMER, ORDERS;</code> (12.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The size of a cartesian product</div><div class="b">Rows are multiplied, columns are added. (12.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The join condition for CUSTOMER and ORDERS</div><div class="b"><code>WHERE CUSTOMER.CustID = ORDERS.CustID</code> (12.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The same join, with the short names C and O</div><div class="b"><code>FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID</code> (12.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The same join, written with JOIN</div><div class="b"><code>FROM CUSTOMER C JOIN ORDERS O ON C.CustID = O.CustID</code> (12.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The natural join of CUSTOMER and ORDERS</div><div class="b"><code>FROM CUSTOMER NATURAL JOIN ORDERS</code> (12.6)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How often does SELECT * show the common column?</div><div class="b">Equi-join: twice. Natural join: once. (12.6)</div></div>
</div>

## The new words: 10 cards

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Function</div><div class="b">a ready-made piece of work with a name; you give it values in brackets. (12.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Aggregate function</div><div class="b">a function that takes the values of many rows and gives one answer. (12.1)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Group</div><div class="b">the rows that have the same value in a column. (12.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">GROUP BY</div><div class="b">makes the groups, so that a function gives one answer for each of them. (12.2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">HAVING</div><div class="b">keeps the groups for which its condition is true. (12.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Condition on a group</div><div class="b">a test of the whole group, such as COUNT(*) &gt; 1. (12.3)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Cartesian product of two tables</div><div class="b">every row of the first table joined to every row of the second. (12.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Join</div><div class="b">a query that puts together rows of two tables. (12.4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Join condition</div><div class="b">the condition that finds the pairs which belong together. (12.5)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Equi-join</div><div class="b">a join whose condition says that two columns are equal. (12.5)</div></div>
</div>

## The words in a list

| Word | Meaning | Section |
| --- | --- | :-: |
| **Function** | a ready-made piece of work with a name; you give it values in brackets | 12.1 |
| **Aggregate function** | a function that takes the values of many rows and gives one answer | 12.1 |
| **Group** | the rows that have the same value in a column | 12.2 |
| **GROUP BY** | makes the groups, so that a function gives one answer for each of them | 12.2 |
| **HAVING** | keeps the groups for which its condition is true | 12.3 |
| **Condition on a group** | a test of the whole group, such as `COUNT(*) > 1` | 12.3 |
| **Cartesian product of two tables** | every row of the first table joined to every row of the second | 12.4 |
| **Join** | a query that puts together rows of two tables | 12.4 |
| **Join condition** | the condition that finds the pairs which belong together | 12.5 |
| **Equi-join** | a join whose condition says that two columns are equal | 12.5 |
