"""Chapter 12 online: 60 new questions by type (29 Dec 2026; online plan section 4, O12-5). The answer is folded below each question.
Every query is run in MySQL while the page is made; the tables are printed from MySQL; no question repeats a printed one.
Run:  py -3.12 -X utf8 tools/ch12_questions.py   (from the repository folder)."""
import difflib
import re

from ch12_common import D, MD, Server, box, checks, count, fold, ok, sql, table, write

(D / 'questions').mkdir(exist_ok=True)
# question, answer, why, difficulty, section
MCQ = [
    ('The column `Fee` holds 100, NULL, 300 and 200. What does `SUM(Fee) / COUNT(*)` give? (a) 200 (b) 150 (c) 300 (d) NULL', '(b)', 'the sum is 600, and `COUNT(*)` counts all 4 rows. `AVG(Fee)` would give 200, because it divides by the 3 values.', 'M', '12.1'),
    ('Which of these gives the number of **different** cities? (a) `COUNT(City)` (b) `DISTINCT COUNT(City)` (c) `COUNT(DISTINCT City)` (d) `SUM(City)`', '(c)', '`DISTINCT` stands inside the brackets, before the column. (a) counts Pune twice.', 'E', '12.1'),
    ('Which query is refused by MySQL? (a) `SELECT MAX(Price), MIN(Price) FROM PRODUCT;` (b) `SELECT MAX(Price) - MIN(Price) FROM PRODUCT;` (c) `SELECT MAX(ODate) FROM ORDERS;` (d) `SELECT Price, MAX(Price) FROM PRODUCT;`', '(d)', 'the largest price is one value, but `Price` has six. (b) is a calculation with two single values, and `MAX` works on dates.', 'M', '12.1'),
    ('A table lists 50 students. 49 of them belong to one of 4 houses; one has NULL in `House`. How many rows does a query with `GROUP BY House` give? (a) 4 (b) 5 (c) 49 (d) 50', '(b)', 'four houses, and one more group for NULL.', 'M', '12.2'),
    ('In which order does MySQL do the work? (a) `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` (b) `GROUP BY`, `WHERE`, `HAVING`, `ORDER BY` (c) `HAVING`, `GROUP BY`, `WHERE`, `ORDER BY` (d) `ORDER BY`, `WHERE`, `GROUP BY`, `HAVING`', '(a)', 'first rows are chosen, then groups are made, then groups are chosen, and sorting comes last.', 'E', '12.3'),
    ('"Show the classes whose average marks are above 75." Which condition is right? (a) `WHERE AVG(Marks) > 75` (b) `WHERE Marks > 75` (c) `HAVING AVG(Marks) > 75` (d) `ORDER BY AVG(Marks) > 75`', '(c)', 'the average belongs to a whole class, so the group is tested. (b) would leave out single students.', 'E', '12.3'),
    ('A has 3 columns and 10 rows, B has 4 columns and 6 rows. They have one column in common. How many columns has `SELECT * FROM A NATURAL JOIN B;`? (a) 7 (b) 12 (c) 60 (d) 6', '(d)', '3 + 4 − 1. The common column is shown once.', 'E', '12.6'),
    ('The cartesian product of A and B has 48 rows; A has 8 rows. One row is added to **B**. How many rows has the product now? (a) 49 (b) 56 (c) 54 (d) 96', '(b)', 'B had 48 ÷ 8 = 6 rows and now has 7. 8 × 7 = 56.', 'M', '12.4'),
    ('A query has `FROM CUSTOMER C, ORDERS O`. How do you write the city of the customer in it? (a) `C.City` (b) `CUSTOMER.City` (c) `City.C` (d) `C(City)`', '(a)', 'the short name, a dot, the column. With an alias the long name no longer works. `City` alone would be right too.', 'E', '12.5'),
    ('Why does the equi-join of `CUSTOMER` and `ORDERS` leave out the guest\'s order? (a) The order has no product. (b) The guest lives in no city. (c) MySQL deletes such rows. (d) Its `CustID` is NULL, and NULL is equal to nothing.', '(d)', 'the join condition is never true for this order. The order itself stays in the table.', 'E', '12.5'),
    ('Which query shows the pieces ordered of each product, the largest number first? (a) `SELECT PCode, SUM(Qty) FROM ORDERS ORDER BY PCode;` (b) `SELECT PCode, Qty FROM ORDERS GROUP BY SUM(Qty) DESC;` (c) `SELECT PCode, SUM(Qty) FROM ORDERS GROUP BY PCode ORDER BY SUM(Qty) DESC;` (d) `SELECT PCode, COUNT(Qty) FROM ORDERS GROUP BY PCode;`', '(c)', '`GROUP BY` makes the groups, `SUM` adds the pieces, and `ORDER BY … DESC` sorts. (d) counts orders, not pieces.', 'M', '12.2'),
    ('No product costs more than ₹5000. What does `SELECT COUNT(*) FROM PRODUCT WHERE Price > 5000;` show? (a) `Empty set` (b) NULL (c) an error (d) 0', '(d)', '`COUNT` always answers with a number. The other four functions would give NULL.', 'M', '12.1'),
]
FILL = [
    ('Inside the brackets of `COUNT( )`, the word ________ leaves out repeated values.', '`DISTINCT`', '`COUNT(DISTINCT City)` counts Pune once.', 'E', '12.1'),
    ('The column `Marks` holds 40, NULL, 60 and 80. `AVG(Marks)` gives ________.', '60 (MySQL shows `60.0000`)', '180 ÷ 3. The NULL is passed over.', 'E', '12.1'),
    ('Complete the query for the number of students in each house: `SELECT House, COUNT(*) FROM STUDENT ________ House;`', '`GROUP BY`', '"each house" names the column of the groups.', 'E', '12.2'),
    ('"The subject-wise average price": the column after `GROUP BY` is ________.', '`Subject`', 'the word before "-wise" makes the groups; the price goes into `AVG( )`.', 'E', '12.2'),
    ('Table A has 7 rows and table B has 9. Their cartesian product has ________ rows.', '63', '7 × 9: every row of A meets every row of B.', 'E', '12.4'),
    ('A join condition usually compares the primary key of one table with the ________ of the other.', 'foreign key', '`CustID` is the primary key of `CUSTOMER` and a foreign key in `ORDERS`.', 'E', '12.5'),
]
TF = [
    ('A query may have a function in `HAVING` that does not stand after `SELECT`.', 'True', '`SELECT City FROM CUSTOMER GROUP BY City HAVING COUNT(*) > 1;` is right.', 'M', '12.3'),
    ('For the table `PRODUCT`, `COUNT(*)` and `COUNT(PCode)` always give the same number.', 'True', '`PCode` is the primary key, so it is never NULL.', 'M', '12.1'),
    ('If no row fits the condition, `SUM(Price)` gives 0.', 'False', 'it gives NULL: there was nothing to add. Only `COUNT` gives 0.', 'M', '12.1'),
    ('`GROUP BY City` also sorts the result by the city.', 'False', 'the groups come in no promised order. To sort, add `ORDER BY City`.', 'M', '12.2'),
    ('In a query on two tables, every column must have the name of its table before it.', 'False', 'only a column that is in both tables needs it.', 'E', '12.5'),
    ('The equi-join of `PRODUCT` and `ORDERS` over `PCode` has as many rows as `ORDERS`.', 'True', 'every order has exactly one product, so each order finds one partner: six rows.', 'M', '12.5'),
]
AR = [
    ('`SELECT Name, COUNT(*) FROM CUSTOMER;` is refused by MySQL.', '`COUNT(*)` is one value, but `Name` has a value in every row.', '(a)', 'the two do not fit into one row, and that is why MySQL refuses.', 'M', '12.1'),
    ('`COUNT(Email)` can be smaller than `COUNT(*)`.', '`COUNT(Email)` counts every address only once.', '(c)', 'A is true because NULLs are passed over. R is false: repeated values are counted each time, if `DISTINCT` is not written.', 'M', '12.1'),
    ('`HAVING COUNT(*) > 2` cannot be written as `WHERE COUNT(*) > 2`.', '`WHERE` works before the groups are made.', '(a)', 'without groups there is nothing to count, so the function is not allowed there.', 'E', '12.3'),
    ('`GROUP BY` and `ORDER BY` can stand in the same query.', 'An aggregate function gives one answer for each group.', '(b)', 'both are true, but R says nothing about sorting.', 'M', '12.2'),
    ('The cartesian product of tables with 4 and 5 columns has 20 columns.', 'In a cartesian product every row of one table is paired with every row of the other.', '(d)', 'R is right, but it is about the rows. The columns are added: 9.', 'E', '12.4'),
    ('In a natural join you write no join condition.', 'MySQL compares the columns that have the same name in both tables.', '(a)', 'the names replace the condition.', 'E', '12.6'),
]
# intro, table, columns, rows, four parts (task, query, rows of the result), note, difficulty, sections
ONE = [
    ('A taxi company writes down its rides.', 'RIDE', 'RideNo INT PRIMARY KEY, Driver VARCHAR(12), City VARCHAR(12), Km INT, Fare INT',
     "(1,'Frank','Delhi',12,240),(2,'Grace','Pune',8,170),(3,'Frank','Delhi',20,380),(4,'Heidi','Pune',5,110),(5,'Grace','Pune',15,300),(6,'Frank','Agra',30,560)",
     [('The number of rides of each driver.', 'SELECT Driver, COUNT(*) FROM RIDE\nGROUP BY Driver;', 3), ('The city-wise total of the fares.', 'SELECT City, SUM(Fare) FROM RIDE\nGROUP BY City;', 3),
      ('The length of the longest ride.', 'SELECT MAX(Km) FROM RIDE;', 1), ('The drivers with more than one ride.', 'SELECT Driver FROM RIDE\nGROUP BY Driver\nHAVING COUNT(*) > 1;', 2)],
     'In (c) no group is needed: the question is about the whole table.', 'E', '12.1–12.3'),
    ('A cinema club rates its films with 1 to 5 stars.', 'FILM', 'FNo INT PRIMARY KEY, FName VARCHAR(15), Genre VARCHAR(10), Minutes INT, Stars INT',
     "(1,'Blue Hills','Drama',140,4),(2,'Space Cat','Comedy',95,3),(3,'Lost Map','Drama',120,5),(4,'Tin Robot','Comedy',100,NULL),(5,'Dark Lake','Thriller',110,4)",
     [('The average length of the films of each genre.', 'SELECT Genre, AVG(Minutes) FROM FILM\nGROUP BY Genre;', 3), ('The number of films that have a rating.', 'SELECT COUNT(Stars) FROM FILM;', 1),
      ('The genres that have a film with 5 stars.', 'SELECT Genre FROM FILM\nGROUP BY Genre\nHAVING MAX(Stars) = 5;', 1), ('The shortest and the longest time of a film.', 'SELECT MIN(Minutes), MAX(Minutes) FROM FILM;', 1)],
     'In (b), Tin Robot has NULL and is not counted. For (c), `SELECT DISTINCT Genre FROM FILM WHERE Stars = 5;` is right too: one row is enough to answer it.', 'M', '12.1–12.3'),
    ('A post office lists its parcels.', 'PARCEL', 'PNo INT PRIMARY KEY, Town VARCHAR(10), Kg INT, SentOn DATE, Cost INT',
     "(1,'Agra',2,'2026-10-03',80),(2,'Kochi',5,'2026-10-12',210),(3,'Agra',1,'2026-11-02',60),(4,'Pune',8,'2026-11-09',300),(5,'Kochi',3,'2026-11-21',150),(6,'Agra',4,'2026-12-01',130)",
     [('The total weight sent to each town.', 'SELECT Town, SUM(Kg) FROM PARCEL\nGROUP BY Town;', 3), ('The number of parcels sent to each town in November 2026.', "SELECT Town, COUNT(*) FROM PARCEL\nWHERE SentOn BETWEEN '2026-11-01'\n  AND '2026-11-30'\nGROUP BY Town;", 3),
      ('The towns whose parcels cost more than ₹280 in all, with the total, the highest first.', 'SELECT Town, SUM(Cost) FROM PARCEL\nGROUP BY Town\nHAVING SUM(Cost) > 280\nORDER BY SUM(Cost) DESC;', 2), ('The average cost of the parcels that weigh more than 2 kg.', 'SELECT AVG(Cost) FROM PARCEL\nWHERE Kg > 2;', 1)],
     'In (b) and (d) the condition is about one parcel: `WHERE`. In (c) it is about a total: `HAVING`.', 'M', '12.1–12.3'),
    ('A builder sells plots of land. `Owner` is NULL as long as a plot is not sold; the price is in lakhs of rupees.', 'PLOT', 'PlotNo INT PRIMARY KEY, Block CHAR(1), Area INT, Price INT, Owner VARCHAR(12)',
     "(1,'A',100,40,'Judy'),(2,'A',150,62,NULL),(3,'B',100,35,NULL),(4,'B',200,70,'Oscar'),(5,'B',120,44,NULL),(6,'C',180,75,NULL)",
     [('The number of plots in each block.', 'SELECT Block, COUNT(*) FROM PLOT\nGROUP BY Block;', 3), ('The number of plots that are not sold.', 'SELECT COUNT(*) FROM PLOT\nWHERE Owner IS NULL;', 1),
      ('The number of **sold** plots in each block, also if it is 0.', 'SELECT Block, COUNT(Owner) FROM PLOT\nGROUP BY Block;', 3), ('The blocks with two or more plots that are not sold.', 'SELECT Block FROM PLOT\nWHERE Owner IS NULL\nGROUP BY Block\nHAVING COUNT(*) >= 2;', 1)],
     'In (c), `COUNT(Owner)` passes over NULL, so block C shows 0. With `WHERE Owner IS NOT NULL` block C would not be shown at all.', 'H', '12.1–12.3'),
    ('Two teams run a race. `Minutes` is NULL for a runner who did not finish.', 'RACE', 'BibNo INT PRIMARY KEY, RName VARCHAR(12), Team VARCHAR(8), Minutes INT',
     "(11,'Alice','Junior',52),(12,'Bob','Senior',47),(13,'Carol','Junior',49),(14,'Dave','Senior',NULL),(15,'Judy','Junior',58),(16,'Oscar','Senior',44)",
     [('The best time of each team.', 'SELECT Team, MIN(Minutes) FROM RACE\nGROUP BY Team;', 2), ('In one query: how many started, and how many finished? Headings: `Started`, `Finished`.', 'SELECT COUNT(*) AS Started, COUNT(Minutes) AS Finished\nFROM RACE;', 1),
      ('The average time of each team, the faster team first.', 'SELECT Team, AVG(Minutes) FROM RACE\nGROUP BY Team\nORDER BY AVG(Minutes);', 2), ('The teams with more than two runners who finished.', 'SELECT Team FROM RACE\nGROUP BY Team\nHAVING COUNT(Minutes) > 2;', 1)],
     'In (a), the best time is the smallest one. In (d), `COUNT(*)` would be wrong: it also counts Dave.', 'M', '12.1–12.3'),
    ('A school collects money for good causes.', 'DONATION', 'DNo INT PRIMARY KEY, Giver VARCHAR(12), Cause VARCHAR(10), Amount INT, GivenOn DATE',
     "(1,'Grace','Books',500,'2026-11-02'),(2,'Ivan','Trees',250,'2026-11-05'),(3,'Grace','Trees',700,'2026-11-18'),(4,'Heidi','Books',200,'2026-12-01'),(5,'Ivan','Books',400,'2026-12-04'),(6,'Grace','Meals',1000,'2026-12-10')",
     [('The total for each cause, the largest first.', 'SELECT Cause, SUM(Amount) FROM DONATION\nGROUP BY Cause\nORDER BY SUM(Amount) DESC;', 3), ('The number of different givers.', 'SELECT COUNT(DISTINCT Giver) FROM DONATION;', 1),
      ('The largest single amount of each giver.', 'SELECT Giver, MAX(Amount) FROM DONATION\nGROUP BY Giver;', 3), ('The causes that got more than ₹500 in December 2026.', "SELECT Cause FROM DONATION\nWHERE GivenOn BETWEEN '2026-12-01'\n  AND '2026-12-31'\nGROUP BY Cause\nHAVING SUM(Amount) > 500;", 2)],
     '(d) has two conditions of two kinds: the date is tested on each row, the total on each group.', 'M', '12.1–12.3'),
    ('A nursery sells plants.', 'NURSERY', 'PlantNo INT PRIMARY KEY, PlantName VARCHAR(10), Kind VARCHAR(8), Stock INT, Price INT',
     "(1,'Rose','Flower',40,60),(2,'Tulsi','Herb',25,30),(3,'Lily','Flower',15,90),(4,'Mint','Herb',50,20),(5,'Mango','Tree',10,250),(6,'Jasmine','Flower',0,70)",
     [('What all the plants of each kind are worth: stock times price, added up. Heading: `Worth`.', 'SELECT Kind, SUM(Stock * Price) AS Worth\nFROM NURSERY\nGROUP BY Kind;', 3), ('For each kind, the number of plants that cost less than ₹80.', 'SELECT Kind, COUNT(*) FROM NURSERY\nWHERE Price < 80\nGROUP BY Kind;', 2),
      ('The price of the dearest flower.', "SELECT MAX(Price) FROM NURSERY\nWHERE Kind = 'Flower';", 1), ('The kinds whose average price is more than ₹50.', 'SELECT Kind FROM NURSERY\nGROUP BY Kind\nHAVING AVG(Price) > 50;', 2)],
     'In (a) the multiplication stands inside the brackets: first each row, then the sum. In (b) the trees are not shown: no tree costs less than ₹80.', 'M', '12.1–12.3'),
    ('A help line writes down its calls.', 'CALLS', 'CallNo INT PRIMARY KEY, Caller VARCHAR(10), CDate DATE, Minutes INT',
     "(1,'Bob','2026-12-01',12),(2,'Carol','2026-12-01',5),(3,'Bob','2026-12-02',20),(4,'Dave','2026-12-02',3),(5,'Carol','2026-12-02',9),(6,'Bob','2026-12-03',7)",
     [('The minutes of all calls, day by day.', 'SELECT CDate, SUM(Minutes) FROM CALLS\nGROUP BY CDate;', 3), ('The callers in alphabetical order, with the number of their calls.', 'SELECT Caller, COUNT(*) FROM CALLS\nGROUP BY Caller\nORDER BY Caller;', 3),
      ('The days with more than two calls.', 'SELECT CDate FROM CALLS\nGROUP BY CDate\nHAVING COUNT(*) > 2;', 1), ('For each caller, the total of the calls that were longer than 5 minutes.', 'SELECT Caller, SUM(Minutes) FROM CALLS\nWHERE Minutes > 5\nGROUP BY Caller;', 2)],
     'In (a), "day by day" means "for each day". In (d), Carol\'s call of exactly 5 minutes is not counted.', 'E', '12.1–12.3'),
]
OUT = [
    ('The tickets sold at a zoo.', 'TICKET', 'TNo INT PRIMARY KEY, Gate VARCHAR(6), People INT, Price INT', "(1,'North',2,100),(2,'South',4,80),(3,'North',3,100),(4,'South',1,120),(5,'East',5,90)",
     [('SELECT Gate, SUM(People) FROM TICKET GROUP BY Gate;', 3), ('SELECT COUNT(*), MAX(Price) FROM TICKET;', 1), ('SELECT Gate FROM TICKET GROUP BY Gate HAVING COUNT(*) > 1;', 2), ("SELECT SUM(People * Price) FROM TICKET WHERE Gate = 'North';", 1)],
     '(d): 2 × 100 + 3 × 100 = 500.', 'E', '12.1–12.3'),
    ('Points at a sports day. One result is not known yet.', 'MEDAL', 'MNo INT PRIMARY KEY, House VARCHAR(6), Event VARCHAR(6), Points INT', "(1,'Red','Run',10),(2,'Blue','Run',7),(3,'Red','Jump',NULL),(4,'Blue','Jump',5),(5,'Green','Run',3)",
     [('SELECT COUNT(*), COUNT(Points) FROM MEDAL;', 1), ('SELECT House, AVG(Points) FROM MEDAL GROUP BY House;', 3), ('SELECT Event, COUNT(Points) FROM MEDAL GROUP BY Event;', 2), ('SELECT House, MAX(Points) FROM MEDAL WHERE Points > 4 GROUP BY House ORDER BY MAX(Points) DESC;', 2)],
     '(b): Red has 10 and NULL, and the average is 10. In (d), Green has no row above 4.', 'M', '12.1–12.3'),
    ('The rain in three towns, in millimetres.', 'RAIN', 'RNo INT PRIMARY KEY, Town VARCHAR(8), RMonth VARCHAR(6), Mm INT', "(1,'Kochi','June',650),(2,'Pune','June',120),(3,'Kochi','July',580),(4,'Pune','July',190),(5,'Agra','July',210),(6,'Agra','June',60)",
     [('SELECT Town, SUM(Mm) FROM RAIN GROUP BY Town;', 3), ('SELECT RMonth, MAX(Mm) FROM RAIN GROUP BY RMonth;', 2), ('SELECT Town FROM RAIN GROUP BY Town HAVING SUM(Mm) > 300;', 2), ("SELECT MIN(Mm), MAX(Mm) FROM RAIN WHERE Town <> 'Kochi';", 1)],
     '(c): the totals are 1230, 310 and 270.', 'E', '12.1–12.3'),
    ('Cameras of three makers.', 'CAMERA', 'CNo INT PRIMARY KEY, Maker VARCHAR(6), Zoom INT, Price INT', "(1,'Lumo',3,12000),(2,'Pixa',5,18000),(3,'Lumo',10,30000),(4,'Orba',5,22000),(5,'Pixa',3,14000)",
     [('SELECT Maker, COUNT(*) FROM CAMERA GROUP BY Maker ORDER BY Maker;', 3), ('SELECT COUNT(DISTINCT Zoom) FROM CAMERA;', 1), ('SELECT Zoom, MIN(Price) FROM CAMERA GROUP BY Zoom ORDER BY Zoom;', 3), ('SELECT Maker, AVG(Price) FROM CAMERA WHERE Zoom < 10 GROUP BY Maker HAVING AVG(Price) < 20000;', 2)],
     '(d): first cross out camera 3. Then Lumo has 12000, Pixa 16000 and Orba 22000.', 'M', '12.1–12.3'),
    ('Days on which students were absent.', 'ABSENT', 'ANo INT PRIMARY KEY, SName VARCHAR(8), Class INT, Days INT', "(1,'Frank',11,2),(2,'Judy',12,4),(3,'Frank',11,1),(4,'Ivan',12,3),(5,'Judy',12,2)",
     [('SELECT SName, SUM(Days) FROM ABSENT GROUP BY SName;', 3), ('SELECT Class, COUNT(DISTINCT SName) FROM ABSENT GROUP BY Class;', 2), ('SELECT Class, SUM(Days) FROM ABSENT GROUP BY Class HAVING SUM(Days) > 5;', 1), ('SELECT MAX(Days) - MIN(Days) FROM ABSENT;', 1)],
     '(b): class 11 has two rows, but both are Frank\'s.', 'M', '12.1–12.3'),
    ('The votes for a school captain.', 'VOTE', 'VNo INT PRIMARY KEY, Candidate VARCHAR(8), Booth CHAR(1), Votes INT', "(1,'Alice','A',120),(2,'Bob','A',95),(3,'Alice','B',80),(4,'Bob','B',130),(5,'Carol','B',60)",
     [('SELECT Candidate, SUM(Votes) FROM VOTE GROUP BY Candidate ORDER BY SUM(Votes) DESC;', 3), ('SELECT Booth, MAX(Votes) FROM VOTE GROUP BY Booth;', 2), ('SELECT Booth, COUNT(*) FROM VOTE WHERE Votes > 90 GROUP BY Booth;', 2), ('SELECT Candidate FROM VOTE GROUP BY Candidate HAVING COUNT(*) = 1;', 1)],
     '(a): Bob wins with 225 votes, although Alice was first at booth A. (d): Carol stood at one booth only.', 'E', '12.1–12.3'),
    ('A computer centre plans its courses.', 'TRAINING', 'TNo INT PRIMARY KEY, Trainer VARCHAR(8), Topic VARCHAR(8), StartOn DATE, Seats INT', "(1,'Heidi','Python','2026-12-01',30),(2,'Oscar','SQL','2026-12-03',25),(3,'Heidi','SQL','2026-12-10',20),(4,'Judy','Python','2026-12-15',35)",
     [('SELECT Topic, MIN(StartOn) FROM TRAINING GROUP BY Topic;', 2), ('SELECT Trainer, COUNT(*) FROM TRAINING GROUP BY Trainer HAVING COUNT(*) > 1;', 1), ("SELECT MAX(StartOn) FROM TRAINING WHERE Topic = 'SQL';", 1), ('SELECT Topic, SUM(Seats), AVG(Seats) FROM TRAINING GROUP BY Topic;', 2)],
     '(a): `MIN` of dates is the earliest. (d): averages have four places after the point: 32.5000 and 22.5000.', 'E', '12.1–12.3'),
    ('The snacks of a stall. Nothing is baked: look closely at (a), (b) and (c).', 'SNACK', 'SNo INT PRIMARY KEY, SName VARCHAR(8), Kind VARCHAR(8), Price INT', "(1,'Idli','Steamed',40),(2,'Vada','Fried',30),(3,'Samosa','Fried',20),(4,'Dhokla','Steamed',50)",
     [("SELECT COUNT(*) FROM SNACK WHERE Kind = 'Baked';", 1), ("SELECT MAX(Price) FROM SNACK WHERE Kind = 'Baked';", 1), ("SELECT Kind, COUNT(*) FROM SNACK WHERE Kind = 'Baked' GROUP BY Kind;", 0), ('SELECT Kind, MAX(Price), MIN(Price) FROM SNACK GROUP BY Kind;', 2)],
     'Without a row, `COUNT` gives 0 and `MAX` gives NULL. In (c) there is no row, so there is no group either, and no line in the result.', 'H', '12.1–12.3'),
]
# intro, [table, columns, rows] twice, four parts, note, difficulty, sections
TWO = [
    ('Three cinemas and their films.', [('CINEMA', 'CinID CHAR(2) PRIMARY KEY, CinName VARCHAR(10), Area VARCHAR(8)', "('C1','Star','North'),('C2','Galaxy','South'),('C3','Moon','North')"),
      ('SCREENING', 'ScrNo INT PRIMARY KEY, CinID CHAR(2), Film VARCHAR(12), Price INT', "(1,'C1','Lost Map',200),(2,'C2','Lost Map',250),(3,'C1','Space Cat',180),(4,'C2','Blue Hills',220),(5,'C1','Blue Hills',210)")],
     [('The names of the cinemas that show Lost Map.', "SELECT CinName FROM CINEMA C, SCREENING S\nWHERE C.CinID = S.CinID\n  AND Film = 'Lost Map';", 2), ('Every film with the area in which it is shown.', 'SELECT Film, Area FROM CINEMA C, SCREENING S\nWHERE C.CinID = S.CinID;', 5),
      ('The number of cinemas in each area.', 'SELECT Area, COUNT(*) FROM CINEMA\nGROUP BY Area;', 2), ('The average ticket price of each cinema, with its name.', 'SELECT CinName, AVG(Price)\nFROM CINEMA NATURAL JOIN SCREENING\nGROUP BY CinName;', 2)],
     '(c) needs only `CINEMA`: after a join the Moon, which shows nothing, would be lost.', 'E', '12.5–12.7'),
    ('An animal doctor keeps a list of the pets and their keepers.', [('KEEPER', 'KID INT PRIMARY KEY, KName VARCHAR(8), Phone CHAR(10)', "(1,'Alice','9000000201'),(2,'Bob',NULL),(3,'Carol','9000000203')"),
      ('PET', 'PetNo INT PRIMARY KEY, KID INT, PetName VARCHAR(8), Species VARCHAR(8), Age INT', "(11,1,'Simba','Cat',3),(12,3,'Bruno','Dog',5),(13,1,'Tara','Dog',2),(14,2,'Kiwi','Parrot',1)")],
     [('The name of every pet with the name of its keeper.', 'SELECT PetName, KName FROM KEEPER K, PET P\nWHERE K.KID = P.KID;', 4), ('The names and phone numbers of the keepers of dogs.', "SELECT KName, Phone FROM KEEPER K, PET P\nWHERE K.KID = P.KID\n  AND Species = 'Dog';", 2),
      ('The average age of each species.', 'SELECT Species, AVG(Age) FROM PET\nGROUP BY Species;', 3), ('The names of the keepers with more than one pet.', 'SELECT KName FROM KEEPER NATURAL JOIN PET\nGROUP BY KName\nHAVING COUNT(*) > 1;', 1)],
     'The common column is `KID`. (c) needs only `PET`.', 'M', '12.5–12.7'),
    ('A company has three bookshops.', [('SHOP', 'ShopID CHAR(2) PRIMARY KEY, ShopName VARCHAR(10), City VARCHAR(8)', "('S1','Book Nook','Delhi'),('S2','Page One','Pune'),('S3','Read Well','Delhi')"),
      ('RECEIPT', 'RecNo INT PRIMARY KEY, ShopID CHAR(2), RDate DATE, Amount INT', "(1,'S1','2026-12-01',800),(2,'S2','2026-12-01',450),(3,'S1','2026-12-02',1200),(4,'S3','2026-12-02',300),(5,'S2','2026-12-03',950)")],
     [('The total amount of each shop, with the name of the shop.', 'SELECT ShopName, SUM(Amount)\nFROM SHOP NATURAL JOIN RECEIPT\nGROUP BY ShopName;', 3), ('The dates and amounts of all receipts from Delhi.', "SELECT RDate, Amount FROM SHOP S, RECEIPT R\nWHERE S.ShopID = R.ShopID\n  AND City = 'Delhi';", 3),
      ('The largest amount of a single receipt.', 'SELECT MAX(Amount) FROM RECEIPT;', 1), ('The cities in which more than ₹2000 was taken.', 'SELECT City FROM SHOP NATURAL JOIN RECEIPT\nGROUP BY City\nHAVING SUM(Amount) > 2000;', 1)],
     'In (d) the two shops of Delhi are in one group: 800 + 1200 + 300 = 2300.', 'M', '12.5–12.7'),
    ('A club offers lessons.', [('COACH', 'CoachID INT PRIMARY KEY, CoachName VARCHAR(8), Skill VARCHAR(10)', "(1,'Grace','Tennis'),(2,'Ivan','Swimming'),(3,'Oscar','Drums')"),
      ('LESSON', 'LNo INT PRIMARY KEY, CoachID INT, Learner VARCHAR(8), Fee INT', "(1,1,'Dave',400),(2,2,'Carol',350),(3,2,'Bob',350),(4,1,'Carol',400),(5,2,'Dave',300)")],
     [('The learners who take lessons in Swimming.', "SELECT Learner FROM COACH C, LESSON L\nWHERE C.CoachID = L.CoachID\n  AND Skill = 'Swimming';", 3), ('The skills and the coaches of Carol.', "SELECT Skill, CoachName FROM COACH C, LESSON L\nWHERE C.CoachID = L.CoachID\n  AND Learner = 'Carol';", 2),
      ('Raise the fee of all lessons of coach 1 by ₹50.', 'UPDATE LESSON SET Fee = Fee + 50\nWHERE CoachID = 1;', 2), ('The number of lessons for each skill.', 'SELECT Skill, COUNT(*)\nFROM COACH NATURAL JOIN LESSON\nGROUP BY Skill;', 2)],
     '(c) is a command, not a query, and works on one table. Drums are not shown in (d): there is no lesson.', 'M', '12.5–12.7, 11.11'),
    ('A state keeps a list of its wells. `Works` is Y or N.', [('VILLAGE', 'VCode CHAR(2) PRIMARY KEY, VName VARCHAR(10), District VARCHAR(6)', "('V1','Rampur','East'),('V2','Lakhanpur','West'),('V3','Devgarh','East')"),
      ('WELL', 'WellNo INT PRIMARY KEY, VCode CHAR(2), Depth INT, Works CHAR(1)', "(1,'V1',60,'Y'),(2,'V1',45,'N'),(3,'V2',80,'Y'),(4,'V3',70,'Y'),(5,'V2',55,'N')")],
     [('The names of the villages that have a well which does not work.', "SELECT VName FROM VILLAGE V, WELL W\nWHERE V.VCode = W.VCode\n  AND Works = 'N';", 2), ('The depth of the deepest well in each district.', 'SELECT District, MAX(Depth)\nFROM VILLAGE NATURAL JOIN WELL\nGROUP BY District;', 2),
      ('All the details of the working wells that are deeper than 65.', "SELECT * FROM WELL\nWHERE Works = 'Y' AND Depth > 65;", 2), ('The cartesian product of the two tables.', 'SELECT * FROM VILLAGE, WELL;', 15)],
     '(d) has 3 × 5 = 15 rows and 3 + 4 = 7 columns; only the first rows are shown here.', 'M', '12.4–12.7'),
    ('A magazine prints poems. `Length` is the number of lines.', [('POET', 'PoetID INT PRIMARY KEY, Poet VARCHAR(8), Born INT', "(1,'Heidi',1980),(2,'Frank',1995),(3,'Judy',2001)"),
      ('POEM', 'PoemNo INT PRIMARY KEY, PoetID INT, Poem VARCHAR(14), Length INT', "(1,1,'Rain',16),(2,3,'Kites',12),(3,1,'The Old Clock',24),(4,2,'Dust',8),(5,3,'Sunday',20)")],
     [('The poems of the poets who were born after 1990, with the name of the poet.', 'SELECT Poem, Poet FROM POET P, POEM M\nWHERE P.PoetID = M.PoetID\n  AND Born > 1990;', 3), ('The number of lines that each poet wrote in all.', 'SELECT Poet, SUM(Length)\nFROM POET NATURAL JOIN POEM\nGROUP BY Poet;', 3),
      ('The poems with more than 15 lines, the longest first.', 'SELECT Poem, Length FROM POEM\nWHERE Length > 15\nORDER BY Length DESC;', 3), ('The poets with more than one poem.', 'SELECT Poet FROM POET NATURAL JOIN POEM\nGROUP BY Poet\nHAVING COUNT(*) > 1;', 2)],
     'The two aliases are P and M: both tables begin with P, so one of them needs another letter.', 'M', '12.5–12.7'),
    ('A food service and its riders.', [('RIDER', 'RID INT PRIMARY KEY, RName VARCHAR(8), Bike VARCHAR(6)', "(1,'Bob','Red'),(2,'Dave','Blue'),(3,'Oscar','Black')"),
      ('DELIVERY', 'DNo INT PRIMARY KEY, RID INT, Food VARCHAR(8), Place VARCHAR(10), Minutes INT', "(1,1,'Pizza','Park Road',25),(2,2,'Dosa','Lake View',18),(3,1,'Momos','Lake View',30),(4,2,'Pizza','Hill Top',40),(5,1,'Dosa','Park Road',15)")],
     [('Who delivered a pizza?', "SELECT RName FROM RIDER R, DELIVERY D\nWHERE R.RID = D.RID\n  AND Food = 'Pizza';", 2), ('The average minutes of each rider, the slower rider first.', 'SELECT RName, AVG(Minutes)\nFROM RIDER NATURAL JOIN DELIVERY\nGROUP BY RName\nORDER BY AVG(Minutes) DESC;', 2),
      ('The number of deliveries to each place.', 'SELECT Place, COUNT(*) FROM DELIVERY\nGROUP BY Place;', 3), ('The riders and the food of all deliveries to Lake View.', "SELECT RName, Food FROM RIDER R, DELIVERY D\nWHERE R.RID = D.RID\n  AND Place = 'Lake View';", 2)],
     'In (b) the slower rider has the larger average, so `DESC`. Oscar has not delivered anything.', 'E', '12.5–12.7'),
    ('A school plans which class uses which laboratory. `Room` in the second table is the number of the laboratory.', [('LAB', 'LabNo INT PRIMARY KEY, LabName VARCHAR(14), Floor INT', "(1,'Physics Lab',1),(2,'Chemistry Lab',1),(3,'Computer Lab',2)"),
      ('SLOT', 'SlotNo INT PRIMARY KEY, Room INT, Class CHAR(3), Subject VARCHAR(10)', "(1,3,'12A','CS'),(2,1,'11B','Physics'),(3,3,'11A','CS'),(4,2,'12A','Chemistry')")],
     [('Every class with the name of the laboratory that it uses.', 'SELECT Class, LabName FROM LAB, SLOT\nWHERE LabNo = Room;', 4), ('The laboratories that class 12A uses.', "SELECT LabName FROM LAB, SLOT\nWHERE LabNo = Room\n  AND Class = '12A';", 2),
      ('The number of slots of each laboratory, with its name.', 'SELECT LabName, COUNT(*) FROM LAB, SLOT\nWHERE LabNo = Room\nGROUP BY LabName;', 3), ('The classes that must go to floor 2.', 'SELECT Class FROM LAB, SLOT\nWHERE LabNo = Room\n  AND Floor = 2;', 2)],
     '**The trap:** the common column has two names, `LabNo` and `Room`. A natural join would give the cartesian product. No dot is needed, because each name stands in one table only.', 'H', '12.5–12.7'),
]
# wrong, what was meant, right, why, how it goes wrong, rows of the right one, difficulty, section
ERR = [
    ('SELECT City, COUNT(Name)\nFROM CUSTOMER\nGROUP BY Name;', 'The number of customers in each city.', 'SELECT City, COUNT(*)\nFROM CUSTOMER\nGROUP BY City;', '"In each city": the groups are made by `City`, the column that stands after `SELECT`. MySQL refuses the wrong query, because the two Alices live in different cities.', 'error', 4, 'E', '12.2'),
    ('SELECT PCode, SUM(Qty)\nFROM ORDERS\nWHERE SUM(Qty) > 2\nGROUP BY PCode;', 'The products of which more than 2 pieces were ordered.', 'SELECT PCode, SUM(Qty)\nFROM ORDERS\nGROUP BY PCode\nHAVING SUM(Qty) > 2;', 'A sum belongs to a group, so the condition goes into `HAVING`, after `GROUP BY`.', 'error', 2, 'E', '12.3'),
    ('SELECT COUNT(Qty)\nFROM ORDERS;', 'How many pieces were ordered in all.', 'SELECT SUM(Qty)\nFROM ORDERS;', '`COUNT` tells how many values there are: 6. The pieces must be added: 10. **There is no error message,** so you must know what the number means.', 'output', 1, 'M', '12.1'),
    ('SELECT Category, MAX(Price)\nFROM PRODUCT\nORDER BY MAX(Price)\nGROUP BY Category;', 'The highest price of each category, the lowest of them first.', 'SELECT Category, MAX(Price)\nFROM PRODUCT\nGROUP BY Category\nORDER BY MAX(Price);', '`ORDER BY` is always the last clause.', 'error', 3, 'E', '12.3'),
    ('SELECT PName, ODate\nFROM PRODUCT, ORDERS\nWHERE PCode = PCode;', 'Each product that was ordered, with the date.', 'SELECT PName, ODate\nFROM PRODUCT, ORDERS\nWHERE PRODUCT.PCode = ORDERS.PCode;', '`PCode` stands in both tables, so each needs the name of its table and a dot.', 'error', 6, 'E', '12.5'),
    ('SELECT Name, SUM(Qty)\nFROM CUSTOMER, ORDERS\nGROUP BY Name;', 'How many pieces each customer has ordered.', 'SELECT Name, SUM(Qty)\nFROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID\nGROUP BY Name;', 'The join condition is missing. MySQL adds up the pieces of **all** orders for every customer, and gives no error. Even Bob, who ordered nothing, gets 10 pieces, and Alice gets 20, because two customers have this name.', 'output', 3, 'H', '12.5, 12.7'),
]

