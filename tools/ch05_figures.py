"""Chapter 5 Files and text files: the figures of the online pages (29 Dec 2026; online plan v1, section 4, O5-1 to
O5-10 approved). Drawn at 600 dpi in the printed chapter's style, by 50-tools/algo_lib.py:
  copy_flow()     copying a file, line by line (5.8, More on 5.8)
  delete_flow()   deleting a line by its number (5.8)
  insert_flow()   putting in a new line (5.8)
  which_path(m)   Figure 5.3 with the path to mode m in orange (See it: which mode?); Figure 5.3 itself comes from
                  the chapter (01-chapters/ch05-text-files/tools/figures_v2.py, its WHICH): the same boxes, numbers
                  and logic, never redrawn by hand
Each flowchart is numbered as the steps of its program on the 5.8 page. The figures of the printed chapter are copied
from 01-chapters/ch05-text-files/images (already marked). Every picture drawn here is marked "© Anurag Gupta" by
50-tools/watermark_v1.py and checked by verify(); the clean copies go to clean-images/ch05/ (not published; git
ignores it). Imported by the page generators; run on its own to draw them all:
    py -3.12 -X utf8 tools/ch05_figures.py"""
import sys

import ch05_common as K
from ch05_common import IMG, ok

sys.path.insert(0, str(K.PROJECT / '50-tools'))
import algo_lib as A  # noqa: E402
from watermark_v1 import mark, verify  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402

DPI = 600
_save = Figure.savefig


def _save600(self, *a, **k):          # algo_lib asks for 300 dpi; the book's figures are drawn at 600 (P-1a)
    k['dpi'] = DPI
    return _save(self, *a, **k)


Figure.savefig = _save600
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


N, E = A.Node, A.Edge
M, R = 1.7, 3.9
COPY = A.Algo('c05-copy-flow', 'Copy a file', [
    N(1, 'start', 'Start', (M, 4.0), next=2),
    N(2, 'process', 'Open the source (r)\nand the copy (w)', (M, 3.35), next=3, size=(1.6, 0.55)),
    N(3, 'decision', 'Another line\nin the source?', (M, 2.4), test='more', yes=4, no=5),
    N(4, 'output', 'Write it to\nthe copy', (R, 2.4), next=3, size=(1.35, 0.55)),
    N(5, 'stop', 'End', (M, 1.45))],
    [E(1, 2), E(2, 3), E(3, 4, 'Yes', out='right', into='left'),
     E(4, 3, out='top', into='top', via=[(R, 3.0), (M, 3.0)]), E(3, 5, 'No', out='bottom', into='top')])

DELETE = A.Algo('c05-delete-line-flow', 'Delete a line by its number', [
    N(1, 'start', 'Start', (M, 5.0), next=2),
    N(2, 'process', 'Read every line\ninto a list', (M, 4.35), next=3, size=(1.5, 0.55)),
    N(3, 'decision', 'number from 1\nto len(lines)?', (M, 3.4), test='fits', yes=4, no=6),
    N(4, 'process', 'lines.pop(number - 1)', (M, 2.45), next=5, size=(1.7, 0.5)),
    N(5, 'output', 'Write the list back\n(w); print the line', (M, 1.7), next=7, size=(1.75, 0.55)),
    N(6, 'output', 'Print "the file has\nonly N lines"', (R, 3.4), next=7, size=(1.55, 0.55)),
    N(7, 'stop', 'End', (M, 0.85))],
    [E(1, 2), E(2, 3), E(3, 4, 'Yes', out='bottom', into='top'), E(4, 5),
     E(3, 6, 'No', out='right', into='left'), E(6, 7, out='bottom', into='right', via=[(R, 0.85)]), E(5, 7)])

INSERT = A.Algo('c05-insert-line-flow', 'Put in a new line', [
    N(1, 'start', 'Start', (M, 3.6), next=2),
    N(2, 'process', 'Read every line\ninto a list', (M, 2.95), next=3, size=(1.5, 0.55)),
    N(3, 'process', 'lines.insert(number - 1,\ntext + "\\n")', (M, 2.2), next=4, size=(1.9, 0.55)),
    N(4, 'output', 'Write the list back (w)', (M, 1.45), next=5, size=(1.9, 0.5)),
    N(5, 'stop', 'End', (M, 0.8))],
    [E(1, 2), E(2, 3), E(3, 4), E(4, 5)])

FLOWS = {'copy': COPY, 'delete': DELETE, 'insert': INSERT}

# ------------------------------------------------------------------ Figure 5.3 with one path in orange
LEAF = {'w': 7, 'w+': 8, 'r': 9, 'r+': 10, 'a': 11, 'a+': 12}
FILE_NAME = {'w': 'w', 'w+': 'wplus', 'r': 'r', 'r+': 'rplus', 'a': 'a', 'a+': 'aplus'}


def which_flow():
    sys.path.insert(0, str(K.CH / 'tools'))
    import figures_v2 as F2      # the chapter's Figure 5.3 (importing it also asks for 600 dpi)
    F2.WHICH.check()
    return F2.WHICH


def path_to(mode):
    """The steps from Start to mode, by the figure's own logic: [(step, its text, the answer taken)]."""
    flow = which_flow()
    goal, out, n = LEAF[mode], [], 1
    def reach(a, b):
        todo, seen = [a], set()
        while todo:
            x = todo.pop()
            if x == b:
                return True
            if x not in seen:
                seen.add(x)
                nd = flow.node(x)
                todo += [s for s in (nd.next, nd.yes, nd.no) if s]
        return False
    while True:
        nd = flow.node(n)
        if nd.kind == 'decision':
            ans = 'Yes' if reach(nd.yes, goal) else 'No'
            ok(reach(nd.no if ans == 'Yes' else nd.yes, goal) is False, (mode, n))   # one way only
            out.append((n, nd.text.replace('\n', ' '), ans))
            n = nd.yes if ans == 'Yes' else nd.no
        else:
            out.append((n, nd.text.replace('\n', ' '), ''))
            if nd.kind == 'stop':
                return out
            n = nd.next


