-- Report file, set 10: The cycle hire. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS HIRE;
DROP TABLE IF EXISTS CYCLE;
CREATE TABLE CYCLE (
  CycleNo INT PRIMARY KEY,
  Model VARCHAR(10) NOT NULL,
  PerHour INT);
CREATE TABLE HIRE (
  HireNo INT PRIMARY KEY,
  CycleNo INT,
  Hirer VARCHAR(15),
  HDate DATE,
  Hours INT,
  FOREIGN KEY (CycleNo)
    REFERENCES CYCLE(CycleNo));
INSERT INTO CYCLE VALUES
  (1, 'City', 30),
  (2, 'Mountain', 50),
  (3, 'City', 30),
  (4, 'Kids', 20);
INSERT INTO HIRE VALUES
  (101, 1, 'Grace', '2026-12-12', 3),
  (102, 2, 'Oscar', '2026-12-12', 2),
  (103, 1, 'Heidi', '2026-12-13', 1),
  (104, 3, 'Grace', '2026-12-13', 4),
  (105, 2, 'Ivan', '2026-12-14', 5);
SELECT * FROM CYCLE;
SELECT * FROM HIRE;
