# Online for 10.3: keys

*Chapter 10 · section 10.3. The book finds the keys of the store's tables; this page works out four tables with the two questions, and then gives you twelve to do.*

## Helps you understand: Two questions, worked out

For every attribute ask: **can two rows have the same value?** and **can it be NULL?** Two answers of "no" make a candidate key.

### 1. The store's customers

![The two questions asked about every attribute of CUSTOMER](../../assets/images/ch10/c10-keys-v2.png){ width="680" }

*Figure 10.5 of the book, larger. Two attributes pass, and one is chosen.*

### 2. School lockers

Each locker has a number. A locker is given to one student, and no student gets two. Some lockers are empty.

![The two questions asked about every attribute of LOCKER](../../assets/images/ch10/c10-web-locker-v1.png){ width="520" }

*`RollNo` never repeats, but it is NULL for an empty locker.*

`RollNo` is the trap. It passes the first question, because no student has two lockers. It fails the second: locker L2 is empty, and a roll number cannot find a row that has none. **One "no" is not enough.** `LockerNo` is the only candidate key, so it is the primary key, and there is no alternate key.

### 3. Cars

Every car has a registration number and an engine number. No two cars share either of them.

![The two questions asked about every attribute of CAR](../../assets/images/ch10/c10-web-car-v1.png){ width="560" }

*Two attributes pass: one is chosen, the other is the alternate key.*

Both numbers pass both questions, so there are two candidate keys. If `RegNo` is chosen as the primary key, `EngineNo` is the alternate key. If `EngineNo` were chosen, the two words would change places.

### 4. Attendance

One row says whether one student was present on one day.

![The two questions asked about every attribute of ATTENDANCE](../../assets/images/ch10/c10-web-attendance-v1.png){ width="480" }

*No attribute passes alone.*

Many students are marked on one day, so `ADate` repeats. One student is marked on many days, so `RollNo` repeats. But one student is marked only **once on one day**: the two together never repeat. They make a composite key.

![Each CustID in ORDERS points to one row of CUSTOMER](../../assets/images/ch10/c10-foreign-key-v2.png){ width="680" }

*Figure 10.6 of the book, larger: what a foreign key can and cannot hold.*

## Practice: "Find the keys"

Twelve questions. For each table, name the **candidate keys**, the **primary key** (where there is a choice, take the one that comes first in the table), the **alternate keys** and the **foreign keys**. Read the words before you look at the rows.

**1.** A school gives every student a different admission number. Roll numbers start again from 1 in every class.

**STUDENT**

| AdmNo | RollNo | SName | Class |
| --- | --- | --- | --- |
| 501 | 1 | Alice | XI |
| 502 | 2 | Bob | XI |
| 503 | 1 | Carol | XII |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `STUDENT` | `AdmNo` | `AdmNo` | none | none |

    `RollNo` 1 is in two rows, and so it does not find one student. There is only one candidate key, so there is no alternate key.

**2.** Every employee has an ID and must give a PAN. No two people have the same PAN.

**EMPLOYEE**

| EmpID | EName | PAN | Dept |
| --- | --- | --- | --- |
| E1 | Alice | AAAPA1111A | Sales |
| E2 | Bob | BBBPB2222B | Stores |
| E3 | Carol | CCCPC3333C | Sales |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `EMPLOYEE` | `EmpID`, `PAN` | `EmpID` | `PAN` | none |

    The three names are different, but only by chance: a second Alice may join tomorrow. No rule says that names cannot repeat.

**3.** An airport board. Each flight number flies once a day, every day.

**FLIGHT**

| FlightNo | FDate | Gate | Pilot |
| --- | --- | --- | --- |
| T101 | 2026-11-02 | 4 | Frank |
| T101 | 2026-11-03 | 2 | Grace |
| T205 | 2026-11-02 | 4 | Heidi |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `FLIGHT` | `FlightNo` and `FDate` together | `FlightNo` and `FDate` together | none | none |

    `FlightNo` repeats on another day, and `FDate` repeats for another flight. The two together come only once: a **composite key**.

**4.** A website: each user name is taken by one person only. Every user must give an e-mail address, and one address can be used for only one account. The phone number need not be given.

**MEMBER**

| UserName | Email | Phone | JoinedOn |
| --- | --- | --- | --- |
| alice7 | alice@example.com | 9000000301 | 2026-10-01 |
| bob_k | bob@example.com | NULL | 2026-10-01 |
| carol | carol@example.com | 9000000303 | 2026-10-09 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `MEMBER` | `UserName`, `Email` | `UserName` | `Email` | none |

    `Phone` can be NULL. Unlike the `CUSTOMER` table of the book, this table can use `Email` as a key, because here everyone must give one. **The rules decide, not the name of the column.**

**5.** A hotel numbers its rooms. The price depends on the kind of room.

**ROOM**

| RoomNo | Floor | Kind | Price |
| --- | --- | --- | --- |
| 101 | 1 | Single | 1800 |
| 102 | 1 | Double | 2600 |
| 201 | 2 | Double | 2600 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `ROOM` | `RoomNo` | `RoomNo` | none | none |

    `Floor`, `Kind` and `Price` all repeat.

**6.** A medicine shop writes one row for each batch. A batch number is never used twice. All the batches of one medicine carry the same bar code.

**MEDICINE**