def which_path(mode):
    flow = which_flow()
    steps = [n for n, _, _ in path_to(mode)]
    for a, b in zip(steps, steps[1:]):          # every step of the path is a real arrow of Figure 5.3
        ok(any(e.src == a and (e.dst == b or e.goes_to == b) for e in flow.edges), (mode, a, b))
    p, _, _ = flow.draw(IMG, suffix=f'-path-{FILE_NAME[mode]}', path=steps)
    return finish(p)


def draw(key):
    flow = FLOWS[key]
    flow.check()
    ok(not flow.crossings(), (key, flow.crossings()))
    p, _, _ = flow.draw(IMG)
    return finish(p)


def draw_all():
    return [draw(k) for k in FLOWS]


def draw_paths():
    return [which_path(m) for m in LEAF]


# ------------------------------------------------------------------ the mind map of the chapter (v4 review, D)
# 29 Dec 2026 (Chapter 5 v4, point D, approved: "the mind map online"): the eight sections around the chapter, each
# with its key points in the book's own words. Every heading and every point is checked against the printed chapter.
MAP = [
    ('5.1 Why files', ['A file keeps data after the program ends', 'Text, binary and CSV files',
                       'A line ends with \\n (the last may not)']),
    ('5.2 Paths', ['Absolute: from the drive', 'Relative: from the working folder', 'r"C:\\Store\\Stock.txt"']),
    ('5.3 Opening and closing a file', ['f = open(name, mode)', 'f.close()', 'with closes the file, even after an error']),
    ('5.4 The six modes', ['r  w  a  r+  w+  a+', 'r keeps, w wipes, a adds', 'the + adds the other action']),
    ('5.5 Writing to a text file', ['write(s): one string', 'writelines(list): no \\n added', 'w empties, a adds at the end']),
    ('5.6 Reading', ['read()  read(n)', 'readline()  readlines()', 'for line in f']),
    ('5.7 `seek()` and `tell()`', ['tell(): where the pointer is', 'seek(n): move it to byte n', 'seek(0): back to the start']),
    ('5.8 Working with the data in a text file', ['open, loop over the lines', 'split(), test, count', 'display or return the number']),
]
CODE_LINES = {'f = open(name, mode)', 'f.close()', 'r  w  a  r+  w+  a+', 'read()  read(n)',
              'readline()  readlines()', 'for line in f', 'r"C:\\Store\\Stock.txt"'}   # all code: Consolas
MAP_CHECK = ['r keeps, w wipes, a adds', 'the `+` adds the other action', 'f.close()', 'readlines()', 'seek(0)',
             'tell()', 'writelines()', 'split()', 'with closes the file, even after an error']


def mind_map():
    """The chapter's mind map, for the chapter's page: c05-mind-map.png, 600 dpi, marked."""
    from matplotlib.patches import FancyBboxPatch, Ellipse
    for head, _ in MAP:
        ok(('## ' + head + '\n') in K.MD, ('not a heading of the chapter', head))
    for t in MAP_CHECK:
        ok(t in K.MD, ('not in the chapter', t))
    W, H = 11.0, 7.2
    fig = Figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis('off')
    ORANGE, PALE, INK = '#C55A11', '#FBE5D6', '#262626'
    cx, cy = W / 2, H / 2
    ax.add_patch(Ellipse((cx, cy), 2.5, 1.2, facecolor=ORANGE, edgecolor=ORANGE))
    ax.text(cx, cy, 'Chapter 5\nFiles and text files', ha='center', va='center', color='white', fontsize=13,
            fontweight='bold', family='Calibri')
    bw, bh = 3.3, 1.35
    ys = [5.65, 3.95, 2.25, 0.55]
    spots = [(0.25, y) for y in ys] + [(W - 0.25 - bw, y) for y in ys]
    for (x, y), (head, points) in zip(spots, MAP):
        left = x < cx
        ex, ey = (x + bw, y + bh / 2) if left else (x, y + bh / 2)
        ax.plot([cx + (-1.25 if left else 1.25) * 0.9, ex], [cy, ey], color=ORANGE, lw=1.6, zorder=0)
        ax.add_patch(FancyBboxPatch((x, y), bw, bh, boxstyle='round,pad=0.02,rounding_size=0.12',
                                    facecolor=PALE, edgecolor=ORANGE, lw=1.4))
        ax.text(x + 0.15, y + bh - 0.2, head.replace('`', ''), ha='left', va='top', fontsize=11.5,
                fontweight='bold', color=ORANGE, family='Calibri')
        for k, t in enumerate(points):
            code = t in CODE_LINES
            ax.text(x + 0.25, y + bh - 0.58 - k * 0.27, '• ' + t, ha='left', va='top', fontsize=10, color=INK,
                    family='Consolas' if code else 'Calibri')
    p = IMG / 'c05-mind-map.png'
    p.parent.joinpath('clean').mkdir(exist_ok=True)
    fig.savefig(p, dpi=DPI, facecolor='white')
    return finish(p)


if __name__ == '__main__':
    for n in draw_all() + draw_paths() + [mind_map()]:
        print('drew and marked', n)
    print(K.checks[0], 'checks passed')
