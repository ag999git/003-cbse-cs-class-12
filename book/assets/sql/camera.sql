-- The table CAMERA in the database STUDIO. All names and numbers are invented.
DROP DATABASE IF EXISTS STUDIO;
CREATE DATABASE STUDIO;
USE STUDIO;
CREATE TABLE CAMERA (
  CamID INT PRIMARY KEY,
  Model VARCHAR(12),
  Price INT,
  Stock INT);
INSERT INTO CAMERA VALUES
  (301, 'Snap 2', 8500, 14),
  (302, 'Zoom X', 15500, 4),
  (303, 'Pocket', 6200, 21);