ALL = []


def tag(d, sec):
    return f'*({d} · {sec})*'


def blanks(s):
    """a row of _ outside code would be read as bold by Markdown"""
    return '`'.join(x.replace('_' * 8, r'\_' * 8) if i % 2 == 0 else x for i, x in enumerate(s.split('`')))


def page(name, title, note, items):
    write(f'questions/{name}.md', f'# Chapter 12: SQL 2: {title} ({len(items)})\n\n*Chapter 12 · Questions (online). {note} Write your answer first, then open ours. In brackets: '
          'the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*\n\n' + ''.join(items))
    ALL.append((name, title, len(items)))


def one(items):
    return [blanks(f'**Q{i}.** {q} {tag(d, s)}\n\n') + fold(f'{a}. *Why:* {w}') for i, (q, a, w, d, s) in enumerate(items, 1)]


def must(srv, q, rows=True):
    kind, out = srv.go_on(q, rows)
    ok(kind == 'output', (q, out))
    return out


def tables(srv, ts):
    srv.fresh(''.join(f'CREATE TABLE {n} ({c}); INSERT INTO {n} VALUES {r};' for n, c, r in ts))
    return ''.join(f'**{n}**\n\n' + box(must(srv, f'SELECT * FROM {n};', False)) for n, _, _ in ts)


