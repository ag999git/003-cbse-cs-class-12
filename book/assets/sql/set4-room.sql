-- Report file, set 4: The hostel. All names and values are invented.
CREATE DATABASE IF NOT EXISTS ReportFile;
USE ReportFile;
DROP TABLE IF EXISTS ROOM;
CREATE TABLE ROOM (
  RoomNo INT PRIMARY KEY,
  Block CHAR(1),
  Beds INT,
  Rent INT,
  Warden VARCHAR(15));
INSERT INTO ROOM VALUES
  (101, 'A', 2, 4000, 'Grace'),
  (102, 'A', 3, 3200, 'Grace'),
  (201, 'B', 2, 4500, NULL),
  (202, 'B', 1, 6000, 'Ivan'),
  (301, 'C', 3, 3000, 'Judy'),
  (302, 'C', 2, 4200, NULL);
SELECT * FROM ROOM;
