-- The table BIRD in the database GARDEN. All names and numbers are invented.
DROP DATABASE IF EXISTS GARDEN;
CREATE DATABASE GARDEN;
USE GARDEN;
CREATE TABLE BIRD (
  BNo INT PRIMARY KEY,
  BName VARCHAR(12),
  Seen INT);
INSERT INTO BIRD VALUES
  (1, 'Myna', 9),
  (2, 'Parrot', 4),
  (3, 'Owl', 1),
  (4, 'Koel', 6);
