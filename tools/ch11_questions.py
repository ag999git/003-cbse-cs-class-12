"""Chapter 11 online: 70 new questions by type (29 Dec 2026; online plan section 7). The answer is folded below each question.
Every query and command is run in MySQL while the page is made; the tables are printed from MySQL; no question repeats a printed one.
Run:  py -3.12 -X utf8 tools/ch11_questions.py   (from the repository folder)."""
import difflib
import re

from ch11_common import D, MD, Server, box, checks, count, fold, ok, sql, table, write

P = 'Based on: CBSE '
# question, answer, why, difficulty, section, source
MCQ = [
    ('Which pair has one DDL command and one DML command? (a) `CREATE`, `DROP` (b) `INSERT`, `DELETE` (c) `ALTER`, `UPDATE` (d) `SELECT`, `UPDATE`',
     '(c)', '`ALTER` changes the design (DDL), `UPDATE` changes the data (DML). In (a) both are DDL; in (b) and (d) both are DML.', 'E', '11.1', ''),
    ('A column shall hold prices such as 249.50. Which data type fits? (a) `INT` (b) `FLOAT` (c) `DATE` (d) `CHAR(6)`',
     '(b)', 'the price has a decimal point. `INT` keeps only whole numbers, and with `CHAR` the price would be a text.', 'E', '11.2', ''),
    ('Which command shows the names of all the databases? (a) `SHOW DATABASE;` (b) `LIST DATABASES;` (c) `DESCRIBE DATABASES;` (d) `SHOW DATABASES;`',
     '(d)', 'the word is in the plural, with S, because you ask for all of them.', 'E', '11.3', ''),
    ('One row of a table is deleted. What stays the same? (a) the cardinality (b) the number of rows (c) the degree (d) the number of records',
     '(c)', 'the degree is the number of columns. The other three are names for the same number, and it becomes one less.', 'E', '11.11', P + 'sample paper 2026–27'),
    ('Which condition finds the products whose names **end** with Bag? (a) `PName LIKE \'Bag%\'` (b) `PName LIKE \'%Bag\'` (c) `PName = \'%Bag\'` (d) `PName LIKE \'_Bag\'`',
     '(b)', 'anything may stand before Bag, and nothing after it. (d) allows exactly one character before Bag.', 'E', '11.8', P + 'sample paper 2024–25'),
    ('Which query shows every city of `CUSTOMER` only once? (a) `SELECT UNIQUE City FROM CUSTOMER;` (b) `SELECT City DISTINCT FROM CUSTOMER;` (c) `SELECT DISTINCT City FROM CUSTOMER;` (d) `SELECT City FROM DISTINCT CUSTOMER;`',
     '(c)', '`DISTINCT` stands directly after `SELECT`. `UNIQUE` is a constraint for a column, not a part of a query.', 'E', '11.6', ''),
    ('What stands directly after the word `UPDATE`? (a) `TABLE` (b) the name of the table (c) `SET` (d) the name of the column',
     '(b)', '`UPDATE PRODUCT SET …`. The word `TABLE` belongs to `CREATE`, `ALTER` and `DROP`.', 'E', '11.11', ''),
    ('Which condition finds the customers who **have** given an e-mail address? (a) `Email <> NULL` (b) `Email = NOT NULL` (c) `Email IS NOT NULL` (d) `NOT Email = NULL`',
     '(c)', 'NULL is tested only with `IS NULL` and `IS NOT NULL`. A comparison with NULL is never true.', 'E', '11.9', ''),
    ('The column `Price` has the values 100, NULL, 300, 0 and 200 in five rows. How many rows does `WHERE Price < 250` find? (a) 2 (b) 3 (c) 4 (d) 5',
     '(b)', 'the rows with 100, 0 and 200. Zero is a value and counts; NULL is not a value, so its comparison is not true.', 'M', '11.9', ''),
    ('Which command takes the primary key away from the table `ROOM`, and keeps the column? (a) `DELETE PRIMARY KEY FROM ROOM;` (b) `DROP PRIMARY KEY ROOM;` (c) `ALTER TABLE ROOM DROP PRIMARY KEY;` (d) `UPDATE ROOM DROP PRIMARY KEY;`',
     '(c)', 'a key belongs to the design, so the command begins with `ALTER TABLE`. The column and its values stay.', 'M', '11.4', P + 'sample paper 2024–25'),
    ("Which name fits the pattern `'__a%'` (two underscores, a, percent)? (a) Carol (b) Dave (c) Judy (d) Grace",
     '(d)', 'the third letter must be a: G-r-**a**-c-e. In Carol and Dave the a is the second letter.', 'M', '11.8', ''),
    ('Slim Jeans cost ₹1499. What does `SELECT Price % 100 FROM PRODUCT WHERE PName = \'Slim Jeans\';` show? (a) 14 (b) 14.99 (c) 99 (d) 1499',
     '(c)', '`%` in a calculation gives the remainder: 1499 = 14 × 100 + 99. It is a wildcard only inside a pattern.', 'M', '11.6', ''),
    ('`WHERE NOT (Qty > 10)` finds the same rows as (a) `Qty < 10` (b) `Qty <= 10` (c) `Qty = 10` (d) `Qty >= 10`',
     '(b)', 'not more than 10 means 10 or less. The 10 itself must not be lost.', 'M', '11.7', ''),
    ('A query ends with `ORDER BY City, Name DESC`. What is sorted from Z to A? (a) only the cities (b) the cities and the names (c) the names, inside each city (d) nothing',
     '(c)', '`DESC` holds only for the column before it. The cities run from A to Z.', 'M', '11.10', ''),
    ('A student forgets the quotes and types `2026-11-05`. What is this for MySQL? (a) a date (b) a text (c) NULL (d) a subtraction: 2010',
     '(d)', '2026 − 11 − 5 = 2010. Only the quotes make it a date.', 'H', '11.2', ''),
]
FILL = [
    ('`ALTER TABLE CUSTOMER ________ Name VARCHAR(40) NOT NULL;` lets the column hold longer names.', '`MODIFY`', 'the column exists already; its type is changed. `ADD` would make a new column.', 'E', '11.4', ''),
    ("`INSERT INTO CUSTOMER ________ ('C106', 'Frank', '9000000106', NULL, 'Delhi');`", '`VALUES`', 'after it come the values, in brackets, in the order of the columns.', 'E', '11.5', ''),
    ('The wildcard that stands for exactly one character is called the ________.', 'underscore', 'the other wildcard, `%`, stands for any number of characters, also for none.', 'E', '11.8', ''),
    ('`SELECT PName FROM PRODUCT ORDER BY Price ________;` shows the dearest product first.', '`DESC`', 'descending: from large to small. Without it the cheapest comes first.', 'E', '11.10', ''),
    ('The constraint ________ forbids both NULL and repeated values, and a table can have only one of it.', '`PRIMARY KEY`', '`NOT NULL` and `UNIQUE` each forbid one of the two, and may be used for many columns.', 'E', '11.2', ''),
    ('`Price BETWEEN 500 AND 900` means `Price ________ 500 AND Price <= 900`.', '`>=`', 'both ends are included, so the sign has `=` on both sides.', 'E', '11.8', ''),
    ('To remove the table `ORDERS`, its design and its rows, write `________ TABLE ORDERS;`.', '`DROP`', '`DELETE FROM ORDERS;` would leave the empty table.', 'E', '11.4', ''),
    ('In MySQL, 3 February 2027 is written `\'________\'`.', '`2027-02-03`', 'the year, the month with two digits, the day with two digits.', 'E', '11.2', P + '2025 (supplementary)'),
]
TF = [
    ('`SELECT PName FROM PRODUCT;` and `select pname from PRODUCT;` show the same rows.', 'True', 'capital and small letters are the same in the words of SQL and in the names of columns.', 'E', '11.1', ''),
    ('`SELECT Price + 100 FROM PRODUCT;` makes every product ₹100 dearer in the table.', 'False', 'a query only shows a result. The table is changed by `UPDATE`.', 'E', '11.6', ''),
    ("`WHERE Email = ''` finds the customers whose e-mail address is NULL.", 'False', "`''` is an empty text, and that is a value. NULL is no value: `WHERE Email IS NULL`.", 'M', '11.9', ''),
    ('One `UPDATE` command can change two columns.', 'True', "write both after `SET`, with a comma: `SET Size = 'L', Price = 1399`.", 'E', '11.11', ''),
    ("`City IN ('Pune')` means the same as `City = 'Pune'`.", 'True', 'the list has only one value, so the city must be equal to it.', 'E', '11.8', ''),
    ('In a column with the constraint `NOT NULL`, all the values must be different.', 'False', '`NOT NULL` only says that a value must be there. `UNIQUE` forbids repeated values.', 'E', '11.2', ''),
    ('`ALTER TABLE PRODUCT DROP Size;` removes the sizes, and all the products stay.', 'True', 'one column goes, with its values. No row goes.', 'E', '11.4', ''),
    ("`WHERE NOT City = 'Pune'` also finds a customer whose city is NULL.", 'False', 'nobody knows whether that city is Pune. The condition is not true, so the row is left out.', 'H', '11.9', ''),
]
AR = [
    ('`City IN (\'Kochi\', \'Pune\')` can also be written with `OR`.', '`IN` is true when the value is equal to any one value of the list.', '(a)', '"equal to any one" is what `OR` says: `City = \'Kochi\' OR City = \'Pune\'`.', 'E', '11.8', ''),
    ('`SELECT DISTINCT Category, Size FROM PRODUCT;` can show T-shirt more than once.', '`DISTINCT` leaves out a row only when all the values shown are repeated.', '(a)', 'T-shirt with M and T-shirt with L are two different rows of the result.', 'M', '11.6', ''),
    ('For the names of people, `VARCHAR(30)` is better than `CHAR(30)`.', '`CHAR(30)` cannot hold a name of fewer than 30 letters.', '(c)', 'A is true: names have different lengths, and `VARCHAR` wastes no places. R is false: `CHAR(30)` holds a shorter name and fills it up with spaces.', 'M', '11.2', ''),
    ('`UPDATE PRODUCT SET Price = 0;` changes only the first row.', 'An `UPDATE` without `WHERE` works on every row.', '(d)', 'R is true, and it shows that A is false: every price becomes 0.', 'E', '11.11', ''),
    ('`SELECT Name FROM CUSTOMER WHERE Email IS NULL;` shows the customers without an e-mail address.', '`WHERE Email = NULL` finds the same customers.', '(c)', 'R is false: a comparison with NULL is never true, so `= NULL` finds nobody.', 'M', '11.9', P + 'sample paper 2026–27'),
    ('A table with a primary key can also have a `UNIQUE` column.', 'A primary key is never NULL.', '(b)', 'both are true. But the reason for A is that `UNIQUE` can be used for any number of columns, not that a key is never NULL.', 'M', '11.2', ''),
    ('`DROP TABLE` is a DDL command.', '`DROP TABLE` removes the design of a table, and not only its rows.', '(a)', 'DDL is about the design, and the design goes.', 'E', '11.4', ''),
    ('A new column is added with `ALTER TABLE`.', 'A new row is added with `INSERT INTO`.', '(b)', 'both are true, but they are two different works; one does not explain the other.', 'E', '11.4', ''),
]
# question, marks, setup, [commands], note, rows changed by the commands (None: not a change), look afterwards, difficulty, section, source
BUS = 'CREATE TABLE BUS (BusNo CHAR(4) PRIMARY KEY, Driver VARCHAR(25) NOT NULL, Seats INT, BoughtOn DATE);'
BUS3 = BUS + "INSERT INTO BUS VALUES ('B001', 'Alice', 40, '2024-06-10'), ('B002', 'Bob', 52, '2025-01-15'), ('B003', 'Carol', 30, NULL);"
GUIDE = "CREATE TABLE GUIDE (GID CHAR(3) PRIMARY KEY, GName VARCHAR(20), Salary INT, Allowance INT); INSERT INTO GUIDE VALUES ('G01', 'Frank', 30000, 2000), ('G02', 'Grace', 26000, NULL), ('G03', 'Heidi', 34000, 1500);"
CMD = [
    ('You work with the database `Exam`. Write commands to (a) see the names of all the databases; (b) go into the database `Exam`; (c) see the columns of its table `TERM1`, with their types.', 3,
     'CREATE DATABASE IF NOT EXISTS Exam; CREATE TABLE IF NOT EXISTS Exam.TERM1 (RollNo INT);', ['SHOW DATABASES;', 'USE Exam;', 'DESCRIBE TERM1;'], '`DESC TERM1;` is also right.', [None] * 3, '', 'E', '11.3, 11.4', P + '2024'),
    ('A school keeps its buses in a table `BUS`: `BusNo` (always 4 characters, the primary key), `Driver` (up to 25 characters, must be given), `Seats` (a whole number) and `BoughtOn` (a date). Write the command that makes the table.', 2,
     '', ['CREATE TABLE BUS (\n  BusNo CHAR(4) PRIMARY KEY,\n  Driver VARCHAR(25) NOT NULL,\n  Seats INT,\n  BoughtOn DATE);'], 'Commas between the columns, none after the last one.', [None], 'DESCRIBE BUS;', 'E', '11.4', ''),
    ('A new bus, B004, is driven by Judy. The number of seats and the date are not known yet. Add it to the table `BUS(BusNo, Driver, Seats, BoughtOn)`. Give two ways.', 2,
     BUS3, ["INSERT INTO BUS (BusNo, Driver) VALUES ('B004', 'Judy');", "INSERT INTO BUS VALUES ('B004', 'Judy', NULL, NULL);"], 'Use one of them. In the first, the columns that you leave out become NULL by themselves.', [1, 'again'], '', 'M', '11.5', ''),
    ('Add two buses to `BUS(BusNo, Driver, Seats, BoughtOn)` with **one** command: B005, Heidi, 45 seats, bought on 1 April 2026; B006, Ivan, 45 seats, bought on 9 April 2026.', 2,
     BUS3, ["INSERT INTO BUS VALUES\n  ('B005', 'Heidi', 45, '2026-04-01'),\n  ('B006', 'Ivan', 45, '2026-04-09');"], 'A pair of brackets for each row, a comma between them; the dates in quotes, the year first.', [2], '', 'E', '11.5', ''),
    ('The bus B002 has a new driver, Dave, and only 48 seats now. Change the table `BUS`.', 2,
     BUS3, ["UPDATE BUS\nSET Driver = 'Dave', Seats = 48\nWHERE BusNo = 'B002';"], 'One `SET`, and a comma between the two changes. `SET Driver = … AND Seats = …` is a common mistake.', [1], '', 'M', '11.11', ''),
    ('The table `GUIDE(GID, GName, Salary, Allowance)` keeps the guides of a museum. Raise by 5% the salary of the guides who get an allowance.', 2,
     GUIDE, ['UPDATE GUIDE\nSET Salary = Salary + Salary * 5 / 100\nWHERE Allowance IS NOT NULL;'], 'A guide without an allowance has NULL there.', [2], 'SELECT * FROM GUIDE;', 'M', '11.9, 11.11', P + 'sample paper 2023–24'),
    ('In the table `PLUMBER(PlumberID, PlName, Phone)`, remove the plumbers whose phone number is not known.', 2,
     "CREATE TABLE PLUMBER (PlumberID INT PRIMARY KEY, PlName VARCHAR(20), Phone CHAR(10)); INSERT INTO PLUMBER VALUES (1, 'Bob', NULL), (2, 'Carol', '9000000502'), (3, 'Ivan', NULL);",
     ['DELETE FROM PLUMBER\nWHERE Phone IS NULL;'], 'Whole rows go, so the command is `DELETE`, without a star and without column names.', [2], '', 'E', '11.9, 11.11', P + '2025 (supplementary)'),
    ('The column `Salary` of `GUIDE` was made as `INT`. (a) Change it so that it can hold 30500.50. (b) Then change the salary of G01 to this amount.', 2,
     GUIDE, ['ALTER TABLE GUIDE MODIFY Salary FLOAT;', "UPDATE GUIDE SET Salary = 30500.50 WHERE GID = 'G01';"], '(a) is work on the design, (b) on the data.', [None, 1], '', 'M', '11.4, 11.11', P + '2025'),
    ('In `LOCKER(RollNo, LockerNo, Floor1)`, `RollNo` is the primary key. The school wants `LockerNo` to be the primary key. Write the commands.', 2,
     'CREATE TABLE LOCKER (RollNo INT PRIMARY KEY, LockerNo CHAR(3), Floor1 INT); INSERT INTO LOCKER VALUES (12, \'L07\', 1), (15, \'L02\', 1);',
     ['ALTER TABLE LOCKER DROP PRIMARY KEY;', 'ALTER TABLE LOCKER ADD PRIMARY KEY (LockerNo);'], 'First the old key goes: a table can have only one. MySQL refuses the second command if `LockerNo` has a NULL or a repeated value.', [None, None], '', 'M', '11.4', ''),
    ('The table `OLDSTOCK` has the columns `ItemNo`, `ItemName` and `Remark`. Write a command to (a) remove all its rows and keep the table; (b) remove the column `Remark`; (c) remove the table.', 3,
     "CREATE TABLE OLDSTOCK (ItemNo INT PRIMARY KEY, ItemName VARCHAR(20), Remark VARCHAR(20)); INSERT INTO OLDSTOCK VALUES (1, 'Cap', 'old'), (2, 'Belt', NULL);",
     ['DELETE FROM OLDSTOCK;', 'ALTER TABLE OLDSTOCK DROP Remark;', 'DROP TABLE OLDSTOCK;'], 'Three commands for three kinds of removing: rows, a column, a table.', [2, None, None], '', 'M', '11.4, 11.11', ''),
]
# intro, table name, columns, rows, [(task, query, rows of the result)], note, difficulty, sections, source
QUERY = [
    ('A bus company keeps its routes.', 'BUSROUTE', 'RNo INT PRIMARY KEY, FromCity VARCHAR(15), ToCity VARCHAR(15), Km INT, Fare INT',
     "(1,'Delhi','Agra',230,450),(2,'Delhi','Jaipur',280,600),(3,'Pune','Mumbai',150,350),(4,'Pune','Nashik',210,NULL),(5,'Kochi','Munnar',130,300),(6,'Delhi','Manali',540,1200)",
     [('The cities that you can reach from Delhi, with the fare.', "SELECT ToCity, Fare FROM BUSROUTE\nWHERE FromCity = 'Delhi';", 3),
      ('All the details of the routes from 150 to 280 km long, both included.', 'SELECT * FROM BUSROUTE\nWHERE Km BETWEEN 150 AND 280;', 4),
      ('The numbers of the routes whose fare is not fixed yet.', 'SELECT RNo FROM BUSROUTE\nWHERE Fare IS NULL;', 1),
      ('The number of each route and the fare for going and coming back, with the heading `BothWays`.', 'SELECT RNo, Fare * 2 AS BothWays\nFROM BUSROUTE;', 6)],
     'In (d), route 4 shows NULL: twice an unknown fare is unknown.', 'E', '11.6–11.9', ''),
    ('These songs are in a playlist.', 'SONG', 'SNo INT PRIMARY KEY, Title VARCHAR(20), Singer VARCHAR(15), Minutes FLOAT, AddedOn DATE',
     "(1,'Monsoon','Alice',3.5,'2026-06-10'),(2,'Night Train','Bob',4.2,'2026-05-02'),(3,'Moonlight','Alice',5.1,'2026-07-21'),(4,'City Lights','Carol',2.8,'2026-06-30'),(5,'Morning','Dave',4.6,'2026-04-15')",
     [('The titles that begin with M.', "SELECT Title FROM SONG\nWHERE Title LIKE 'M%';", 3), ('The titles added in June 2026.', "SELECT Title FROM SONG\nWHERE AddedOn BETWEEN '2026-06-01'\n  AND '2026-06-30';", 2),
      ('The names of the singers, each only once.', 'SELECT DISTINCT Singer FROM SONG;', 4), ('The titles with their minutes, the longest song first.', 'SELECT Title, Minutes FROM SONG\nORDER BY Minutes DESC;', 5)],
     'In (b), the song of 30 June is included: both ends count.', 'E', '11.6–11.10', ''),
    ('A school plans its summer camps.', 'CAMP', 'CampID CHAR(3) PRIMARY KEY, Place VARCHAR(15), StartDate DATE, Seats INT, Fee INT',
     "('C01','Manali','2027-05-10',40,6500),('C02','Ooty','2027-05-18',30,5200),('C03','Munnar','2027-06-01',25,5800),('C04','Rishikesh','2027-05-10',50,4500),('C05','Coorg','2027-06-12',30,4900)",
     [('The places where the fee is less than 5500 and there are more than 25 seats.', 'SELECT Place FROM CAMP\nWHERE Fee < 5500 AND Seats > 25;', 3),
      ('All the details of the camps in Ooty, Munnar and Coorg.', "SELECT * FROM CAMP\nWHERE Place IN ('Ooty', 'Munnar', 'Coorg');", 3),
      ('The places and dates of the camps that start after 31 May 2027.', "SELECT Place, StartDate FROM CAMP\nWHERE StartDate > '2027-05-31';", 2),
      ('The place, start and fee of every camp, by date; camps of the same day with the lower fee first.', 'SELECT Place, StartDate, Fee FROM CAMP\nORDER BY StartDate, Fee;', 5)],
     '"Ooty, Munnar **and** Coorg" is a list for one column: `IN` or `OR`, never `AND`.', 'M', '11.7–11.10', ''),
    ('A sports club gives points to its players.', 'PLAYER', 'PNo INT PRIMARY KEY, PName VARCHAR(15), Game VARCHAR(10), Points INT, Coach VARCHAR(15)',
     "(11,'Alice','Chess',82,'Grace'),(12,'Bob','Kabaddi',64,NULL),(13,'Carol','Chess',91,'Grace'),(14,'Dave','Carrom',58,'Heidi'),(15,'Frank','Kabaddi',77,NULL),(16,'Ivan','Carrom',69,'Heidi')",
     [('The names of the players who have a coach.', 'SELECT PName FROM PLAYER\nWHERE Coach IS NOT NULL;', 4),
      ('The names of the players who play chess or have more than 75 points.', "SELECT PName FROM PLAYER\nWHERE Game = 'Chess' OR Points > 75;", 3),
      ('The names whose second letter is a.', "SELECT PName FROM PLAYER\nWHERE PName LIKE '_a%';", 2),
      ('For the chess players: the name, and the points still missing to 100, with the heading `ToGo`.', "SELECT PName, 100 - Points AS ToGo\nFROM PLAYER\nWHERE Game = 'Chess';", 2)],
     'In (c), Frank is not found: his second letter is r.', 'M', '11.6–11.9', ''),
    ('The flats of three houses, A, B and C, are for rent. `FreeFrom` is NULL when a flat is not free.', 'FLAT', 'FlatNo CHAR(4) PRIMARY KEY, Storey INT, Rooms INT, Rent INT, FreeFrom DATE',
     "('A101',1,2,14000,'2027-01-01'),('A203',2,3,19000,NULL),('B102',1,1,9000,'2027-02-15'),('B304',3,3,21000,'2027-01-20'),('C201',2,2,15500,NULL),('C302',3,2,16000,'2027-03-01')",
     [('The numbers and rents of the flats with two rooms that will be free.', 'SELECT FlatNo, Rent FROM FLAT\nWHERE Rooms = 2 AND FreeFrom IS NOT NULL;', 2),
      ('All the details of the flats in the houses A and C.', "SELECT * FROM FLAT\nWHERE FlatNo LIKE 'A%'\n  OR FlatNo LIKE 'C%';", 4),
      ('The number of each flat on storey 3 and its rent for a year, with the heading `Yearly`.', 'SELECT FlatNo, Rent * 12 AS Yearly\nFROM FLAT\nWHERE Storey = 3;', 2),
      ('The numbers and rents of the flats that cost less than 10000 or more than 20000.', 'SELECT FlatNo, Rent FROM FLAT\nWHERE Rent NOT BETWEEN 10000 AND 20000;', 2)],
     'In (b), write `FlatNo LIKE` again after `OR`. In (d), `Rent < 10000 OR Rent > 20000` is just as good.', 'M', '11.6–11.9', ''),
    ('A club holds workshops in the holidays.', 'WORKSHOP', 'WCode CHAR(3) PRIMARY KEY, Topic VARCHAR(15), Trainer VARCHAR(15), Hours INT, Fee INT',
     "('W01','Robotics','Heidi',12,1800),('W02','Painting','Ivan',8,900),('W03','Photography','Heidi',10,1500),('W04','Pottery','Judy',6,750),('W05','Web Design','Grace',15,2100)",
     [('The topics that begin with P and end with y.', "SELECT Topic FROM WORKSHOP\nWHERE Topic LIKE 'P%y';", 2),
      ('The topics and hours of the workshops that take less than 10 hours and are not held by Judy.', "SELECT Topic, Hours FROM WORKSHOP\nWHERE Hours < 10 AND Trainer <> 'Judy';", 1),
      ('The topics and fees, from A to Z.', 'SELECT Topic, Fee FROM WORKSHOP\nORDER BY Topic;', 5),
      ('The topic and the new fee of every workshop, if each fee becomes ₹100 less; heading `Offer`.', 'SELECT Topic, Fee - 100 AS Offer\nFROM WORKSHOP;', 5)],
     'In (d) nothing is changed in the table: the question asks only what the fee **would** be.', 'M', '11.6–11.10', ''),
    ('Three cities send their weather every day. `Rain` is in millimetres.', 'WEATHER', 'RecNo INT PRIMARY KEY, City VARCHAR(10), WDate DATE, MaxTemp INT, MinTemp INT, Rain FLOAT',
     "(1,'Delhi','2026-12-01',24,9,0),(2,'Kochi','2026-12-01',31,23,12.5),(3,'Shimla','2026-12-01',11,2,NULL),(4,'Delhi','2026-12-02',23,8,0),(5,'Kochi','2026-12-02',30,24,4.5),(6,'Shimla','2026-12-02',9,-1,0)",
     [('The city, the date and the difference between the two temperatures, with the heading `Spread`.', 'SELECT City, WDate, MaxTemp - MinTemp AS Spread\nFROM WEATHER;', 6),
      ('The city and date of the records with rain.', 'SELECT City, WDate FROM WEATHER\nWHERE Rain > 0;', 2),
      ('The city and date of the records in which the rain was not measured.', 'SELECT City, WDate FROM WEATHER\nWHERE Rain IS NULL;', 1),
      ('The cities and the highest temperatures of 2 December 2026, the warmest first.', "SELECT City, MaxTemp FROM WEATHER\nWHERE WDate = '2026-12-02'\nORDER BY MaxTemp DESC;", 3)],
     'No rain is 0; not measured is NULL. Record 3 is in (c) but not in (b).', 'M', '11.6–11.10', ''),
    ('A school enters its students for a computer festival.', 'ENTRY', 'EntryNo INT PRIMARY KEY, PName VARCHAR(15), EventName VARCHAR(15), Class INT, RegFee INT',
     "(1,'Alice','Web Challenge',11,200),(2,'Bob','Quiz',12,100),(3,'Carol','Robo Race',12,300),(4,'Dave','Quiz',11,100),(5,'Grace','App Challenge',12,200),(6,'Heidi','Robo Race',11,300)",
     [('The different events.', 'SELECT DISTINCT EventName FROM ENTRY;', 4), ('All the details of the participants whose name contains an a.', "SELECT * FROM ENTRY\nWHERE PName LIKE '%a%';", 4),
      ('The names and fees of class 12, the highest fee first.', 'SELECT PName, RegFee FROM ENTRY\nWHERE Class = 12\nORDER BY RegFee DESC;', 3),
      ('The quiz now costs 150. Change the table.', "UPDATE ENTRY SET RegFee = 150\nWHERE EventName = 'Quiz';", 2)],
     'In (b), Alice is found too: for `LIKE`, `A` and `a` are the same letter in MySQL.', 'M', '11.6–11.11', P + 'sample paper 2026–27'),
]
OUTPUT = [
    ('Five hotels:', 'HOTEL', 'HNo INT PRIMARY KEY, HName VARCHAR(15), City VARCHAR(10), Rooms INT, Rate INT',
     "(1,'Sea View','Kochi',40,2500),(2,'Hill Top','Shimla',25,3200),(3,'Lake Side','Udaipur',60,4100),(4,'Green Park','Delhi',80,2800),(5,'Palm Grove','Kochi',35,2200)",
     [('SELECT HName FROM HOTEL WHERE Rate BETWEEN 2500 AND 3200;', 3), ("SELECT City, Rooms FROM HOTEL WHERE HName LIKE 'G%' OR Rooms < 30;", 2), ('SELECT DISTINCT City FROM HOTEL;', 4),
      ("SELECT HName, Rate * 2 AS TwoNights FROM HOTEL WHERE City = 'Kochi';", 2)], '(a) Both ends count. (c) Kochi comes only once. (d) The heading is the alias.', 'E', '11.6–11.8', ''),
    ('A race; `Secs` is NULL for a runner who did not finish.', 'RUNNER', 'Bib INT PRIMARY KEY, RName VARCHAR(10), Team VARCHAR(10), Secs FLOAT',
     "(21,'Alice','Red',14.2),(22,'Bob','Blue',13.8),(23,'Carol','Red',NULL),(24,'Dave','Green',13.5),(25,'Heidi','Blue',15.1)",
     [('SELECT RName, Secs FROM RUNNER WHERE Secs < 14 ORDER BY Secs;', 2), ('SELECT RName FROM RUNNER WHERE Secs IS NULL;', 1), ("SELECT Bib FROM RUNNER WHERE Team <> 'Red';", 3),
      ('SELECT RName, Team FROM RUNNER ORDER BY Team, RName DESC;', 5)], '(d) The teams run from A to Z; inside a team the names run from Z to A: Heidi before Bob, Carol before Alice.', 'M', '11.7–11.10', ''),
    ('Seeds in a garden shop; `Packs` is the number in stock.', 'SEED', 'SCode CHAR(2) PRIMARY KEY, SName VARCHAR(10), Season VARCHAR(10), Days INT, Packs INT',
     "('S1','Tomato','Summer',75,120),('S2','Spinach','Winter',40,200),('S3','Carrot','Winter',70,90),('S4','Okra','Summer',55,0),('S5','Peas','Winter',60,NULL)",
     [('SELECT SName FROM SEED WHERE Packs < 100;', 2), ("SELECT SName FROM SEED WHERE SName LIKE '____';", 2), ("SELECT SName, Days FROM SEED WHERE Season = 'Winter' ORDER BY Days DESC;", 3), ("SELECT SCode FROM SEED WHERE NOT Season = 'Winter';", 2)],
     '(a) Okra has 0, and 0 is less than 100. Peas has NULL and is left out. (b) Four underscores: exactly four letters.', 'M', '11.7–11.10', ''),
    ('The commands are typed **one after another**, so each one works on the table as the last one left it.', 'TOY', 'TNo INT PRIMARY KEY, TName VARCHAR(10), Age INT, Price INT',
     "(1,'Kite',6,80),(2,'Puzzle',8,250),(3,'Robot',10,900),(4,'Ball',4,120)",
     [('UPDATE TOY SET Price = Price - 20 WHERE Price > 100;', 3), ('SELECT TName, Price FROM TOY;', 4), ('DELETE FROM TOY WHERE Age > 8;', 1), ('SELECT * FROM TOY WHERE Price >= 80;', 3)],
     '(a) Three rows change; the kite is not above 100. (c) Only the robot goes: 8 is not more than 8. For (a) and (c), say how many rows are changed or removed.', 'M', '11.7, 11.11', ''),
    ('Paintings in an art gallery:', 'PAINTING', 'PID CHAR(2) PRIMARY KEY, Title VARCHAR(12), Artist VARCHAR(10), Made INT, Cost INT',
     "('P1','Sunrise','Grace',2021,5000),('P2','River','Ivan',2023,7500),('P3','Sunflower','Grace',2024,6200),('P4','Rainy Day','Judy',2023,4800),('P5','Sunset','Ivan',2025,9000)",
     [("SELECT Title FROM PAINTING WHERE Title LIKE 'Sun%';", 3), ("SELECT Title FROM PAINTING WHERE Artist IN ('Judy', 'Ivan') AND Cost > 5000;", 2), ('SELECT Title, Cost FROM PAINTING WHERE Made = 2023 ORDER BY Cost;', 2), ('SELECT DISTINCT Artist FROM PAINTING WHERE Cost > 6000;', 2)],
     '(b) Rainy Day is by Judy, but it costs only 4800. (d) First the rows are chosen, then the repeats go: Ivan has two such paintings.', 'M', '11.6–11.10', ''),
    ('Tickets of a car park. The fee of ticket 3 is not known yet.', 'PARKING', 'TNo INT PRIMARY KEY, Kind VARCHAR(6), InDate DATE, Fee INT',
     "(1,'Car','2026-12-20',60),(2,'Bike','2026-12-20',20),(3,'Car','2026-12-21',NULL),(4,'Van','2026-12-22',90),(5,'Bike','2026-12-23',30)",
     [("SELECT TNo, Kind FROM PARKING WHERE InDate > '2026-12-21';", 2), ('SELECT TNo, Fee FROM PARKING WHERE Fee <> 20;', 3), ("SELECT Kind FROM PARKING WHERE InDate = '2026-12-20' AND Fee IS NOT NULL;", 2), ("SELECT TNo, Fee + 10 AS NewFee FROM PARKING WHERE Kind = 'Car';", 2)],
     '(b) Ticket 3 is not shown: NULL <> 20 is not true. (d) In this query ticket 3 is shown, because its kind is Car; NULL + 10 is NULL.', 'H', '11.6–11.9', ''),
    ('Bags in a shop. Compare (a) and (b): only the brackets are different.', 'BAG', 'BNo INT PRIMARY KEY, BType VARCHAR(8), Colour VARCHAR(6), Price INT',
     "(1,'School','Blue',900),(2,'Laptop','Black',1500),(3,'School','Red',700),(4,'Travel','Black',2200),(5,'Laptop','Blue',1300)",
     [("SELECT BNo FROM BAG WHERE BType = 'School' OR BType = 'Laptop' AND Colour = 'Blue';", 3), ("SELECT BNo FROM BAG WHERE (BType = 'School' OR BType = 'Laptop') AND Colour = 'Blue';", 2), ('SELECT BNo FROM BAG WHERE NOT (Price > 1000);', 2), ('SELECT BNo, Colour, Price FROM BAG ORDER BY Colour, Price DESC;', 5)],
     '(a) `AND` goes first: all the school bags, and the blue laptop bags. So the red school bag 3 is there. (b) The brackets go first: school and laptop bags, and only the blue ones.', 'H', '11.7, 11.10', ''),
    ('Marks out of 100. Carol was absent in Physics.', 'RESULT', 'RollNo INT PRIMARY KEY, SName VARCHAR(10), Maths INT, Physics INT',
     "(1,'Alice',78,82),(2,'Bob',45,60),(3,'Carol',91,NULL),(4,'Dave',60,55)",
     [('SELECT SName, Maths + Physics AS Total FROM RESULT;', 4), ('SELECT SName FROM RESULT WHERE Maths > Physics;', 1), ('SELECT SName FROM RESULT WHERE Maths >= 60 AND Physics >= 60;', 1), ('SELECT SName, Maths % 10 FROM RESULT WHERE RollNo < 3;', 2)],
     '(a) Carol\'s total is NULL. (b) Only Dave: 91 > NULL is not true. (d) The remainder after division by 10; without an alias the heading is the calculation as it was typed.', 'H', '11.6–11.9', ''),
]
# wrong, what was meant, right, mistakes, what MySQL does with the wrong one ('error' or 'runs'), proof for the right one, difficulty, section
ERR = [
    ('CREATE TABLE GUEST (\n  GNo INT PRIMARY KEY,\n  GName VARCHAR,\n  Phone CHAR(10),\n);', 'A table for the guests of a hotel.', 'CREATE TABLE GUEST (\n  GNo INT PRIMARY KEY,\n  GName VARCHAR(20),\n  Phone CHAR(10)\n);',
     '(1) `VARCHAR` needs a length in brackets. (2) There is no comma after the last column.', 'error', None, 'E', '11.4'),
    ("SELECT PName Price\nFROM PRODUCT\nWHERE Category = T-shirt;", 'The names and prices of the T-shirts.', "SELECT PName, Price\nFROM PRODUCT\nWHERE Category = 'T-shirt';",
     '(1) A comma is missing between the columns. (2) A text needs quotes. The first mistake is dangerous: without the comma, MySQL takes `Price` as a new heading for `PName` and shows no error.', 'error', 3, 'M', '11.6, 11.7'),
    ("INSERT INTO ORDERS (5007, 'C102', 'P203', 2, 1-12-2026);", 'Order 5007 of Bob: two pieces of P203 on 1 December 2026.', "INSERT INTO ORDERS VALUES (5007, 'C102', 'P203', 2, '2026-12-01');",
     '(1) The word `VALUES` is missing. (2) A date stands in quotes, in the form YYYY-MM-DD.', 'error', 1, 'E', '11.5'),
    ("SELECT Name, City FROM CUSTOMER\nORDER BY Name\nWHERE City IN 'Pune', 'Kochi';", 'The customers from Pune and Kochi, by name.', "SELECT Name, City FROM CUSTOMER\nWHERE City IN ('Pune', 'Kochi')\nORDER BY Name;",
     '(1) `WHERE` comes before `ORDER BY`: first the rows are chosen, then they are sorted. (2) The list after `IN` stands in brackets.', 'error', 3, 'M', '11.8, 11.10'),
    ("DELETE City FROM CUSTOMER\nWHERE CustID = 'C102';", "Remove only the city of Bob, C102. Bob stays a customer.", "UPDATE CUSTOMER SET City = NULL\nWHERE CustID = 'C102';",
     '`DELETE` removes whole rows, so it can name no column. One value in a row is changed by `UPDATE`; "no value" is NULL.', 'error', 1, 'H', '11.9, 11.11'),
]


