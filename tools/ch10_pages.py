"""Chapter 10 online: the four section pages (28 Dec 2026; online plan section 3).
  10.1  One table or two?      10 tables
  10.2  Degree, cardinality    10 tables
  10.3  Two questions, worked  4 tables;  Find the keys, 12 (six single tables, six pairs)
  10.4  Fifteen changes
Every table is made in MySQL: the rows shown are accepted, the candidate keys are those the rules give, a wrong link and a
repeated or missing primary key are refused, every degree and cardinality is counted there, every change is done there.
Run after ch10_figures.py:  py -3.12 -X utf8 tools/ch10_pages.py   (from the repository folder)."""
from ch10_common import candidates, checks, fig, fold, head, make, ok, scheme, table, values, write
from store_data_v2 import store

N = 'NULL'

# ------------------------------------------------------------------------------------------------ 10.1
# (setting and rule, attributes, rows, None or the two tables [(name, attributes, primary key, foreign key)], the reason)
SPLIT = [
    ('A **clinic** writes one row for every visit.', ['PatID', 'PName', 'Phone', 'VisitDate', 'Doctor'],
     [['P1', 'Alice', '9000000201', '2026-11-02', 'Dr Rao'], ['P2', 'Bob', '9000000202', '2026-11-02', 'Dr Sen'],
      ['P1', 'Alice', '9000000201', '2026-11-16', 'Dr Rao']],
     [('PATIENT', ['PatID', 'PName', 'Phone'], 'PatID', None), ('VISIT', ['VisitNo', 'PatID', 'VisitDate', 'Doctor'], 'VisitNo', 'PatID')],
     'One patient can make many visits. Alice\'s name and phone are written again for each visit, as in Fix 1 of the book.'),
    ('A **gym** gives each member exactly one locker.', ['MemID', 'MName', 'Phone', 'LockerNo'],
     [['M1', 'Alice', '9000000211', '14'], ['M2', 'Bob', '9000000212', '9'], ['M3', 'Carol', '9000000213', '21']],
     None, 'A member has one name, one phone and one locker. Nothing here can be "many" for one member, so one row holds it all.'),
    ('A **library** lets a member borrow up to three books.', ['MemID', 'MName', 'Class', 'Book1', 'Book2', 'Book3'],
     [['M1', 'Alice', 'XII', 'Wings of Fire', '', ''], ['M2', 'Bob', 'XI', 'Malgudi Days', 'The Hobbit', ''],
      ['M3', 'Carol', 'XII', '', '', '']],
     [('MEMBER', ['MemID', 'MName', 'Class'], 'MemID', None), ('LOAN', ['LoanNo', 'MemID', 'Book'], 'LoanNo', 'MemID')],
     'One member can have many loans. This is Fix 2: six of the nine book cells are empty, and a fourth book would need a new column.'),
    ('A **bank** keeps its people and their accounts.', ['PersonID', 'PName', 'City', 'Accounts'],
     [['B1', 'Alice', 'Kochi', '7001, 7004'], ['B2', 'Bob', 'Delhi', '7002'], ['B3', 'Carol', 'Pune', '7003']],
     [('PERSON', ['PersonID', 'PName', 'City'], 'PersonID', None), ('ACCOUNT', ['AccountNo', 'PersonID', 'Balance'], 'AccountNo', 'PersonID')],
     'One person can have many accounts. This is Fix 3: a list in one cell, with no place for the balance of each account.'),
    ('An **exam hall** list says where each student sits in tomorrow\'s paper.', ['RollNo', 'SName', 'Room', 'Seat'],
     [['11', 'Alice', 'R1', '1'], ['12', 'Bob', 'R1', '2'], ['13', 'Carol', 'R2', '1']],
     None, 'Each student has one room and one seat. R1 is written twice, but it is not a copy of one fact: "Alice sits in R1" and '
     '"Bob sits in R1" are two facts. If Alice is moved, Bob\'s row must stay as it is.'),
    ('A **school** keeps the bus of each student, with the driver\'s phone.', ['StuID', 'SName', 'BusNo', 'Driver', 'DriverPhone'],
     [['S1', 'Alice', '4', 'Frank', '9000000221'], ['S2', 'Bob', '4', 'Frank', '9000000221'], ['S3', 'Carol', '7', 'Grace', '9000000222']],
     [('BUS', ['BusNo', 'Driver', 'DriverPhone'], 'BusNo', None), ('STUDENT', ['StuID', 'SName', 'BusNo'], 'StuID', 'BusNo')],
     'One bus carries many students. The driver\'s phone is a fact about the **bus**, but it is written in the row of every student '
     'who rides in it. The link goes on the "many" side: each student\'s row holds one `BusNo`.'),
    ('An **animal shelter** lists the animals that live there.', ['PetID', 'PetName', 'Animal', 'ArrivedOn'],
     [['A1', 'Bruno', 'Dog', '2026-10-05'], ['A2', 'Misty', 'Cat', '2026-10-19'], ['A3', 'Rocky', 'Dog', '2026-11-01']],
     None, 'Every column is one fact about one animal: it has one name, it is one kind of animal, and it arrived on one day.'),
    ('A **phone\'s contacts**: a contact can have any number of phone numbers.', ['ContactID', 'CName', 'Mobile', 'Home', 'Office'],
     [['1', 'Alice', '9000000231', '', ''], ['2', 'Bob', '9000000232', '', '0484200232'], ['3', 'Carol', '9000000233', '', '']],
     [('CONTACT', ['ContactID', 'CName'], 'ContactID', None), ('PHONE', ['PhoneNo', 'ContactID', 'Kind'], 'PhoneNo', 'ContactID')],
     'The words say "any number", so one contact can have many. With a fixed set of columns, five of the nine cells are empty here, '
     'and a second mobile number has no place. `Kind` keeps the word mobile, home or office.'),
    ('An **office** gives every employee one desk of their own.', ['EmpID', 'EName', 'Dept', 'DeskNo'],
     [['E1', 'Alice', 'Sales', 'D12'], ['E2', 'Bob', 'Accounts', 'D13'], ['E3', 'Carol', 'Sales', 'D20']],
     None, 'One employee, one department, one desk. The day the office wants to store the phone number of each department, '
     'the answer changes: that would be a fact about the department, and it would be repeated.'),
    ('A **repair shop** writes one row for each phone brought in.', ['JobNo', 'CustPhone', 'CName', 'Address', 'Fault'],
     [['J1', '9000000241', 'Alice', '12 Hill Road', 'Screen'], ['J2', '9000000242', 'Bob', '3 Lake View', 'Battery'],
      ['J3', '9000000241', 'Alice', '12 Hill Road', 'Speaker']],
     [('CUSTOMER', ['CustPhone', 'CName', 'Address'], 'CustPhone', None), ('JOB', ['JobNo', 'CustPhone', 'Fault'], 'JobNo', 'CustPhone')],
     'One customer can bring many phones. Alice\'s name and address are stored twice. The shop knows its customers by their phone '
     'number, so `CustPhone` can be the link.'),
]


