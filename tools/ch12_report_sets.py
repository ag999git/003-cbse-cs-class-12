"""Chapter 12 online: five sets of SQL tasks for the report file, eight tasks each, each set on two linked tables (29 Dec 2026; O12-6).
Writes report-file-sets.md and the files assets/sql/set6-train.sql ... set10-cycle.sql. Every task runs in MySQL, one after another.
Run:  py -3.12 -X utf8 tools/ch12_report_sets.py   (from the repository folder)."""
import re

from ch12_common import MD, ROOT, Server, box, checks, count, fold, ok, sql, write

STYLES = 'SELECT Style, SUM(Tickets)\nFROM BAND NATURAL JOIN CONCERT\nGROUP BY Style;'
# short name, title, intro, two tables (name, columns, rows), eight tasks (task, commands, rows of the answer, then show this or a remark)
SETS = [
    ('train', 'The trains', 'A railway keeps its trains, and the passengers of one day.',
     [('TRAIN', 'TNo INT PRIMARY KEY, TName VARCHAR(20) NOT NULL, FromCity VARCHAR(15), ToCity VARCHAR(15)',
       ["(12, 'River Express', 'Delhi', 'Agra')", "(15, 'Hill Mail', 'Delhi', 'Shimla')", "(21, 'Coast Express', 'Mumbai', 'Goa')", "(30, 'Desert Queen', 'Jaipur', 'Delhi')"]),
      ('PASSENGER', 'PNo INT PRIMARY KEY, PName VARCHAR(15), TNo INT, Age INT, Fare INT, FOREIGN KEY (TNo) REFERENCES TRAIN(TNo)',
       ["(501, 'Alice', 12, 34, 450)", "(502, 'Bob', 15, 61, 820)", "(503, 'Carol', 12, 16, 450)", "(504, 'Dave', 21, 45, 990)", "(505, 'Grace', 15, 67, 820)", "(506, 'Heidi', 12, 8, 225)"])],
     [('Show the name of every passenger with the name of the train.', 'SELECT PName, TName\nFROM TRAIN T, PASSENGER P\nWHERE T.TNo = P.TNo;', 6, ''),
      ('Show the names and ages of the passengers to Agra.', "SELECT PName, Age\nFROM TRAIN T, PASSENGER P\nWHERE T.TNo = P.TNo\n  AND ToCity = 'Agra';", 3, ''),
      ('Show the number of passengers for each train number.', 'SELECT TNo, COUNT(*) FROM PASSENGER\nGROUP BY TNo;', 3, 'One table is enough. Train 30 is not shown: it has no passenger.'),
      ('Show the total of the fares for each train, with the name of the train, the highest total first.', 'SELECT TName, SUM(Fare)\nFROM TRAIN NATURAL JOIN PASSENGER\nGROUP BY TName\nORDER BY SUM(Fare) DESC;', 3, ''),
      ('Show the age of the oldest passenger and the average fare.', 'SELECT MAX(Age), AVG(Fare) FROM PASSENGER;', 1, ''),
      ('Show the names of the trains with more than one passenger.', 'SELECT TName\nFROM TRAIN NATURAL JOIN PASSENGER\nGROUP BY TName\nHAVING COUNT(*) > 1;', 2, ''),
      ('How many rows has the cartesian product of the two tables? Work it out first, then ask MySQL.', 'SELECT COUNT(*) FROM TRAIN, PASSENGER;', 1, '4 × 6 = 24.'),
      ('Passengers over 60 now pay half the fare. Change the table, and show it.', 'UPDATE PASSENGER SET Fare = Fare / 2\nWHERE Age > 60;', 2, 'SELECT * FROM PASSENGER;')]),
    ('band', 'The concerts', 'Four bands and their concerts. `Tickets` is the number of tickets sold; for one concert it is not known yet.',
     [('BAND', 'BandNo INT PRIMARY KEY, BandName VARCHAR(15) NOT NULL, Style VARCHAR(10), Members INT',
       ["(1, 'Red Kites', 'Rock', 5)", "(2, 'Quiet Rain', 'Folk', 3)", "(3, 'Loud Owls', 'Rock', 4)", "(4, 'Blue Lamp', 'Jazz', 6)"]),
      ('CONCERT', 'CNo INT PRIMARY KEY, BandNo INT, City VARCHAR(15), CDate DATE, Tickets INT, FOREIGN KEY (BandNo) REFERENCES BAND(BandNo)',
       ["(1, 1, 'Delhi', '2026-10-03', 800)", "(2, 2, 'Pune', '2026-10-10', 350)", "(3, 1, 'Pune', '2026-10-24', 650)", "(4, 3, 'Delhi', '2026-11-07', NULL)", "(5, 4, 'Kochi', '2026-11-14', 420)", "(6, 2, 'Delhi', '2026-11-21', 500)"])],
     [('Show the band, the city and the date of every concert, the latest first.', 'SELECT BandName, City, CDate\nFROM BAND B, CONCERT C\nWHERE B.BandNo = C.BandNo\nORDER BY CDate DESC;', 6, ''),
      ('Show the names of the rock bands with the cities where they play.', "SELECT BandName, City\nFROM BAND B, CONCERT C\nWHERE B.BandNo = C.BandNo\n  AND Style = 'Rock';", 3, ''),
      ('Show the number of concerts in each city.', 'SELECT City, COUNT(*) FROM CONCERT\nGROUP BY City;', 3, ''),
      ('For how many concerts is the number of tickets known?', 'SELECT COUNT(Tickets) FROM CONCERT;', 1, '`COUNT(*)` would give 6.'),
      ('Show the number of tickets sold for each style of music.', STYLES, 3, ''),
      ('Show the names of the bands that sold more than 700 tickets in all.', 'SELECT BandName\nFROM BAND NATURAL JOIN CONCERT\nGROUP BY BandName\nHAVING SUM(Tickets) > 700;', 2, ''),
      ('Show the bands that play in November 2026, each with the number of its concerts in that month.', "SELECT BandName, COUNT(*)\nFROM BAND NATURAL JOIN CONCERT\nWHERE CDate BETWEEN '2026-11-01'\n  AND '2026-11-30'\nGROUP BY BandName;", 3, ''),
      ('Concert 4 sold 610 tickets. Write the number into the table, and answer task 5 again.', 'UPDATE CONCERT SET Tickets = 610\nWHERE CNo = 4;', 1, STYLES)]),
    ('farmer', 'The fruit market', 'Farmers bring crates of fruit to a market. `Rate` is the price of one kilogram.',
     [('FARMER', 'FID INT PRIMARY KEY, FName VARCHAR(15) NOT NULL, Village VARCHAR(15), Phone CHAR(10)',
       ["(1, 'Frank', 'Rampur', '9000000301')", "(2, 'Grace', 'Devgarh', NULL)", "(3, 'Ivan', 'Rampur', '9000000303')", "(4, 'Judy', 'Sitapur', '9000000304')"]),
      ('CRATE', 'CrateNo INT PRIMARY KEY, FID INT, Fruit VARCHAR(10), Kg INT, Rate INT, FOREIGN KEY (FID) REFERENCES FARMER(FID)',
       ["(1, 1, 'Mango', 20, 80)", "(2, 2, 'Apple', 15, 120)", "(3, 1, 'Guava', 12, 50)", "(4, 3, 'Mango', 25, 75)", "(5, 2, 'Mango', 10, 90)", "(6, 4, 'Apple', 18, 110)"])],
     [('Show the names and phone numbers of the farmers who bring mangoes.', "SELECT FName, Phone\nFROM FARMER F, CRATE C\nWHERE F.FID = C.FID\n  AND Fruit = 'Mango';", 3, ''),
      ('Show the farmer, the fruit and the worth (weight multiplied by rate) of every crate. Heading: `Worth`.', 'SELECT FName, Fruit, Kg * Rate AS Worth\nFROM FARMER NATURAL JOIN CRATE;', 6, ''),
      ('Show the total weight and the highest rate of each fruit.', 'SELECT Fruit, SUM(Kg), MAX(Rate) FROM CRATE\nGROUP BY Fruit;', 3, ''),
      ('Show the fruits of which there are more than 30 kg in all.', 'SELECT Fruit FROM CRATE\nGROUP BY Fruit\nHAVING SUM(Kg) > 30;', 2, ''),
      ('How many different fruits are there?', 'SELECT COUNT(DISTINCT Fruit) FROM CRATE;', 1, ''),
      ('Show the village-wise total of the weight.', 'SELECT Village, SUM(Kg)\nFROM FARMER NATURAL JOIN CRATE\nGROUP BY Village;', 3, 'The two farmers of Rampur are in one group.'),
      ('Show the names of the farmers whose phone number is not known.', 'SELECT FName FROM FARMER\nWHERE Phone IS NULL;', 1, 'One table is enough.'),
      ('The rate of apples falls by ₹10. Change the table, and show it.', "UPDATE CRATE SET Rate = Rate - 10\nWHERE Fruit = 'Apple';", 2, 'SELECT * FROM CRATE;')]),
    ('tutor', 'The language classes', 'Four tutors and their batches. `Seats` is the number of places in a batch, `Taken` the number of learners, and `Fee` is for one learner.',
     [('TUTOR', 'TutorID CHAR(2) PRIMARY KEY, TutorName VARCHAR(15) NOT NULL, Language VARCHAR(10), Fee INT',
       ["('T1', 'Alice', 'French', 3000)", "('T2', 'Bob', 'German', 3500)", "('T3', 'Carol', 'French', 2800)", "('T4', 'Dave', 'Japanese', 4000)"]),
      ('BATCH', 'BNo INT PRIMARY KEY, TutorID CHAR(2), StartOn DATE, Seats INT, Taken INT, FOREIGN KEY (TutorID) REFERENCES TUTOR(TutorID)',
       ["(1, 'T1', '2027-01-04', 20, 18)", "(2, 'T2', '2027-01-04', 15, 9)", "(3, 'T1', '2027-02-01', 20, 11)", "(4, 'T3', '2027-01-11', 25, 25)", "(5, 'T4', '2027-02-01', 10, 4)", "(6, 'T2', '2027-03-01', 15, 0)"])],
     [('Show the tutor and the language of the batches that start on 4 January 2027: once by an equi-join, and once by a natural join.', "SELECT TutorName, Language\nFROM TUTOR T, BATCH B\nWHERE T.TutorID = B.TutorID\n  AND StartOn = '2027-01-04';", 2, "SELECT TutorName, Language\nFROM TUTOR NATURAL JOIN BATCH\nWHERE StartOn = '2027-01-04';"),
      ('Show the number, the tutor and the free places of every batch. Heading: `FreeSeats`.', 'SELECT BNo, TutorName, Seats - Taken AS FreeSeats\nFROM TUTOR NATURAL JOIN BATCH;', 6, ''),
      ('Show the names of the tutors who have a full batch.', 'SELECT TutorName\nFROM TUTOR T, BATCH B\nWHERE T.TutorID = B.TutorID\n  AND Seats = Taken;', 1, ''),
      ('Show the number of learners of each language.', 'SELECT Language, SUM(Taken)\nFROM TUTOR NATURAL JOIN BATCH\nGROUP BY Language;', 3, '`COUNT(*)` would give the number of batches.'),
      ('Show the ID of the tutors with two or more batches.', 'SELECT TutorID FROM BATCH\nGROUP BY TutorID\nHAVING COUNT(*) >= 2;', 2, 'One table is enough.'),
      ('Show the number, the tutor and the income (fee multiplied by the learners) of every batch, the highest income first. Heading: `Income`.', 'SELECT BNo, TutorName, Fee * Taken AS Income\nFROM TUTOR NATURAL JOIN BATCH\nORDER BY Income DESC;', 6, ''),
      ('Nobody came to batch 6. Take it out, and show the table.', 'DELETE FROM BATCH\nWHERE BNo = 6;', 1, 'SELECT * FROM BATCH;'),
      ('Take only the batches that start in January 2027, and show the average number of learners in a batch for each language.', "SELECT Language, AVG(Taken)\nFROM TUTOR NATURAL JOIN BATCH\nWHERE StartOn BETWEEN '2027-01-01'\n  AND '2027-01-31'\nGROUP BY Language;", 2, 'Japanese is not shown: its batch starts in February.')]),
    ('cycle', 'The cycle hire', 'Here you do **everything** yourself, from the two empty tables to the last change. A shop hires out cycles by the hour.',
     [('CYCLE', 'CycleNo INT PRIMARY KEY, Model VARCHAR(10) NOT NULL, PerHour INT', ["(1, 'City', 30)", "(2, 'Mountain', 50)", "(3, 'City', 30)", "(4, 'Kids', 20)"]),
      ('HIRE', 'HireNo INT PRIMARY KEY, CycleNo INT, Hirer VARCHAR(15), HDate DATE, Hours INT, FOREIGN KEY (CycleNo) REFERENCES CYCLE(CycleNo)',
       ["(101, 1, 'Grace', '2026-12-12', 3)", "(102, 2, 'Oscar', '2026-12-12', 2)", "(103, 1, 'Heidi', '2026-12-13', 1)", "(104, 3, 'Grace', '2026-12-13', 4)", "(105, 2, 'Ivan', '2026-12-14', 5)"])],
     [('Make the table `CYCLE` with `CycleNo` (whole number, primary key), `Model` (up to 10 characters, must be given) and `PerHour` (whole number). Then make `HIRE` with `HireNo` (whole number, primary key), `CycleNo` (foreign key to `CYCLE`), `Hirer` (up to 15 characters), `HDate` (a date) and `Hours` (whole number).', None, None, 'DESCRIBE HIRE;'),
      ('Fill both tables with the rows below.', None, None, ''),
      ('Show the name of every hirer with the model of the cycle.', 'SELECT Hirer, Model\nFROM CYCLE C, HIRE H\nWHERE C.CycleNo = H.CycleNo;', 5, ''),
      ('Show the hire number, the hirer and the amount to pay (the price of an hour multiplied by the hours). Heading: `ToPay`.', 'SELECT HireNo, Hirer, PerHour * Hours AS ToPay\nFROM CYCLE NATURAL JOIN HIRE;', 5, ''),
      ('Show the total of the hours for each model.', 'SELECT Model, SUM(Hours)\nFROM CYCLE NATURAL JOIN HIRE\nGROUP BY Model;', 2, 'The two City cycles are in one group. The Kids cycle was not hired.'),
      ('Show the hirers who came more than once.', 'SELECT Hirer FROM HIRE\nGROUP BY Hirer\nHAVING COUNT(*) > 1;', 1, ''),
      ('Try to add hire 106: Judy, cycle 9, 14 December 2026, 2 hours. What does MySQL answer, and why?', "INSERT INTO HIRE\nVALUES (106, 9, 'Judy', '2026-12-14', 2);", 'error', 'There is no cycle 9 in `CYCLE`. The foreign key keeps the wrong row out. (Our database had the name `store`; your message says `reportfile` in its place.)'),
      ('Take out the hires made before 13 December 2026, and show the number of hires left for each day.', "DELETE FROM HIRE\nWHERE HDate < '2026-12-13';", 2, 'SELECT HDate, COUNT(*) FROM HIRE\nGROUP BY HDate;')]),
]


