-- Report file, set 5: The repair shop. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS REPAIR;
CREATE TABLE REPAIR (
  RNo INT PRIMARY KEY,
  Device VARCHAR(15) NOT NULL,
  Owner VARCHAR(15),
  GivenOn DATE,
  Charge INT);
INSERT INTO REPAIR VALUES
  (1, 'Phone', 'Alice', '2026-12-01', 800),
  (2, 'Laptop', 'Bob', '2026-12-04', 2500),
  (3, 'Phone', 'Carol', '2026-12-07', 1200),
  (4, 'Watch', 'Dave', '2026-12-09', 300);
SELECT * FROM REPAIR;
