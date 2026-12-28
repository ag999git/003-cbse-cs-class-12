"""Chapter 10 online: 36 new questions by type (28 Dec 2026; online plan section 4). The answer directly below, with Why.
Checked here: the case-study tables and their answers in MySQL; the counts by arithmetic; no question repeats a printed one.
Run:  py -3.12 -X utf8 tools/ch10_questions.py   (from the repository folder)."""
import difflib
import re

from ch10_common import MD, checks, head, ok, table, values, write
from ch10_pages import N, T, test
from store_data_v2 import store

P = 'Based on: CBSE '
MCQ = [
    ('In a table of results, `Grade` can only be one of {A, B, C, D, E}. This set of values is called the ________ of `Grade`. (a) tuple (b) degree (c) domain (d) schema',
     '(c)', 'the domain is every value the attribute may take, even if no student has an E today.', 'E', '10.2', P + 'sample paper 2026–27'),
    ('A table has five candidate keys. One of them is chosen as the primary key. How many alternate keys are there? (a) 1 (b) 4 (c) 5 (d) 6',
     '(b)', 'the candidate keys that are not chosen are the alternate keys: 5 − 1 = 4.', 'E', '10.3', P + '2026'),
    ('A relation has 7 columns and 12 rows. One column is removed and 5 rows are added. Its degree is now (a) 6 (b) 8 (c) 11 (d) 17',
     '(a)', 'the degree counts only columns: 7 − 1 = 6. (17 is the new cardinality.)', 'E', '10.4', P + 'sample paper 2025–26'),
    ('A relation has 9 tuples and 3 attributes. 2 tuples are removed and 2 attributes are added. Its cardinality is now (a) 5 (b) 7 (c) 9 (d) 11',
     '(b)', 'the cardinality counts only tuples: 9 − 2 = 7. (5 is the new degree.)', 'E', '10.4', P + '2026'),
    ('`TeamID` is the primary key of `TEAM`. The table `PLAYER` has a column `TeamID` that says which team each player is in. In `PLAYER`, `TeamID` is (a) a primary key (b) an alternate key (c) a composite key (d) a foreign key',
     '(d)', 'its values come from the primary key of another table. It repeats, because a team has many players.', 'E', '10.3', P + 'sample paper 2026–27'),
    ('A customer\'s address is in two rows. It is changed in one row only. The table now has (a) data isolation (b) inconsistent data (c) a new schema (d) a higher degree',
     '(b)', 'two copies of one fact no longer agree. The redundancy was there before; the change made it an inconsistency.', 'E', '10.1', ''),
    ('Which of these can be NULL? (a) a primary key (b) a candidate key (c) an alternate key (d) a foreign key',
     '(d)', 'the first three must be able to identify every row. A foreign key may have nothing to point to.', 'M', '10.3', P + '2025 (supplementary)'),
    ('Each product of the store comes in several colours. Where should the colours be kept? (a) in one cell of `PRODUCT`, with commas (b) in columns `Colour1`, `Colour2`, `Colour3` (c) in a new table with `PCode` and `Colour` (d) in the name of the product',
     '(c)', 'one product can have many colours, so they need a table of their own, linked by `PCode`.', 'M', '10.1', ''),
    ('Which of these breaks a rule of a relation? (a) a cell that holds `Red, Blue` (b) a cell that holds NULL (c) two rows with the same city (d) a table with one column',
     '(a)', 'each cell holds one value, never a list. The other three are all allowed.', 'M', '10.2', ''),
    ('The DBMS keeps, for its own use, a description of the tables and their columns. This is the (a) data dictionary (b) domain (c) state (d) foreign key',
     '(a)', 'the state is the data in the tables; the data dictionary describes the tables.', 'E', '10.1', 'Based on: NCERT, Chapter 8, Exercise 1'),
]
FILL = [
    ('In the relational model, a column of a table is called an ________.', 'attribute', 'a row is a tuple, and the table is a relation.', 'E', '10.2', ''),
    ('The candidate keys of a table are its primary key and its ________ keys.', 'alternate', 'every candidate key is either the one chosen or one of those left over.', 'E', '10.3', ''),
    ('The tables of a database, their columns and their links, without the data, are its ________.', 'schema', 'the data at one moment is the state.', 'E', '10.1', ''),
    ('A relation with 6 attributes and no tuples has cardinality ________.', '0', 'the cardinality counts tuples, and there are none. The degree is still 6.', 'E', '10.2', ''),
    ('The full form of DBMS is ________.', 'database management system', 'it is the software, such as MySQL; the data it looks after is the database.', 'E', '10.1', ''),
]
TF = [
    ('An alternate key can be NULL in some rows.', 'False', 'an alternate key is a candidate key, and a candidate key is never NULL.', 'M', '10.3', ''),
    ('Two tables of a database can both have an attribute called `CustID`.', 'True', 'attribute names must be different inside **one** table. `CUSTOMER` and `ORDERS` both have `CustID`, and that is how they are linked.', 'E', '10.2', ''),
    ('The primary key of a table must always be a number.', 'False', 'it can be text, such as C101. It must only be different in every row, and never NULL.', 'E', '10.3', ''),
    ('Removing a column changes the schema of the database.', 'True', 'the schema is the design, and the columns are part of it.', 'E', '10.4', ''),
    ('Splitting one table into two linked tables removes every repeated value.', 'False', 'the linking value still repeats: C101 is in two orders. It is the **facts** about the customer that are no longer repeated.', 'M', '10.1', ''),
    ('One attribute can be a foreign key and also a part of the primary key of the same table.', 'True', 'in a table of the items on each bill, `BillNo` points to the bills, and `BillNo` with `Item` identifies a row.', 'H', '10.3', ''),
]
AR = [
    ('`Name` is a poor primary key for a table of customers.', 'Two customers can have the same name.', '(a)', 'both are true, and R is exactly the reason.', 'E', '10.3', ''),
    ('The order of the rows of a relation does not matter.', 'No two tuples of a relation are exactly the same.', '(b)', 'both are rules of a relation, but one is not the reason for the other.', 'M', '10.2', ''),
    ('Adding a column to a table increases its cardinality.', 'When a column is added, every row gets a new cell.', '(d)', 'A is false: no row is added, so the degree grows and the cardinality does not. R is true.', 'M', '10.4', ''),
    ('A table can have two foreign keys.', 'A table can have two primary keys.', '(c)', 'A is true: `ORDERS` has two. R is false: only one candidate key is chosen as the primary key.', 'E', '10.3', ''),
    ('Keeping the same data in two files can lead to inconsistency.', 'One copy may be changed while the other is not.', '(a)', 'both are true, and R says how it happens.', 'E', '10.1', ''),
    ('A primary key can be NULL when its value is not known yet.', 'NULL marks a value that is missing or not known.', '(d)', 'R is the meaning of NULL. A is false: a primary key must identify every row, so it is never NULL.', 'M', '10.3', P + '2025 (supplementary)'),
]
DEFINE = [
    ('Define **candidate key**, and give one example.', 1, 'A candidate key is an attribute that can identify every row of a table: no two rows have the same value in it, and it is never NULL. Example: `AdmNo` in a table of the students of a school.', 'E', '10.3', ''),
    ('What is the difference between a tuple and an attribute? Give one of each from `CUSTOMER`.', 2, 'A tuple is a row: all the facts about one customer, such as the row of C102, Bob. An attribute is a column: one kind of fact about every customer, such as `City`.', 'E', '10.2', ''),
    ('What is a composite key? Give an example.', 2, 'A composite key is a primary key made of two or more attributes, used when no single attribute can identify a row. Example: in `ATTENDANCE(ADate, RollNo, Status)`, a date repeats and a roll number repeats, but `ADate` and `RollNo` together do not.', 'M', '10.3', ''),
    ('Give two differences between keeping data in files and keeping it in a database with a DBMS.', 2, 'Any two: (1) The same data is often repeated in several files; in linked tables it is kept once. (2) With files, a new question needs a new program; a DBMS answers questions in SQL. (3) If the format of a file changes, the programs that read it must change; a DBMS stands between the programs and the stored data. (4) A DBMS can let each user see only what they need; this is hard with files.', 'E', '10.1', 'Based on: NCERT, Chapter 8, Exercise 5'),
    ('The `Balance` of one account is 0, and that of another is NULL. What does each of them tell you?', 2, '0 is a value: there is no money in the account. NULL means that there is no value, or that it is not known: the bank cannot say how much there is.', 'E', '10.2', ''),
]