def queries(srv, items):
    out = []
    for i, (intro, ts, parts, note, d, s) in enumerate(items, 1):
        ok(len(parts) == 4, intro)
        t = f'**Q{i}.** {intro} [4] {tag(d, s)}\n\n' + tables(srv, ts)
        a = ''
        for x, (task, q, n) in zip('abcd', parts):
            t += f'({x}) {task}\n\n'
            r = must(srv, q)
            ok(count(r) == n, (q, n, r))
            a += f'**({x})**\n\n' + sql(q) + box(r[:6] + ['...', r[-1]] if n > 10 else r)
        out.append(t + fold(a + note))
    return out


def outputs(srv):
    out = []
    for i, (intro, name, cols, rows, parts, note, d, s) in enumerate(OUT, 1):
        ok(len(parts) == 4, name)
        t = f'**Q{i}.** {intro} Write the output of (a) to (d). [4] {tag(d, s)}\n\n' + tables(srv, [(name, cols, rows)])
        a = ''
        for x, (q, n) in zip('abcd', parts):
            t += f'({x})\n\n' + sql(re.sub(r' (WHERE|GROUP BY|HAVING|ORDER BY) ', r'\n\1 ', q) if len(q) > 50 else q)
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
        good = must(srv, right)
        ok(count(good) == n and good != r, (right, good))
        out.append(f'**Q{i}.** *Meant:* {meant} [2] {tag(d, s)}\n\n' + sql(wrong) + fold(sql(right) + box(good) + why))
    return out


