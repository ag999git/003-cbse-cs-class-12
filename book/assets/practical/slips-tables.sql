-- The four small databases of the practice slips (Part D step 5c, 31 Dec 2026; plan part-d-online-plan-v1.md, 3.4,
-- OD-13): a library, a school, a hospital and a bus pass office, two tables each. The slips also use the store
-- (50-tools\sql\store-v2.sql), which is not changed. All people and data are invented.
-- Run by the website's tools/ch14_slips.py on the book's own server (50-tools\sql\mysql_server_v1.py).
DROP DATABASE IF EXISTS Library;
CREATE DATABASE Library;
USE Library;
CREATE TABLE BOOK (
  BookID INT PRIMARY KEY,
  Title VARCHAR(25) NOT NULL,
  Author VARCHAR(15),               -- NULL: the author is not known
  Subject VARCHAR(12),
  Price INT,
  Copies INT);
CREATE TABLE ISSUE (
  IssueNo INT PRIMARY KEY,
  BookID INT NOT NULL,
  Member VARCHAR(12),
  IssueDate DATE,
  ReturnDate DATE,                  -- NULL: not returned yet
  FOREIGN KEY (BookID) REFERENCES BOOK(BookID));
INSERT INTO BOOK VALUES
  (101, 'Python Basics',      'R. Mehta', 'Computers', 450, 5),
  (102, 'Data at Work',       'S. Iyer',  'Computers', 620, 2),
  (103, 'The Night Train',    'A. Khan',  'Fiction',   299, 4),
  (104, 'Rivers of India',    'P. Das',   'Geography', 380, 0),
  (105, 'Small Wonders',      'A. Khan',  'Fiction',   350, 3),
  (106, 'Networks Made Easy', 'R. Mehta', 'Computers', 540, 1),
  (107, 'Moon Stories',       NULL,       'Fiction',   199, 6);
INSERT INTO ISSUE VALUES
  (1, 101, 'Ishaan', '2026-11-03', '2026-11-10'),
  (2, 103, 'Meher',  '2026-11-04', NULL),
  (3, 101, 'Kabir',  '2026-11-12', NULL),
  (4, 105, 'Ishaan', '2026-11-15', '2026-11-22'),
  (5, 106, 'Tara',   '2026-11-18', NULL);

DROP DATABASE IF EXISTS School;
CREATE DATABASE School;
USE School;
CREATE TABLE CLUB (
  ClubID CHAR(2) PRIMARY KEY,
  ClubName VARCHAR(10) NOT NULL,
  Teacher VARCHAR(10));
CREATE TABLE STUDENT (
  Roll INT PRIMARY KEY,
  Name VARCHAR(10) NOT NULL,
  Section CHAR(1),
  Stream VARCHAR(10),
  Marks INT,                        -- NULL: absent from the test
  City VARCHAR(10),
  ClubID CHAR(2),                   -- NULL: in no club
  FOREIGN KEY (ClubID) REFERENCES CLUB(ClubID));
INSERT INTO CLUB VALUES
  ('C1', 'Coding',   'Ms Rao'),
  ('C2', 'Music',    'Mr Paul'),
  ('C3', 'Robotics', 'Ms Sen'),
  ('C4', 'Drama',    'Mr Bose');
INSERT INTO STUDENT VALUES
  (1, 'Aarav',  'A', 'Science',    91,   'Delhi',  'C1'),
  (2, 'Diya',   'B', 'Commerce',   78,   'Pune',   'C2'),
  (3, 'Kabir',  'A', 'Science',    64,   'Delhi',  'C3'),
  (4, 'Meher',  'C', 'Humanities', 88,   'Jaipur', 'C4'),
  (5, 'Rohan',  'B', 'Commerce',   55,   'Pune',   NULL),
  (6, 'Sara',   'A', 'Science',    NULL, 'Kochi',  'C1'),
  (7, 'Tanvi',  'C', 'Humanities', 72,   'Delhi',  'C2'),
  (8, 'Vivaan', 'B', 'Science',    83,   'Jaipur', 'C1');

DROP DATABASE IF EXISTS Hospital;
CREATE DATABASE Hospital;
USE Hospital;
CREATE TABLE DOCTOR (
  DocID CHAR(3) PRIMARY KEY,
  Name VARCHAR(15) NOT NULL,
  Dept VARCHAR(12),
  Fee INT);
CREATE TABLE PATIENT (
  PID INT PRIMARY KEY,
  Name VARCHAR(10) NOT NULL,
  Age INT,
  Gender CHAR(1),
  DocID CHAR(3),
  AdmitDate DATE,
  Charges INT,                      -- NULL: the bill is not made yet
  FOREIGN KEY (DocID) REFERENCES DOCTOR(DocID));
INSERT INTO DOCTOR VALUES
  ('D01', 'Dr Anand',     'Cardiology',   800),
  ('D02', 'Dr Bhatt',     'Orthopaedics', 600),
  ('D03', 'Dr Chopra',    'ENT',          500),
  ('D04', 'Dr Dutta',     'Cardiology',   900),
  ('D05', 'Dr Fernandes', 'Paediatrics',  550);
INSERT INTO PATIENT VALUES
  (1, 'Kiran', 54, 'M', 'D01', '2026-10-02', 12000),
  (2, 'Lata',  67, 'F', 'D04', '2026-10-05', 18500),
  (3, 'Neel',   9, 'M', 'D05', '2026-10-09', 4200),
  (4, 'Pooja', 31, 'F', 'D03', '2026-10-11', NULL),
  (5, 'Rahul', 45, 'M', 'D02', '2026-10-15', 9800),
  (6, 'Sneha', 12, 'F', 'D05', '2026-10-20', 3600),
  (7, 'Tarun', 72, 'M', 'D01', '2026-10-28', 15400);

DROP DATABASE IF EXISTS BusPass;
CREATE DATABASE BusPass;
USE BusPass;
CREATE TABLE ROUTE (
  RouteNo INT PRIMARY KEY,
  FromStop VARCHAR(15),
  ToStop VARCHAR(15),
  KM INT);
CREATE TABLE PASS (
  PassNo CHAR(5) PRIMARY KEY,
  Name VARCHAR(10) NOT NULL,
  Kind VARCHAR(8),
  RouteNo INT,
  Amount INT,                       -- NULL: the amount is not fixed yet
  ValidTill DATE,
  FOREIGN KEY (RouteNo) REFERENCES ROUTE(RouteNo));
INSERT INTO ROUTE VALUES
  (11, 'Sector 12',       'City Centre', 14),
  (14, 'Railway Station', 'University',   9),
  (21, 'Old Market',      'Tech Park',   22),
  (27, 'Airport',         'City Centre', 31);
INSERT INTO PASS VALUES
  ('BP101', 'Anya',   'Student', 14, 300,  '2027-03-31'),
  ('BP102', 'Dev',    'General', 21, 1200, '2027-01-31'),
  ('BP103', 'Farah',  'Senior',  11, 250,  '2026-12-31'),
  ('BP104', 'Gautam', 'General', 27, 1500, '2027-02-28'),
  ('BP105', 'Hina',   'Student', 21, 450,  '2027-03-31'),
  ('BP106', 'Jay',    'General', 11, 900,  '2027-01-31'),
  ('BP107', 'Kavya',  'Senior',  27, NULL, '2027-02-28');
