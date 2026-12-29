-- Report file, set 6: The trains. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS PASSENGER;
DROP TABLE IF EXISTS TRAIN;
CREATE TABLE TRAIN (
  TNo INT PRIMARY KEY,
  TName VARCHAR(20) NOT NULL,
  FromCity VARCHAR(15),
  ToCity VARCHAR(15));
CREATE TABLE PASSENGER (
  PNo INT PRIMARY KEY,
  PName VARCHAR(15),
  TNo INT,
  Age INT,
  Fare INT,
  FOREIGN KEY (TNo)
    REFERENCES TRAIN(TNo));
INSERT INTO TRAIN VALUES
  (12, 'River Express', 'Delhi', 'Agra'),
  (15, 'Hill Mail', 'Delhi', 'Shimla'),
  (21, 'Coast Express', 'Mumbai', 'Goa'),
  (30, 'Desert Queen', 'Jaipur', 'Delhi');
INSERT INTO PASSENGER VALUES
  (501, 'Alice', 12, 34, 450),
  (502, 'Bob', 15, 61, 820),
  (503, 'Carol', 12, 16, 450),
  (504, 'Dave', 21, 45, 990),
  (505, 'Grace', 15, 67, 820),
  (506, 'Heidi', 12, 8, 225);
SELECT * FROM TRAIN;
SELECT * FROM PASSENGER;
