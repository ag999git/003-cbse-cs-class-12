"""Chapter 6 Binary files and CSV files: the figures of the online pages (30 Dec 2026; online plan v1, section 4,
O6-1 to O6-12 approved). Drawn at 600 dpi in the printed chapter's style:
  grow()          Customers.dat growing in four frames, one dump() at a time (6.2)
  load_frames()   the four load() calls, the pointer before each, the last one EOFError (6.2)
  grid()          a list of records as a grid, records[1][2] marked (6.3)
  copy_filter()   copy_gold(): three records read, one copied, the first file unchanged (6.4)
  memory_disk()   the update in five steps, memory and disk side by side (Ravi 80 -> 130) (6.5)
  round_trips()   one order through pickle and through csv: what comes back (6.6)
  bin_path(), csv_path()  Figures 6.7 and 6.8 with the path of one run in orange; the flowcharts come from the
                  chapter (01-chapters/ch06-binary-and-csv-files/tools/figures_v4.py, BIN and CSVF), never redrawn
  mind_map()      the chapter's mind map, for the chapter's page
Every byte count and every value is made here by Python (real files in a scratch folder) and asserted. Every picture
is marked "(c) Anurag Gupta" by 50-tools/watermark_v1.py and checked by verify(); the clean copies go to
clean-images/ch06/ (not published). Run on its own to draw them all:
    py -3.12 -X utf8 tools/ch06_figures.py"""
import csv
import io
import pickle
import sys
import tempfile
from pathlib import Path

import ch06_common as K
from ch06_common import CUSTOMERS, IMG, ok

sys.path.insert(0, str(K.PROJECT / '50-tools'))
import algo_lib as A  # noqa: E402,F401
from watermark_v1 import mark, verify  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle, Ellipse, FancyArrowPatch  # noqa: E402

DPI = 600
_save = Figure.savefig


def _save600(self, *a, **k):          # algo_lib asks for 300 dpi; the book's figures are drawn at 600 (P-1a)
    k['dpi'] = DPI
    return _save(self, *a, **k)


Figure.savefig = _save600
ORANGE, PALE, INK, GREY, RED = '#C55A11', '#FBE5D6', '#262626', '#8C8C8C', '#B00020'
FONT = 'Calibri'
MONO = 'Consolas'
MARKED = []


def finish(p):
    """Mark the picture, check the mark, and move its clean copy out of the published folder."""
    p.with_name(p.stem + '-grey.png').unlink(missing_ok=True)      # algo_lib's grey copy is not used online
    mark(p, dpi=DPI)
    good, how = verify(p)
    ok(good, (p.name, how))
    K.CLEAN.mkdir(parents=True, exist_ok=True)
    (p.parent / 'clean' / p.name).replace(K.CLEAN / p.name)
    MARKED.append(p.name)
    return p.name


def canvas(W, H):
    fig = Figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    return fig, ax


def save(fig, name):
    p = IMG / name
    p.parent.joinpath('clean').mkdir(parents=True, exist_ok=True)
    fig.savefig(p, dpi=DPI, facecolor='white')
    return finish(p)


def box(ax, x, y, w, h, fc='white', ec=INK, lw=1.0, r=0.06):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0.01,rounding_size={r}', fc=fc, ec=ec, lw=lw))


def t(ax, x, y, s, size=10.5, mono=False, **kw):
    kw.setdefault('ha', 'center')
    kw.setdefault('va', 'center')
    kw.setdefault('color', INK)
    ax.text(x, y, s, fontsize=size, family=MONO if mono else FONT, **kw)


def arrow(ax, a, b, color=INK, lw=1.3):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=12, color=color, lw=lw))


# ------------------------------------------------------------------ the bytes, made by Python
def sizes():
    """The size of each pickled record of Customers.dat, as dump() writes it (27, 27, 28)."""
    s = [len(pickle.dumps(r)) for r in CUSTOMERS]
    ok(s == [27, 27, 28], s)
    return s


def starts():
    s, out = sizes(), [0]
    for n in s:
        out.append(out[-1] + n)
    ok(out == [0, 27, 54, 82], out)
    return out


SCALE = 0.075          # inches per byte on the strip of the file


