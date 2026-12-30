# Chapter 13: Python with MySQL: assertion and reason (6)

*Chapter 13 · Questions (online). One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** **A:** A program that only displays rows does not call `con.commit()`. **R:** A `SELECT` does not change the table. *(E · 13.4)*

??? success "Answer"

    (a). *Why:* there is nothing to make permanent, because nothing was changed.

**Q2.** **A:** The cursor is made after the connection. **R:** One cursor can execute several queries. *(M · 13.2)*

??? success "Answer"

    (b). *Why:* both are true. But the cursor comes later because it is made **from** the connection.

**Q3.** **A:** A program can display `rows` after `con.close()`. **R:** `con.close()` stops the MySQL server. *(M · 13.3)*

??? success "Answer"

    (c). *Why:* A is true: the rows are in the program. R is false: only this one connection ends.

**Q4.** **A:** A `DELETE` whose condition fits no row stops the program with an error. **R:** After such a `DELETE`, `cur.rowcount` is 0. *(M · 13.4)*

??? success "Answer"

    (d). *Why:* A is false: the statement is correct, it only finds nothing. R is true.

**Q5.** **A:** `fetchone()` is enough when you search by the primary key. **R:** A value of the primary key stands in at most one row. *(E · 13.3)*

??? success "Answer"

    (a). *Why:* one row or none can be found, so one call gets it all.

**Q6.** **A:** In `WHERE City = %s`, no quotes stand round `%s`. **R:** The connector adds the quotes when the value is a text. *(M · 13.5)*

??? success "Answer"

    (a). *Why:* with quotes of your own there would be two pairs, and MySQL would give error 1064.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