def cases(db):
    """Four case studies; every answer about a key or a row is asked of MySQL."""
    out = []
    # 1: a music school
    te = T('TEACHER', ['TID', 'TName', 'Phone'], [['T1', 'Grace', '9000000401'], ['T2', 'Heidi', '9000000402']], ['TID', 'Phone'], (), ['TID'])
    co = T('COURSE', ['CNo', 'Instrument', 'TID', 'Fee'], [['1', 'Guitar', 'T1', '1500'], ['2', 'Piano', 'T2', '2000'], ['3', 'Violin', 'T1', '1800'], ['4', 'Drums', N, '1600']],
           ['CNo'], ['TID'], ['CNo'], {'TID': ('TEACHER', 'TID')})
    ok(set(test(db, te)) == {'TID', 'Phone'} and test(db, co) == ['CNo'])
    ok('1452' in db.error("INSERT INTO x_COURSE VALUES ('5','Flute','T3','1500')") and db.error("INSERT INTO x_COURSE VALUES ('5','Flute','T2','1500')") == '')
    out.append(('A music school keeps two tables. Every teacher must give a phone number, and no two give the same one. A new course may wait for its teacher.', [te, co],
                '(a) Name the candidate keys of `TEACHER`. (b) `TID` is its primary key. What is `Phone` then? (c) Name the foreign key of `COURSE`. Why is it NULL in the last row? (d) Can the row 5, Flute, T3, 1500 be added to `COURSE`?',
                '(a) `TID` and `Phone`. (b) An alternate key. (c) `TID`; the Drums course has no teacher yet, and a foreign key can be NULL. (d) No: there is no teacher T3 in `TEACHER`.',
                'M', '10.3', 'Based on: NCERT, Chapter 8, Exercises 12 and 13'))
    # 2: cycles for hire
    cy = T('CYCLE', ['CycleNo', 'FrameNo', 'Kind'], [['1', 'F880', 'City'], ['2', 'F881', 'Mountain'], ['3', 'F917', 'City']], ['CycleNo', 'FrameNo'], (), ['CycleNo'])
    hi = T('HIRE', ['HireNo', 'CycleNo', 'HDate', 'Hours'], [['51', '1', '2026-11-07', '2'], ['52', '3', '2026-11-07', '1'], ['53', '1', '2026-11-08', '4']],
           ['HireNo'], (), ['HireNo'], {'CycleNo': ('CYCLE', 'CycleNo')})
    test(db, cy)
    test(db, hi)
    db.query("ALTER TABLE x_HIRE ADD Paid INT; INSERT INTO x_HIRE VALUES ('54','2','2026-11-08','1',50),('55','3','2026-11-09','2',90)")
    ok((len(db.columns('x_HIRE')), db.query('SELECT COUNT(*) FROM x_HIRE')) == (5, [['5']]))
    out.append(('A park hires out cycles. Each cycle has a number painted on it, and a frame number that no other cycle has. Each hire gets a new number.', [cy, hi],
                '(a) Give the degree and the cardinality of `HIRE`. (b) Why can `CycleNo` not be the primary key of `HIRE`? (c) What is `CycleNo` called in `HIRE`? (d) The park adds a column `Paid` and two new hires. Give the new degree and cardinality of `HIRE`.',
                '(a) Degree 4, cardinality 3. (b) It repeats: cycle 1 was hired twice. (c) A foreign key; it points to the primary key of `CYCLE`. (d) Degree 5, cardinality 5.',
                'M', '10.3, 10.4', ''))
    # 3: one table to split
    pay = T('PAYMENT', ['SID', 'SName', 'Phone', 'PayDate', 'Amount'], [['S1', 'Alice', '9000000411', '2026-09-01', '3000'], ['S2', 'Bob', '9000000412', '2026-09-01', '3000'],
            ['S1', 'Alice', '9000000411', '2026-10-01', '3000'], ['S1', 'Alice', '9000000411', '2026-11-01', '3000']])
    s = T('STUDENT', ['SID', 'SName', 'Phone'], [['S1', 'Alice', '9000000411'], ['S2', 'Bob', '9000000412']], ['SID'], (), ['SID'])
    q = T('PAID', ['PayNo', 'SID', 'PayDate', 'Amount'], [['1', 'S1', '2026-09-01', '3000'], ['2', 'S2', '2026-09-01', '3000'], ['3', 'S1', '2026-10-01', '3000'], ['4', 'S1', '2026-11-01', '3000']],
          ['PayNo'], (), ['PayNo'], {'SID': ('STUDENT', 'SID')})
    test(db, s)
    test(db, q)
    back = db.query('SELECT x_PAID.SID, SName, Phone, PayDate, Amount FROM x_PAID, x_STUDENT WHERE x_PAID.SID = x_STUDENT.SID ORDER BY PayNo')
    ok(back == pay['rows'], back)
    out.append(('A dance class writes one row for every payment.', [pay],
                '(a) Which facts about Alice are stored three times? What is this called? (b) Alice gets a new phone number, and it is changed in two of the rows. What is the problem now? (c) Design two tables that store each fact once. (d) Name the attribute that links them, and say where it can repeat.',
                '(a) Her name and phone number: redundancy. (b) Inconsistency: her rows do not agree about her number. (c) `STUDENT(SID, SName, Phone)` and `PAID(PayNo, SID, PayDate, Amount)`. (d) `SID`. It comes once in `STUDENT`, and it can repeat in `PAID`, because a student pays many times.',
                'M', '10.1', ''))
    # 4: marks, a composite key
    m = T('MARKS', ['RollNo', 'Subject', 'Marks'], [['11', 'Physics', '71'], ['11', 'Maths', '88'], ['12', 'Physics', '64'], ['12', 'Maths', N]], (), ['Marks'], ['RollNo', 'Subject'])
    test(db, m)
    rows = {'e1': ['12', 'Physics', '70'], 'e2': ['13', 'Physics', '55']}
    ok('1062' in db.error(f'INSERT INTO x_MARKS VALUES {values(rows["e1"])}') and db.error(f'INSERT INTO x_MARKS VALUES {values(rows["e2"])}') == '')
    out.append(('One row holds the marks of one student in one subject, out of 100. A student who was absent has NULL.', [m],
                '(a) Can `RollNo` be the primary key? Give the reason. (b) Which attributes together make the primary key, and what is such a key called? (c) What is the domain of `Marks`? (d) Can the row 12, Physics, 70 be added?',
                '(a) No: each roll number comes once for every subject, so it repeats. (b) `RollNo` and `Subject` together: a composite key. (c) The whole numbers from 0 to 100. (d) No: 12 with Physics is there already, and a primary key cannot repeat.',
                'M', '10.2, 10.3', ''))
    return out