def page1(db):
    md = head('Online for 10.1: why databases', 'section 10.1', 'The book has the story of Alice\'s second order: three fixes that '
              'fail, and two tables that work. This page has ten small tables, for you to decide')
    md += ('## Practice: One table or two?\n\nAsk the question of Figure 10.3 about each table: **can one of these have many of '
           'those?** If no fact in the table can be "many", it stays one table. If one can, write the two tables and the column that '
           'links them; a table that has no number of its own, such as the visits of a clinic, may be given one. Then open the answer.\n\n')
    two = 0
    for k, (rule, cols, rows, parts, why) in enumerate(SPLIT, 1):
        md += f'**{k}.** {rule}\n\n' + table(cols, rows)
        if parts is None:
            md += fold('**One table.** ' + why)
            continue
        two += 1
        (a, ac, apk, _), (b, bc, bpk, fk) = parts
        link = fk
        make(db, a, ac, [], [apk], pk=[apk])
        make(db, b, bc, [], [bpk], pk=[bpk], fk={link: (a, link)})
        one = [f'v{i}' for i in range(len(ac))]
        many = lambda n: values([one[ac.index(link)] if c == link else f'{c}{n}{i}' for i, c in enumerate(bc)])
        ok(db.error(f'INSERT INTO x_{a} VALUES {values(one)}; INSERT INTO x_{b} VALUES {many(1)}, {many(2)}') == '', (k, 'one has many'))
        ok('1452' in db.error(f'INSERT INTO x_{b} VALUES {many(3)}'), (k, 'a wrong link'))
        db.query(f'DROP TABLE x_{b}, x_{a}')
        md += fold(f'**Two tables:** {scheme(a, ac)} and {scheme(b, bc)}, linked by `{link}`.\n\n{why}')
    ok((len(SPLIT), two) == (10, 6))
    empty = lambda k, cs: sum(r[SPLIT[k][1].index(c)] == '' for r in SPLIT[k][2] for c in cs)
    ok(empty(2, ['Book1', 'Book2', 'Book3']) == 6 and empty(7, ['Mobile', 'Home', 'Office']) == 5, 'empty cells')
    write('more-10-1-why-databases.md', md, foot=True)