def tag(d, sec, based):
    return f'*({d} · {sec}' + (f' · {based}' if based else '') + ')*'


def blanks(s):
    """a row of _ outside code would be read as bold by Markdown"""
    return '`'.join(x.replace('_' * 8, r'\_' * 8) if i % 2 == 0 else x for i, x in enumerate(s.split('`')))


ALL = []


def page(name, title, note, items):
    write(f'questions/{name}.md', f'# Chapter 11: SQL 1: {title} ({len(items)})\n\n*Chapter 11 · Questions (online). {note} Write your answer first, then open ours. In brackets: '
          'the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*\n\n' + ''.join(items))
    ALL.append((name, title, len(items)))


def one(items):
    return [blanks(f'**Q{i}.** {q} {tag(d, s, b)}\n\n') + fold(f'{a}. *Why:* {w}') for i, (q, a, w, d, s, b) in enumerate(items, 1)]


def must(srv, q, rows=True):
    kind, out = srv.go_on(q, rows)
    ok(kind == 'output', (q, out))
    return out


def new(srv, name, cols, rows):
    srv.fresh(f'CREATE TABLE {name} ({cols}); INSERT INTO {name} VALUES {rows};')
    return f'**{name}**\n\n' + box(must(srv, f'SELECT * FROM {name};', False))


