# Online for 10.2: the relational model

*Chapter 10 · section 10.2. The book has the words on the store's `PRODUCT` and `ORDERS` tables; this page has the picture larger, and ten more tables to count.*

![The PRODUCT table with relation, attribute, tuple, domain, degree and cardinality labelled](../../assets/images/ch10/c10-relation-v1.png){ width="680" }

*Figure 10.4 of the book, larger.*

## Practice: Degree, cardinality and domain

For each table give three things: its **degree**, its **cardinality**, and the **domain** of the attribute named. Then open the answer.

**1.** The paper is out of 100, and marks are whole numbers. What is the domain of `Marks`?

**RESULT**

| RollNo | SName | Marks |
| --- | --- | --- |
| 11 | Alice | 78 |
| 12 | Bob | 64 |
| 13 | Carol | 91 |

??? success "Answer"

    **Degree 3. Cardinality 3. Domain of `Marks`:** the whole numbers from 0 to 100 (the paper is out of 100).

    The domain is not {64, 78, 91}: those are only the values that are there now.

**2.** P is present, A is absent. What is the domain of `Status`?

**ATTEND**

| ADate | RollNo | Status |
| --- | --- | --- |
| 2026-11-02 | 11 | P |
| 2026-11-02 | 12 | P |
| 2026-11-02 | 13 | P |
| 2026-11-03 | 11 | P |
| 2026-11-03 | 12 | P |
| 2026-11-03 | 13 | P |

??? success "Answer"

    **Degree 3. Cardinality 6. Domain of `Status`:** {P, A}.

    Everybody was present, so no A is in the table, but A may come tomorrow.

**3.** Four teams play: Lions, Tigers, Bears and Wolves. What is the domain of `Winner`?

**FIXTURE**

| MatchNo | Home | Away | Winner |
| --- | --- | --- | --- |
| 1 | Lions | Tigers | Lions |
| 2 | Bears | Wolves | NULL |
| 3 | Lions | Bears | NULL |

??? success "Answer"

    **Degree 4. Cardinality 3. Domain of `Winner`:** {Lions, Tigers, Bears, Wolves}.

    Two matches are not played yet, so their winner is NULL. Those tuples are counted like any other.

**4.** An ice-cream shop's list. What is the domain of `FName`?

**FLAVOUR**

| FName |
| --- |
| Vanilla |
| Mango |
| Chocolate |
| Kesar |

??? success "Answer"

    **Degree 1. Cardinality 4. Domain of `FName`:** the names of the flavours the shop may sell.

    A relation may have only one attribute. The heading `FName` is not a tuple.

**5.** The store has just made this table, and nobody has used it yet. What is the domain of `PCode`?

`WISHLIST(CustID, PCode, AddedOn)`, with no rows.

??? success "Answer"

    **Degree 3. Cardinality 0. Domain of `PCode`:** the product codes of the store.

    A table with no rows is still a table. Its cardinality is 0.

**6.** Only the design is given, not the rows. What is the domain of `Seats`?

`BUS(BusNo, Route, Seats, Driver)`

??? success "Answer"

    **Degree 4. Cardinality not known. Domain of `Seats`:** the whole numbers above 0.

    The brackets show only the attributes, so the cardinality cannot be found.

**7.** The school has four houses: Red, Blue, Green and Yellow. What is the domain of `House`?

**HOUSE**

| AdmNo | SName | Class | House |
| --- | --- | --- | --- |
| 501 | Alice | XII | Red |
| 502 | Bob | XII | Blue |
| 503 | Carol | XI | Red |
| 504 | Dave | XI | Red |
| 505 | Frank | XII | Green |

??? success "Answer"

    **Degree 4. Cardinality 5. Domain of `House`:** {Red, Blue, Green, Yellow}.

    No student shown is in Yellow house, but the house exists.

**8.** A music app's table. What is the domain of `Seconds`?

**SONG**

| SongNo | Title | Singer | Seconds | Likes |
| --- | --- | --- | --- | --- |
| 1 | Rain | Heidi | 201 | 15 |
| 2 | Rain | Frank | 188 | 0 |

??? success "Answer"

    **Degree 5. Cardinality 2. Domain of `Seconds`:** the whole numbers above 0.

    Two songs have the same title, but the tuples are different. 0 likes is a value, not NULL.

**9.** A small hall has two rows, A and B, of three seats each. What is the domain of `SeatRow`?

**SEAT**

| SeatRow | SeatNo |
| --- | --- |
| A | 1 |
| A | 2 |
| A | 3 |
| B | 1 |
| B | 2 |
| B | 3 |

??? success "Answer"

    **Degree 2. Cardinality 6. Domain of `SeatRow`:** {A, B}.

    Every tuple is different from every other, although each attribute repeats.

**10.** A parcel company's table. What is the domain of `ReachedOn`?

**PARCEL**

| PNo | City | Weight | SentOn | ReachedOn | Rider |
| --- | --- | --- | --- | --- | --- |
| 81 | Pune | 2 | 2026-11-02 | 2026-11-05 | Grace |
| 82 | Kochi | 1 | 2026-11-04 | NULL | NULL |
| 83 | Pune | 4 | 2026-11-04 | 2026-11-06 | Heidi |
| 84 | Delhi | 3 | 2026-11-05 | NULL | NULL |

??? success "Answer"

    **Degree 6. Cardinality 4. Domain of `ReachedOn`:** the dates on which a parcel can arrive.

    Two parcels are still on the way, so two of their values are NULL.

## Practice: Flashcards

The seven new words of section 10.2, relation, attribute, tuple, domain, degree, cardinality and NULL, are on the [flashcards of the chapter](flashcards.md), with the other words. Click a card to turn it over.

---

*Every table with keys on this page was made in MySQL, and every answer about it was checked there.*