# ------------------------------------------------------------------------------------------------ 10.2
# (name, attributes, rows or None, the attribute asked, its domain, a note)
COUNT = [
    ('RESULT', ['RollNo', 'SName', 'Marks'], [['11', 'Alice', '78'], ['12', 'Bob', '64'], ['13', 'Carol', '91']], 'Marks',
     'the whole numbers from 0 to 100 (the paper is out of 100)', 'The domain is not {64, 78, 91}: those are only the values that are there now.', 'The paper is out of 100, and marks are whole numbers.'),
    ('ATTEND', ['ADate', 'RollNo', 'Status'], [['2026-11-02', '11', 'P'], ['2026-11-02', '12', 'P'], ['2026-11-02', '13', 'P'],
     ['2026-11-03', '11', 'P'], ['2026-11-03', '12', 'P'], ['2026-11-03', '13', 'P']], 'Status', '{P, A}',
     'Everybody was present, so no A is in the table, but A may come tomorrow.', 'P is present, A is absent.'),
    ('FIXTURE', ['MatchNo', 'Home', 'Away', 'Winner'], [['1', 'Lions', 'Tigers', 'Lions'], ['2', 'Bears', 'Wolves', N],
     ['3', 'Lions', 'Bears', N]], 'Winner', '{Lions, Tigers, Bears, Wolves}',
     'Two matches are not played yet, so their winner is NULL. Those tuples are counted like any other.', 'Four teams play: Lions, Tigers, Bears and Wolves.'),
    ('FLAVOUR', ['FName'], [['Vanilla'], ['Mango'], ['Chocolate'], ['Kesar']], 'FName', 'the names of the flavours the shop may sell',
     'A relation may have only one attribute. The heading `FName` is not a tuple.', 'An ice-cream shop\'s list.'),
    ('WISHLIST', ['CustID', 'PCode', 'AddedOn'], [], 'PCode', 'the product codes of the store',
     'A table with no rows is still a table. Its cardinality is 0.', 'The store has just made this table, and nobody has used it yet.'),
    ('BUS', ['BusNo', 'Route', 'Seats', 'Driver'], None, 'Seats', 'the whole numbers above 0',
     'The brackets show only the attributes, so the cardinality cannot be found.', 'Only the design is given, not the rows.'),
    ('HOUSE', ['AdmNo', 'SName', 'Class', 'House'], [['501', 'Alice', 'XII', 'Red'], ['502', 'Bob', 'XII', 'Blue'],
     ['503', 'Carol', 'XI', 'Red'], ['504', 'Dave', 'XI', 'Red'], ['505', 'Frank', 'XII', 'Green']], 'House', '{Red, Blue, Green, Yellow}',
     'No student shown is in Yellow house, but the house exists.', 'The school has four houses: Red, Blue, Green and Yellow.'),
    ('SONG', ['SongNo', 'Title', 'Singer', 'Seconds', 'Likes'], [['1', 'Rain', 'Heidi', '201', '15'], ['2', 'Rain', 'Frank', '188', '0']],
     'Seconds', 'the whole numbers above 0', 'Two songs have the same title, but the tuples are different. 0 likes is a value, not NULL.', 'A music app\'s table.'),
    ('SEAT', ['SeatRow', 'SeatNo'], [['A', '1'], ['A', '2'], ['A', '3'], ['B', '1'], ['B', '2'], ['B', '3']], 'SeatRow', '{A, B}',
     'Every tuple is different from every other, although each attribute repeats.', 'A small hall has two rows, A and B, of three seats each.'),
    ('PARCEL', ['PNo', 'City', 'Weight', 'SentOn', 'ReachedOn', 'Rider'], [['81', 'Pune', '2', '2026-11-02', '2026-11-05', 'Grace'],
     ['82', 'Kochi', '1', '2026-11-04', N, N], ['83', 'Pune', '4', '2026-11-04', '2026-11-06', 'Heidi'], ['84', 'Delhi', '3', '2026-11-05', N, N]],
     'ReachedOn', 'the dates on which a parcel can arrive', 'Two parcels are still on the way, so two of their values are NULL.', 'A parcel company\'s table.'),
]


