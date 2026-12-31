-- Model paper 3 (31 Dec 2026): the tables of Questions 15, 16, 32, 34 and 35, on the book's own server
DROP DATABASE IF EXISTS PHONEDB;
CREATE DATABASE PHONEDB;
USE PHONEDB;
CREATE TABLE PHONE (
  PhoneID CHAR(4) PRIMARY KEY,
  Model VARCHAR(20) NOT NULL,
  Type VARCHAR(10),
  Price INT,
  Stock INT,
  RAM INT);
INSERT INTO PHONE VALUES
  ('F101', 'Nova X14', 'Smart', 15999, 6, 8),
  ('F102', 'Pixie 2', 'Basic', 1499, 20, 1),
  ('F103', 'Aero Tab 8', 'Tablet', 18999, 3, 6),
  ('F104', 'Comet 5G', 'Smart', 12499, 0, 6),
  ('F105', 'Nova X20', 'Smart', 24999, 4, 12),
  ('F106', 'Pixie 3', 'Basic', 1899, 15, 1),
  ('F107', 'Aero Tab 10', 'Tablet', 27999, 2, 8),
  ('F108', 'Comet Lite', 'Smart', 8999, 9, 4);
CREATE TABLE SERVICE (
  JobID CHAR(3) PRIMARY KEY,
  PhoneID CHAR(4),
  Customer VARCHAR(20),
  Charge INT,
  Days INT);
INSERT INTO SERVICE VALUES
  ('J1', 'F101', 'Isha', 1200, 2),
  ('J2', 'F104', 'Rohan', 800, 1),
  ('J3', 'F101', 'Arjun', 2500, 4),
  ('J4', 'F107', 'Meera', 3000, 5),
  ('J5', 'F108', 'Kabir', 600, 1);
