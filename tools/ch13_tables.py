"""Chapter 13 online: the tables of the questions and of the report-file programs (30 Dec 2026), and how a program is put
together from its middle part. Imported, never run."""
from ch13_common import P, ROOT, box, ok

SQL = ROOT / 'book' / 'assets' / 'sql'
# database, user, password, table, columns (name, type), rows
T = {
    'LIGHTHOUSE': ('COASTS', 'root', 'waves', [('LNo', 'INT'), ('LName', 'VARCHAR(15)'), ('Coast', 'VARCHAR(8)'), ('Height', 'INT')],
                   [(1, 'White Rock', 'West', 32), (2, 'Long Point', 'East', 47), (3, 'Palm Bay', 'East', 28), (4, 'Red Cliff', 'West', 55)]),
    'TRIP': ('METRO', 'root', 'Rail26', [('TripNo', 'INT'), ('Line', 'VARCHAR(8)'), ('Minutes', 'INT'), ('Delay', 'INT')],
             [(11, 'Blue', 42, 0), (12, 'Blue', 55, 13), (13, 'Green', 31, 6), (14, 'Red', 38, 2)]),
    'CAMERA': ('STUDIO', 'admin', 'Lens50', [('CamID', 'INT'), ('Model', 'VARCHAR(12)'), ('Price', 'INT'), ('Stock', 'INT')],
               [(301, 'Snap 2', 8500, 14), (302, 'Zoom X', 15500, 4), (303, 'Pocket', 6200, 21)]),
    'COURSE': ('ACADEMY', 'root', 'study', [('CNo', 'INT'), ('CName', 'VARCHAR(12)'), ('Fee', 'INT'), ('Seats', 'INT')],
               [(1, 'Pottery', 1800, 12), (2, 'Guitar', 2400, 8), (3, 'Origami', 900, 20)]),
    'FLIGHT': ('AIRPORT', 'tower', 'Sky2026', [('FNo', 'CHAR(4)'), ('Dest', 'VARCHAR(10)'), ('Gate', 'CHAR(2)'), ('Status', 'VARCHAR(10)')],
               [('F101', 'Goa', 'A1', 'On time'), ('F102', 'Leh', 'B4', 'On time'), ('F103', 'Pune', 'B4', 'On time'), ('F104', 'Kochi', 'C2', 'Boarding')]),
    'COUPON': ('OFFERS', 'root', 'save', [('CCode', 'CHAR(5)'), ('Shop', 'VARCHAR(12)'), ('Worth', 'INT'), ('Expiry', 'DATE')],
               [('BK100', 'Book House', 100, '2026-08-31'), ('FR050', 'Fruit Bowl', 50, '2026-12-31'), ('SH200', 'Shoe Tree', 200, '2026-09-15')]),
    'PUPPY': ('SHELTER', 'root', 'woof', [('TagNo', 'INT'), ('PetName', 'VARCHAR(10)'), ('Breed', 'VARCHAR(12)'), ('Age', 'INT')],
              [(71, 'Bruno', 'Beagle', 2), (72, 'Coco', 'Pug', 1), (73, 'Simba', 'Labrador', 3)]),
    'STAMP': ('ALBUMS', 'admin', 'Post1', [('StampNo', 'INT'), ('Country', 'VARCHAR(10)'), ('SYear', 'INT'), ('Worth', 'FLOAT')],
              [(1, 'Japan', 1964, 120.5), (2, 'Kenya', 1978, 45)]),
    'CONCERT': ('TOWNHALL', 'root', 'music', [('CNo', 'INT'), ('Artist', 'VARCHAR(12)'), ('CDate', 'DATE'), ('Tickets', 'INT')],
                [(1, 'Grace', '2027-01-16', 250), (2, 'Oscar', '2027-02-06', 180)]),
    'RUNNER': ('MARATHON', 'coach', 'Run42', [('RunNo', 'INT'), ('RName', 'VARCHAR(10)'), ('Town', 'VARCHAR(10)'), ('Minutes', 'FLOAT')],
               [(5, 'Heidi', 'Agra', 58.5), (6, 'Ivan', 'Surat', 63.2), (7, 'Judy', 'Agra', 49.75)]),
    'BIRD': ('GARDEN', 'root', 'your_password', [('BNo', 'INT'), ('BName', 'VARCHAR(12)'), ('Seen', 'INT')],
             [(1, 'Myna', 9), (2, 'Parrot', 4), (3, 'Owl', 1), (4, 'Koel', 6)]),
    'NOVEL': ('READERS', 'root', 'your_password', [('NovelNo', 'INT'), ('Title', 'VARCHAR(20)'), ('Author', 'VARCHAR(10)'), ('Copies', 'INT')],
              [(1, 'The Silent Hill', 'Frank', 3), (2, 'Hill of Stars', 'Grace', 1), (3, 'A Boat for Two', 'Heidi', 4), (4, 'Monsoon Letters', 'Grace', 2)]),
    'DONOR': ('BLOODBANK', 'root', 'your_password', [('DonorNo', 'INT'), ('DName', 'VARCHAR(10)'), ('BGroup', 'VARCHAR(3)'), ('Phone', 'CHAR(10)')],
              [(1, 'Alice', 'A+', '9000000201'), (2, 'Bob', 'O-', '9000000202'), (3, 'Carol', 'B+', '9000000203')]),
    'METER': ('POWER', 'root', 'your_password', [('MeterNo', 'INT'), ('Owner', 'VARCHAR(10)'), ('Reading', 'INT')],
              [(501, 'Dave', 1240), (502, 'Judy', 980), (503, 'Oscar', 2115)]),
    'BOOKING': ('THEATRE', 'root', 'your_password', [('BookNo', 'INT'), ('Guest', 'VARCHAR(10)'), ('Seats', 'INT'), ('ShowDate', 'DATE')],
                [(21, 'Ivan', 2, '2027-01-09'), (22, 'Heidi', 4, '2027-01-09'), (23, 'Frank', 1, '2027-01-10')]),
}
WORD = {'INT': 'integer', 'VARCHAR': 'string', 'CHAR': 'string', 'DATE': 'date', 'FLOAT': 'float'}


