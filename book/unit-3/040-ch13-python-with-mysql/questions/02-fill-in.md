# Chapter 13: Python with MySQL: fill in the blanks (6)

*Chapter 13 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** To install the connector, you type `pip install` and the name \_\_\_\_\_\_\_\_. *(E · 13.1)*

??? success "Answer"

    `mysql-connector-python`. *Why:* in the program it is called `mysql.connector`. The two names are different.

**Q2.** `fetchall()` gives a list, and each item of this list is a \_\_\_\_\_\_\_\_. *(E · 13.3)*

??? success "Answer"

    tuple. *Why:* one tuple is one row of the table.

**Q3.** The number of rows that a `DELETE` has removed stands in `cur.`\_\_\_\_\_\_\_\_. *(E · 13.4)*

??? success "Answer"

    `rowcount`. *Why:* after a change, it counts the changed rows.

**Q4.** The city is in the variable `city`. As a tuple with one value it is written \_\_\_\_\_\_\_\_. *(M · 13.5)*

??? success "Answer"

    `(city,)`. *Why:* the comma makes the tuple, not the brackets.

**Q5.** In a query for `format()`, the place of a value is marked with \_\_\_\_\_\_\_\_. *(E · 13.5)*

??? success "Answer"

    `{}`. *Why:* for a text or a date, with quotes round it.

**Q6.** `con.`\_\_\_\_\_\_\_\_`()` ends the connection of the program. *(E · 13.2)*

??? success "Answer"

    `close`. *Why:* the server goes on working for other clients.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