def commands(srv):
    out = []
    for i, (q, k, setup, cmds, note, rows, look, d, s, b) in enumerate(CMD, 1):
        srv.fresh(setup)
        t = ''
        for c, n in zip(cmds, rows):
            if c == 'USE Exam;':                                       # the runner adds the database itself: go in, and look at once
                must(srv, 'USE Exam;\nDESCRIBE TERM1;')
            elif c != 'DESCRIBE TERM1;':
                if n == 'again':
                    srv.fresh(setup)
                r = must(srv, c)
                if isinstance(n, int) or n == 'again':
                    ok(count(r) == (1 if n == 'again' else n), (c, r))
            t += sql(c)
        a = t + note + '\n\n'
        if look:
            a += ('The table that it makes:\n\n' if look.startswith('DESC') else 'The table afterwards:\n\n') + box(must(srv, look, False))
        out.append(f'**Q{i}.** {q} [{k}] {tag(d, s, b)}\n\n' + fold(a))
    return out


def queries(srv):
    out = []
    for i, (intro, name, cols, rows, parts, note, d, s, b) in enumerate(QUERY, 1):
        ok(len(parts) == 4, name)
        t = f'**Q{i}.** {intro} [4] {tag(d, s, b)}\n\n' + new(srv, name, cols, rows)
        a = ''
        for x, (task, q, n) in zip('abcd', parts):
            t += f'({x}) {task}\n\n'
            r = must(srv, q)
            ok(count(r) == n, (q, n, r))
            a += f'**({x})**\n\n' + sql(q) + box(r)
        out.append(t + fold(a + note))
    return out