def columns(t):
    c = [f'`{n}` ({WORD[y.split("(")[0]]})' for n, y in T[t][3]]
    return ', '.join(c[:-1]) + ' and ' + c[-1]


def script(t):
    db, _, _, cols, rows = T[t]
    q = lambda v: "'" + v + "'" if isinstance(v, str) else str(v)
    return (f'-- The table {t} in the database {db}. All names and numbers are invented.\nDROP DATABASE IF EXISTS {db};\nCREATE DATABASE {db};\nUSE {db};\n'
            f'CREATE TABLE {t} (\n' + ',\n'.join(f'  {n} {y}' + (' PRIMARY KEY' if i == 0 else '') for i, (n, y) in enumerate(cols)) + ');\n'
            f'INSERT INTO {t} VALUES\n' + ',\n'.join('  (' + ', '.join(map(q, r)) + ')' for r in rows) + ';\n')


def load(srv, t):
    kind, out = srv.go_on(script(t))
    ok(kind == 'output', (t, out))


def table_now(srv, t):
    kind, out = srv.go_on(f'SELECT * FROM {T[t][0]}.{t};', False)
    ok(kind == 'output', out)
    return box(out)


def file(t):
    """The file that makes the table, for the student, and the link to it from a page in questions/ or in the chapter"""
    name = f'{t.lower()}.sql'
    (SQL / name).write_text(script(t), encoding='utf-8', newline='\n')
    return name


def whole(t, body, fn='', head=''):
    """The program round its middle part. fn: the same as a function, with its call at the end"""
    db, user, pw = T[t][:3]
    b = (f'con = mysql.connector.connect(host="localhost",\n    user="{user}", password="{pw}",\n    database="{db}")\ncur = con.cursor()\n' + body + '\ncon.close()')
    if fn:
        b = f'def {fn}():\n' + '\n'.join('    ' + l if l else l for l in b.split('\n')) + f'\n\n{fn}()'
        return (head + '\n' if head else '') + 'import mysql.connector\n\n' + b
    return (head + '\n' if head else '') + 'import mysql.connector\n' + b


def rows_of(t):
    return P.tables()[T[t][0].lower(), t.lower()]