def page2(db):
    md = head('Online for 10.2: the relational model', 'section 10.2', 'The book has the words on the store\'s `PRODUCT` and `ORDERS` '
              'tables; this page has the picture larger, and ten more tables to count')
    md += fig('c10-relation-v1.png', 'The PRODUCT table with relation, attribute, tuple, domain, degree and cardinality labelled',
              'Figure 10.4 of the book, larger.')
    md += ('## Practice: Degree, cardinality and domain\n\nFor each table give three things: its **degree**, its **cardinality**, and the '
           '**domain** of the attribute named. Then open the answer.\n\n')
    for k, (name, cols, rows, attr, dom, note, words) in enumerate(COUNT, 1):
        md += f'**{k}.** {words} What is the domain of `{attr}`?\n\n'
        if rows:
            md += f'**{name}**\n\n' + table(cols, rows)
        else:
            md += scheme(name, cols) + (', with no rows.\n\n' if rows is not None else '\n\n')
        optional = {c for r in rows or [] for c, v in zip(cols, r) if v == N}
        make(db, name, cols, rows or [], optional=optional)
        deg = len(db.columns(f'x_{name}'))
        card = int(db.query(f'SELECT COUNT(*) FROM x_{name}')[0][0])
        ok((deg, card) == (len(cols), len(rows or [])), name)
        db.query(f'DROP TABLE x_{name}')
        if rows:
            ok(len({tuple(r) for r in rows}) == len(rows), (name, 'two tuples the same'))
        if dom.startswith('{'):
            allowed = set(dom.strip('{}').split(', '))
            ok({r[cols.index(attr)] for r in rows} - {N} <= allowed, (name, dom))
        md += fold(f'**Degree {deg}. Cardinality {card if rows is not None else "not known"}. Domain of `{attr}`:** {dom}.\n\n{note}')
    ok(len(COUNT) == 10)
    md += ('## Practice: Flashcards\n\nThe seven new words of section 10.2, relation, attribute, tuple, domain, degree, cardinality and '
           'NULL, are on the [flashcards of the chapter](flashcards.md), with the other words. Click a card to turn it over.\n\n')
    write('more-10-2-relational-model.md', md, foot=True)


# ------------------------------------------------------------------------------------------------ 10.3
def T(name, cols, rows, unique=(), optional=(), pk=(), fk=None):
    return dict(name=name, cols=cols, rows=rows, unique=list(unique), optional=list(optional), pk=list(pk), fk=fk or {})


