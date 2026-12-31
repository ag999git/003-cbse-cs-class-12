-- Model paper 2 (31 Dec 2026): the tables of Questions 32 and 34 (and 27, 35), on the book's own server
DROP DATABASE IF EXISTS BOOKDB;
CREATE DATABASE BOOKDB;
USE BOOKDB;
CREATE TABLE PUBLISHER (
  PubID CHAR(3) PRIMARY KEY,
  PName VARCHAR(20) NOT NULL,
  City VARCHAR(15));
INSERT INTO PUBLISHER VALUES
  ('P01', 'Lotus Press', 'Delhi'),
  ('P02', 'Bright Minds', 'Bengaluru'),
  ('P03', 'Kavya House', 'Kolkata'),
  ('P04', 'Globe Books', 'Mumbai');
CREATE TABLE BOOK (
  BookID CHAR(4) PRIMARY KEY,
  Title VARCHAR(25) NOT NULL,
  Genre VARCHAR(10),
  Price INT,
  Stock INT,
  PubID CHAR(3),
  Rating INT);
INSERT INTO BOOK VALUES
  ('B101', 'The Silent Reader', 'Fiction', 399, 12, 'P01', 4),
  ('B102', 'Stars Above', 'Science', 550, 0, 'P02', 5),
  ('B103', 'Rain Songs', 'Poetry', 249, 7, 'P03', NULL),
  ('B104', 'Code for Kids', 'Science', 699, 4, 'P02', 4),
  ('B105', 'Monsoon Tales', 'Fiction', 299, 20, 'P01', 3),
  ('B106', 'The Lost Map', 'Fiction', 450, 0, 'P04', NULL),
  ('B107', 'Leaves of Light', 'Poetry', 199, 9, 'P03', 4),
  ('B108', 'Planet Atlas', 'Science', 899, 2, 'P04', 5);