def tag(d, sec, based):
    return f'*({d} · {sec}' + (f' · {based}' if based else '') + ')*'


def page(name, title, n, note, body):
    body = body.replace('_' * 8, r'\_' * 8)            # a row of _ alone is read as bold by Markdown
    write(f'questions/{name}.md', f'# Chapter 10: Database concepts: {title} ({n})\n\n*Chapter 10 · Questions (online). {note} Try each one first. The '
          'difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None '
          'repeats a question printed in the book.*\n\n' + body)
    ALL.append((name, title, n))


ALL = []
if __name__ == '__main__':
    with store() as db:
        CASE = cases(db)
    one = lambda items: ''.join(f'**Q{i}.** {q} {tag(d, s, b)}\n\n**Answer.** {a}. *Why:* {w}\n\n' for i, (q, a, w, d, s, b) in enumerate(items, 1))
    page('01-mcq', 'multiple-choice questions', len(MCQ), 'One mark each.', one(MCQ))
    page('02-fill-in', 'fill in the blanks', len(FILL), 'One mark each.', one(FILL))
    page('03-true-false', 'true or false', len(TF), 'One mark each.', one(TF))
    page('04-assertion-reason', 'assertion and reason', len(AR), 'One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does '
         'not explain A. (c) A is true, R is false. (d) A is false, R is true.',
         ''.join(f'**Q{i}.** **A:** {a} **R:** {r} {tag(d, s, b)}\n\n**Answer.** {x}. *Why:* {w}\n\n' for i, (a, r, x, w, d, s, b) in enumerate(AR, 1)))
    page('05-define-and-differentiate', 'define and differentiate', len(DEFINE), 'The marks are in square brackets.',
         ''.join(f'**Q{i}.** {q} [{k}] {tag(d, s, b)}\n\n**Answer.** {a}\n\n' for i, (q, k, a, d, s, b) in enumerate(DEFINE, 1)))
    page('06-case-studies', 'case studies', len(CASE), 'Four marks each, one for each part.',
         ''.join(f'**Q{i}.** {q} [4] {tag(d, s, b)}\n\n' + ''.join(f'**{t["name"]}**\n\n' + table(t['cols'], t['rows']) for t in ts) + f'{parts}\n\n**Answer.** {a}\n\n'
                 for i, (q, ts, parts, a, d, s, b) in enumerate(CASE, 1)))
    total = sum(n for *_, n in ALL)
    ok(total == 36 and [n for *_, n in ALL] == [10, 5, 6, 6, 5, 4], total)
    ok((5 - 1, 7 - 1, 12 + 5, 9 - 2, 3 + 2) == (4, 6, 17, 7, 5))
    for i, (q, a, *_r) in enumerate(MCQ):
        ok(all(f'({x})' in q for x in 'abcd') and a in q, i)
    # none printed in the chapter
    plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`]|\([a-dA-D]\).*', '', s)).strip().lower()
    printed = [plain(x) for x in re.findall(r'^\*\*(?:Q?\d+\.)\*\* (.+)$', MD, re.M)] + [plain(x) for x in re.findall(r'^\*\*(?:Define|Differentiate)\.\*\* (.+)$', MD, re.M)]
    ok(len(printed) >= 40, len(printed))
    mine = [x[0] for x in MCQ + FILL + TF + DEFINE + CASE] + [f'A: {a} R: {r}' for a, r, *_ in AR]
    near = sorted(((difflib.SequenceMatcher(None, plain(a), b).ratio(), plain(a)[:90], b[:90]) for a in mine for b in printed), reverse=True)[:4]
    for x in near:
        print(round(x[0], 2), '|', x[1], '|', x[2])
    ok(near[0][0] < 0.9, near[0])
    based = sum('CBSE' in x[-1] for x in MCQ + FILL + TF + AR + DEFINE + CASE)
    write('questions/index.md', '# Chapter 10: Database concepts: questions\n\n*Chapter 10 · Questions (online). '
          f'{total} questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], [[f'[{t[0].upper() + t[1:]}]({n}.md)', k] for n, t, k in ALL] + [['**All**', f'**{total}**']], 'lc')
          + f'{based} of them are rewritten from the CBSE board papers of 2025 and 2026 and the sample papers of 2025–26 and 2026–27, with new values; each names its paper. There is more practice on the pages of '
          'the sections: [one table or two?](../more-10-1-why-databases.md), [degree, cardinality and domain](../more-10-2-relational-model.md), '
          '[find the keys](../more-10-3-keys.md) and [fifteen changes](../more-10-4-when-the-table-changes.md).\n')
    print(total, 'questions;', based, 'from papers;', checks[0], 'checks passed')
