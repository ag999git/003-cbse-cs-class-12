-- Model paper 3, Question 27: the table SPARE, made without a primary key, in a database of its own
DROP DATABASE IF EXISTS Q27DB3;
CREATE DATABASE Q27DB3;
USE Q27DB3;
CREATE TABLE SPARE (
  PartNo CHAR(4) NOT NULL,
  PName VARCHAR(20),
  Colour VARCHAR(10),
  Price INT);
INSERT INTO SPARE VALUES ('S101', 'Screen', 'Black', 2499), ('S102', 'Battery', NULL, 1299);