def strip(ax, x0, y, n_rec, h=0.42, hi=None, dim=False):
    """Customers.dat as a strip drawn to scale: the first n_rec records; hi is the record drawn in orange."""
    st = starts()
    for i in range(n_rec):
        a, b = st[i], st[i + 1]
        fc = ORANGE if i == hi else ('#F2F2F2' if dim else PALE)
        ax.add_patch(Rectangle((x0 + a * SCALE, y), (b - a) * SCALE, h, fc=fc, ec=ORANGE if not dim else GREY, lw=1.0))
        t(ax, x0 + (a + b) / 2 * SCALE, y + h / 2, repr(CUSTOMERS[i]), 9.5, mono=True,
          color='white' if i == hi else INK)
    return st


def grow():
    """Four frames: the file after 0, 1, 2 and 3 dump() calls; its size is tell() after the last dump."""
    st = starts()
    W, H = 9.0, 3.5
    fig, ax = canvas(W, H)
    x0 = 1.55
    for k in range(4):
        y = H - 0.75 - k * 0.78
        t(ax, 0.1, y + 0.21, ['Before any dump()', 'After dump(Asha)', 'After dump(Ravi)', 'After dump(Meera)'][k],
          10.5, ha='left')
        if k == 0:
            ax.add_patch(Rectangle((x0, y), 0.02, 0.42, fc=GREY, ec=GREY))
            t(ax, x0 + 1.55, y + 0.21, 'the file is empty: 0 bytes', 10, ha='left', color=GREY, style='italic')
        else:
            strip(ax, x0, y, k, hi=k - 1)
        t(ax, x0 + st[k] * SCALE + 0.12, y + 0.21, f'tell() = {st[k]}', 10, mono=True, ha='left', color=ORANGE)
    t(ax, W / 2, 0.18, 'Each dump() writes one record at the end of the file; tell() then gives the size so far.',
      10, color=INK, style='italic')
    return save(fig, 'c06-file-grows.png')


def load_frames():
    """Four load() calls on the file of three records: the pointer before each, and what each gives."""
    st = starts()
    W, H = 10.4, 3.75
    fig, ax = canvas(W, H)
    x0 = 1.35
    gives = [repr(r) for r in CUSTOMERS] + ['EOFError']
    for k in range(4):
        y = H - 0.75 - k * 0.8
        t(ax, 0.1, y + 0.21, f'load() no. {k + 1}', 10.5, ha='left')
        strip(ax, x0, y, 3, hi=k if k < 3 else None, dim=False)
        px = x0 + st[k] * SCALE
        ax.plot([px, px], [y - 0.06, y + 0.5], color=RED if k == 3 else INK, lw=2)
        t(ax, px, y + 0.6, f'pointer {st[k]}', 9.5, mono=True, color=RED if k == 3 else INK)
        t(ax, x0 + 82 * SCALE + 0.25, y + 0.21, '→ ' + gives[k], 10, mono=True, ha='left',
          color=RED if k == 3 else ORANGE)
    t(ax, W / 2, 0.15, 'Each load() reads from the pointer to the end of one record; at the end of the file it raises '
      'EOFError.', 10, style='italic')
    # the facts the picture states, checked on a real file
    b = b''.join(pickle.dumps(r) for r in CUSTOMERS)
    f = io.BytesIO(b)
    seen = []
    for _ in range(3):
        seen.append((f.tell(), pickle.load(f)))
    ok(seen == list(zip(st[:3], CUSTOMERS)), seen)
    try:
        pickle.load(f)
        ok(False, 'no EOFError')
    except EOFError:
        pass
    return save(fig, 'c06-load-frames.png')


def grid():
    """records = the three records in a list; the grid of records[i][j], records[1][2] marked."""
    records = [list(r) for r in CUSTOMERS]
    ok(records[1][2] == 80 and records[2][1] == 'Meera', records)
    W, H = 7.6, 2.9
    fig, ax = canvas(W, H)
    cw, ch, x0, y0 = 1.25, 0.5, 1.85, 0.55
    for j in range(3):
        t(ax, x0 + j * cw + cw / 2, y0 + 3 * ch + 0.22, f'[{j}]', 10.5, mono=True, color=ORANGE)
    t(ax, x0 + 1.5 * cw, y0 + 3 * ch + 0.55, 'j: the field', 10.5, style='italic')
    for i in range(3):
        y = y0 + (2 - i) * ch
        t(ax, x0 - 0.15, y + ch / 2, f'records[{i}]', 10.5, mono=True, ha='right', color=ORANGE)
        for j in range(3):
            hi = (i, j) == (1, 2)
            ax.add_patch(Rectangle((x0 + j * cw, y), cw, ch, fc=ORANGE if hi else PALE, ec=ORANGE, lw=1.0))
            t(ax, x0 + j * cw + cw / 2, y + ch / 2, repr(records[i][j]), 10.5, mono=True,
              color='white' if hi else INK)
    t(ax, x0 + 3 * cw + 0.15, y0 + 1.5 * ch, 'records[1][2]\nis 80:\nrecord 1, field 2', 10.5, mono=False,
      ha='left', color=ORANGE)
    t(ax, W / 2, 0.2, 'The first index picks the record (a row); the second picks the field in it (a column).', 10,
      style='italic')
    return save(fig, 'c06-records-grid.png')


