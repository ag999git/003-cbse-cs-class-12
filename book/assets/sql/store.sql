-- The online clothing store: three tables. All people, phone numbers and addresses are invented.
DROP DATABASE IF EXISTS Store;
CREATE DATABASE Store;
USE Store;
CREATE TABLE CUSTOMER (
  CustID CHAR(4) PRIMARY KEY,
  Name VARCHAR(20) NOT NULL,
  Phone CHAR(10) NOT NULL UNIQUE,   -- a candidate key: the store allows one account for a phone number
  Email VARCHAR(30),                -- may be NULL: a customer need not give one
  City VARCHAR(15));
CREATE TABLE PRODUCT (
  PCode CHAR(4) PRIMARY KEY,
  PName VARCHAR(20) NOT NULL,
  Category VARCHAR(10),
  Size VARCHAR(3),
  Price INT);
CREATE TABLE ORDERS (
  OrderNo INT PRIMARY KEY,
  CustID CHAR(4),                   -- NULL: a guest who bought without an account
  PCode CHAR(4) NOT NULL,
  Qty INT,
  ODate DATE,
  FOREIGN KEY (CustID) REFERENCES CUSTOMER(CustID),
  FOREIGN KEY (PCode) REFERENCES PRODUCT(PCode));
INSERT INTO CUSTOMER VALUES
  ('C101', 'Alice',  '9000000101', 'alice@example.com', 'Kochi'),
  ('C102', 'Bob',    '9000000102', NULL,                 'Delhi'),
  ('C103', 'Carol',  '9000000103', 'carol@example.com', 'Pune'),
  ('C104', 'Dave',   '9000000104', 'dave@example.com',  'Kolkata'),
  ('C105', 'Alice',  '9000000105', NULL,                 'Pune');
INSERT INTO PRODUCT VALUES
  ('P201', 'Plain T-shirt',   'T-shirt', 'M',   499),
  ('P202', 'Printed T-shirt', 'T-shirt', 'L',   699),
  ('P203', 'Polo T-shirt',    'T-shirt', 'XL',  899),
  ('P204', 'Slim Jeans',      'Jeans',   'M',  1499),
  ('P205', 'Black Jeans',     'Jeans',   'L',  1799),
  ('P206', 'Rain Jacket',     'Jacket',  'L',  2499);
INSERT INTO ORDERS VALUES
  (5001, 'C101', 'P201', 2, '2026-11-02'),
  (5002, 'C103', 'P204', 1, '2026-11-05'),
  (5003, 'C101', 'P206', 1, '2026-11-05'),
  (5004, NULL,   'P202', 3, '2026-11-09'),
  (5005, 'C104', 'P201', 1, '2026-11-14'),
  (5006, 'C103', 'P203', 2, '2026-11-20');
