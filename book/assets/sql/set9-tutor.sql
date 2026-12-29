-- Report file, set 9: The language classes. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS BATCH;
DROP TABLE IF EXISTS TUTOR;
CREATE TABLE TUTOR (
  TutorID CHAR(2) PRIMARY KEY,
  TutorName VARCHAR(15) NOT NULL,
  Language VARCHAR(10),
  Fee INT);
CREATE TABLE BATCH (
  BNo INT PRIMARY KEY,
  TutorID CHAR(2),
  StartOn DATE,
  Seats INT,
  Taken INT,
  FOREIGN KEY (TutorID)
    REFERENCES TUTOR(TutorID));
INSERT INTO TUTOR VALUES
  ('T1', 'Alice', 'French', 3000),
  ('T2', 'Bob', 'German', 3500),
  ('T3', 'Carol', 'French', 2800),
  ('T4', 'Dave', 'Japanese', 4000);
INSERT INTO BATCH VALUES
  (1, 'T1', '2027-01-04', 20, 18),
  (2, 'T2', '2027-01-04', 15, 9),
  (3, 'T1', '2027-02-01', 20, 11),
  (4, 'T3', '2027-01-11', 25, 25),
  (5, 'T4', '2027-02-01', 10, 4),
  (6, 'T2', '2027-03-01', 15, 0);
SELECT * FROM TUTOR;
SELECT * FROM BATCH;
