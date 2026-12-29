-- Report file, set 1: The school canteen. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS DISH;
CREATE TABLE DISH (
  DNo INT PRIMARY KEY,
  DName VARCHAR(20) NOT NULL,
  Kind VARCHAR(10),
  Price INT,
  Sold INT);
INSERT INTO DISH VALUES
  (1, 'Idli', 'Breakfast', 40, 120),
  (2, 'Dosa', 'Breakfast', 60, 95),
  (3, 'Rajma Rice', 'Lunch', 90, 80),
  (4, 'Fried Rice', 'Lunch', 100, 110),
  (5, 'Samosa', 'Snack', 20, 240),
  (6, 'Fruit Bowl', 'Snack', 50, NULL);
SELECT * FROM DISH;
