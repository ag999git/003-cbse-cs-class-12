-- The table COURSE in the database ACADEMY. All names and numbers are invented.
DROP DATABASE IF EXISTS ACADEMY;
CREATE DATABASE ACADEMY;
USE ACADEMY;
CREATE TABLE COURSE (
  CNo INT PRIMARY KEY,
  CName VARCHAR(12),
  Fee INT,
  Seats INT);
INSERT INTO COURSE VALUES
  (1, 'Pottery', 1800, 12),
  (2, 'Guitar', 2400, 8),
  (3, 'Origami', 900, 20);
