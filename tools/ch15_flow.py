"""Chapter 15 online: the flowcharts of the worked project, invoice.py (P15-1, approved by Anurag on 31 Dec 2026:
"P15-1, P15-3 and P15-5 approved as recommended, make Chapter 15 v4").

The program is read from the newest Chapter 15 (never typed again). Its four parts are drawn by hand with algo_lib,
as Chapter 14 drew the bill-split app, because each has a `try` or a bare `return` that the automatic builders do not
draw: the menu loop, add_line(), lines_of() and invoice(). Each box says what the line of the program does; a
`try` that may fail is a decision ("a whole number?"), its `except` block the No branch.

Every chart is checked: algo_lib's check() (one Start, one End, every box reachable, every decision with Yes and No),
no crossing arrows, and a WALK: the chart is run box by box on the book's Orders.csv (or with no file at all) with
typed inputs, and what it prints and the file it leaves must be what the printed program prints and leaves, run by
Python 3.12. The pictures go to book/assets/images/ch15/ (marked by tools/mark_site_pictures.py afterwards).
Run from the repository root:  py -3.12 -X utf8 tools/ch15_flow.py   (ch15_project.py reads the pictures)."""
import ast
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ch14_flow import feeder, walk  # noqa: E402
from algo_lib import Algo, Edge, Node  # noqa: E402