| BatchNo | MName | BarCode | Expiry |
| --- | --- | --- | --- |
| B771 | Paracetamol | 890100 | 2027-06-30 |
| B772 | Cetirizine | 890200 | 2027-03-31 |
| B773 | Ibuprofen | 890300 | 2027-09-30 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `MEDICINE` | `BatchNo` | `BatchNo` | none | none |

    In these rows every attribute is different, but only by chance. The next batch of Paracetamol will repeat `MName` and `BarCode`, and two batches can expire on the same day.

**7.** A league: every team has a different name. A player plays for one team. Shirt numbers repeat from team to team.

**TEAM**

| TeamID | TName | City |
| --- | --- | --- |
| T1 | Lions | Pune |
| T2 | Bears | Kochi |

**PLAYER**

| PlayerID | PName | TeamID | ShirtNo |
| --- | --- | --- | --- |
| 1 | Alice | T1 | 7 |
| 2 | Bob | T2 | 7 |
| 3 | Carol | T1 | 10 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `TEAM` | `TeamID`, `TName` | `TeamID` | `TName` | none |
    | `PLAYER` | `PlayerID` | `PlayerID` | none | `TeamID` (points to `TEAM`) |

    `TName` is a candidate key because the words say that every team has a different name.

**8.** A bus company: a spare bus is not on any route.

**ROUTE**

| RouteNo | StartsAt | EndsAt |
| --- | --- | --- |
| R1 | Station | Airport |
| R2 | Station | College |

**BUS**

| RegNo | RouteNo | Seats |
| --- | --- | --- |
| KL07B1001 | R1 | 40 |
| KL07B1002 | R1 | 40 |
| KL07B1003 | NULL | 32 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `ROUTE` | `RouteNo` | `RouteNo` | none | none |
    | `BUS` | `RegNo` | `RegNo` | none | `RouteNo` (points to `ROUTE`) |

    `RouteNo` in `BUS` repeats, and it is NULL for the spare bus. Both are allowed for a foreign key.

**9.** A hospital: every doctor has a licence, and no two licences have the same number. Each appointment gets a new number.

**DOCTOR**

| DocID | DName | LicenceNo |
| --- | --- | --- |
| D1 | Grace | MC4410 |
| D2 | Frank | MC4502 |

**APPOINTMENT**

| ApptNo | DocID | Patient | ADate |
| --- | --- | --- | --- |
| 1 | D1 | Alice | 2026-11-10 |
| 2 | D1 | Bob | 2026-11-10 |
| 3 | D2 | Alice | 2026-11-12 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `DOCTOR` | `DocID`, `LicenceNo` | `DocID` | `LicenceNo` | none |
    | `APPOINTMENT` | `ApptNo` | `ApptNo` | none | `DocID` (points to `DOCTOR`) |

    The same patient, the same doctor and the same date can all come again, so only `ApptNo` identifies an appointment.

**10.** A shop's bills: an item is written only once on a bill, with its quantity.

**BILL**

| BillNo | BDate | Total |
| --- | --- | --- |
| 901 | 2026-11-02 | 340 |
| 902 | 2026-11-02 | 120 |

**BILLITEM**

| BillNo | Item | Qty |
| --- | --- | --- |
| 901 | Pen | 4 |
| 901 | Notebook | 2 |
| 902 | Pen | 6 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `BILL` | `BillNo` | `BillNo` | none | none |
    | `BILLITEM` | `BillNo` and `Item` together | `BillNo` and `Item` together | none | `BillNo` (points to `BILL`) |

    In `BILLITEM`, `BillNo` repeats and `Item` repeats, but the two together do not: a composite key. `BillNo` is also a foreign key. Here it cannot be NULL, because it is a part of the primary key.

**11.** A publisher: each book is by one author. Authors need not give an e-mail address.

**AUTHOR**

| AuthorID | AName | Email |
| --- | --- | --- |
| A1 | Heidi | heidi@example.com |
| A2 | Frank | NULL |

**BOOK**

| ISBN | Title | AuthorID | Price |
| --- | --- | --- | --- |
| 97801 | First Steps | A1 | 250 |
| 97802 | Second Steps | A1 | 300 |
| 97803 | First Steps | A2 | 275 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `AUTHOR` | `AuthorID` | `AuthorID` | none | none |
    | `BOOK` | `ISBN` | `ISBN` | none | `AuthorID` (points to `AUTHOR`) |

    Two books can have the same title. Each book has its own ISBN.

**12.** A passport office: a person has at most one passport, and every passport belongs to one person.

**PERSON**

| PersonID | PName | BirthDate |
| --- | --- | --- |
| 1 | Alice | 2008-04-12 |
| 2 | Bob | 2007-12-30 |
| 3 | Carol | 2008-04-12 |

**PASSPORT**

| PassNo | PersonID | Expiry |
| --- | --- | --- |
| Z100 | 1 | 2031-05-01 |
| Z101 | 3 | 2032-01-15 |

??? success "Answer"

    | Table | Candidate keys | Primary key | Alternate keys | Foreign keys |
    | --- | --- | --- | --- | --- |
    | `PERSON` | `PersonID` | `PersonID` | none | none |
    | `PASSPORT` | `PassNo`, `PersonID` | `PassNo` | `PersonID` | `PersonID` (points to `PERSON`) |

    A hard one. In `PASSPORT`, `PersonID` points to `PERSON`, so it is a foreign key. But a person has at most one passport, and every passport has an owner, so here it cannot repeat or be NULL: it is a candidate key too.

---

*Every table with keys on this page was made in MySQL, and every answer about it was checked there.*
