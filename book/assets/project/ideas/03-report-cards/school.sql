CREATE DATABASE IF NOT EXISTS school;
USE school;
CREATE TABLE MARKS (Roll INT PRIMARY KEY, Name VARCHAR(15) NOT NULL,
  Stream VARCHAR(10), English INT, Maths INT, CS INT);
INSERT INTO MARKS VALUES (1, 'Aarav', 'Science', 82, 91, 95),
  (2, 'Diya', 'Commerce', 88, 76, 84),
  (3, 'Kabir', 'Science', 70, 64, 72);