def facts(srv):
    """what the 1-mark answers say, asked of MySQL"""
    srv.fresh("CREATE TABLE T (N INT PRIMARY KEY, Fee INT, Marks INT); INSERT INTO T VALUES (1,100,40),(2,NULL,NULL),(3,300,60),(4,200,80);")
    val = lambda q: must(srv, q)[3].strip('| ').strip()
    n = lambda q: count(must(srv, q))
    ok(val('SELECT SUM(Fee) / COUNT(*) FROM T;') == '150.0000' and val('SELECT AVG(Fee) FROM T;') == '200.0000' and val('SELECT AVG(Marks) FROM T;') == '60.0000')
    ok(val('SELECT COUNT(DISTINCT City) FROM CUSTOMER;') == '4' and val('SELECT COUNT(City) FROM CUSTOMER;') == '5')
    for q in ('SELECT Price, MAX(Price) FROM PRODUCT;', 'SELECT DISTINCT COUNT(City FROM CUSTOMER;', 'SELECT Name, COUNT(*) FROM CUSTOMER;', 'SELECT PCode, Qty FROM ORDERS GROUP BY SUM(Qty) DESC;', 'SELECT PCode, SUM(Qty) FROM ORDERS ORDER BY PCode;', 'SELECT CUSTOMER.City FROM CUSTOMER C, ORDERS O;'):
        ok(srv.go_on(q)[0] == 'error', q)
    for q in ('SELECT MAX(Price), MIN(Price) FROM PRODUCT;', 'SELECT MAX(Price) - MIN(Price) FROM PRODUCT;', 'SELECT MAX(ODate) FROM ORDERS;', 'SELECT C.City, City FROM CUSTOMER C, ORDERS O;'):
        must(srv, q)
    ok(n('SELECT CustID FROM ORDERS GROUP BY CustID;') == 4)                    # three customers and NULL
    ok(n('SELECT City FROM CUSTOMER GROUP BY City HAVING COUNT(*) > 1;') == 1 and n('SELECT PCode, SUM(Qty) FROM ORDERS GROUP BY PCode ORDER BY SUM(Qty) DESC;') == 5)
    ok(val('SELECT COUNT(*) FROM PRODUCT WHERE Price > 5000;') == '0' and val('SELECT SUM(Price) FROM PRODUCT WHERE Price > 5000;') == 'NULL')
    r = '\n'.join(must(srv, 'SELECT Name, SUM(Qty) FROM CUSTOMER, ORDERS GROUP BY Name;'))
    ok(re.search(r'Bob +\| +10 ', r) and re.search(r'Alice +\| +20 ', r), r)
    ok(val('SELECT COUNT(*) FROM PRODUCT, ORDERS WHERE PRODUCT.PCode = ORDERS.PCode;') == '6')


