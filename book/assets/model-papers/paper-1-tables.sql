-- Model paper 1 (31 Dec 2026): the tables of Questions 15, 16, 32 and 34, on the book's own server
DROP DATABASE IF EXISTS STOREDB;
CREATE DATABASE STOREDB;
USE STOREDB;
CREATE TABLE PRODUCT (
  PCode CHAR(4) PRIMARY KEY,
  PName VARCHAR(20) NOT NULL,
  Category VARCHAR(10),
  Price INT,
  Qty INT,
  SupID CHAR(3));
INSERT INTO PRODUCT VALUES
  ('P101', 'Cotton Kurta', 'Ethnic', 899, 12, 'S01'),
  ('P102', 'Silk Kurta', 'Ethnic', 1999, 5, 'S04'),
  ('P103', 'Denim Jeans', 'Western', 1499, 0, 'S02'),
  ('P104', 'Linen Shirt', 'Western', 1299, 8, 'S01'),
  ('P105', 'Sneakers', 'Footwear', 2299, 3, 'S03'),
  ('P106', 'Sandals', 'Footwear', 799, 0, 'S03'),
  ('P107', 'T-shirt', 'Western', 499, 20, 'S02'),
  ('P108', 'Loafers', 'Footwear', 1899, 6, 'S03');
CREATE TABLE SUPPLIER (
  SupID CHAR(3) PRIMARY KEY,
  SName VARCHAR(20) NOT NULL,
  City VARCHAR(15),
  Since DATE);
INSERT INTO SUPPLIER VALUES
  ('S01', 'Jaipur Weavers', 'Jaipur', '2019-04-01'),
  ('S02', 'Western Wear Co', 'Ahmedabad', '2021-07-15'),
  ('S03', 'Agra Footwear', 'Agra', '2018-11-20'),
  ('S04', 'Surat Looms', 'Surat', '2023-02-10');
CREATE TABLE CUSTOMER (
  CustID CHAR(4) PRIMARY KEY,
  CName VARCHAR(20),
  Phone CHAR(10));
INSERT INTO CUSTOMER VALUES
  ('C1', 'Aarav', '9810012345'), ('C2', 'Kabir', NULL), ('C3', 'Sana', '9820054321'),
  ('C4', 'Rohan', '9830011122'), ('C5', 'Dev', NULL), ('C6', 'Meera', '9840033344');
CREATE TABLE ORDERS (
  OrderID INT PRIMARY KEY,
  Customer VARCHAR(25) NOT NULL,
  Amount INT,
  City VARCHAR(20));
INSERT INTO ORDERS VALUES
  (5001, 'Aarav', 2499, 'Pune'), (5002, 'Diya', 1299, 'Delhi'), (5003, 'Kabir', 3150, 'Pune');
