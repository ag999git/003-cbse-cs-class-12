"""Chapter 1 Python revision 1: the figures of the online pages (28 Dec 2026; online plan v1, section 4).
Drawn in the printed chapter's style (Calibri and Consolas, deep orange; tools/figures_v2.py of the chapter), every
value taken from running the chapter's own code:
  tokens(key, title, lines)       the tokens of each line, by Python's tokenize (1.2)
  names(key, src)                 names and objects, one panel a line, from the objects Python made (1.4)
  floor(a, b)                     a // b, a % b and int(a / b) on the number line (1.6)
  flow_program(key, src, cut)     a program's flowchart, the path of its run in orange (1.8, 1.9; the Class XI builder
                                  via tools/ch03_flow.py); cut: one picture for each kind of turn of a loop
Imported by the page generators; run on its own it draws a sample of each into the images folder."""
import ast
import contextlib
import io
import keyword
import tokenize
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon  # noqa: E402

from ch01_common import IMG, ok  # noqa: E402

INK, OR, OR3, BLUE, GREY, PANEL = '#262626', '#C55A11', '#FBE5D6', '#DEEAF6', '#7F7F7F', '#F7F7F7'
GREEN, YELLOW = '#E2EFDA', '#FFF2CC'
plt.rcParams['font.family'] = 'Calibri'
MONO = 'Consolas'
CW = 0.5498 / 72
ax = None


def new(w, h):
    global ax
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis('off')
    return fig


def txt(x, y, s, size, **kw):
    ax.text(x, y, s, fontsize=size, **kw)


def box(x, y, w, h, fc=PANEL, ec=GREY, lw=0.7, ls='-', z=1, r=0.04):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, ls=ls,
                                zorder=z))


def save(fig, name):
    fig.savefig(IMG / name, dpi=600)          # 600 dpi (Anurag, 31 Dec 2026; it was 200)
    plt.close(fig)
    return name


# ------------------------------------------------------------------ tokens
OPS = {'>=', '*', '+', '-', '/', '//', '%', '**', '==', '<', '>', '<=', '!=', '=', '+=', '-=', '*=', '/=', '//=',
       '%=', '**='}
KIND = {'K': ('keyword', OR3, OR), 'I': ('identifier', BLUE, '#2E75B6'), 'L': ('literal', GREEN, '#548235'),
        'O': ('operator', YELLOW, '#BF9000'), 'P': ('punctuator', PANEL, GREY)}


def token_kinds(line):
    """[(text, kind)] of one line, by Python's own tokenize; kind None for a comment. A word operator (and, or, not,
    in, is) is a keyword to tokenize and an operator to the book: it is shown as K, as Python lists it."""
    out = []
    for tk in tokenize.generate_tokens(io.StringIO(line.strip() + '\n').readline):
        if tk.type == tokenize.NAME:
            out.append((tk.string, 'K' if keyword.iskeyword(tk.string) else 'I'))
        elif tk.type in (tokenize.NUMBER, tokenize.STRING):
            out.append((tk.string, 'L'))
        elif tk.type == tokenize.OP:
            out.append((tk.string, 'O' if tk.string in OPS else 'P'))
        elif tk.type == tokenize.COMMENT:
            out.append((tk.string, None))
    return out


def tokens(key, lines, W=7.4):
    FS = 10
    rows = [token_kinds(ln) for ln in lines]
    H = 0.62 * len(rows) + 0.4
    fig = new(W, H)
    y = H - 0.45
    for k, toks in enumerate(rows):
        txt(0.05, y + 0.13, f'line {k + 1}', 9, color=GREY, va='center')
        x = 0.6
        for s, kind in toks:
            w = len(s) * CW * FS + 0.16
            if kind is None:
                box(x + 0.06, y, w, 0.26, fc='white', ls='--')
                txt(x + 0.06 + w / 2, y + 0.13, s, FS, family=MONO, ha='center', va='center', color=GREY)
                txt(x + 0.06 + w / 2, y - 0.12, 'not a token', 8.5, ha='center', va='center', color=GREY)
                x += w + 0.12
                continue
            _, fc, ec = KIND[kind]
            box(x, y, w, 0.26, fc=fc, ec=ec, lw=0.9)
            txt(x + w / 2, y + 0.13, s, FS, family=MONO, ha='center', va='center', weight='bold')
            txt(x + w / 2, y - 0.12, kind, 8.5, ha='center', va='center', color=ec, weight='bold')
            x += w + 0.07
        ok(x < W, (key, lines[k]))
        y -= 0.62
    x = 0.6
    for kind, (name, fc, ec) in KIND.items():
        box(x, 0.05, 0.17, 0.17, fc=fc, ec=ec, lw=0.9)
        txt(x + 0.085, 0.135, kind, 9, ha='center', va='center', weight='bold', color=ec)
        txt(x + 0.24, 0.135, name, 9.5, va='center')
        x += 1.15
    return save(fig, f'c01-tok-{key}.png'), rows


