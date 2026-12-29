-- Report file, set 7: The concerts. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS CONCERT;
DROP TABLE IF EXISTS BAND;
CREATE TABLE BAND (
  BandNo INT PRIMARY KEY,
  BandName VARCHAR(15) NOT NULL,
  Style VARCHAR(10),
  Members INT);
CREATE TABLE CONCERT (
  CNo INT PRIMARY KEY,
  BandNo INT,
  City VARCHAR(15),
  CDate DATE,
  Tickets INT,
  FOREIGN KEY (BandNo)
    REFERENCES BAND(BandNo));
INSERT INTO BAND VALUES
  (1, 'Red Kites', 'Rock', 5),
  (2, 'Quiet Rain', 'Folk', 3),
  (3, 'Loud Owls', 'Rock', 4),
  (4, 'Blue Lamp', 'Jazz', 6);
INSERT INTO CONCERT VALUES
  (1, 1, 'Delhi', '2026-10-03', 800),
  (2, 2, 'Pune', '2026-10-10', 350),
  (3, 1, 'Pune', '2026-10-24', 650),
  (4, 3, 'Delhi', '2026-11-07', NULL),
  (5, 4, 'Kochi', '2026-11-14', 420),
  (6, 2, 'Delhi', '2026-11-21', 500);
SELECT * FROM BAND;
SELECT * FROM CONCERT;
