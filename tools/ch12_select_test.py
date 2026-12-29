"""Chapter 12 online: "Try a query with groups and joins" compared with MySQL (29 Dec 2026; O12-3, O12-4).
Every SELECT on the store's tables in the printed chapter and on the online pages, and the list below, is run in MySQL and in the page's own
program (ch11-select.js, level 12). The answers must be the same to the letter; without ORDER BY the order of the rows may differ. Errors must be
the same message, or the page must say "for this you need MySQL".     Run:  py -3.12 -X utf8 tools/ch12_select_test.py   (repository folder)."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

from ch12_common import D, MD, ROOT, Server

MORE = r'''
SELECT COUNT(*) FROM PRODUCT;
select count(*), sum(price), avg(price), max(price), min(price) from product;
SELECT COUNT(Email), COUNT(*), COUNT(City) FROM CUSTOMER;
SELECT COUNT(DISTINCT City) AS Cities, COUNT(DISTINCT Name) FROM CUSTOMER;
SELECT COUNT(DISTINCT CustID), COUNT(CustID) FROM ORDERS;
SELECT SUM(DISTINCT Qty), AVG(DISTINCT Qty) FROM ORDERS;
SELECT MIN(ODate), MAX(ODate) FROM ORDERS;
SELECT MIN(Name), MAX(Name), MAX(Email) FROM CUSTOMER;
SELECT SUM(Price * 2), SUM(Price) * 2, AVG(Price) + 1 FROM PRODUCT;
SELECT MAX(Price) - MIN(Price) AS Range1 FROM PRODUCT;
SELECT SUM(Price) / COUNT(*) FROM PRODUCT;
SELECT AVG(Price / 2), SUM(Price / 2) FROM PRODUCT;
SELECT AVG(Qty) FROM ORDERS WHERE CustID = 'C101';
SELECT COUNT(*) FROM PRODUCT WHERE Category = 'Shoes';
SELECT SUM(Price), AVG(Price), MAX(Price), MIN(PName) FROM PRODUCT WHERE Category = 'Shoes';
SELECT COUNT(*) FROM CUSTOMER WHERE Email IS NULL;
SELECT COUNT(*) FROM CUSTOMER WHERE Email = NULL;
SELECT COUNT (*) FROM PRODUCT;
SELECT MAX (Price) FROM PRODUCT;
SELECT COUNT (Email) FROM CUSTOMER;
SELECT Category, AVG (Price) FROM PRODUCT GROUP BY Category;
SELECT SUM(*) FROM PRODUCT;
SELECT SUM (Price) FROM PRODUCT;
SELECT MIN (Price) FROM PRODUCT;
SELECT AVG (Price) FROM PRODUCT;
SELECT PName AVG (Price) FROM PRODUCT;
SELECT MAX(Price) FROM PRODUCT ORDER BY PName, Cost;
SELECT City MAX(Name) FROM CUSTOMER;
SELECT COUNT() FROM PRODUCT;
SELECT COUNT(Price FROM PRODUCT;
SELECT COUNT(Cost) FROM PRODUCT;
SELECT PName, MAX(Price) FROM PRODUCT;
SELECT MAX(Price), PName FROM PRODUCT;
SELECT *, COUNT(*) FROM PRODUCT;
SELECT PName FROM PRODUCT WHERE Price = MAX(Price);
SELECT Category FROM PRODUCT WHERE COUNT(*) > 1 GROUP BY Category;
SELECT MAX(COUNT(*)) FROM PRODUCT;
SELECT MAX(AVG(Price)) FROM PRODUCT GROUP BY Category;
SELECT Category, COUNT(*) FROM PRODUCT WHERE Category = 'T-shirt';
SELECT PName, MAX(Price) FROM PRODUCT WHERE PCode = 'P201';
SELECT Category, COUNT(*) FROM PRODUCT;
SELECT COUNT(*) Items FROM PRODUCT;
SELECT COUNT(*) AS 'All Items' FROM PRODUCT;
SELECT COUNT(*) FROM PRODUCT ORDER BY Price;
SELECT PName FROM PRODUCT ORDER BY COUNT(*);
SELECT Category FROM PRODUCT GROUP BY Category;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category ORDER BY Category;
SELECT Category, COUNT(*) AS N FROM PRODUCT GROUP BY Category ORDER BY N DESC;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category ORDER BY COUNT(*) DESC, Category;
SELECT Category, MAX(Price) FROM PRODUCT GROUP BY Category ORDER BY MIN(Price);
SELECT Category, MAX(Price) FROM PRODUCT GROUP BY Category ORDER BY 2 DESC;
SELECT Category AS Kind, COUNT(*) FROM PRODUCT GROUP BY Kind;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY 1;
SELECT COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT Category, PName, AVG(Price) FROM PRODUCT GROUP BY Category;
SELECT Category, Size, COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT Category, Size, COUNT(*) FROM PRODUCT GROUP BY Category, Size;
SELECT PName, COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT * FROM PRODUCT GROUP BY Category;
SELECT * FROM PRODUCT GROUP BY PCode;
SELECT CustID, Name FROM CUSTOMER GROUP BY CustID;
SELECT Phone, Name FROM CUSTOMER GROUP BY Phone;
SELECT Category FROM PRODUCT GROUP BY Category ORDER BY Price;
SELECT Size, SUM(Price) FROM PRODUCT GROUP BY Size ORDER BY SUM(Price);
SELECT CustID, SUM(Qty) FROM ORDERS GROUP BY CustID;
SELECT CustID, COUNT(*) FROM ORDERS GROUP BY CustID ORDER BY CustID;
SELECT ODate, COUNT(*) FROM ORDERS GROUP BY ODate;
SELECT ODate, SUM(Qty) FROM ORDERS GROUP BY ODate ORDER BY ODate DESC;
SELECT City, COUNT(Email) FROM CUSTOMER GROUP BY City;
SELECT Email, COUNT(*) FROM CUSTOMER GROUP BY Email;
SELECT Name, COUNT(*) FROM CUSTOMER GROUP BY Name HAVING COUNT(*) > 1;
SELECT Price * 2, COUNT(*) FROM PRODUCT GROUP BY Price * 2;
SELECT Price > 1000, COUNT(*) FROM PRODUCT GROUP BY Price > 1000;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY COUNT(*);
SELECT Category, COUNT(*) AS N FROM PRODUCT GROUP BY N;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Kind;
SELECT Category, COUNT(*) FROM PRODUCT GROUP Category;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category WHERE Price > 500;
SELECT Category, COUNT(*) FROM PRODUCT WHERE Price > 500 GROUP BY Category;
SELECT Category, COUNT(*) FROM PRODUCT ORDER BY Category GROUP BY Category;
SELECT Category, COUNT(*) FROM PRODUCT HAVING COUNT(*) > 1 GROUP BY Category;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category HAVING COUNT(*) > 1;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category HAVING COUNT(*) = 1;
SELECT Category, COUNT(*) AS N FROM PRODUCT GROUP BY Category HAVING N >= 2;
SELECT Category FROM PRODUCT GROUP BY Category HAVING MAX(Price) > 1000 AND MIN(Price) < 2000;
SELECT Category FROM PRODUCT GROUP BY Category HAVING AVG(Price) BETWEEN 600 AND 1700;
SELECT Category FROM PRODUCT GROUP BY Category HAVING COUNT(*) IN (1, 3);
SELECT Category, AVG(Price) FROM PRODUCT GROUP BY Category HAVING Category <> 'Jacket';
SELECT Category, AVG(Price) FROM PRODUCT GROUP BY Category HAVING Price > 500;
SELECT Category, AVG(Price) FROM PRODUCT GROUP BY Category HAVING Category LIKE 'J%';
SELECT Category FROM PRODUCT GROUP BY Category HAVING;
SELECT Category FROM PRODUCT GROUP BY Category HAVING COUNT(*) > 1 AND;
SELECT PName, Price FROM PRODUCT HAVING Price > 1000;
SELECT PName FROM PRODUCT HAVING Price > 1000;
SELECT COUNT(*) FROM PRODUCT HAVING COUNT(*) > 10;
SELECT COUNT(*) FROM PRODUCT HAVING COUNT(*) > 3;
SELECT City FROM CUSTOMER GROUP BY City HAVING COUNT(*) > 1;
SELECT CustID, SUM(Qty) FROM ORDERS GROUP BY CustID HAVING SUM(Qty) > 2;
SELECT CustID, MAX(Qty) FROM ORDERS WHERE CustID IS NOT NULL GROUP BY CustID HAVING MAX(Qty) > 1 ORDER BY CustID DESC;
SELECT PCode, COUNT(*) FROM ORDERS GROUP BY PCode HAVING MAX(ODate) > '2026-11-10';
SELECT DISTINCT COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT DISTINCT Category, COUNT(*) FROM PRODUCT GROUP BY Category ORDER BY Category;
SELECT Category, SUM(PName) FROM PRODUCT GROUP BY Category;
SELECT Category, ROUND(AVG(Price)) FROM PRODUCT GROUP BY Category;
SELECT * FROM CUSTOMER, ORDERS;
SELECT COUNT(*) FROM CUSTOMER, PRODUCT;
SELECT COUNT(*) FROM CUSTOMER, ORDERS;
SELECT Name, PName FROM CUSTOMER, PRODUCT;
SELECT Name, OrderNo FROM CUSTOMER, ORDERS WHERE CUSTOMER.CustID = ORDERS.CustID;
SELECT * FROM CUSTOMER, ORDERS WHERE CUSTOMER.CustID = ORDERS.CustID ORDER BY OrderNo;
SELECT CustID, Name FROM CUSTOMER, ORDERS WHERE CUSTOMER.CustID = ORDERS.CustID;
SELECT Name FROM CUSTOMER, ORDERS WHERE CustID = CustID;
SELECT Name FROM CUSTOMER, ORDERS WHERE CustID = 'C101';
SELECT customer.CustID, Name FROM CUSTOMER, ORDERS WHERE customer.custid = orders.custid;
SELECT C.CustID, O.CustID FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID;
SELECT C.* FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID;
SELECT O.*, Name FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID;
SELECT X.* FROM CUSTOMER C, ORDERS O;
SELECT CUSTOMER.Name FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID;
SELECT Name FROM CUSTOMER C, ORDERS O WHERE CUSTOMER.CustID = O.CustID;
SELECT C.OrderNo FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID;
SELECT Name FROM CUSTOMER AS C, ORDERS AS O WHERE C.CustID = O.CustID AND Qty > 1;
SELECT Name, Qty FROM CUSTOMER C JOIN ORDERS O ON C.CustID = O.CustID;
SELECT Name, Qty FROM CUSTOMER C INNER JOIN ORDERS O ON C.CustID = O.CustID WHERE Qty = 1;
SELECT Name, Qty FROM CUSTOMER JOIN ORDERS ON CustID = CustID;
SELECT Name, Qty FROM CUSTOMER JOIN ORDERS ON CUSTOMER.CustID = ORDERS.CustID ORDER BY Qty DESC, Name;
SELECT Name FROM CUSTOMER JOIN ORDERS;
SELECT Name FROM CUSTOMER C JOIN ORDERS O WHERE C.CustID = O.CustID;
SELECT Name FROM CUSTOMER C, ORDERS O ON C.CustID = O.CustID;
SELECT Name FROM CUSTOMER C JOIN ORDERS O ON;
SELECT Name FROM CUSTOMER C JOIN ON C.CustID = O.CustID;
SELECT Name FROM CUSTOMER C JOIN ORDERS O ON COUNT(*) > 1;
SELECT Nam FROM CUSTOMER C JOIN ORDERS O ON C.Cust = O.CustID WHERE Q > 1;
SELECT Name FROM CUSTOMER C JOIN ORDERS O ON C.Cust = O.CustID WHERE Q > 1;
SELECT * FROM CUSTOMER NATURAL JOIN ORDERS;
SELECT * FROM ORDERS NATURAL JOIN CUSTOMER;
SELECT * FROM ORDERS NATURAL JOIN PRODUCT ORDER BY OrderNo;
SELECT CustID, Name FROM CUSTOMER NATURAL JOIN ORDERS;
SELECT CUSTOMER.CustID, ORDERS.CustID FROM CUSTOMER NATURAL JOIN ORDERS;
SELECT COUNT(*) FROM CUSTOMER NATURAL JOIN PRODUCT;
SELECT COUNT(*) FROM CUSTOMER NATURAL JOIN ORDERS;
SELECT Name FROM CUSTOMER NATURAL JOIN ORDERS ON CUSTOMER.CustID = ORDERS.CustID;
SELECT Name FROM CUSTOMER NATURAL ORDERS;
SELECT Name FROM CUSTOMER NATURAL JOIN;
SELECT Name FROM CUSTOMER NATURAL JOIN ORDERS WHERE Qty > 1;
SELECT Name, SUM(Qty) FROM CUSTOMER NATURAL JOIN ORDERS GROUP BY Name;
SELECT CustID, Name, SUM(Qty) FROM CUSTOMER NATURAL JOIN ORDERS GROUP BY CustID;
SELECT C.CustID, Name, COUNT(*) FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID GROUP BY C.CustID;
SELECT C.CustID, Name, COUNT(*) FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID GROUP BY O.CustID;
SELECT C.CustID, COUNT(*) FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID GROUP BY CustID;
SELECT Name, COUNT(*) FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID GROUP BY CustID;
SELECT C.CustID, Name FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID ORDER BY CustID;
SELECT Name FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID ORDER BY CustID;
SELECT Name, OrderNo, COUNT(*) FROM CUSTOMER NATURAL JOIN ORDERS GROUP BY Name;
SELECT City, COUNT(*) FROM CUSTOMER NATURAL JOIN ORDERS GROUP BY City HAVING COUNT(*) > 1;
SELECT PName, SUM(Qty), SUM(Qty * Price) AS Sales FROM PRODUCT NATURAL JOIN ORDERS GROUP BY PName ORDER BY Sales DESC;
SELECT PCode, PName, SUM(Qty) FROM PRODUCT NATURAL JOIN ORDERS GROUP BY PCode ORDER BY PCode;
SELECT Category, SUM(Price * Qty) FROM PRODUCT P, ORDERS O WHERE P.PCode = O.PCode GROUP BY Category HAVING SUM(Qty) > 1;
SELECT Category, AVG(Qty) FROM PRODUCT P JOIN ORDERS O ON P.PCode = O.PCode GROUP BY Category ORDER BY AVG(Qty), Category;
SELECT SUM(Price * Qty) FROM PRODUCT NATURAL JOIN ORDERS;
SELECT SUM(Price * Qty) AS Bill FROM PRODUCT NATURAL JOIN ORDERS WHERE CustID = 'C101';
SELECT DISTINCT Name FROM CUSTOMER NATURAL JOIN ORDERS;
SELECT DISTINCT Name FROM CUSTOMER NATURAL JOIN ORDERS ORDER BY OrderNo;
SELECT PName, OrderNo FROM PRODUCT, ORDERS WHERE PRODUCT.PCode = ORDERS.PCode AND Price > 1000 AND ODate < '2026-11-10';
SELECT PName, OrderNo FROM PRODUCT, ORDERS WHERE PRODUCT.PCode = ORDERS.PCode AND (Qty = 3 OR Price < 500);
SELECT PName FROM PRODUCT, ORDERS WHERE PRODUCT.PCode = ORDERS.PCode AND ODate = '5 November';
SELECT Name FROM CUSTOMER, ORDER WHERE CUSTOMER.CustID = ORDER.CustID;
SELECT Name FROM CUSTOMER, ORDRS;
SELECT Name FROM CUSTOMERS, ORDERS WHERE Qty > 1;
SELECT Name FROM CUSTOMER ORDERS;
SELECT Name FROM CUSTOMER, WHERE Qty > 1;
SELECT Name FROM CUSTOMER, CUSTOMER;
SELECT A.Name, B.Name FROM CUSTOMER A, CUSTOMER B WHERE A.City = B.City AND A.CustID < B.CustID;
SELECT Name FROM CUSTOMER C, PRODUCT C;
SELECT Name, PName FROM CUSTOMER, ORDERS, PRODUCT;
SELECT Name FROM CUSTOMER LEFT JOIN ORDERS ON CUSTOMER.CustID = ORDERS.CustID;
SELECT Name FROM CUSTOMER JOIN ORDERS USING (CustID);
SELECT Name FROM CUSTOMER WHERE CustID IN (SELECT CustID FROM ORDERS);
SELECT Name FROM CUSTOMER LIMIT 1;
SELECT C.Name FROM CUSTOMER C WHERE C.City = 'Pune' ORDER BY C.Name;
SELECT P.PName AS Item, P.Price Cost FROM PRODUCT P ORDER BY Cost;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category ORDER BY Size;
SELECT Category, COUNT(PCode) N FROM PRODUCT GROUP BY Category HAVING N > 1 ORDER BY N;
SELECT Category, SUM(Price) + COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT Category, Price + COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT MIN(Price), MAX(Price) FROM PRODUCT WHERE Size = 'L' OR Size = 'M';
SELECT PName AS N, MAX(Price) FROM PRODUCT GROUP BY N ORDER BY MAX(Price) DESC;
SELECT COUNT(*), CustID FROM ORDERS WHERE Qty >= 1 GROUP BY CustID HAVING CustID IS NULL;
SELECT COUNT;
SELECT Category, COUNT(*), FROM PRODUCT GROUP BY Category;
SELECT Category COUNT(*) FROM PRODUCT GROUP BY Category;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category, ;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category HAVING COUNT(Cost) > 1;
SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category HAVING WHERE COUNT(*) > 1;
'''


def statements(text):
    return [s.strip() + ';' for s in re.sub(r'^\s*\n', '', text, flags=re.M).split(';\n') if s.strip()]


def from_pages():
    out = []
    for f, t in [('book', MD)] + [(p.name, p.read_text(encoding='utf-8')) for p in sorted(D.glob('*.md'))]:
        for m in re.finditer(r'^ *```sql[^\n]*\n(.*?)^ *```', t, re.S | re.M):
            code = re.sub(r'^ {4}', '', m[1], flags=re.M).strip()
            if re.match(r'SELECT\b', code) and code.count(';') == 1 and re.search(r'FROM (CUSTOMER|PRODUCT|ORDERS)\b', code):
                out.append(code)
        out += [m[1] for m in re.finditer(r'`(SELECT [^`…]*;)`', t) if re.search(r'FROM (CUSTOMER|PRODUCT|ORDERS)\b', m[1])]
    return out


qs = list(dict.fromkeys(from_pages() + statements(MORE)))
data = json.loads((ROOT / 'tools' / 'ch11_store.json').read_text(encoding='utf-8'))
with Server() as srv:
    srv.fresh()
    mysql = []
    for q in qs:
        kind, out = srv.go_on(q)
        mysql.append([kind, '\n'.join(out)])
JS = ROOT / 'book' / 'assets' / 'javascripts'
with tempfile.TemporaryDirectory() as t:
    (Path(t) / 'q.json').write_text(json.dumps([data, qs]), encoding='utf-8')
    (Path(t) / 'run.js').write_text('''const [,, js, f] = process.argv; const fs = require("fs");
require(js + "/sqljs/sql-wasm.js")({ locateFile: n => js + "/sqljs/" + n }).then(SQL => {
  const [data, qs] = JSON.parse(fs.readFileSync(f, "utf8")); const ask = require(js + "/ch11-select.js").open(SQL, data, 12);
  console.log(JSON.stringify(qs.map(ask))); });''', encoding='utf-8')
    p = subprocess.run(['node', str(Path(t) / 'run.js'), JS.as_posix(), str(Path(t) / 'q.json')], capture_output=True, text=True, encoding='utf-8')
    assert p.returncode == 0, p.stderr
    mine = json.loads(p.stdout)
same = err = need = bad = 0
for q, (kind, text), m in zip(qs, mysql, mine):
    text = re.sub(r', \d+ warnings?', '', text)
    if m['kind'] == 'need':
        need += 1
        print('NEEDS MYSQL', repr(q), '|', m['text'][:80])
        continue
    a, b = text, m['text']
    if kind == 'output' and m['kind'] == 'result' and not m['ordered']:
        a, b = sorted(a.split('\n')), sorted(b.split('\n'))
    if a == b and (kind == 'error') == (m['kind'] == 'error'):
        same += kind == 'output'
        err += kind == 'error'
    else:
        bad += 1
        print('DIFFERENT', repr(q), '\n  MySQL:', text, '\n  page: ', m['kind'], m['text'])
print(f'{len(qs)} queries: {same} the same result, {err} the same error, {need} "for this you need MySQL", {bad} different')
raise SystemExit(bool(bad))
