-- Report file, set 2: The electricity bills. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS BILL;
CREATE TABLE BILL (
  BillNo INT PRIMARY KEY,
  HouseNo CHAR(4) NOT NULL,
  Units INT,
  Amount INT,
  PaidOn DATE);
INSERT INTO BILL VALUES
  (101, 'H001', 120, 720, '2026-11-08'),
  (102, 'H002', 85, 510, '2026-11-12'),
  (103, 'H003', 240, 1560, NULL),
  (104, 'H004', 160, 960, '2026-11-20'),
  (105, 'H005', 310, 2170, NULL),
  (106, 'H006', 95, 570, '2026-11-09');
SELECT * FROM BILL;
