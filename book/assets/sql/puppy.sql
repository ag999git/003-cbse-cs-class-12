-- The table PUPPY in the database SHELTER. All names and numbers are invented.
DROP DATABASE IF EXISTS SHELTER;
CREATE DATABASE SHELTER;
USE SHELTER;
CREATE TABLE PUPPY (
  TagNo INT PRIMARY KEY,
  PetName VARCHAR(10),
  Breed VARCHAR(12),
  Age INT);
INSERT INTO PUPPY VALUES
  (71, 'Bruno', 'Beagle', 2),
  (72, 'Coco', 'Pug', 1),
  (73, 'Simba', 'Labrador', 3);
