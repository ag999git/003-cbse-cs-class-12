-- The table METER in the database POWER. All names and numbers are invented.
DROP DATABASE IF EXISTS POWER;
CREATE DATABASE POWER;
USE POWER;
CREATE TABLE METER (
  MeterNo INT PRIMARY KEY,
  Owner VARCHAR(10),
  Reading INT);
INSERT INTO METER VALUES
  (501, 'Dave', 1240),
  (502, 'Judy', 980),
  (503, 'Oscar', 2115);