# ------------------------------------------------------------------ names and objects
def tag(x, y, s, size=9):
    w = len(s) * CW * size + 0.17
    h = 0.22
    ax.add_patch(Polygon([(x, y + h / 2), (x + 0.1, y + h), (x + w, y + h), (x + w, y), (x + 0.1, y)], closed=True,
                         fc=BLUE, ec=INK, lw=0.7, zorder=4))
    ax.add_patch(Circle((x + 0.09, y + h / 2), 0.022, fc='white', ec=INK, lw=0.5, zorder=5))
    txt(x + 0.15, y + h / 2, s, size, family=MONO, va='center', zorder=6)
    return x + w, y + h / 2


def obj_draw(x, y, v, new_):
    """A list is a sheet (it can be written on); any other value a laminated card. Returns (height, left middle)."""
    ec = OR if new_ else INK
    if isinstance(v, list):
        lines = [repr(i) for i in v] or ['(empty)']
        w = max(0.75, max(len(s) for s in lines) * CW * 9 + 0.25)
        h = 0.16 + 0.17 * len(lines)
        ax.add_patch(Polygon([(x, y), (x + w, y), (x + w, y + h - 0.09), (x + w - 0.09, y + h), (x, y + h)],
                             closed=True, fc='white', ec=ec, lw=1.3 if new_ else 0.7, zorder=2))
        for k, s in enumerate(lines):
            txt(x + 0.08, y + h - 0.15 - k * 0.17, s, 9, va='center', family=MONO, zorder=4)
        return h, (x, y + h / 2)
    s = repr(v)
    w = max(0.6, len(s) * CW * 9.5 + 0.3)
    box(x, y, w, 0.34, fc='#EEF5FB', ec=ec, lw=1.4, z=2)
    ax.plot([x + 0.06, x + 0.16], [y + 0.27, y + 0.07], color='white', lw=2.2, zorder=3)
    txt(x + w / 2, y + 0.17, s, 9.5, ha='center', va='center', family=MONO, zorder=4)
    return 0.34, (x, y + 0.17)


def states(src):
    """Run src one top-level statement at a time: [(line text, {name: value}, error or None)]; print() is silent.
    Values are kept as the objects themselves, so that two names on one object can be seen."""
    ns = {'print': lambda *a, **k: None}
    out = []
    for node in ast.parse(src).body:
        text = ast.get_source_segment(src, node)
        err = None
        try:
            exec(compile(ast.Module([node], []), '<p>', 'exec'), ns)
        except Exception as e:  # noqa: BLE001
            err = f'{type(e).__name__}: {e}'
        import copy
        # each name: (the identity of its object, a copy of the object as it is now): the panels are drawn later
        names = {k: (id(v), copy.deepcopy(v)) for k, v in ns.items() if not k.startswith('__') and k != 'print'}
        out.append((text, names, err))
        if err:
            break
    return out


def obj_height(v):
    return 0.16 + 0.17 * max(1, len(v)) if isinstance(v, list) else 0.34


def names(key, src, per_row=3, W=7.4):
    """One panel for each line that names or changes an object (print lines are left out). In a panel: the line at
    the top; the names (tags) at the left; the objects at the right, each tied to its names; an object made or
    changed by this line has an orange edge."""
    st = [s for s in states(src) if not s[0].startswith('print(') or s[2]]

    def objs_of(ns):
        objs = {}
        for oid, v in ns.values():
            objs.setdefault(oid, v)
        return list(objs.items())
    inner = max(max(0.3 * len(ns), sum(obj_height(o) + 0.12 for _, o in objs_of(ns))) for _, ns, _ in st)
    PH = 0.75 + inner
    rows = (len(st) + per_row - 1) // per_row
    fig = new(W, rows * (PH + 0.08))
    pw = (W - 0.1) / per_row
    before = {}
    for k, (text, ns, err) in enumerate(st):
        r, col = divmod(k, per_row)
        x0, y0 = 0.05 + col * pw, (rows - 1 - r) * (PH + 0.08)
        box(x0, y0 + 0.02, pw - 0.08, PH - 0.04, ec=OR if err else GREY, lw=1.0 if err else 0.6)
        ok(len(f'{k + 1}. {text}') * CW * 8.5 < pw - 0.2, text)
        txt(x0 + 0.1, y0 + PH - 0.2, f'{k + 1}. {text}', 8.5, family=MONO, va='center', weight='bold')
        spots = {}
        y = y0 + PH - 0.45
        for oid, o in objs_of(ns):
            h = obj_height(o)
            changed = oid not in before or before[oid] != repr(o)
            _, mid = obj_draw(x0 + pw * 0.56, y - h, o, changed and not err)
            spots[oid] = mid
            y -= h + 0.12
        yt = y0 + PH - 0.7
        for n, (oid, v) in ns.items():
            end = tag(x0 + 0.1, yt, n)
            mx, my = spots[oid]
            ax.plot([end[0], mx], [end[1], my], color=GREY, lw=0.7, zorder=3)
            yt -= 0.3
        before = {oid: repr(o) for oid, o in objs_of(ns)}
        if err:
            txt(x0 + 0.1, y0 + 0.14, err.split(':')[0], 9, color=OR, va='center', weight='bold')
    return save(fig, f'c01-names-{key}.png'), st


