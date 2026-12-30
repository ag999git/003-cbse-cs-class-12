-- The table BOOKING in the database THEATRE. All names and numbers are invented.
DROP DATABASE IF EXISTS THEATRE;
CREATE DATABASE THEATRE;
USE THEATRE;
CREATE TABLE BOOKING (
  BookNo INT PRIMARY KEY,
  Guest VARCHAR(10),
  Seats INT,
  ShowDate DATE);
INSERT INTO BOOKING VALUES
  (21, 'Ivan', 2, '2027-01-09'),
  (22, 'Heidi', 4, '2027-01-09'),
  (23, 'Frank', 1, '2027-01-10');
