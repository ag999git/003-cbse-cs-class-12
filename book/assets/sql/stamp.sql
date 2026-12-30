-- The table STAMP in the database ALBUMS. All names and numbers are invented.
DROP DATABASE IF EXISTS ALBUMS;
CREATE DATABASE ALBUMS;
USE ALBUMS;
CREATE TABLE STAMP (
  StampNo INT PRIMARY KEY,
  Country VARCHAR(10),
  SYear INT,
  Worth FLOAT);
INSERT INTO STAMP VALUES
  (1, 'Japan', 1964, 120.5),
  (2, 'Kenya', 1978, 45);