def outputs(srv):
    out = []
    for i, (intro, name, cols, rows, parts, note, d, s, b) in enumerate(OUTPUT, 1):
        ok(len(parts) == 4, name)
        t = f'**Q{i}.** {intro} Write the output of (a) to (d). [4] {tag(d, s, b)}\n\n' + new(srv, name, cols, rows)
        a = ''
        for x, (q, n) in zip('abcd', parts):
            wrapped = re.sub(r' (WHERE|ORDER BY) ', r'\n\1 ', q) if len(q) > 60 else q
            t += f'({x})\n\n' + sql(wrapped)
            r = must(srv, q)
            ok(count(r) == n, (q, n, r))
            a += f'**({x})**\n\n' + box(r)
        out.append(t + fold(a + note))
    return out


def errors(srv):
    out = []
    for i, (wrong, meant, right, why, how, n, d, s) in enumerate(ERR, 1):
        srv.fresh()
        kind, r = srv.go_on(wrong)
        ok(kind == how, (wrong, r))
        srv.fresh()
        r = must(srv, right)
        ok(n is None or count(r) == n, (right, r))
        out.append(f'**Q{i}.** *Meant:* {meant} [2] {tag(d, s, "")}\n\n' + sql(wrong) + fold(sql(right) + why))
    return out


