-- Report file, set 8: The fruit market. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS CRATE;
DROP TABLE IF EXISTS FARMER;
CREATE TABLE FARMER (
  FID INT PRIMARY KEY,
  FName VARCHAR(15) NOT NULL,
  Village VARCHAR(15),
  Phone CHAR(10));
CREATE TABLE CRATE (
  CrateNo INT PRIMARY KEY,
  FID INT,
  Fruit VARCHAR(10),
  Kg INT,
  Rate INT,
  FOREIGN KEY (FID)
    REFERENCES FARMER(FID));
INSERT INTO FARMER VALUES
  (1, 'Frank', 'Rampur', '9000000301'),
  (2, 'Grace', 'Devgarh', NULL),
  (3, 'Ivan', 'Rampur', '9000000303'),
  (4, 'Judy', 'Sitapur', '9000000304');
INSERT INTO CRATE VALUES
  (1, 1, 'Mango', 20, 80),
  (2, 2, 'Apple', 15, 120),
  (3, 1, 'Guava', 12, 50),
  (4, 3, 'Mango', 25, 75),
  (5, 2, 'Mango', 10, 90),
  (6, 4, 'Apple', 18, 110);
SELECT * FROM FARMER;
SELECT * FROM CRATE;
