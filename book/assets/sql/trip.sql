-- The table TRIP in the database METRO. All names and numbers are invented.
DROP DATABASE IF EXISTS METRO;
CREATE DATABASE METRO;
USE METRO;
CREATE TABLE TRIP (
  TripNo INT PRIMARY KEY,
  Line VARCHAR(8),
  Minutes INT,
  Delay INT);
INSERT INTO TRIP VALUES
  (11, 'Blue', 42, 0),
  (12, 'Blue', 55, 13),
  (13, 'Green', 31, 6),
  (14, 'Red', 38, 2);