def facts(srv):
    """what the 1-mark answers say, asked of MySQL"""
    T = "CREATE TABLE T (N INT PRIMARY KEY, Price INT, City VARCHAR(9)); INSERT INTO T VALUES (1,100,'Pune'),(2,NULL,NULL),(3,300,'Agra'),(4,0,'Pune'),(5,200,'Agra');"
    srv.fresh(T)
    n = lambda q: count(must(srv, q))
    ok(n('SELECT * FROM T WHERE Price < 250;') == 3)
    ok(n("SELECT * FROM T WHERE NOT City = 'Pune';") == 2)
    ok([x for x in ('Carol', 'Dave', 'Judy', 'Grace') if n(f"SELECT '{x}' FROM T WHERE N = 1 AND '{x}' LIKE '__a%';")] == ['Grace'])
    ok('2010' in ''.join(must(srv, 'SELECT 2026-11-05 AS X;')))
    ok('|   99 |' in '\n'.join(must(srv, "SELECT Price % 100 AS Rest FROM PRODUCT WHERE PName = 'Slim Jeans';")))
    ok(n("SELECT * FROM CUSTOMER WHERE Email = '';") == 0 and n('SELECT * FROM CUSTOMER WHERE Email = NULL;') == 0 and n('SELECT * FROM CUSTOMER WHERE Email IS NULL;') == 2)
    ok(must(srv, 'SELECT PName FROM PRODUCT;')[3:] == must(srv, 'select pname from PRODUCT;')[3:])
    ok(n("SELECT * FROM CUSTOMER WHERE City IN ('Pune');") == n("SELECT * FROM CUSTOMER WHERE City = 'Pune';") == 2)
    ok(sum('T-shirt' in l for l in must(srv, 'SELECT DISTINCT Category, Size FROM PRODUCT;')) == 3)
    for q in ('SHOW DATABASE;', 'SELECT UNIQUE City FROM CUSTOMER;', 'SELECT City DISTINCT FROM CUSTOMER;', 'DELETE PRIMARY KEY FROM PRODUCT;', 'UPDATE TABLE PRODUCT SET Price = 1;', 'SELECT * FROM CUSTOMER WHERE Email = NOT NULL;'):
        kind, r = srv.go_on(q)
        ok(kind == 'error' or count(r) == 0, q)
    ok(n('ALTER TABLE CUSTOMER MODIFY Name VARCHAR(40) NOT NULL;') == 0)
    ok(n("INSERT INTO CUSTOMER VALUES ('C106', 'Frank', '9000000106', NULL, 'Delhi');") == 1)
    ok(n("UPDATE PRODUCT SET Size = 'L', Price = 1399 WHERE PCode = 'P204';") == 1)
    ok(n('UPDATE PRODUCT SET Price = 0;') == 6)