def copy_filter():
    """copy_gold(): every record of Customers.dat is read; the one with 200 points or more is dumped to Gold.dat."""
    gold = [r for r in CUSTOMERS if r[2] >= 200]
    ok(gold == [[101, 'Asha', 250]], gold)
    W, H = 8.0, 2.9
    fig, ax = canvas(W, H)
    t(ax, 1.3, 2.6, 'Customers.dat (rb)', 11, mono=True, color=ORANGE, fontweight='bold')
    t(ax, 4.0, 2.6, 'the test', 11, color=ORANGE, fontweight='bold')
    t(ax, 6.7, 2.6, 'Gold.dat (wb)', 11, mono=True, color=ORANGE, fontweight='bold')
    box(ax, 3.15, 0.75, 1.7, 1.45, fc='white', ec=ORANGE)
    t(ax, 4.0, 1.47, 'rec[2] >= 200 ?', 10.5, mono=True)
    for i, r in enumerate(CUSTOMERS):
        y = 1.95 - i * 0.6
        passed = r[2] >= 200
        box(ax, 0.2, y - 0.2, 2.2, 0.4, fc=PALE, ec=ORANGE)
        t(ax, 1.3, y, repr(r), 10, mono=True)
        arrow(ax, (2.45, y), (3.1, 1.47 + (1 - i) * 0.3), color=INK)
        t(ax, 4.95, 1.47 + (1 - i) * 0.3, 'Yes' if passed else 'No', 10, ha='left',
          color=ORANGE if passed else GREY)
    box(ax, 5.6, 1.75, 2.2, 0.4, fc=ORANGE, ec=ORANGE)
    t(ax, 6.7, 1.95, repr(gold[0]), 10, mono=True, color='white')
    arrow(ax, (5.3, 1.77), (5.58, 1.9), color=ORANGE, lw=2)
    t(ax, W / 2, 0.25, f'3 read, {len(gold)} copied; Customers.dat still has its 3 records. copy_gold() returns '
      f'{len(gold)}.', 10, style='italic')
    return save(fig, 'c06-copy-filter.png')


STEPS5 = [
    ('1. The file on the disk', None, CUSTOMERS),
    ('2. load() every record into a list', CUSTOMERS, CUSTOMERS),
    ('3. Ravi: 80 to 130 in the list', [[102, 'Ravi', 130] if r[0] == 102 else r for r in CUSTOMERS], CUSTOMERS),
    ('4. Open the file in wb: it is emptied', [[102, 'Ravi', 130] if r[0] == 102 else r for r in CUSTOMERS], []),
    ('5. dump() every record back', [[102, 'Ravi', 130] if r[0] == 102 else r for r in CUSTOMERS],
     [[102, 'Ravi', 130] if r[0] == 102 else r for r in CUSTOMERS]),
]