KEYS = [  # (the rules in words, the tables, why)
    ('A school gives every student a different admission number. Roll numbers start again from 1 in every class.',
     [T('STUDENT', ['AdmNo', 'RollNo', 'SName', 'Class'], [['501', '1', 'Alice', 'XI'], ['502', '2', 'Bob', 'XI'], ['503', '1', 'Carol', 'XII']],
        ['AdmNo'], (), ['AdmNo'])],
     '`RollNo` 1 is in two rows, and so it does not find one student. There is only one candidate key, so there is no alternate key.'),
    ('Every employee has an ID and must give a PAN. No two people have the same PAN.',
     [T('EMPLOYEE', ['EmpID', 'EName', 'PAN', 'Dept'], [['E1', 'Alice', 'AAAPA1111A', 'Sales'], ['E2', 'Bob', 'BBBPB2222B', 'Stores'],
        ['E3', 'Carol', 'CCCPC3333C', 'Sales']], ['EmpID', 'PAN'], (), ['EmpID'])],
     'The three names are different, but only by chance: a second Alice may join tomorrow. No rule says that names cannot repeat.'),
    ('An airport board. Each flight number flies once a day, every day.',
     [T('FLIGHT', ['FlightNo', 'FDate', 'Gate', 'Pilot'], [['T101', '2026-11-02', '4', 'Frank'], ['T101', '2026-11-03', '2', 'Grace'],
        ['T205', '2026-11-02', '4', 'Heidi']], (), (), ['FlightNo', 'FDate'])],
     '`FlightNo` repeats on another day, and `FDate` repeats for another flight. The two together come only once: a **composite key**.'),
    ('A website: each user name is taken by one person only. Every user must give an e-mail address, and one address can be used for only one account. '
     'The phone number need not be given.',
     [T('MEMBER', ['UserName', 'Email', 'Phone', 'JoinedOn'], [['alice7', 'alice@example.com', '9000000301', '2026-10-01'],
        ['bob_k', 'bob@example.com', N, '2026-10-01'], ['carol', 'carol@example.com', '9000000303', '2026-10-09']],
        ['UserName', 'Email'], ['Phone'], ['UserName'])],
     '`Phone` can be NULL. Unlike the `CUSTOMER` table of the book, this table can use `Email` as a key, because here everyone must give one. '
     '**The rules decide, not the name of the column.**'),
    ('A hotel numbers its rooms. The price depends on the kind of room.',
     [T('ROOM', ['RoomNo', 'Floor', 'Kind', 'Price'], [['101', '1', 'Single', '1800'], ['102', '1', 'Double', '2600'], ['201', '2', 'Double', '2600']],
        ['RoomNo'], (), ['RoomNo'])],
     '`Floor`, `Kind` and `Price` all repeat.'),
    ('A medicine shop writes one row for each batch. A batch number is never used twice. All the batches of one medicine carry the same bar code.',
     [T('MEDICINE', ['BatchNo', 'MName', 'BarCode', 'Expiry'], [['B771', 'Paracetamol', '890100', '2027-06-30'], ['B772', 'Cetirizine', '890200', '2027-03-31'],
        ['B773', 'Ibuprofen', '890300', '2027-09-30']], ['BatchNo'], (), ['BatchNo'])],
     'In these rows every attribute is different, but only by chance. The next batch of Paracetamol will repeat `MName` and `BarCode`, and two '
     'batches can expire on the same day.'),
    ('A league: every team has a different name. A player plays for one team. Shirt numbers repeat from team to team.',
     [T('TEAM', ['TeamID', 'TName', 'City'], [['T1', 'Lions', 'Pune'], ['T2', 'Bears', 'Kochi']], ['TeamID', 'TName'], (), ['TeamID']),
      T('PLAYER', ['PlayerID', 'PName', 'TeamID', 'ShirtNo'], [['1', 'Alice', 'T1', '7'], ['2', 'Bob', 'T2', '7'], ['3', 'Carol', 'T1', '10']],
        ['PlayerID'], (), ['PlayerID'], {'TeamID': ('TEAM', 'TeamID')})],
     '`TName` is a candidate key because the words say that every team has a different name.'),
    ('A bus company: a spare bus is not on any route.',
     [T('ROUTE', ['RouteNo', 'StartsAt', 'EndsAt'], [['R1', 'Station', 'Airport'], ['R2', 'Station', 'College']], ['RouteNo'], (), ['RouteNo']),
      T('BUS', ['RegNo', 'RouteNo', 'Seats'], [['KL07B1001', 'R1', '40'], ['KL07B1002', 'R1', '40'], ['KL07B1003', N, '32']],
        ['RegNo'], ['RouteNo'], ['RegNo'], {'RouteNo': ('ROUTE', 'RouteNo')})],
     '`RouteNo` in `BUS` repeats, and it is NULL for the spare bus. Both are allowed for a foreign key.'),
    ('A hospital: every doctor has a licence, and no two licences have the same number. Each appointment gets a new number.',
     [T('DOCTOR', ['DocID', 'DName', 'LicenceNo'], [['D1', 'Grace', 'MC4410'], ['D2', 'Frank', 'MC4502']], ['DocID', 'LicenceNo'], (), ['DocID']),
      T('APPOINTMENT', ['ApptNo', 'DocID', 'Patient', 'ADate'], [['1', 'D1', 'Alice', '2026-11-10'], ['2', 'D1', 'Bob', '2026-11-10'], ['3', 'D2', 'Alice', '2026-11-12']],
        ['ApptNo'], (), ['ApptNo'], {'DocID': ('DOCTOR', 'DocID')})],
     'The same patient, the same doctor and the same date can all come again, so only `ApptNo` identifies an appointment.'),
    ('A shop\'s bills: an item is written only once on a bill, with its quantity.',
     [T('BILL', ['BillNo', 'BDate', 'Total'], [['901', '2026-11-02', '340'], ['902', '2026-11-02', '120']], ['BillNo'], (), ['BillNo']),
      T('BILLITEM', ['BillNo', 'Item', 'Qty'], [['901', 'Pen', '4'], ['901', 'Notebook', '2'], ['902', 'Pen', '6']],
        (), (), ['BillNo', 'Item'], {'BillNo': ('BILL', 'BillNo')})],
     'In `BILLITEM`, `BillNo` repeats and `Item` repeats, but the two together do not: a composite key. `BillNo` is also a foreign key. Here it '
     'cannot be NULL, because it is a part of the primary key.'),
    ('A publisher: each book is by one author. Authors need not give an e-mail address.',
     [T('AUTHOR', ['AuthorID', 'AName', 'Email'], [['A1', 'Heidi', 'heidi@example.com'], ['A2', 'Frank', N]], ['AuthorID'], ['Email'], ['AuthorID']),
      T('BOOK', ['ISBN', 'Title', 'AuthorID', 'Price'], [['97801', 'First Steps', 'A1', '250'], ['97802', 'Second Steps', 'A1', '300'], ['97803', 'First Steps', 'A2', '275']],
        ['ISBN'], (), ['ISBN'], {'AuthorID': ('AUTHOR', 'AuthorID')})],
     'Two books can have the same title. Each book has its own ISBN.'),
    ('A passport office: a person has at most one passport, and every passport belongs to one person.',
     [T('PERSON', ['PersonID', 'PName', 'BirthDate'], [['1', 'Alice', '2008-04-12'], ['2', 'Bob', '2007-12-30'], ['3', 'Carol', '2008-04-12']],
        ['PersonID'], (), ['PersonID']),
      T('PASSPORT', ['PassNo', 'PersonID', 'Expiry'], [['Z100', '1', '2031-05-01'], ['Z101', '3', '2032-01-15']],
        ['PassNo', 'PersonID'], (), ['PassNo'], {'PersonID': ('PERSON', 'PersonID')})],
     'A hard one. In `PASSPORT`, `PersonID` points to `PERSON`, so it is a foreign key. But a person has at most one passport, and every passport has an '
     'owner, so here it cannot repeat or be NULL: it is a candidate key too.'),
]


