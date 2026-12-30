-- The table LIGHTHOUSE in the database COASTS. All names and numbers are invented.
DROP DATABASE IF EXISTS COASTS;
CREATE DATABASE COASTS;
USE COASTS;
CREATE TABLE LIGHTHOUSE (
  LNo INT PRIMARY KEY,
  LName VARCHAR(15),
  Coast VARCHAR(8),
  Height INT);
INSERT INTO LIGHTHOUSE VALUES
  (1, 'White Rock', 'West', 32),
  (2, 'Long Point', 'East', 47),
  (3, 'Palm Bay', 'East', 28),
  (4, 'Red Cliff', 'West', 55);