# ------------------------------------------------------------------ // and % on the number line
def floor(a, b, W=7.4):
    q, r, t = a // b, a % b, int(a / b)
    exact = a / b
    ok(q * b + r == a or abs(q * b + r - a) < 1e-9)
    lo, hi = int(min(q, t, exact)) - 2, int(max(q, t, exact)) + 2
    fig = new(W, 1.45)
    sc = (W - 1.0) / (hi - lo)
    X = lambda v: 0.5 + (v - lo) * sc  # noqa: E731
    yl = 0.55
    M = lambda v: str(v).replace('-', '−')  # noqa: E731
    ax.plot([X(lo - 0.3), X(hi + 0.3)], [yl, yl], color=INK, lw=0.9)
    for v in range(lo, hi + 1):
        ax.plot([X(v), X(v)], [yl - 0.05, yl + 0.05], color=INK, lw=0.8)
        txt(X(v), yl - 0.16, M(v), 9.5, ha='center', va='center')
    ax.plot([X(exact)], [yl], 'o', color=OR, ms=5, zorder=5)
    txt(X(exact), yl + 0.55, f'{M(a)} / {M(b)} = {M(round(exact, 4))}', 10, ha='center', va='center', color=OR,
        weight='bold')
    if q != exact:
        ax.add_patch(FancyArrowPatch((X(exact), yl + 0.04), (X(q), yl + 0.04), arrowstyle='-|>', mutation_scale=9,
                                     color=OR, lw=1.2, connectionstyle='arc3,rad=0.8' if q < exact else 'arc3,rad=-0.8'))
    txt(0.05, 1.3, f'{M(a)} // {M(b)} = {M(q)}  (down)    {M(a)} % {M(b)} = {M(r)}  ({M(q)} × {M(b)} + {M(r)} = {M(a)})'
        f'    int({M(a)} / {M(b)}) = {M(t)}  (towards 0)', 9.5, va='center', family=MONO)
    name = 'c01-floor-' + f'{a}_{b}'.replace('-', 'm').replace('.', 'p') + '.png'     # -17, 5 -> c01-floor-m17_5.png
    return save(fig, name), (q, r, t)


# ------------------------------------------------------------------ flowcharts with a path
def flow_program(key, src, cut=False):
    """The flowchart of a whole program, its path in orange; with cut, also one picture for each different way
    through the loop (the boxes between two visits of the loop's head), named -turnN. Returns the file names and,
    for cut, [(boxes of the turn, the turns of the run that take it)]."""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import ch03_flow as CF
    import flow13 as F13
    al = F13.Builder(f'c01-flow-{key}', src).build()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(src, '<p>', 'exec'), {})
    boxes, got = CF.fwalk(al, {})
    ok(got == buf.getvalue(), (key, got))
    files = []
    p, _, _ = al.draw(IMG, path=boxes)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    files.append(p.name)
    turns = []
    if cut:
        head = next(b for b in boxes if boxes.count(b) > 1)
        starts = [i for i, b in enumerate(boxes) if b == head]
        segs = [boxes[s:e] for s, e in zip(starts, starts[1:] + [len(boxes)])]
        kinds = []
        for k, seg in enumerate(segs, 1):
            for kk in kinds:
                if kk[0] == seg:
                    kk[1].append(k)
                    break
            else:
                kinds.append((seg, [k]))
        for j, (seg, which) in enumerate(kinds, 1):
            a2 = F13.Builder(f'c01-flow-{key}-turn{j}', src).build()
            p, _, _ = a2.draw(IMG, path=seg)
            Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
            files.append(p.name)
            turns.append((seg, which))
    return files, turns, boxes


if __name__ == '__main__':
    print(tokens('sample', ['total = price * 2  # two shirts', 'if price > 999:'])[0])
    print(names('sample', 'cart = ["Shirt", "Jeans"]\nshared_cart = cart\nshared_cart.append("Cap")\n')[0])
    print(floor(-17, 5)[0])
    print(flow_program('sample', 'for n in range(1, 4):\n    if n == 2:\n        continue\n    print(n)\n', cut=True)[:2])
