-- The table NOVEL in the database READERS. All names and numbers are invented.
DROP DATABASE IF EXISTS READERS;
CREATE DATABASE READERS;
USE READERS;
CREATE TABLE NOVEL (
  NovelNo INT PRIMARY KEY,
  Title VARCHAR(20),
  Author VARCHAR(10),
  Copies INT);
INSERT INTO NOVEL VALUES
  (1, 'The Silent Hill', 'Frank', 3),
  (2, 'Hill of Stars', 'Grace', 1),
  (3, 'A Boat for Two', 'Heidi', 4),
  (4, 'Monsoon Letters', 'Grace', 2);