def memory_disk():
    """The update of 6.5 in five steps: what is in memory (the list) and on the disk (the file) after each."""
    W, H = 8.4, 6.0
    fig, ax = canvas(W, H)
    t(ax, 4.15, H - 0.3, 'Memory: the list records', 11, color=ORANGE, fontweight='bold')
    t(ax, 6.85, H - 0.3, 'Disk: Customers.dat', 11, color=ORANGE, fontweight='bold')
    for k, (what, mem, disk) in enumerate(STEPS5):
        y = H - 1.25 - k * 0.98
        t(ax, 0.1, y + 0.1, what, 10.5, ha='left', wrap=True)
        for col, data, x in ((0, mem, 3.0), (1, disk, 5.7)):
            if data is None:
                t(ax, x + 1.15, y + 0.1, '(no list yet)', 10, color=GREY, style='italic')
                continue
            if not data:
                box(ax, x, y - 0.25, 2.3, 0.7, fc='#F2F2F2', ec=GREY)
                t(ax, x + 1.15, y + 0.1, 'empty: 0 bytes', 10, color=GREY, style='italic')
                continue
            box(ax, x, y - 0.25, 2.3, 0.7, fc=PALE, ec=ORANGE)
            for i, r in enumerate(data):
                changed = r[0] == 102 and r[2] == 130
                t(ax, x + 1.15, y + 0.3 - i * 0.2, repr(r), 9.5, mono=True,
                  color=ORANGE if changed else INK, fontweight='bold' if changed else 'normal')
    # the five steps checked on a real file
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / 'Customers.dat'
        with open(p, 'wb') as f:
            for r in CUSTOMERS:
                pickle.dump(r, f)
        recs = []
        with open(p, 'rb') as f:
            try:
                while True:
                    recs.append(pickle.load(f))
            except EOFError:
                pass
        ok(recs == STEPS5[1][1], recs)
        for r in recs:
            if r[0] == 102:
                r[2] = 130
        ok(recs == STEPS5[2][1], recs)
        with open(p, 'wb') as f:
            ok(p.stat().st_size == 0, 'wb empties')
            for r in recs:
                pickle.dump(r, f)
        ok(K.loads(p.read_bytes()) == STEPS5[4][2], 'step 5')
    t(ax, W / 2, 0.2, 'Only step 3 changes a value; steps 4 and 5 write the whole list back.', 10, style='italic')
    return save(fig, 'c06-memory-and-disk.png')


ORDER = [501, 'Kurta', 2, 1598]


def round_trips():
    """One order through pickle and through csv: what each gives back."""
    back_bin = pickle.loads(pickle.dumps(ORDER))
    s = io.StringIO(newline='')
    csv.writer(s).writerow(ORDER)
    back_csv = next(csv.reader(io.StringIO(s.getvalue(), newline='')))
    ok(back_bin == ORDER and back_csv == ['501', 'Kurta', '2', '1598'], (back_bin, back_csv))
    ok(s.getvalue() == '501,Kurta,2,1598\r\n', s.getvalue())
    W, H = 9.9, 3.3
    fig, ax = canvas(W, H)
    for row, (name, how_w, mid, how_r, back) in enumerate((
            ('Binary', 'pickle.dump()', f'{len(pickle.dumps(ORDER))} bytes of codes', 'pickle.load()', repr(back_bin)),
            ('CSV', 'writerow()', '501,Kurta,2,1598', 'next(reader)', repr(back_csv)))):
        y = 2.25 - row * 1.35
        t(ax, 0.1, y + 0.55, name, 11.5, ha='left', color=ORANGE, fontweight='bold')
        box(ax, 0.1, y - 0.2, 2.0, 0.45, fc=PALE, ec=ORANGE)
        t(ax, 1.1, y + 0.02, repr(ORDER), 9.5, mono=True)
        arrow(ax, (2.15, y + 0.02), (3.55, y + 0.02))
        t(ax, 2.85, y + 0.22, how_w, 9.5, mono=True)
        box(ax, 3.6, y - 0.2, 2.0, 0.45, fc='white', ec=INK)
        t(ax, 4.6, y + 0.02, mid, 9.5, mono=row == 1)
        arrow(ax, (5.65, y + 0.02), (7.05, y + 0.02))
        t(ax, 6.35, y + 0.22, how_r, 9.5, mono=True)
        box(ax, 7.1, y - 0.2, 2.7, 0.45, fc=ORANGE if row == 0 else '#F2F2F2', ec=ORANGE)
        t(ax, 8.45, y + 0.02, back, 9.5, mono=True, color='white' if row == 0 else INK)
        t(ax, 8.45, y - 0.38, 'the same list, numbers still numbers' if row == 0 else 'every value a string',
          10, color=ORANGE if row == 0 else INK, style='italic')
    return save(fig, 'c06-round-trips.png')


# ------------------------------------------------------------------ Figures 6.7 and 6.8, one path in orange
def flows():
    sys.path.insert(0, str(K.CH / 'tools'))
    import figures_v4 as F4      # the chapter's Figures 6.7 and 6.8
    F4.BIN.check()
    F4.CSVF.check()
    return F4.BIN, F4.CSVF


