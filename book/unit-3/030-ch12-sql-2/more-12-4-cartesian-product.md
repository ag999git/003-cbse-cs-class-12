# Online for 12.4: every pair

*Chapter 12 · section 12.4. See all the pairs of two small tables, and then count without seeing them.*

## See it: the pairs of CUSTOMER and ORDERS

At the side stand the five customers, at the top the six orders with the `CustID` in them. **Every square is one pair,** that is one row of the cartesian product. Press *Join condition*, and watch the wrong pairs fade.

<div class="c11box" id="c12-pairs">
<noscript>This part needs JavaScript. The picture below shows six pairs.</noscript>
</div>

**Look closely**

**1.** Switch the condition on. Two customers have no pair left in their line. Who are they, and why?

??? success "Answer"

    Bob and the second Alice (C105). No order has their number, so none of their pairs fits.

**2.** One order has no pair left in its column. Which one?

??? success "Answer"

    Order 5004, the guest's. Its `CustID` is NULL, and NULL is equal to nothing.

**3.** Carol orders once more. How many pairs are there now, and how many of them fit? Say it first, then press the button.

??? success "Answer"

    5 × 7 = 35 pairs: every customer meets the new order. But only **one** more pair fits, so there are 6.

**4.** Switch *Natural join* on. What changes in the result, and what does not?

??? success "Answer"

    The rows are the same five. One column has gone: `CustID` stands once, so there are 9 columns and not 10. Section 12.6 explains it.

![Every customer with every order: only two of the six pairs belong together](../../assets/images/ch12/c12-pairs-v1.png){ width="680" }

*Figure 12.3 of the book, larger: the same with three customers and two orders.*

## Practice: ten questions on degree and cardinality

The degree is the number of columns, the cardinality the number of rows. No computer is needed: work with paper.

**1.** A has 3 rows and 4 columns, B has 5 rows and 2 columns. Give the degree and the cardinality of their cartesian product.

??? success "Answer"

    Degree 4 + 2 = **6**, cardinality 3 × 5 = **15**.

**2.** How many rows and columns has `SELECT * FROM CUSTOMER, PRODUCT;`?

??? success "Answer"

    5 × 6 = **30** rows and 5 + 5 = **10** columns.

**3.** A has degree 6 and cardinality 4; B has degree 3 and cardinality 9. Give the degree and the cardinality of `SELECT * FROM B, A;`

??? success "Answer"

    Degree **9**, cardinality **36**. The order of the two tables changes the order of the columns, but not their number.

**4.** **Backwards.** The cartesian product of A and B has 24 rows. A has 6 rows. How many has B?

??? success "Answer"

    24 ÷ 6 = **4** rows.

**5.** **Backwards.** The product has degree 9. A has degree 4. What is the degree of B?

??? success "Answer"

    9 − 4 = **5**. Columns are added, so here you subtract and do not divide.

**6.** **Backwards.** The product has 35 rows, and neither table has only one row. How many rows have the two tables?

??? success "Answer"

    **5 and 7.** 35 = 5 × 7 is the only way without a 1.

**7.** A has 8 rows and B is empty. How many rows has the product?

??? success "Answer"

    **None:** 8 × 0 = 0. There is nothing to pair with. MySQL shows `Empty set`.

**8.** `PRODUCT` and `ORDERS` give 36 pairs. One new product comes in. How many pairs are there now?

??? success "Answer"

    7 × 6 = **42**. The new product is paired with all six orders.

**9.** `ORDERS` gets one more column with `ALTER TABLE`. What happens to the degree and the cardinality of `SELECT * FROM PRODUCT, ORDERS;`?

??? success "Answer"

    The degree grows from 10 to **11**. The cardinality stays **36**, because no row was added.

**10.** **Backwards.** The product has 12 rows and 7 columns. A has 4 rows and 3 columns. Describe B.

??? success "Answer"

    B has 12 ÷ 4 = **3 rows** and 7 − 3 = **4 columns**.

**Rows times, columns plus.** If you mixed them up, think of the grid above: the squares are the rows, and squares are counted by multiplying.

<script type="application/json" id="c12-store">{"CUSTOMER": [["C101", "Alice", "9000000101", "alice@example.com", "Kochi"], ["C102", "Bob", "9000000102", null, "Delhi"], ["C103", "Carol", "9000000103", "carol@example.com", "Pune"], ["C104", "Dave", "9000000104", "dave@example.com", "Kolkata"], ["C105", "Alice", "9000000105", null, "Pune"]], "ORDERS": [[5001, "C101", "P201", 2, "2026-11-02"], [5002, "C103", "P204", 1, "2026-11-05"], [5003, "C101", "P206", 1, "2026-11-05"], [5004, null, "P202", 3, "2026-11-09"], [5005, "C104", "P201", 1, "2026-11-14"], [5006, "C103", "P203", 2, "2026-11-20"]]}</script>
<script src="../../../assets/javascripts/ch12-see.js"></script>

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
