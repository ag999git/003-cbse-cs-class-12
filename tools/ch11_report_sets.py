"""Chapter 11 online: five sets of SQL tasks for the report file, eight tasks each, each on its own table (29 Dec 2026; online plan section 7).
Writes report-file-sets.md and the files assets/sql/set1-dish.sql ... set5-repair.sql. Every task runs in MySQL, one after another.
Run:  py -3.12 -X utf8 tools/ch11_report_sets.py   (from the repository folder)."""
import re

from ch11_common import MD, ROOT, Server, box, checks, count, fold, ok, sql, write

SETS = [
    ('dish', 'The school canteen', 'DISH', 'The canteen writes down what it sold in one week.',
     'DNo INT PRIMARY KEY, DName VARCHAR(20) NOT NULL, Kind VARCHAR(10), Price INT, Sold INT',
     ["(1, 'Idli', 'Breakfast', 40, 120)", "(2, 'Dosa', 'Breakfast', 60, 95)", "(3, 'Rajma Rice', 'Lunch', 90, 80)", "(4, 'Fried Rice', 'Lunch', 100, 110)", "(5, 'Samosa', 'Snack', 20, 240)", "(6, 'Fruit Bowl', 'Snack', 50, NULL)"],
     [('Show all the details of the lunch dishes.', "SELECT * FROM DISH\nWHERE Kind = 'Lunch';", 2, ''),
      ('Show the different kinds of dishes.', 'SELECT DISTINCT Kind FROM DISH;', 3, ''),
      ('Show the name and price of the dishes that cost from ₹40 to ₹60.', 'SELECT DName, Price FROM DISH\nWHERE Price BETWEEN 40 AND 60;', 3, ''),
      ('Show the names that end with Rice.', "SELECT DName FROM DISH\nWHERE DName LIKE '%Rice';", 2, ''),
      ('Show the name and the income (price multiplied by the number sold) of each dish. Heading: `Income`.', 'SELECT DName, Price * Sold AS Income\nFROM DISH;', 6, ''),
      ('Show the name and the number sold, for the dishes where it is known, the most sold first.', 'SELECT DName, Sold FROM DISH\nWHERE Sold IS NOT NULL\nORDER BY Sold DESC;', 5, ''),
      ('The number for the Fruit Bowl is found: 35. Write it into the table.', "UPDATE DISH SET Sold = 35\nWHERE DName = 'Fruit Bowl';", 1, ''),
      ('Every snack becomes ₹5 dearer. Change the table, and show it.', "UPDATE DISH SET Price = Price + 5\nWHERE Kind = 'Snack';", 2, 'SELECT * FROM DISH;')]),
    ('bill', 'The electricity bills', 'BILL', 'The bills of six houses for October. `PaidOn` is NULL as long as a bill is not paid.',
     'BillNo INT PRIMARY KEY, HouseNo CHAR(4) NOT NULL, Units INT, Amount INT, PaidOn DATE',
     ["(101, 'H001', 120, 720, '2026-11-08')", "(102, 'H002', 85, 510, '2026-11-12')", "(103, 'H003', 240, 1560, NULL)", "(104, 'H004', 160, 960, '2026-11-20')", "(105, 'H005', 310, 2170, NULL)", "(106, 'H006', 95, 570, '2026-11-09')"],
     [('Show all the details of the bills that are not paid.', 'SELECT * FROM BILL\nWHERE PaidOn IS NULL;', 2, ''),
      ('Show the bills paid from 8 to 12 November 2026.', "SELECT * FROM BILL\nWHERE PaidOn BETWEEN '2026-11-08'\n  AND '2026-11-12';", 3, ''),
      ('Show the house and the units of the paid bills with more than 100 units.', 'SELECT HouseNo, Units FROM BILL\nWHERE Units > 100 AND PaidOn IS NOT NULL;', 2, ''),
      ('Show the bill number and amount for the houses H002, H003 and H005.', "SELECT BillNo, Amount FROM BILL\nWHERE HouseNo IN ('H002', 'H003', 'H005');", 3, ''),
      ('Show the houses and amounts, the highest amount first.', 'SELECT HouseNo, Amount FROM BILL\nORDER BY Amount DESC;', 6, ''),
      ('H003 pays on 2 December 2026. Change the table.', "UPDATE BILL SET PaidOn = '2026-12-02'\nWHERE HouseNo = 'H003';", 1, ''),
      ('Add ₹50 to every bill that is still not paid, and show the table.', 'UPDATE BILL SET Amount = Amount + 50\nWHERE PaidOn IS NULL;', 1, 'SELECT * FROM BILL;'),
      ('Add a column `Reader` for the name of the person who read the meter, and show the structure of the table.', 'ALTER TABLE BILL ADD Reader VARCHAR(20);', None, 'DESCRIBE BILL;')]),
    ('animal', 'The zoo', 'ANIMAL', 'A small zoo keeps a list of its animals. `FoodKg` is the food for one day, in kilograms.',
     'ANo INT PRIMARY KEY, AName VARCHAR(15), Species VARCHAR(15) NOT NULL, ArrivedOn DATE, FoodKg FLOAT',
     ["(1, 'Raja', 'Tiger', '2023-03-14', 7.5)", "(2, 'Moti', 'Elephant', '2019-08-02', 150)", "(3, 'Chiku', 'Monkey', '2025-01-20', 1.5)", "(4, 'Rani', 'Tiger', '2024-06-11', 6.5)", "(5, 'Gaja', 'Elephant', '2021-12-05', 130)", "(6, 'Mithu', 'Parrot', '2025-05-30', 0.2)"],
     [('Show the names and dates of the animals that arrived after 2023.', "SELECT AName, ArrivedOn FROM ANIMAL\nWHERE ArrivedOn > '2023-12-31';", 3, ''),
      ('Show the names with exactly four letters.', "SELECT AName FROM ANIMAL\nWHERE AName LIKE '____';", 4, 'four underscores'),
      ('Show all the details of the animals that are neither tigers nor elephants.', "SELECT * FROM ANIMAL\nWHERE Species NOT IN ('Tiger', 'Elephant');", 2, ''),
      ('Show the name of each elephant and its food for a week. Heading: `PerWeek`.', "SELECT AName, FoodKg * 7 AS PerWeek\nFROM ANIMAL\nWHERE Species = 'Elephant';", 2, ''),
      ('Show the species, name and date of all the animals: the species from A to Z, and in each species the newest animal first.', 'SELECT Species, AName, ArrivedOn FROM ANIMAL\nORDER BY Species, ArrivedOn DESC;', 6, ''),
      ('The bear Bholu, number 7, arrives on 15 December 2026. Its food is not decided. Add it.', "INSERT INTO ANIMAL\nVALUES (7, 'Bholu', 'Bear', '2026-12-15', NULL);", 1, ''),
      ('Raja now gets 8 kg. Change the table.', "UPDATE ANIMAL SET FoodKg = 8\nWHERE ANo = 1;", 1, ''),
      ('The parrot Mithu goes to another zoo. Take it out, and show the table.', 'DELETE FROM ANIMAL\nWHERE ANo = 6;', 1, 'SELECT * FROM ANIMAL;')]),
    ('room', 'The hostel', 'ROOM', 'The rooms of a hostel; `Rent` is for one bed and one month. Some rooms have no warden yet.',
     'RoomNo INT PRIMARY KEY, Block CHAR(1), Beds INT, Rent INT, Warden VARCHAR(15)',
     ["(101, 'A', 2, 4000, 'Grace')", "(102, 'A', 3, 3200, 'Grace')", "(201, 'B', 2, 4500, NULL)", "(202, 'B', 1, 6000, 'Ivan')", "(301, 'C', 3, 3000, 'Judy')", "(302, 'C', 2, 4200, NULL)"],
     [('Show the numbers of the rooms without a warden.', 'SELECT RoomNo FROM ROOM\nWHERE Warden IS NULL;', 2, ''),
      ('Show the number and rent of the rooms with two beds and a rent below 4400.', 'SELECT RoomNo, Rent FROM ROOM\nWHERE Beds = 2 AND Rent < 4400;', 2, ''),
      ('Show the number and rent of the rooms whose rent is **not** from 3500 to 5000.', 'SELECT RoomNo, Rent FROM ROOM\nWHERE Rent NOT BETWEEN 3500 AND 5000;', 3, ''),
      ('Show the rent of each room when all its beds are taken. Heading: `FullRoom`.', 'SELECT RoomNo, Beds * Rent AS FullRoom\nFROM ROOM;', 6, ''),
      ('Show the block, number and rent of the rooms of blocks A and C, the lowest rent first.', "SELECT Block, RoomNo, Rent FROM ROOM\nWHERE Block = 'A' OR Block = 'C'\nORDER BY Rent;", 4, ''),
      ('Heidi becomes the warden of the rooms that have none. Change the table.', "UPDATE ROOM SET Warden = 'Heidi'\nWHERE Warden IS NULL;", 2, ''),
      ('Names of up to 30 letters must fit into `Warden`. Change the column, and show the structure of the table.', 'ALTER TABLE ROOM MODIFY Warden VARCHAR(30);', None, 'DESCRIBE ROOM;'),
      ('Take out the column `Block`, and show the table.', 'ALTER TABLE ROOM DROP Block;', None, 'SELECT * FROM ROOM;')]),
    ('repair', 'The repair shop', 'REPAIR', 'Here you do **everything** yourself, from the empty table to the last change. A repair shop writes down each device that it gets.',
     'RNo INT PRIMARY KEY, Device VARCHAR(15) NOT NULL, Owner VARCHAR(15), GivenOn DATE, Charge INT',
     ["(1, 'Phone', 'Alice', '2026-12-01', 800)", "(2, 'Laptop', 'Bob', '2026-12-04', 2500)", "(3, 'Phone', 'Carol', '2026-12-07', 1200)", "(4, 'Watch', 'Dave', '2026-12-09', 300)"],
     [('Make the table `REPAIR` with the columns `RNo` (whole number, primary key), `Device` (up to 15 characters, must be given), `Owner` (up to 15 characters), `GivenOn` (a date) and `Charge` (whole number). Show its structure.', None, None, 'DESCRIBE REPAIR;'),
      ('Add four repairs with one command: 1, phone of Alice, 1 December 2026, ₹800; 2, laptop of Bob, 4 December, ₹2500; 3, phone of Carol, 7 December, ₹1200; 4, watch of Dave, 9 December, ₹300.', None, 4, ''),
      ('Add repair 5: a tablet of Frank, given on 10 December 2026. The charge is not known. Name the columns, and show the table.', "INSERT INTO REPAIR (RNo, Device, Owner, GivenOn)\nVALUES (5, 'Tablet', 'Frank', '2026-12-10');", 1, 'SELECT * FROM REPAIR;'),
      ('Show the devices and owners whose charge is not known.', 'SELECT Device, Owner FROM REPAIR\nWHERE Charge IS NULL;', 1, ''),
      ('Show the owner and charge of the phones, the higher charge first.', "SELECT Owner, Charge FROM REPAIR\nWHERE Device = 'Phone'\nORDER BY Charge DESC;", 2, ''),
      ('Show the device and the charge with 18% tax added, where the charge is known. Heading: `ToPay`.', 'SELECT Device, Charge + Charge * 18 / 100 AS ToPay\nFROM REPAIR\nWHERE Charge IS NOT NULL;', 4, ''),
      ('The charge for repair 5 is ₹950. Change the table.', 'UPDATE REPAIR SET Charge = 950\nWHERE RNo = 5;', 1, ''),
      ('The repairs given before 5 December 2026 are finished. Take them out, and show the table.', "DELETE FROM REPAIR\nWHERE GivenOn < '2026-12-05';", 2, 'SELECT * FROM REPAIR;')]),
]