if __name__ == '__main__':
    with Server() as srv:
        facts(srv)
        ten, q8, o8, e5 = commands(srv), queries(srv), outputs(srv), errors(srv)
    page('01-mcq', 'multiple-choice questions', 'One mark each.', one(MCQ))
    page('02-fill-in', 'fill in the blanks', 'One mark each.', one(FILL))
    page('03-true-false', 'true or false', 'One mark each.', one(TF))
    page('04-assertion-reason', 'assertion and reason', 'One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true.',
         [f'**Q{i}.** **A:** {a} **R:** {r} {tag(d, s, b)}\n\n' + fold(f'{x}. *Why:* {w}') for i, (a, r, x, w, d, s, b) in enumerate(AR, 1)])
    page('05-write-the-command', 'write the command', 'The marks are in square brackets.', ten)
    page('06-write-the-query', 'write the query', 'Four marks each, one for each part.', q8)
    page('07-write-the-output', 'write the output', 'Four marks each, one for each part. Write the headings too.', o8)
    page('08-find-the-error', 'find and correct the error', 'Two marks each. Say what is wrong, and write the command correctly.', e5)
    total = sum(n for *_, n in ALL)
    ok([n for *_, n in ALL] == [15, 8, 8, 8, 10, 8, 8, 5] and total == 70, ALL)
    for q, a, *_ in MCQ:
        ok(all(f'({x})' in q for x in 'abcd') and a in q, q)
    ok(len({a for _, a, *_ in MCQ}) == 3 or len({a for _, a, *_ in MCQ}) == 4)
    names = [x[1] for x in QUERY + OUTPUT] + ['BUS', 'GUIDE', 'PLUMBER', 'LOCKER', 'OLDSTOCK', 'GUEST']
    for x in names:
        ok(len(re.findall(rf'\b{x}\b', MD)) == 0, ('a table of the book', x))
    plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`]|\([a-dA-D]\).*', '', s)).strip().lower()
    printed = [plain(x) for x in re.findall(r'^\*\*(?:Q?\d+\.)\*\* (.+)$', MD, re.M)] + [plain(x) for x in re.findall(r'^\((?:\d|[a-g])\) (.+)$', MD, re.M)]
    practice = [plain(x) for p in D.glob('more-11-*.md') for x in re.findall(r'^\*\*\d+\.\*\* (.+)$', p.read_text(encoding='utf-8'), re.M)]
    ok(len(printed) >= 60 and len(practice) == 168 - 20, (len(printed), len(practice)))
    mine = [x[0] for x in MCQ + FILL + TF + CMD] + [f'A: {a} R: {r}' for a, r, *_ in AR]
    near = sorted(((difflib.SequenceMatcher(None, plain(a), b).ratio(), plain(a)[:100], b[:100]) for a in mine for b in printed + practice if len(b) > 25), reverse=True)[:6]
    for x in near:
        print(round(x[0], 2), '|', x[1], '|', x[2])
    ok(near[0][0] < 0.85, near[0])
    based = sum('CBSE' in x[-1] for x in MCQ + FILL + TF + AR + CMD + QUERY + OUTPUT)
    write('questions/index.md', '# Chapter 11: SQL 1: questions\n\n*Chapter 11 · Questions (online). '
          f'{total} questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], [[f'[{t[0].upper() + t[1:]}]({n}.md)', k] for n, t, k in ALL] + [['**All**', f'**{total}**']], 'lc')
          + f'{based} of them are rewritten from the CBSE board papers of 2024 and 2025 and the sample papers of 2023–24, 2024–25 and 2026–27, with new tables and values; each names its paper.\n\n'
          '**For the queries and outputs,** make the table in MySQL if you can, and run your own answer. For the queries on one table there are also [five sets for the report file](../report-file-sets.md).\n')
    print(total, 'questions;', based, 'from papers;', checks[0], 'checks passed')
