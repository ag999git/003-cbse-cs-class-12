-- Report file, set 3: The zoo. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS ANIMAL;
CREATE TABLE ANIMAL (
  ANo INT PRIMARY KEY,
  AName VARCHAR(15),
  Species VARCHAR(15) NOT NULL,
  ArrivedOn DATE,
  FoodKg FLOAT);
INSERT INTO ANIMAL VALUES
  (1, 'Raja', 'Tiger', '2023-03-14', 7.5),
  (2, 'Moti', 'Elephant', '2019-08-02', 150),
  (3, 'Chiku', 'Monkey', '2025-01-20', 1.5),
  (4, 'Rani', 'Tiger', '2024-06-11', 6.5),
  (5, 'Gaja', 'Elephant', '2021-12-05', 130),
  (6, 'Mithu', 'Parrot', '2025-05-30', 0.2);
SELECT * FROM ANIMAL;
