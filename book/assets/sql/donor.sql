-- The table DONOR in the database BLOODBANK. All names and numbers are invented.
DROP DATABASE IF EXISTS BLOODBANK;
CREATE DATABASE BLOODBANK;
USE BLOODBANK;
CREATE TABLE DONOR (
  DonorNo INT PRIMARY KEY,
  DName VARCHAR(10),
  BGroup VARCHAR(3),
  Phone CHAR(10));
INSERT INTO DONOR VALUES
  (1, 'Alice', 'A+', '9000000201'),
  (2, 'Bob', 'O-', '9000000202'),
  (3, 'Carol', 'B+', '9000000203');
