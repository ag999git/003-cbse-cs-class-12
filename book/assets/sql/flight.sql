-- The table FLIGHT in the database AIRPORT. All names and numbers are invented.
DROP DATABASE IF EXISTS AIRPORT;
CREATE DATABASE AIRPORT;
USE AIRPORT;
CREATE TABLE FLIGHT (
  FNo CHAR(4) PRIMARY KEY,
  Dest VARCHAR(10),
  Gate CHAR(2),
  Status VARCHAR(10));
INSERT INTO FLIGHT VALUES
  ('F101', 'Goa', 'A1', 'On time'),
  ('F102', 'Leh', 'B4', 'On time'),
  ('F103', 'Pune', 'B4', 'On time'),
  ('F104', 'Kochi', 'C2', 'Boarding');
