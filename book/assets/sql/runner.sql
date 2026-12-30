-- The table RUNNER in the database MARATHON. All names and numbers are invented.
DROP DATABASE IF EXISTS MARATHON;
CREATE DATABASE MARATHON;
USE MARATHON;
CREATE TABLE RUNNER (
  RunNo INT PRIMARY KEY,
  RName VARCHAR(10),
  Town VARCHAR(10),
  Minutes FLOAT);
INSERT INTO RUNNER VALUES
  (5, 'Heidi', 'Agra', 58.5),
  (6, 'Ivan', 'Surat', 63.2),
  (7, 'Judy', 'Agra', 49.75);
