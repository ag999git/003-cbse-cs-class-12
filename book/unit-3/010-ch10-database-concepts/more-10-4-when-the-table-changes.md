# Online for 10.4: when the table changes

*Chapter 10 · section 10.4. The book has the rule and one example; this page has fifteen changes, from one row to several changes at once.*

## Practice: Fifteen changes

**Columns change only the degree; rows change only the cardinality.** Work out **both** counts each time, even when a question of the paper would ask for only one.

### One change

**1.** A relation has degree 4 and cardinality 7. One tuple is added.

??? success "Answer"

    **Degree 4, cardinality 8.** Degree: 4, as before. Cardinality: 7 + 1 = 8.

**2.** A relation has degree 6 and cardinality 20. One attribute is removed.

??? success "Answer"

    **Degree 5, cardinality 20.** Degree: 6 − 1 = 5. Cardinality: 20, as before.

**3.** A relation has degree 3 and cardinality 12. Five rows are removed.

??? success "Answer"

    **Degree 3, cardinality 7.** Degree: 3, as before. Cardinality: 12 − 5 = 7.

**4.** A relation has degree 5 and cardinality 9. Two columns are added.

??? success "Answer"

    **Degree 7, cardinality 9.** Degree: 5 + 2 = 7. Cardinality: 9, as before.

**5.** A relation has degree 5 and cardinality 8. The price is changed in three rows.

??? success "Answer"

    **Degree 5, cardinality 8.** Degree: 5, as before. Cardinality: 8, as before. A value changes; no row or column comes or goes.

### Rows and columns together

**6.** A relation has degree 4 and cardinality 10. One column and three rows are added.

??? success "Answer"

    **Degree 5, cardinality 13.** Degree: 4 + 1 = 5. Cardinality: 10 + 3 = 13.

**7.** A relation has degree 7 and cardinality 15. Two attributes are removed and four tuples are added.

??? success "Answer"

    **Degree 5, cardinality 19.** Degree: 7 − 2 = 5. Cardinality: 15 + 4 = 19.

**8.** A relation has degree 3 and cardinality 6. Three attributes are added and two tuples are removed.

??? success "Answer"

    **Degree 6, cardinality 4.** Degree: 3 + 3 = 6. Cardinality: 6 − 2 = 4.

**9.** A relation has degree 8 and cardinality 11. Five rows are added, then five other rows are removed. One column is removed too.

??? success "Answer"

    **Degree 7, cardinality 11.** Degree: 8 − 1 = 7. Cardinality: 11 + 5 − 5 = 11.

**10.** A relation has degree 6 and cardinality 14. All the rows are removed, and one column is added.

??? success "Answer"

    **Degree 7, cardinality 0.** Degree: 6 + 1 = 7. Cardinality: 14 − 14 = 0. A table with no rows still has its columns.

### Find the start

Here you are given the end. Undo the change: what was added is taken away, and what was removed is put back.

**11.** After three rows were added, a relation has degree 5 and cardinality 12. What were they at the start?

??? success "Answer"

    **Degree 5, cardinality 9.** Degree: 5, as before. Cardinality: 12 − 3 = 9.

**12.** After two columns were removed, a relation has degree 4 and cardinality 10. What were they at the start?

??? success "Answer"

    **Degree 6, cardinality 10.** Degree: 4 + 2 = 6. Cardinality: 10, as before.

**13.** After two attributes were added and four tuples were removed, a relation has degree 5 and cardinality 7. What were they at the start?

??? success "Answer"

    **Degree 3, cardinality 11.** Degree: 5 − 2 = 3. Cardinality: 7 + 4 = 11.

**14.** After six tuples were added and one attribute was removed, a relation has degree 6 and cardinality 8. What were they at the start?

??? success "Answer"

    **Degree 7, cardinality 2.** Degree: 6 + 1 = 7. Cardinality: 8 − 6 = 2.

**15.** After all its eight rows were removed, a relation has degree 4 and cardinality 0. What were they at the start?

??? success "Answer"

    **Degree 4, cardinality 8.** Degree: 4, as before. Cardinality: 0 + 8 = 8.

## The store's three tables

![The three tables of the store with their keys and links](../../assets/images/ch10/c10-store-v1.png){ width="680" }

*Figure 10.7 of the book, larger: the design you will change, and ask questions of, in Chapters 11 to 13.*


---

*Every change on this page was made to a real table in MySQL, and both counts were taken there.*
