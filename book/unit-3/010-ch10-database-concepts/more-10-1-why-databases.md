# Online for 10.1: why databases

*Chapter 10 · section 10.1. The book has the story of Alice's second order: three fixes that fail, and two tables that work. This page has ten small tables, for you to decide.*

## Practice: One table or two?

Ask the question of Figure 10.3 about each table: **can one of these have many of those?** If no fact in the table can be "many", it stays one table. If one can, write the two tables and the column that links them; a table that has no number of its own, such as the visits of a clinic, may be given one. Then open the answer.

**1.** A **clinic** writes one row for every visit.

| PatID | PName | Phone | VisitDate | Doctor |
| --- | --- | --- | --- | --- |
| P1 | Alice | 9000000201 | 2026-11-02 | Dr Rao |
| P2 | Bob | 9000000202 | 2026-11-02 | Dr Sen |
| P1 | Alice | 9000000201 | 2026-11-16 | Dr Rao |

??? success "Answer"

    **Two tables:** `PATIENT(PatID, PName, Phone)` and `VISIT(VisitNo, PatID, VisitDate, Doctor)`, linked by `PatID`.

    One patient can make many visits. Alice's name and phone are written again for each visit, as in Fix 1 of the book.

**2.** A **gym** gives each member exactly one locker.

| MemID | MName | Phone | LockerNo |
| --- | --- | --- | --- |
| M1 | Alice | 9000000211 | 14 |
| M2 | Bob | 9000000212 | 9 |
| M3 | Carol | 9000000213 | 21 |

??? success "Answer"

    **One table.** A member has one name, one phone and one locker. Nothing here can be "many" for one member, so one row holds it all.

**3.** A **library** lets a member borrow up to three books.

| MemID | MName | Class | Book1 | Book2 | Book3 |
| --- | --- | --- | --- | --- | --- |
| M1 | Alice | XII | Wings of Fire |  |  |
| M2 | Bob | XI | Malgudi Days | The Hobbit |  |
| M3 | Carol | XII |  |  |  |

??? success "Answer"

    **Two tables:** `MEMBER(MemID, MName, Class)` and `LOAN(LoanNo, MemID, Book)`, linked by `MemID`.

    One member can have many loans. This is Fix 2: six of the nine book cells are empty, and a fourth book would need a new column.

**4.** A **bank** keeps its people and their accounts.

| PersonID | PName | City | Accounts |
| --- | --- | --- | --- |
| B1 | Alice | Kochi | 7001, 7004 |
| B2 | Bob | Delhi | 7002 |
| B3 | Carol | Pune | 7003 |

??? success "Answer"

    **Two tables:** `PERSON(PersonID, PName, City)` and `ACCOUNT(AccountNo, PersonID, Balance)`, linked by `PersonID`.

    One person can have many accounts. This is Fix 3: a list in one cell, with no place for the balance of each account.

**5.** An **exam hall** list says where each student sits in tomorrow's paper.

| RollNo | SName | Room | Seat |
| --- | --- | --- | --- |
| 11 | Alice | R1 | 1 |
| 12 | Bob | R1 | 2 |
| 13 | Carol | R2 | 1 |

??? success "Answer"

    **One table.** Each student has one room and one seat. R1 is written twice, but it is not a copy of one fact: "Alice sits in R1" and "Bob sits in R1" are two facts. If Alice is moved, Bob's row must stay as it is.

**6.** A **school** keeps the bus of each student, with the driver's phone.

| StuID | SName | BusNo | Driver | DriverPhone |
| --- | --- | --- | --- | --- |
| S1 | Alice | 4 | Frank | 9000000221 |
| S2 | Bob | 4 | Frank | 9000000221 |
| S3 | Carol | 7 | Grace | 9000000222 |

??? success "Answer"

    **Two tables:** `BUS(BusNo, Driver, DriverPhone)` and `STUDENT(StuID, SName, BusNo)`, linked by `BusNo`.

    One bus carries many students. The driver's phone is a fact about the **bus**, but it is written in the row of every student who rides in it. The link goes on the "many" side: each student's row holds one `BusNo`.

**7.** An **animal shelter** lists the animals that live there.

| PetID | PetName | Animal | ArrivedOn |
| --- | --- | --- | --- |
| A1 | Bruno | Dog | 2026-10-05 |
| A2 | Misty | Cat | 2026-10-19 |
| A3 | Rocky | Dog | 2026-11-01 |

??? success "Answer"

    **One table.** Every column is one fact about one animal: it has one name, it is one kind of animal, and it arrived on one day.

**8.** A **phone's contacts**: a contact can have any number of phone numbers.

| ContactID | CName | Mobile | Home | Office |
| --- | --- | --- | --- | --- |
| 1 | Alice | 9000000231 |  |  |
| 2 | Bob | 9000000232 |  | 0484200232 |
| 3 | Carol | 9000000233 |  |  |

??? success "Answer"

    **Two tables:** `CONTACT(ContactID, CName)` and `PHONE(PhoneNo, ContactID, Kind)`, linked by `ContactID`.

    The words say "any number", so one contact can have many. With a fixed set of columns, five of the nine cells are empty here, and a second mobile number has no place. `Kind` keeps the word mobile, home or office.

**9.** An **office** gives every employee one desk of their own.

| EmpID | EName | Dept | DeskNo |
| --- | --- | --- | --- |
| E1 | Alice | Sales | D12 |
| E2 | Bob | Accounts | D13 |
| E3 | Carol | Sales | D20 |

??? success "Answer"

    **One table.** One employee, one department, one desk. The day the office wants to store the phone number of each department, the answer changes: that would be a fact about the department, and it would be repeated.

**10.** A **repair shop** writes one row for each phone brought in.

| JobNo | CustPhone | CName | Address | Fault |
| --- | --- | --- | --- | --- |
| J1 | 9000000241 | Alice | 12 Hill Road | Screen |
| J2 | 9000000242 | Bob | 3 Lake View | Battery |
| J3 | 9000000241 | Alice | 12 Hill Road | Speaker |

??? success "Answer"

    **Two tables:** `CUSTOMER(CustPhone, CName, Address)` and `JOB(JobNo, CustPhone, Fault)`, linked by `CustPhone`.

    One customer can bring many phones. Alice's name and address are stored twice. The shop knows its customers by their phone number, so `CustPhone` can be the link.

---

*Every table with keys on this page was made in MySQL, and every answer about it was checked there.*