RUN_PATH = [1, 2, 3, 5, 6, 7, 6, 7, 6, 7, 6, 8, 9]       # three records (or rows), then the end of the file


def path_fig(flow, suffix):
    for a, b in zip(RUN_PATH, RUN_PATH[1:]):          # every step of the path is a real arrow of the figure
        ok(any(e.src == a and (e.dst == b or e.goes_to == b) for e in flow.edges), (flow.name, a, b))
    p, _, _ = flow.draw(IMG, suffix=suffix, path=RUN_PATH)
    return finish(p)


def bin_path():
    return path_fig(flows()[0], '-path-copy')


def csv_path():
    return path_fig(flows()[1], '-path-count')


# ------------------------------------------------------------------ the mind map of the chapter (O6-9)
MAP = [
    ('6.1 Binary files and `pickle`', ['bytes, not characters', 'pickling: an object to bytes', 'import pickle']),
    ('6.2 `dump()` and `load()`', ['pickle.dump(obj, f)', 'obj = pickle.load(f)', 'EOFError at the end']),
    ('6.3 Create, add and show', ['wb makes, ab adds', 'the reading loop: try, while True', 'rb to show']),
    ('6.4 Search', ['a test inside the loop', 'found = False before the loop', 'copy: rb in, wb out']),
    ('6.5 Update', ['read all into a list', 'change it in the list', 'write all back in wb']),
    ('6.6 CSV files and `writer()`', ["newline=''", 'writerow(list)', 'writerows(list of lists)']),
    ('6.7 Reading a CSV file with `reader()`', ['for row in reader', 'next(reader) skips the header', 'int() first']),
    ('6.8 Text, binary or CSV?', ['text: lines to read', 'binary: Python objects', 'CSV: a table']),
]
CODE_LINES = {'import pickle', 'pickle.dump(obj, f)', 'obj = pickle.load(f)', "newline=''", 'writerow(list)',
              'writerows(list of lists)', 'for row in reader'}
MAP_CHECK = ['pickle.dump(', 'pickle.load(', 'EOFError', 'found = False', 'next(', "newline=", 'writerows(', 'rb+']


def mind_map():
    for head, _ in MAP:
        ok(('## ' + head + '\n') in K.MD, ('not a heading of the chapter', head))
    for s in MAP_CHECK:
        ok(s in K.MD, ('not in the chapter', s))
    W, H = 11.0, 7.2
    fig, ax = canvas(W, H)
    cx, cy = W / 2, H / 2
    ax.add_patch(Ellipse((cx, cy), 2.6, 1.25, facecolor=ORANGE, edgecolor=ORANGE))
    t(ax, cx, cy, 'Chapter 6\nBinary files and\nCSV files', 13, color='white', fontweight='bold')
    bw, bh = 3.3, 1.35
    ys = [5.65, 3.95, 2.25, 0.55]
    spots = [(0.25, y) for y in ys] + [(W - 0.25 - bw, y) for y in ys]
    for (x, y), (head, points) in zip(spots, MAP):
        left = x < cx
        ex, ey = (x + bw, y + bh / 2) if left else (x, y + bh / 2)
        ax.plot([cx + (-1.3 if left else 1.3) * 0.9, ex], [cy, ey], color=ORANGE, lw=1.6, zorder=0)
        ax.add_patch(FancyBboxPatch((x, y), bw, bh, boxstyle='round,pad=0.02,rounding_size=0.12',
                                    facecolor=PALE, edgecolor=ORANGE, lw=1.4))
        t(ax, x + 0.15, y + bh - 0.2, head.replace('`', ''), 11.5, ha='left', va='top', fontweight='bold',
          color=ORANGE)
        for k, s in enumerate(points):
            t(ax, x + 0.25, y + bh - 0.58 - k * 0.27, '• ' + s, 10, mono=s in CODE_LINES, ha='left', va='top')
    return save(fig, 'c06-mind-map.png')


def draw_all():
    return [grow(), load_frames(), grid(), copy_filter(), memory_disk(), round_trips(), bin_path(), csv_path(),
            mind_map()]


if __name__ == '__main__':
    for n in draw_all():
        print('drew and marked', n)
    print(K.checks[0], 'checks passed')
