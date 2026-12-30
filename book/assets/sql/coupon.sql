-- The table COUPON in the database OFFERS. All names and numbers are invented.
DROP DATABASE IF EXISTS OFFERS;
CREATE DATABASE OFFERS;
USE OFFERS;
CREATE TABLE COUPON (
  CCode CHAR(5) PRIMARY KEY,
  Shop VARCHAR(12),
  Worth INT,
  Expiry DATE);
INSERT INTO COUPON VALUES
  ('BK100', 'Book House', 100, '2026-08-31'),
  ('FR050', 'Fruit Bowl', 50, '2026-12-31'),
  ('SH200', 'Shoe Tree', 200, '2026-09-15');