def test(db, t):
    """Make the table; the candidate keys come from the rules; the primary key and the links are kept by MySQL."""
    make(db, t['name'], t['cols'], t['rows'], t['unique'], t['optional'], t['pk'], t['fk'])
    cand = [] if len(t['pk']) > 1 else candidates(db, t['name'])
    if len(t['pk']) == 1:
        ok(set(cand) == set(t['unique']) - set(t['optional']) and t['pk'][0] in cand, (t['name'], cand))
    else:
        for c in t['pk']:                             # neither part identifies a row alone, in the rows shown
            v = [r[t['cols'].index(c)] for r in t['rows']]
            ok(len(set(v)) < len(v), (t['name'], c))
    first = list(t['rows'][0])
    ok('1062' in db.error(f'INSERT INTO x_{t["name"]} VALUES {values(first)}'), (t['name'], 'repeated key'))
    for c in t['fk']:
        r = [f'{v}9' for v in first]
        r[t['cols'].index(c)] = 'nobody'
        ok('1452' in db.error(f'INSERT INTO x_{t["name"]} VALUES {values(r)}'), (t['name'], 'wrong link'))
    return cand


def key_row(t, cand):
    join = lambda cs: ', '.join(f'`{c}`' for c in cs) or 'none'
    pk = join(t['pk']) if len(t['pk']) == 1 else ' and '.join(f'`{c}`' for c in t['pk']) + ' together'
    alt = [c for c in cand if c not in t['pk']]
    return [f'`{t["name"]}`', join(cand) if cand else pk, pk, join(alt),
            ', '.join(f'`{c}` (points to `{r[0]}`)' for c, r in t['fk'].items()) or 'none']


