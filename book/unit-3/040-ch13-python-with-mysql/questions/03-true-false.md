# Chapter 13: Python with MySQL: true or false (6)

*Chapter 13 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** After `con.close()`, a program can still print the list `rows` that it fetched before. *(M · 13.3)*

??? success "Answer"

    True. *Why:* the rows are already in the program, in an ordinary list.

**Q2.** After an `UPDATE`, `cur.fetchall()` gives the rows that were changed. *(H · 13.4)*

??? success "Answer"

    False. *Why:* a change gives no rows, so there is nothing to fetch. To see the changed rows, send a `SELECT` afterwards.

**Q3.** One `con.commit()` can make several changes permanent. *(M · 13.4)*

??? success "Answer"

    True. *Why:* it keeps everything that was executed since the last commit.

**Q4.** With `%s`, a date needs single quotes in the query. *(M · 13.5)*

??? success "Answer"

    False. *Why:* the connector writes the quotes. They are your work only with `format()`.

**Q5.** The value of `host` can only be `localhost`. *(M · 13.2)*

??? success "Answer"

    False. *Why:* `host` names the computer on which the server runs. It is `localhost` when that is your own.

**Q6.** A query in a Python string must end with a semicolon. *(E · 13.3)*

??? success "Answer"

    False. *Why:* the semicolon is for the `mysql>` prompt. In a program it is not needed.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