ROOT = HERE.parent
CH = ROOT.parents[1] / '01-chapters' / 'ch15-project-guide'
MD = max(CH.glob('ch15-project-guide-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name)[1]))
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch15'
FAILS = []
CHECKS = [0]


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


SRC_MD = MD.read_text(encoding='utf-8')
SRC = re.search(r'```python \{[^}]*label=invoice\.py\}\n(.*?)```', SRC_MD, re.S)[1]
ORDERS = re.search(r'```file \{name=Orders\.csv\}\n(.*?)```', SRC_MD, re.S)[1]


def defs_part(src):
    """The program without its menu loop: the import, the two names and the three functions."""
    tree = ast.parse(src)
    keep = [n for n in tree.body if not isinstance(n, ast.While)]
    return ast.unparse(ast.Module(keep, []))


def whole(s):
    """Would int() take it? The question the try of add_line() asks."""
    try:
        int(s)
        return True
    except ValueError:
        return False


# ---------------------------------------------------------------- the menu loop
YT, YL, YD, YA, YR = 2.60, 2.22, 1.74, 1.07, 0.60
DS, AS = (1.25, 0.56), (1.20, 0.44)


def menu():
    nodes = [
        Node(1, 'start', 'Start', (0.55, YT), next=2),
        Node(2, 'output', 'print the menu', (1.85, YT), show='"1 Add a line  2 Invoice  3 Exit"', next=3,
             size=(1.25, 0.46)),
        Node(3, 'input', 'choice = input(\n"Choice: ")', (3.45, YT), reads=['choice'], next=4, size=(1.55, 0.50)),
        Node(4, 'decision', 'choice == "1"?', (0.75, YD), test='choice == "1"', yes=5, no=6, size=DS),
        Node(5, 'process', 'add_line()', (0.75, YA), do='add_line()', next=2, size=AS),
        Node(6, 'decision', 'choice == "2"?', (2.20, YD), test='choice == "2"', yes=7, no=8, size=DS),
        Node(7, 'process', 'invoice()', (2.20, YA), do='invoice()', next=2, size=AS),
        Node(8, 'decision', 'choice == "3"?', (4.75, YD), test='choice == "3"', yes=10, no=9, size=DS),
        Node(9, 'output', 'print("Choose\n1 to 3")', (4.75, YA), show='"Choose 1 to 3"', next=2, size=AS),
        Node(10, 'stop', 'End\n(break)', (4.75, YT), size=(0.95, 0.46)),
    ]
    edges = [
        Edge(1, 2), Edge(2, 3),
        Edge(3, 4, out='bottom', into='top', via=[(3.45, YL), (0.75, YL)]),
        Edge(4, 5, 'Yes', out='bottom', into='top'), Edge(4, 6, 'No', out='right', into='left'),
        Edge(6, 7, 'Yes', out='bottom', into='top'), Edge(6, 8, 'No', out='right', into='left'),
        Edge(8, 9, 'No', out='bottom', into='top'),
        Edge(8, 10, 'Yes', out='top', into='bottom'),
        Edge(9, 2, out='bottom', into='top', via=[(4.75, YR), (0.08, YR), (0.08, 2.97), (1.85, 2.97)]),
        Edge(5, (0.75, YR), out='bottom', goes_to=2),
        Edge(7, (2.20, YR), out='bottom', goes_to=2),
    ]
    return Algo('c15-flow-menu', 'The menu loop of invoice.py', nodes, edges)


# ---------------------------------------------------------------- add_line()
def add_line():
    M, R, F = 1.60, 3.75, 5.05
    D, B = (1.55, 0.66), (1.75, 0.46)
    nodes = [
        Node(1, 'start', 'def add_line():', (M, 6.55), next=2, size=(1.35, 0.34)),
        Node(2, 'input', 'Input order,\nitem, category', (M, 5.95), reads=['order', 'item', 'category'], next=3,
             size=B),
        Node(3, 'process', 'category =\ncategory.title()', (M, 5.30), do='category = category.title()', next=4,
             size=B),
        Node(4, 'decision', 'category\nin GST?', (M, 4.55), test='category in GST', yes=6, no=5, size=D),
        Node(5, 'output', 'print("Category must\nbe one of", list(GST))', (R, 4.55),
             show='"Category must be one of " + str(list(GST))', next=13, size=(1.95, 0.50)),
        Node(6, 'input', 'try: input qty', (M, 3.80), reads=['qty'], next=7, size=B),
        Node(7, 'decision', 'qty a whole\nnumber?', (M, 3.10), test='whole(qty)', yes=8, no=11, size=D),
        Node(8, 'input', 'input price', (M, 2.40), reads=['price'], next=9, size=B),
        Node(9, 'decision', 'price a whole\nnumber?', (M, 1.70), test='whole(price)', yes=10, no=11, size=D),
        Node(10, 'process', 'with open(FILE, "a"):\nwrite the row [order, item,\ncategory, qty, price]', (M, 0.95),
             do='with open(FILE, "a", newline="") as f:\n'
                '    csv.writer(f).writerow([order, item, category, int(qty), int(price)])', next=12,
             size=(2.05, 0.62)),
        Node(11, 'output', 'except ValueError:\nprint("Quantity and price\nmust be whole numbers")', (R, 1.70),
             show='"Quantity and price must be whole numbers"', next=13, size=(1.95, 0.62)),
        Node(12, 'output', 'print("Added to\norder", order)', (M, 0.20), show='"Added to order " + str(order)',
             next=13, size=B),
        Node(13, 'stop', 'End (return)', (M, -0.45), size=(1.25, 0.40)),
    ]
    edges = [
        Edge(1, 2), Edge(2, 3), Edge(3, 4),
        Edge(4, 6, 'Yes', out='bottom', into='top'),
        Edge(4, 5, 'No', out='right', into='left'),
        Edge(6, 7), Edge(7, 8, 'Yes', out='bottom', into='top'),
        Edge(7, 11, 'No', out='right', into='top', via=[(R, 3.10)]),
        Edge(8, 9), Edge(9, 10, 'Yes', out='bottom', into='top'),
        Edge(9, 11, 'No', out='right', into='left'),
        Edge(10, 12), Edge(12, 13),
        Edge(5, 13, out='right', into='right', via=[(F, 4.55), (F, -0.45)]),
        Edge(11, (F, 1.70), out='right', goes_to=13),
    ]
    return Algo('c15-flow-add-line', 'add_line()', nodes, edges)


# ---------------------------------------------------------------- lines_of(order)
def lines_of():
    M, R, F, L = 1.60, 3.55, 5.00, 0.20
    D, B = (1.50, 0.62), (1.70, 0.44)
    nodes = [
        Node(1, 'start', 'def lines_of(order):', (M, 6.60), next=2, size=(1.60, 0.34)),
        Node(2, 'process', 'rows = []', (M, 6.05), do='rows = []', next=3, size=B),
        Node(3, 'decision', 'try: does FILE\nopen?', (M, 5.35), test='os.path.exists(FILE)', yes=4, no=11, size=D),
        Node(4, 'process', 'f = open(FILE)', (M, 4.65), do='f = open(FILE, newline="")', next=5, size=B),
        Node(5, 'process', 'Take the rows\nof csv.reader(f)', (M, 4.05), do='_s = list(csv.reader(f))\n_k = 0',
             next=6, size=B),
        Node(6, 'decision', 'A row\nleft?', (M, 3.35), test='_k < len(_s)', yes=7, no=10, size=D),
        Node(7, 'process', 'row = the\nnext row', (M, 2.65), do='row = _s[_k]\n_k = _k + 1', next=8, size=B),
        Node(8, 'decision', 'row[0] ==\norder?', (M, 1.95), test='row[0] == order', yes=9, no=6, size=D),
        Node(9, 'process', 'rows.append(row)', (M, 1.25), do='rows.append(row)', next=6, size=B),
        Node(10, 'process', 'f.close()', (R, 1.25), do='f.close()', next=12, size=(1.20, 0.40)),
        Node(11, 'output', 'except FileNotFoundError:\nprint("No orders yet")', (F, 5.35),
             show='"No orders yet"', next=12, size=(1.95, 0.50)),
        Node(12, 'output', 'Return rows', (M, 0.45), show='str(rows)', next=13, size=B),
        Node(13, 'stop', 'End', (M, -0.15)),
    ]
    edges = [
        Edge(1, 2), Edge(2, 3), Edge(3, 4, 'Yes', out='bottom', into='top'),
        Edge(3, 11, 'No', out='right', into='left'),
        Edge(4, 5), Edge(5, 6), Edge(6, 7, 'Yes', out='bottom', into='top'),
        Edge(6, 10, 'No', out='right', into='top', via=[(R, 3.35)]),
        Edge(7, 8), Edge(8, 9, 'Yes', out='bottom', into='top'),
        Edge(9, 6, out='left', into='left', via=[(L, 1.25), (L, 3.35)]),
        Edge(8, (L, 1.95), 'No', out='left', goes_to=6),
        Edge(11, 12, out='bottom', into='right', via=[(F, 0.45)]),
        Edge(10, (R, 0.45), out='bottom', goes_to=12),
        Edge(12, 13),
    ]
    return Algo('c15-flow-lines-of', 'lines_of(order)', nodes, edges)


# ---------------------------------------------------------------- invoice()
def invoice():
    M, R, F, L, X = 1.75, 3.95, 4.90, 0.15, 3.15
    D, B = (1.45, 0.60), (2.10, 0.46)
    ys = [9.30, 8.75, 8.15, 7.45]
    nodes = [
        Node(1, 'start', 'def invoice():', (M, ys[0]), next=2, size=(1.30, 0.34)),
        Node(2, 'input', 'Input order', (M, ys[1]), reads=['order'], next=3, size=B),
        Node(3, 'process', 'rows = lines_of(order)', (M, ys[2]), do='rows = lines_of(order)', next=4, size=B),
        Node(4, 'decision', 'len(rows)\n== 0?', (M, ys[3]), test='len(rows) == 0', yes=5, no=6, size=D),
        Node(5, 'output', 'print("No such\norder")', (R, ys[3]), show='"No such order"', next=21,
             size=(1.35, 0.46)),
        Node(6, 'output', 'print("Invoice for\norder", order)', (M, 6.75), show='"Invoice for order " + str(order)',
             next=7, size=B),
        Node(7, 'process', 'totals = {}', (M, 6.20), do='totals = {}', next=8, size=B),
        Node(8, 'process', 'Take the rows', (M, 5.70), do='_s = rows\n_k = 0', next=9, size=B),
        Node(9, 'decision', 'A row\nleft?', (M, 5.05), test='_k < len(_s)', yes=10, no=14, size=D),
        Node(10, 'process', 'no, item, category, qty,\nprice = the next row', (M, 4.40),
             do='no, item, category, qty, price = _s[_k]\n_k = _k + 1', next=11, size=B),
        Node(11, 'process', 'amount = qty × price', (M, 3.85), do='amount = int(qty) * int(price)', next=12,
             size=B),
        Node(12, 'output', 'print item, qty, "x",\nprice, "=", amount', (M, 3.30),
             show='" ".join(map(str, [" ", item, qty, "x", price, "=", amount]))', next=13, size=B),
        Node(13, 'process', 'totals[category] = totals.\nget(category, 0) + amount', (M, 2.70),
             do='totals[category] = totals.get(category, 0) + amount', next=9, size=B),
        Node(14, 'process', 'to_pay = 0', (M, 2.00), do='to_pay = 0', next=15, size=(1.10, 0.40)),
        Node(15, 'process', 'Take the categories\nof totals', (M, 1.40), do='_c = list(totals)\n_j = 0',
             next=16, size=(1.55, 0.46)),
        Node(16, 'decision', 'A category\nleft?', (M, 0.75), test='_j < len(_c)', yes=17, no=20, size=D),
        Node(17, 'process', 'category = the next;\ntax = totals[category]\n× GST[category] / 100',
             (M, 0.00), do='category = _c[_j]\n_j = _j + 1\ntax = totals[category] * GST[category] / 100',
             next=18, size=(1.75, 0.62)),
        Node(18, 'output', 'print category, its total,\n"+ GST", GST[category],\n"% =", round(tax, 2)',
             (M, -0.75),
             show='" ".join(map(str, [" ", category, totals[category], "+ GST", GST[category], "% =", '
                  'round(tax, 2)]))', next=19, size=(1.90, 0.62)),
        Node(19, 'process', 'to_pay = to_pay +\ntotals[category] + tax', (M, -1.50),
             do='to_pay = to_pay + totals[category] + tax', next=16, size=(1.75, 0.46)),
        Node(20, 'output', 'print("To pay:",\nround(to_pay, 2))', (R, 0.75),
             show='"To pay: " + str(round(to_pay, 2))', next=21, size=(1.45, 0.46)),
        Node(21, 'stop', 'End (return)', (R, -1.50), size=(1.25, 0.40)),
    ]
    edges = [
        Edge(1, 2), Edge(2, 3), Edge(3, 4),
        Edge(4, 5, 'Yes', out='right', into='left'),
        Edge(4, 6, 'No', out='bottom', into='top'),
        Edge(6, 7), Edge(7, 8), Edge(8, 9),
        Edge(9, 10, 'Yes', out='bottom', into='top'),
        Edge(9, 14, 'No', out='right', into='right', via=[(X, 5.05), (X, 2.00)]),
        Edge(10, 11), Edge(11, 12), Edge(12, 13),
        Edge(13, 9, out='left', into='left', via=[(L, 2.70), (L, 5.05)]),
        Edge(14, 15), Edge(15, 16),
        Edge(16, 17, 'Yes', out='bottom', into='top'),
        Edge(16, 20, 'No', out='right', into='left'),
        Edge(17, 18), Edge(18, 19),
        Edge(19, 16, out='left', into='left', via=[(L, -1.50), (L, 0.75)]),
        Edge(20, 21, out='bottom', into='top'),
        Edge(5, 21, out='right', into='right', via=[(F, ys[3]), (F, -1.50)]),
    ]
    return Algo('c15-flow-invoice', 'invoice()', nodes, edges)


# ---------------------------------------------------------------- the walks
def in_folder(with_file, fn):
    d = Path(tempfile.mkdtemp())
    if with_file:
        (d / 'Orders.csv').write_text(ORDERS, encoding='utf-8', newline='')
    old = os.getcwd()
    os.chdir(d)
    try:
        out = fn()
        left = (d / 'Orders.csv').read_text(encoding='utf-8') if (d / 'Orders.csv').exists() else None
        return out, left
    finally:
        os.chdir(old)
        shutil.rmtree(d, ignore_errors=True)


def program_globals(typed):
    g = {'input': feeder(typed), 'whole': whole, 'os': os, '__name__': '__main__'}
    exec(compile(defs_part(SRC), 'invoice.py', 'exec'), g)
    return g


def run_python(fname, typed, args, with_file):
    def go():
        g = program_globals(typed)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            if fname is None:
                exec(compile(SRC, 'invoice.py', 'exec'), g)
            else:
                r = g[fname](**args)
                if r is not None:
                    print(r)
        return buf.getvalue()
    return in_folder(with_file, go)


def run_chart(al, typed, args, with_file, boxes_out):
    def go():
        g = program_globals(typed)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            boxes, _ = walk(al, {}, dict(args), g)
        boxes_out.append(boxes)
        return buf.getvalue()
    return in_folder(with_file, go)


TESTS = {   # chart: (the function drawn, [(typed, arguments, with Orders.csv?)])
    'c15-flow-menu': (None, [(['2', '1001', '7', '1', '1002', 'Belt', 'Bags', '1', '799', '2', '1002', '3'], {}, True),
                             (['3'], {}, True), (['2', '1001', '3'], {}, False)]),
    'c15-flow-add-line': ('add_line', [(['1002', 'Belt', 'Bags', '1', '799'], {}, True),
                                       (['1002', 'Teddy', 'Toys'], {}, True),
                                       (['1002', 'Belt', 'Bags', 'one'], {}, True),
                                       (['1002', 'Socks', 'clothing', '3', 'x'], {}, True),
                                       (['1003', 'Socks', 'clothing', '3', '99'], {}, False)]),
    'c15-flow-lines-of': ('lines_of', [([], {'order': '1001'}, True), ([], {'order': '1009'}, True),
                                       ([], {'order': '1001'}, False)]),
    'c15-flow-invoice': ('invoice', [(['1001'], {}, True), (['1009'], {}, True), (['1001'], {}, False)]),
}


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    made = []
    for al in (menu(), add_line(), lines_of(), invoice()):
        al.check()
        ok(not al.crossings(), (al.name, 'crossings', al.crossings()))
        fname, tests = TESTS[al.name]
        first = None
        for typed, args, with_file in tests:
            want = run_python(fname, list(typed), args, with_file)
            boxes = []
            got = run_chart(al, list(typed), args, with_file, boxes)
            first = first or boxes[0]
            ok(want == got, (al.name, typed, args, with_file, want, got))
            ok(want[0].strip() or want[1] != (ORDERS if with_file else None), (al.name, typed, 'shows nothing'))
        p, w, h = al.draw(IMG, path=first, dpi=600)
        Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
        made.append((p.name, round(w, 2), round(h, 2)))
    for m in made:
        print(*m)
    print(len(made), 'charts drawn and walked;', CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