def page3(db):
    md = head('Online for 10.3: keys', 'section 10.3', 'The book finds the keys of the store\'s tables; this page works out four tables '
              'with the two questions, and then gives you twelve to do')
    md += ('## Helps you understand: Two questions, worked out\n\nFor every attribute ask: **can two rows have the same value?** and **can it be '
           'NULL?** Two answers of "no" make a candidate key.\n\n### 1. The store\'s customers\n\n')
    md += fig('c10-keys-v2.png', 'The two questions asked about every attribute of CUSTOMER', 'Figure 10.5 of the book, larger. Two attributes pass, and one is chosen.')
    md += '### 2. School lockers\n\nEach locker has a number. A locker is given to one student, and no student gets two. Some lockers are empty.\n\n'
    md += fig('c10-web-locker-v1.png', 'The two questions asked about every attribute of LOCKER', '`RollNo` never repeats, but it is NULL for an empty locker.', 520)
    md += ('`RollNo` is the trap. It passes the first question, because no student has two lockers. It fails the second: locker L2 is empty, and '
           'a roll number cannot find a row that has none. **One "no" is not enough.** `LockerNo` is the only candidate key, so it is the primary key, and '
           'there is no alternate key.\n\n### 3. Cars\n\nEvery car has a registration number and an engine number. No two cars share either of them.\n\n')
    md += fig('c10-web-car-v1.png', 'The two questions asked about every attribute of CAR', 'Two attributes pass: one is chosen, the other is the alternate key.', 560)
    md += ('Both numbers pass both questions, so there are two candidate keys. If `RegNo` is chosen as the primary key, `EngineNo` is the alternate '
           'key. If `EngineNo` were chosen, the two words would change places.\n\n### 4. Attendance\n\nOne row says whether one student was present on one day.\n\n')
    md += fig('c10-web-attendance-v1.png', 'The two questions asked about every attribute of ATTENDANCE', 'No attribute passes alone.', 480)
    md += ('Many students are marked on one day, so `ADate` repeats. One student is marked on many days, so `RollNo` repeats. But one student is marked '
           'only **once on one day**: the two together never repeat. They make a composite key.\n\n')
    md += fig('c10-foreign-key-v2.png', 'Each CustID in ORDERS points to one row of CUSTOMER', 'Figure 10.6 of the book, larger: what a foreign key can and cannot hold.')
    md += ('## Practice: "Find the keys"\n\nTwelve questions. For each table, name the **candidate keys**, the **primary key** (where there is a choice, take the '
           'one that comes first in the table), the **alternate keys** and the **foreign keys**. Read the words before you look at the rows.\n\n')
    comp = pairs = 0
    for k, (words, tabs, why) in enumerate(KEYS, 1):
        md += f'**{k}.** {words}\n\n'
        rows = []
        for t in tabs:
            cand = test(db, t)
            ok(len(t['pk']) > 1 or t['pk'][0] == next(c for c in t['cols'] if c in cand), (t['name'], 'the first one is chosen'))
            comp += len(t['pk']) > 1
            rows.append(key_row(t, cand))
            md += f'**{t["name"]}**\n\n' + table(t['cols'], t['rows'])
        pairs += len(tabs) == 2
        db.query('DROP TABLE ' + ', '.join(f'x_{t["name"]}' for t in reversed(tabs)))
        md += fold(table(['Table', 'Candidate keys', 'Primary key', 'Alternate keys', 'Foreign keys'], rows) + why)
    ok((len(KEYS), pairs, comp) == (12, 6, 2))
    write('more-10-3-keys.md', md, foot=True)


# ------------------------------------------------------------------------------------------------ 10.4
# forward: (degree, cardinality, [(what, how many)], words);  what: 'c' columns, 'r' rows, 'v' values changed
FORWARD = [
    (4, 7, [('r', 1)], 'One tuple is added.'),
    (6, 20, [('c', -1)], 'One attribute is removed.'),
    (3, 12, [('r', -5)], 'Five rows are removed.'),
    (5, 9, [('c', 2)], 'Two columns are added.'),
    (5, 8, [('v', 3)], 'The price is changed in three rows.'),
    (4, 10, [('c', 1), ('r', 3)], 'One column and three rows are added.'),
    (7, 15, [('c', -2), ('r', 4)], 'Two attributes are removed and four tuples are added.'),
    (3, 6, [('c', 3), ('r', -2)], 'Three attributes are added and two tuples are removed.'),
    (8, 11, [('r', 5), ('r', -5), ('c', -1)], 'Five rows are added, then five other rows are removed. One column is removed too.'),
    (6, 14, [('r', -14), ('c', 1)], 'All the rows are removed, and one column is added.'),
]
BACK = [
    (5, 9, [('r', 3)], 'After three rows were added, a relation has degree 5 and cardinality 12.'),
    (6, 10, [('c', -2)], 'After two columns were removed, a relation has degree 4 and cardinality 10.'),
    (3, 11, [('c', 2), ('r', -4)], 'After two attributes were added and four tuples were removed, a relation has degree 5 and cardinality 7.'),
    (7, 2, [('r', 6), ('c', -1)], 'After six tuples were added and one attribute was removed, a relation has degree 6 and cardinality 8.'),
    (4, 8, [('r', -8)], 'After all its eight rows were removed, a relation has degree 4 and cardinality 0.'),
]


