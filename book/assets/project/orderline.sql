-- The worked project of Chapter 15, section 15.2, in its MySQL form (Part D step 5d, 31 Dec 2026; plan
-- part-d-online-plan-v1.md, 3.5): the table ORDERLINE in the store's database, in place of the file Orders.csv,
-- with the same four lines of two orders. Run after the store (50-tools\sql\store-v2.sql), which is not changed.
-- Run by the website's tools/ch15_project.py on the book's own server; given to students as orderline.sql.
USE store;
DROP TABLE IF EXISTS ORDERLINE;
CREATE TABLE ORDERLINE (
  LineNo INT PRIMARY KEY,           -- the program gives the next one
  OrderNo INT NOT NULL,
  Item VARCHAR(20) NOT NULL,
  Category VARCHAR(10) NOT NULL,
  Qty INT,
  Price INT);
INSERT INTO ORDERLINE VALUES
  (1, 1001, 'Kurta',    'Clothing', 2,  899),
  (2, 1001, 'Sneakers', 'Footwear', 1, 2299),
  (3, 1001, 'Tote bag', 'Bags',     1,  650),
  (4, 1002, 'Jeans',    'Clothing', 1, 1499);