def parts(name, cols, rows):
    c = ',\n  '.join(re.split(r', (?=[A-Z][A-Za-z]* [A-Z])', cols))
    return f'CREATE TABLE {name} (\n  {c});', f'INSERT INTO {name} VALUES\n  ' + ',\n  '.join(rows) + ';'


if __name__ == '__main__':
    t = '''# Chapter 11: SQL 1: five sets for the report file

*Chapter 11 · Practise and revise. Five small tables with eight tasks each. Every set uses `SELECT` with different conditions, and changes the table too.*

**What is the report file?** For the practical examination you hand in a file with your own work. The syllabus asks for at least fifteen Python programs, at least **five sets of SQL queries** on one or two tables, and at least four programs that join Python with SQL. Here are five sets on **one** table. Sets on two tables, and with `GROUP BY`, come with Chapter 12; choose from both.

**How to work through a set**

1. Download the file of the set into the folder `C:\\sql`. At the `mysql>` prompt type the line that is given there. It makes a database `ReportFile` with the table in it.
2. Do the tasks **in order**: from the first change on, every task works on the table as the last one left it. To begin again, type the `source` line again.
3. Write each query yourself, run it, and only then open the answer.
4. For your file, keep three things for each task: the task in words, your command, and the result. How to save them is on the page [The first ten minutes](../../get-started/mysql-first-ten-minutes.md#save-work).

Make the set your own: change the names and the values in the table, and add two or three rows. Then the results are yours too. Ask your teacher in which form the file shall be written.

'''
    folder = ROOT / 'book' / 'assets' / 'sql'
    with Server() as srv:
        srv.fresh()
        for i, (short, title, name, intro, cols, rows, tasks) in enumerate(SETS, 1):
            ok(len(tasks) == 8 and not re.search(rf'\b{name}\b', MD), name)
            make, fill = parts(name, cols, rows)
            file = f'set{i}-{short}.sql'
            text = f'-- Report file, set {i}: {title}. All names and values are invented.\nCREATE DATABASE IF NOT EXISTS ReportFile;\nUSE ReportFile;\nDROP TABLE IF EXISTS {name};\n{make}\n{fill}\nSELECT * FROM {name};\n'
            (folder / file).write_text(text, encoding='utf-8', newline='\n')
            for _ in range(2):                                                    # the file can be run again and again
                kind, out = srv.go_on(text)
                ok(kind == 'output' and count(out) == len(rows), out)
            srv.fresh()
            t += f'## Set {i}: {title}\n\n{intro}\n\n'
            own = short == 'repair'
            if own:
                t += f'Go into a database of your own first, for example `CREATE DATABASE ReportFile;` and `USE ReportFile;`. (Only to compare, or if you want to skip tasks 1 and 2: [{file}](../../assets/sql/{file}){{ download="{file}" }}.)\n\n'
            else:
                kind, out = srv.go_on(make + '\n' + fill + f'\nSELECT * FROM {name};', False)
                ok(kind == 'output', out)
                k = next(j for j, l in enumerate(out) if l.startswith('+'))
                t += f'The file: [{file}](../../assets/sql/{file}){{ download="{file}" }}. At the prompt: `source C:/sql/{file}`\n\n**{name}**\n\n' + box(out[k:]) + fold(sql(make + '\n' + fill), 'The commands that make this table')
            for j, (task, q, n, look) in enumerate(tasks, 1):
                if own and j < 3:
                    q = (make, fill)[j - 1]
                kind, out = srv.go_on(q)
                ok(kind == 'output', (q, out))
                ok(n is None or count(out) == n, (q, n, out))
                a = sql(q) + box(out)
                if look.startswith(('SELECT', 'DESC')):
                    kind, out = srv.go_on(look)
                    ok(kind == 'output', out)
                    a += sql(look) + box(out)
                elif look:
                    a += f'In the pattern: {look}.\n\n'
                t += f'**{i}.{j}** {task}\n\n' + fold(a)
    ok(len(re.findall(r'^\*\*\d\.\d\*\*', t, re.M)) == 40)
    write('report-file-sets.md', t)
    print('5 sets, 40 tasks;', checks[0], 'checks passed')