def done(db, n, deg, card, ops):
    """Do the changes in MySQL and count; every change is done on a real table."""
    t = f'chg{n}'
    db.query(f'CREATE TABLE {t} (' + ', '.join(f'a{i} INT' for i in range(deg)) + ')')
    add = lambda k: db.query(f'INSERT INTO {t} (' + db.columns(t)[-1][0] + ') VALUES ' + ', '.join(['(1)'] * k))
    add(card)
    for i, (what, k) in enumerate(ops):
        if what == 'r':
            add(k) if k > 0 else db.query(f'DELETE FROM {t} LIMIT {-k}')
        elif what == 'c':
            cs = [c[0] for c in db.columns(t)]
            db.query(f'ALTER TABLE {t} ' + ', '.join(f'ADD b{i}{j} INT' for j in range(k)) if k > 0
                     else f'ALTER TABLE {t} ' + ', '.join(f'DROP {c}' for c in cs[:-k]))
        else:
            db.query(f'UPDATE {t} SET {db.columns(t)[-1][0]} = 2 LIMIT {k}')
    out = len(db.columns(t)), int(db.query(f'SELECT COUNT(*) FROM {t}')[0][0])
    db.query(f'DROP TABLE {t}')
    return out


def sums(start, ops, what):
    """'4 + 1 = 5', or the count unchanged."""
    ks = [k for w, k in ops if w == what]
    if not ks:
        return f'{start}, as before'
    return f'{start}' + ''.join(f' {"+" if k > 0 else "−"} {abs(k)}' for k in ks) + f' = {start + sum(ks)}'


def page4(db):
    md = head('Online for 10.4: when the table changes', 'section 10.4', 'The book has the rule and one example; this page has fifteen changes, '
              'from one row to several changes at once')
    md += ('## Practice: Fifteen changes\n\n**Columns change only the degree; rows change only the cardinality.** Work out **both** counts each '
           'time, even when a question of the paper would ask for only one.\n\n### One change\n\n')
    for n, (deg, card, ops, words) in enumerate(FORWARD, 1):
        if n == 6:
            md += '### Rows and columns together\n\n'
        new = done(db, n, deg, card, ops)
        ok(new == (deg + sum(k for w, k in ops if w == 'c'), card + sum(k for w, k in ops if w == 'r')), (n, new))
        note = ' A value changes; no row or column comes or goes.' if ops[0][0] == 'v' else \
            ' A table with no rows still has its columns.' if new[1] == 0 else ''
        md += (f'**{n}.** A relation has degree {deg} and cardinality {card}. {words}\n\n'
               + fold(f'**Degree {new[0]}, cardinality {new[1]}.** Degree: {sums(deg, ops, "c")}. Cardinality: {sums(card, ops, "r")}.{note}'))
    md += '### Find the start\n\nHere you are given the end. Undo the change: what was added is taken away, and what was removed is put back.\n\n'
    for n, (deg, card, ops, words) in enumerate(BACK, 11):
        new = done(db, n, deg, card, ops)
        ok(f'degree {new[0]} and cardinality {new[1]}.' in words, (n, new))
        undo = [(w, -k) for w, k in ops]
        md += (f'**{n}.** {words} What were they at the start?\n\n'
               + fold(f'**Degree {deg}, cardinality {card}.** Degree: {sums(new[0], undo, "c")}. Cardinality: {sums(new[1], undo, "r")}.'))
    ok(len(FORWARD) + len(BACK) == 15)
    md += ('## The store\'s three tables\n\n' + fig('c10-store-v1.png', 'The three tables of the store with their keys and links',
           'Figure 10.7 of the book, larger: the design you will change, and ask questions of, in Chapters 11 to 13.'))
    write('more-10-4-when-the-table-changes.md', md + '\n---\n\n*Every change on this page was made to a real table in MySQL, and both counts were taken there.*')


if __name__ == '__main__':
    with store() as db:
        page1(db)
        page2(db)
        page3(db)
        page4(db)
    print(checks[0], 'checks passed')
