"""Chapter 10 online: the pictures (28 Dec 2026). Figures 10.4 to 10.7 are the chapter's own, copied (already marked);
three new ones, in the form of Figure 10.5, for the worked tables of the 10.3 page. The tables are made in MySQL and
every yes and no is read from there. Marked "(c) Anurag Gupta" and verified; the clean copies go to clean-images/ (never committed).
Run:  py -3.12 -X utf8 tools/ch10_figures.py   (from the repository folder)."""
import shutil
import sys

from ch10_common import CH, IMG, ROOT, candidates, checks, make, ok

sys.path.insert(0, str(CH / 'tools'))
import figures_sample_v1 as F  # noqa: E402
from figures_sample_v1 import GREY, MONO, OR, OR2, OR3, RH, canvas, cell, txt  # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402
from store_data_v2 import store  # noqa: E402
from watermark_v1 import verify  # noqa: E402

BOOK = ['c10-relation-v1.png', 'c10-keys-v2.png', 'c10-foreign-key-v2.png', 'c10-store-v1.png']
WORKED = {   # name: columns, widths, rows, unique, optional, primary key, words under the key columns, the line on top
    'LOCKER': (['LockerNo', 'RollNo', 'SName', 'Floor'], [0.9, 0.8, 0.8, 0.7],
               [['L1', '11', 'Alice', '1'], ['L2', 'NULL', 'NULL', '1'], ['L3', '14', 'Bob', '2'], ['L4', '12', 'Carol', '2']],
               ['LockerNo', 'RollNo'], ['RollNo', 'SName'], ['LockerNo'], 'one candidate key'),
    'CAR': (['RegNo', 'EngineNo', 'Model', 'Colour'], [1.1, 0.95, 0.9, 0.8],
            [['KL07A1001', 'E5521', 'Hatch', 'White'], ['MH12B2040', 'E5522', 'Sedan', 'Red'],
             ['MH12B2041', 'E6108', 'Hatch', 'White']],
            ['RegNo', 'EngineNo'], [], ['RegNo'], 'two candidate keys'),
    'ATTENDANCE': (['ADate', 'RollNo', 'Status'], [1.05, 0.8, 0.75],
                   [['2026-11-02', '11', 'P'], ['2026-11-02', '12', 'A'], ['2026-11-03', '11', 'P'], ['2026-11-03', '12', 'P']],
                   [], [], ['ADate', 'RollNo'], 'no attribute alone; two together'),
}


def worked(db, name):
    cols, w, rows, unique, optional, pk, line = WORKED[name]
    make(db, name, cols, rows, unique, optional, pk)
    info = {c: (null, uniq) for c, null, uniq in db.columns(f'x_{name}')}
    if len(pk) > 1:                                   # MySQL counts the columns of a composite key one by one here
        info = {c: (null, False) for c, (null, _) in info.items()}
    cand = [c for c in cols if info[c][1] and not info[c][0]]
    H = 0.42 + (len(rows) + 3) * RH + 0.75
    fig, ax = canvas(1.75 + sum(w) + 0.1, H)
    x0 = 1.75
    xs = [x0 + sum(w[:i]) for i in range(len(cols))]
    on = cand or pk
    y = H - 0.42 - RH
    txt(ax, x0 + sum(w) / 2, H - 0.16, line, 9.5, ha='center', color=OR, fontweight='bold')
    txt(ax, x0 - 0.08, y + RH / 2, name, 9.5, ha='right', family=MONO, fontweight='bold')
    for c, x, wd in zip(cols, xs, w):
        cell(ax, x, y, wd, c, OR2 if c in on else '#E7E6E6', bold=True)
    for r in rows:
        y -= RH
        for c, v, x, wd in zip(cols, r, xs, w):
            cell(ax, x, y, wd, v, OR3 if c in on else 'white', null=v == 'NULL')
    y -= 0.08
    for label, k in (('Can two rows have the same value?', 1), ('Can it be NULL?', 0)):
        y -= RH + 0.05
        txt(ax, x0 - 0.08, y + RH / 2, label if k == 0 else 'Can two rows have\nthe same value?', 9, ha='right', linespacing=0.95)
        for c, x, wd in zip(cols, xs, w):
            yes = (not info[c][1]) if k else info[c][0]
            cell(ax, x, y, wd, 'yes' if yes else 'no', OR3 if c in on else 'white', bold=not yes, align='center', mono=False, size=9.5)
    if len(pk) > 1:
        a, b = xs[cols.index(pk[0])], xs[cols.index(pk[-1])] + w[cols.index(pk[-1])]
        ax.plot([a, a, b, b], [y - 0.04, y - 0.12, y - 0.12, y - 0.04], color=OR, lw=1)
        txt(ax, (a + b) / 2, y - 0.25, 'primary key: the two together', 9.5, ha='center', color=OR, fontweight='bold')
    else:
        for c in cand:
            m = xs[cols.index(c)] + w[cols.index(c)] / 2
            ax.add_patch(FancyArrowPatch((m, y - 0.01), (m, y - 0.17), arrowstyle='-|>', mutation_scale=8, color=OR, lw=1,
                                         shrinkA=0, shrinkB=0))
            txt(ax, m, y - 0.25, 'primary key' if [c] == pk else 'alternate key', 9.5, ha='center', color=OR, fontweight='bold')
    F.save(fig, f'c10-web-{name.lower()}-v1')
    return cand


if __name__ == '__main__':
    for n in BOOK:
        ok(verify(CH / 'images' / n)[0], n)
        shutil.copy2(CH / 'images' / n, IMG / n)
    F.IMG = IMG
    with store() as db:
        for name in WORKED:
            print(name, 'candidate keys:', worked(db, name))
    keep = ROOT / 'clean-images' / 'ch10'
    keep.mkdir(parents=True, exist_ok=True)
    for p in (IMG / 'clean').glob('*'):
        shutil.move(str(p), str(keep / p.name))
    (IMG / 'clean').rmdir()
    print(len(list(IMG.glob('*.png'))), 'pictures;', checks[0], 'checks passed')