if __name__ == '__main__':
    with Server() as srv:
        facts(srv)
        a8, o8, b8, e6 = queries(srv, [(x[0], [x[1:4]], *x[4:]) for x in ONE]), outputs(srv), queries(srv, TWO), errors(srv)
    page('01-mcq', 'multiple-choice questions', 'One mark each.', one(MCQ))
    page('02-fill-in', 'fill in the blanks', 'One mark each.', one(FILL))
    page('03-true-false', 'true or false', 'One mark each.', one(TF))
    page('04-assertion-reason', 'assertion and reason', 'One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true.',
         [f'**Q{i}.** **A:** {a} **R:** {r} {tag(d, s)}\n\n' + fold(f'{x}. *Why:* {w}') for i, (a, r, x, w, d, s) in enumerate(AR, 1)])
    page('05-queries-one-table', 'write the query, one table', 'Four marks each, one for each part.', a8)
    page('06-outputs-one-table', 'write the output, one table', 'Four marks each, one for each part. Write the headings too; without `ORDER BY` your rows may stand in another order.', o8)
    page('07-queries-two-tables', 'write the query, two tables', 'Four marks each, one for each part. Not every part needs both tables. The comma with `WHERE` and `JOIN … ON` are equally right; so is a natural join, if the common column has the same name in both tables.', b8)
    page('08-find-the-error', 'find and correct the error', 'Two marks each, on the tables of the store. Say what is wrong, and write the query correctly.', e6)
    total = sum(n for *_, n in ALL)
    ok([n for *_, n in ALL] == [12, 6, 6, 6, 8, 8, 8, 6] and total == 60, ALL)
    for q, a, *_ in MCQ:
        ok(all(f'({x})' in q for x in 'abcd') and a in q, q)
    ok({a for _, a, *_ in MCQ} == {'(a)', '(b)', '(c)', '(d)'} and {x[2] for x in AR} == {'(a)', '(b)', '(c)', '(d)'})
    names = [x[1] for x in ONE + OUT] + [t[0] for x in TWO for t in x[1]]
    ok(len(set(names)) == 32)
    for x in names:
        ok(len(re.findall(rf'\b{x}\b', MD)) == 0, ('a table of the book', x))
    plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`]|\([a-dA-D]\).*', '', s)).strip().lower()
    printed = [plain(x) for x in re.findall(r'^\*\*(?:Q?\d+\.)\*\* (.+)$', MD, re.M)] + [plain(x) for x in re.findall(r'^\((?:\d|[a-g])\) (.+)$', MD, re.M)]
    practice = [plain(x) for p in D.glob('more-12-*.md') for x in re.findall(r'^\*\*\d+\.\*\* (.+)$', p.read_text(encoding='utf-8'), re.M)]
    ok(len(printed) >= 50 and len(practice) >= 87, (len(printed), len(practice)))
    mine = [x[0] for x in MCQ + FILL + TF] + [f'A: {a} R: {r}' for a, r, *_ in AR]
    near = sorted(((difflib.SequenceMatcher(None, plain(a), b).ratio(), plain(a)[:100], b[:100]) for a in mine for b in printed + practice if len(b) > 25), reverse=True)[:5]
    for x in near:
        print(round(x[0], 2), '|', x[1], '|', x[2])
    ok(near[0][0] < 0.85, near[0])
    write('questions/index.md', '# Chapter 12: SQL 2: questions\n\n*Chapter 12 · Questions (online). '
          f'{total} questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], [[f'[{t[0].upper() + t[1:]}]({n}.md)', k] for n, t, k in ALL] + [['**All**', f'**{total}**']], 'lc')
          + 'All of them are new, on new tables. The questions that are based on the CBSE papers stand in the book, each with its paper.\n\n'
          '**The most important page** is *Write the query, two tables*: every recent paper has such a question, for 4 marks. For your report file there are [five sets on two tables](../report-file-sets.md).\n')
    print(total, 'questions;', checks[0], 'checks passed')
