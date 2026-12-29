"""Chapter 11 online: "Try a SELECT query" compared with MySQL (29 Dec 2026; O11-6: about 150 queries).
Every SELECT on the store's tables in the printed chapter and on the online pages, and the list below, is run in MySQL and in the
page's own program (book/assets/javascripts/ch11-select.js, with sql.js, by node). The answers must be the same, to the letter; without ORDER BY the
order of the rows may differ, because MySQL promises none. Errors must be the same message, or the page must say "for this you need MySQL".
Run:  py -3.12 -X utf8 tools/ch11_select_test.py   (from the repository folder)."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

from ch11_common import D, MD, ROOT, Server

MORE = r'''
select pname, price from product;
SELECT Price-50 FROM PRODUCT;
SELECT Price - 50, Price + 0.5, Price * 1.1, Price * 1.25 FROM PRODUCT;
SELECT Price / 7, Price % 7, Price / 2 / 5 FROM PRODUCT;
SELECT Price / 2 * 3 AS A, (Price + 1) / 4 B, -Price C FROM PRODUCT;
SELECT PName "Product", Price 'The Price' FROM PRODUCT;
SELECT *, Price * 2 AS Pair FROM PRODUCT;
SELECT PRODUCT.PName, product.Price FROM PRODUCT;
SELECT `PName` FROM `PRODUCT`;
SELECT 'Hello', PName FROM PRODUCT;
SELECT 2 + 3;
SELECT 7 / 2, 7 % 2, 10 * 1.5;
SELECT Qty * 100 + 1 FROM ORDERS;
SELECT Price > 1000 AS Dear FROM PRODUCT;
SELECT Email IS NULL AS Missing, Name FROM CUSTOMER;
SELECT CustID, Qty FROM ORDERS WHERE CustID IS NULL;
SELECT Qty FROM ORDERS WHERE Qty > 2;
SELECT Size FROM PRODUCT WHERE PCode = 'p203';
SELECT Name FROM CUSTOMER WHERE City = "Pune";
SELECT Name FROM CUSTOMER WHERE Name = 'ALICE' AND City LIKE '%UNE';
SELECT Name FROM CUSTOMER WHERE Name > 'Bob';
SELECT Name FROM CUSTOMER WHERE Name >= 'bob' AND Name < 'D';
SELECT Name FROM CUSTOMER WHERE Phone = 9000000101;
SELECT PName FROM PRODUCT WHERE Price = '499';
SELECT PName FROM PRODUCT WHERE Price IN ('499', 699);
SELECT PName FROM PRODUCT WHERE 1000 < Price;
SELECT PName FROM PRODUCT WHERE Price * 2 > 3000;
SELECT PName FROM PRODUCT WHERE Price / 2 = 249.5;
SELECT PName FROM PRODUCT WHERE Price BETWEEN 1499 AND 699;
SELECT PName FROM PRODUCT WHERE Price NOT BETWEEN 699 AND 1499 AND Size = 'L';
SELECT PName FROM PRODUCT WHERE PName BETWEEN 'P' AND 'Pp';
SELECT PName FROM PRODUCT WHERE PName LIKE '%t';
SELECT PName FROM PRODUCT WHERE PName LIKE '%T-SHIRT';
SELECT PName FROM PRODUCT WHERE PName NOT LIKE '%s%';
SELECT PName FROM PRODUCT WHERE PName LIKE 'P\%';
SELECT PName FROM PRODUCT WHERE PName = 'P%';
SELECT PName FROM PRODUCT WHERE Price LIKE '%99';
SELECT PName FROM PRODUCT WHERE Price LIKE '_99';
SELECT OrderNo FROM ORDERS WHERE ODate LIKE '2026-11-0%';
SELECT OrderNo FROM ORDERS WHERE ODate = '2026-11-5';
SELECT OrderNo FROM ORDERS WHERE ODate = '05-11-2026';
SELECT OrderNo FROM ORDERS WHERE ODate > '2026-11-31';
SELECT OrderNo FROM ORDERS WHERE ODate IN ('2026-11-02', '2026-11-20');
SELECT OrderNo FROM ORDERS WHERE CustID <> 'C101' OR CustID IS NULL;
SELECT OrderNo FROM ORDERS WHERE NOT CustID = 'C101';
SELECT OrderNo FROM ORDERS WHERE CustID NOT IN ('C101', NULL);
SELECT OrderNo FROM ORDERS WHERE CustID IN ('C101', NULL);
SELECT Name FROM CUSTOMER WHERE Email = NULL;
SELECT Name FROM CUSTOMER WHERE Email <> NULL;
SELECT Name FROM CUSTOMER WHERE NOT Email IS NULL;
SELECT Name FROM CUSTOMER WHERE Email LIKE '%';
SELECT PName FROM PRODUCT WHERE Category = 'Jeans' OR Category = 'Jacket' AND Size = 'M';
SELECT PName FROM PRODUCT WHERE NOT Category = 'Jeans' AND NOT Size = 'L';
SELECT PName FROM PRODUCT WHERE NOT (Category = 'Jeans' OR Size = 'L');
SELECT PName FROM PRODUCT ORDER BY PName;
SELECT PName, Price FROM PRODUCT ORDER BY Price DESC, PName;
SELECT PName, Price * 3 AS T FROM PRODUCT ORDER BY T DESC;
SELECT PName, Price FROM PRODUCT ORDER BY 2 DESC;
SELECT PName FROM PRODUCT ORDER BY Price;
SELECT Email, Name, CustID FROM CUSTOMER ORDER BY Email DESC, CustID;
SELECT DISTINCT Size FROM PRODUCT ORDER BY Size DESC;
SELECT DISTINCT Price FROM PRODUCT ORDER BY Price;
SELECT DISTINCT City FROM CUSTOMER WHERE Name = 'Alice' ORDER BY City;
SELECT DISTINCT Qty, CustID FROM ORDERS ORDER BY Qty, CustID;
SELECT DISTINCT Category FROM PRODUCT ORDER BY Price;
SELECT DISTINCT CustID FROM ORDERS;
SELECT PName -- the name
FROM PRODUCT;
SELECT * FROM PRODUCT WHERE PName = 'x';
SELECT * FORM PRODUCT;
SELECT * PRODUCT;
SELECT PName Price Size FROM PRODUCT;
SELECT PName, FROM PRODUCT;
SELECT Price, * FROM PRODUCT;
SELECT FROM PRODUCT;
SELECT * FROM;
SELECT * FROM PRODUCT WHERE;
SELECT * FROM PRODUCT WHERE Price => 500;
SELECT * FROM PRODUCT WHERE Price =< 500;
SELECT * FROM PRODUCT WHERE Price == 500;
SELECT * FROM PRODUCT WHERE Price > 500 AND;
SELECT * FROM PRODUCT WHERE Price BETWEEN 500, 900;
SELECT * FROM PRODUCT WHERE Price BETWEEN 500 TO 900;
SELECT * FROM PRODUCT WHERE Size IN 'L', 'M';
SELECT * FROM PRODUCT WHERE Size IN ();
SELECT * FROM PRODUCT WHERE (Size = 'L';
SELECT * FROM PRODUCT WHERE Size = 'L' ORDER Price;
SELECT * FROM PRODUCT ORDER BY;
SELECT * FROM PRODUCT ORDER BY Price WHERE Size = 'M';
SELECT * FROM PRODUCT WHERE Price < 700 WHERE Size = 'M';
SELECT * FROM PRODUCT WHERE Size IS 'L';
SELECT * FROM PRODUCT WHERE Size LIKE;
SELEC * FROM PRODUCT;
SELECT DISTINCT FROM PRODUCT;
SELECT PName DISTINCT FROM PRODUCT;
SELECT PName AS FROM PRODUCT;
SELECT PName AS Order FROM PRODUCT;
SELECT PName
FROM PRODUCT
WHERE Price > > 5;
SELECT * FROM PRODUCTS;
SELECT PNam FROM PRODUCT;
SELECT PName FROM PRODUCT WHERE Pric > 5;
SELECT PName FROM PRODUCT WHERE Category = Jeans;
SELECT PName, Price * 2 AS Pair FROM PRODUCT WHERE Pair > 2000;
SELECT PName FROM PRODUCT ORDER BY Cost;
SELECT PName, Price;
SELECT *;
SELECT Name FROM PRODUCT WHERE Price > 5;
SELECT CUSTOMER.Name FROM PRODUCT;
SELECT Qty FROM ORDERS ORDER BY OrderNo;
SELECT City, Email FROM CUSTOMER WHERE City = 'Delhi';
SELECT CustID FROM ORDERS WHERE OrderNo = 5005;
SELECT Price * 10 / 100 FROM PRODUCT WHERE Price = 499;
SELECT Price - Price * 10 / 100 AS 'Sale Price' FROM PRODUCT;
SELECT PName FROM PRODUCT WHERE Price IS NOT NULL AND Size <> 'XL' ORDER BY PName DESC;
SELECT COUNT(*) FROM PRODUCT;
SELECT Name FROM CUSTOMER LIMIT 2;
SELECT Name, OrderNo FROM CUSTOMER, ORDERS;
SELECT UPPER(Name) FROM CUSTOMER;
SELECT Category FROM PRODUCT GROUP BY Category;
'''


def statements(text):
    return [s.strip() + ';' for s in re.sub(r'^\s*\n', '', text, flags=re.M).split(';\n') if s.strip()]


def from_pages():
    out = []
    for f, t in [('book', MD)] + [(p.name, p.read_text(encoding='utf-8')) for p in sorted(D.glob('more-*.md'))]:
        for m in re.finditer(r'^ *```sql[^\n]*\n(.*?)^ *```', t, re.S | re.M):
            code = re.sub(r'^ {4}', '', m[1], flags=re.M).strip()
            if re.match(r'SELECT\b', code) and code.count(';') == 1 and re.search(r'FROM (CUSTOMER|PRODUCT|ORDERS)\b', code):
                out.append(code)
        for m in re.finditer(r'`(SELECT [^`…]*;)`', t):
            out.append(m[1])
    return out


qs = list(dict.fromkeys(from_pages() + [s[:-1] if s.endswith(';;') else s for s in statements(MORE)]))
with Server() as srv:
    srv.fresh()
    data = {}
    from store_data_v2 import Store
    for n in ('CUSTOMER', 'PRODUCT', 'ORDERS'):
        num = {'PRODUCT': [4], 'ORDERS': [0, 3]}.get(n, [])
        data[n] = [[int(v) if i in num else v for i, v in enumerate(r)] for r in Store().rows(n)]
    mysql = []
    for q in qs:
        kind, out = srv.go_on(q)
        mysql.append([kind, '\n'.join(out)])
JS = ROOT / 'book' / 'assets' / 'javascripts'
(ROOT / 'tools' / 'ch11_store.json').write_text(json.dumps(data), encoding='utf-8', newline='\n')
with tempfile.TemporaryDirectory() as t:
    (Path(t) / 'q.json').write_text(json.dumps([data, qs]), encoding='utf-8')
    (Path(t) / 'run.js').write_text('''const [,, js, f] = process.argv; const fs = require("fs");
require(js + "/sqljs/sql-wasm.js")({ locateFile: n => js + "/sqljs/" + n }).then(SQL => {
  const [data, qs] = JSON.parse(fs.readFileSync(f, "utf8")); const ask = require(js + "/ch11-select.js").open(SQL, data);
  console.log(JSON.stringify(qs.map(ask))); });''', encoding='utf-8')
    p = subprocess.run(['node', str(Path(t) / 'run.js'), JS.as_posix(), str(Path(t) / 'q.json')], capture_output=True, text=True, encoding='utf-8')
    assert p.returncode == 0, p.stderr
    mine = json.loads(p.stdout)
same = err = need = bad = 0
for q, (kind, text), m in zip(qs, mysql, mine):
    text = re.sub(r', \d+ warnings?', '', text)
    if m['kind'] == 'need':
        need += 1
        print('NEEDS MYSQL', repr(q), '|', m['text'][:70])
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