def parts(name, cols, rows):
    c = ',\n  '.join(re.split(r', (?=[A-Z][A-Za-z]* [A-Z(])', cols)).replace(' REFERENCES', '\n    REFERENCES')
    return f'CREATE TABLE {name} (\n  {c});', f'INSERT INTO {name} VALUES\n  ' + ',\n  '.join(rows) + ';'


if __name__ == '__main__':
    t = '''# Chapter 12: SQL 2: five sets on two tables for the report file

*Chapter 12 · Practise and revise. Five pairs of linked tables with eight tasks each: functions, `GROUP BY`, `HAVING`, joins, and one or two changes.*

**For your report file** the syllabus asks for at least **five sets of SQL queries** on one or two tables. Chapter 11 has [five sets on one table](../020-ch11-sql-1/report-file-sets.md); here are sets 6 to 10, on **two**. Choose from both.

**How to work through a set**

1. Download the file of the set into the folder `C:\\sql`. At the `mysql>` prompt type the line that is given there. It makes a database `ReportFile` with the two tables in it.
2. Do the tasks **in order**: a change in the table stays for the tasks after it. To begin again, type the `source` line again.
3. For each task ask first: **one table or two?** Write the query, run it, and only then open the answer. Without `ORDER BY`, your rows may stand in another order than ours.
4. For your file, keep three things for each task: the task in words, your command, and the result. How to save them is on the page [The first ten minutes](../../get-started/mysql-first-ten-minutes.md#save-work).

Make the set your own: change the names and the values, and add two or three rows to each table. Then the results are yours too. Ask your teacher in which form the file shall be written.

'''
    folder = ROOT / 'book' / 'assets' / 'sql'
    with Server() as srv:
        srv.fresh()
        for i, (short, title, intro, tables, tasks) in enumerate(SETS, 6):
            names = [x[0] for x in tables]
            ok(len(tasks) == 8 and len(names) == 2 and not any(re.search(rf'\b{n}\b', MD) for n in names), names)
            cmds = [parts(*x) for x in tables]
            make, fill = '\n'.join(c[0] for c in cmds), '\n'.join(c[1] for c in cmds)
            show = [f'SELECT * FROM {n};' for n in names]
            file = f'set{i}-{short}.sql'
            text = (f'-- Report file, set {i}: {title}. All names and values are invented.\nCREATE DATABASE IF NOT EXISTS ReportFile;\nUSE ReportFile;\n'
                    f'DROP TABLE IF EXISTS {names[1]};\nDROP TABLE IF EXISTS {names[0]};\n{make}\n{fill}\n' + '\n'.join(show) + '\n')
            (folder / file).write_text(text, encoding='utf-8', newline='\n')
            for _ in range(2):                                                    # the file can be run again and again
                kind, out = srv.go_on(text)
                ok(kind == 'output' and all(any(x.split(', ')[0].strip("('") in l for l in out) for tb in tables for x in tb[2]), out)
            srv.fresh()
            own = short == 'cycle'
            kind, out = srv.go_on(make + '\n' + fill)
            ok(kind == 'output', out)
            both = ''
            for n, s, tb in zip(names, show, tables):
                kind, out = srv.go_on(s)
                ok(kind == 'output' and count(out) == len(tb[2]), out)
                both += f'**{n}**\n\n' + box(srv.go_on(s, False)[1])
            if own:
                srv.fresh()
            t += f'## Set {i}: {title}\n\n{intro}\n\n'
            link = f'[{file}](../../assets/sql/{file}){{ download="{file}" }}'
            if own:
                t += f'Go into the database first: `CREATE DATABASE IF NOT EXISTS ReportFile;` and `USE ReportFile;`. (Only to compare, or if you want to skip tasks 1 and 2: {link}.)\n\n'
            else:
                t += f'The file: {link}. At the prompt: `source C:/sql/{file}`\n\n' + both + fold(sql(make + '\n' + fill), 'The commands that make these tables')
            for j, (task, q, n, look) in enumerate(tasks, 1):
                if own and j < 3:
                    q = (make, fill)[j - 1]
                kind, out = srv.go_on(q)
                ok(kind == ('error' if n == 'error' else 'output'), (q, out))
                ok(not isinstance(n, int) or count(out) == n, (q, n, out))
                a = sql(q) + box(out)
                if look.startswith(('SELECT', 'DESC')):
                    kind, out = srv.go_on(look)
                    ok(kind == 'output', out)
                    a += sql(look) + box(out)
                elif look:
                    a += look + '\n\n'
                t += f'**{i}.{j}** {task}\n\n' + (both if own and j == 2 else '') + fold(a)
    ok(len(re.findall(r'^\*\*\d+\.\d\*\*', t, re.M)) == 40)
    write('report-file-sets.md', t)
    print('5 sets, 40 tasks;', checks[0], 'checks passed')
