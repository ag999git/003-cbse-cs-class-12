"""Chapter 2 Python revision 2: the figures of the online pages (28 Dec 2026; online plan v1, section 4, O2-1 approved).
Drawn in the printed chapter's style (Calibri and Consolas, deep orange), every value taken from Python itself:
  slice_fig(key, s, start, stop, step)   the positions of a sequence, the items a slice takes, the stop not taken (2.1)
  split_fig(key, s, sep, how)            where split() or partition() cuts, and the pieces (2.2)
  build_fig(key, src, name)              a string built in a loop: one row a turn, from Python's own trace (2.2)
  list_fig(key, start, ops)              a list before and after each method (2.3)
  tuple_fig(key)                         += on a list and on a tuple: one object or two (2.4)
  count_fig(key, items)                  a dictionary filled in a loop, one row a turn (2.5)
  turns_fig(key, turns)                  for each turn of a loop, the values a random call can give (2.6)
For the web: about twice the screen size (6.3 in at 220 dpi). Every picture is marked "© Anurag Gupta" by
50-tools/watermark_v1.py (W-1 to W-5) with letters of at least 8 pixels, and checked by verify(); the clean pictures
are moved to clean-images/ch02/ at the repository root (not published; git ignores it).
Imported by the page generators."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle  # noqa: E402

from ch02_common import IMG, ok  # noqa: E402
from ch02_pagekit import mark, verify  # noqa: E402

INK, OR, OR2, OR3, GREY, BLUE, PANEL = '#262626', '#C55A11', '#F8CBAD', '#FBE5D6', '#7F7F7F', '#1F4E79', '#F7F7F7'
for f in ('calibri.ttf', 'calibrib.ttf', 'consola.ttf', 'consolab.ttf'):
    font_manager.fontManager.addfont('C:/Windows/Fonts/' + f)
plt.rcParams['font.family'] = 'Calibri'
MONO = 'Consolas'
DPI = 600                       # Anurag, 31 Dec 2026 (it was 220)
MARKED = []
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


def save(fig, name):
    p = IMG / name
    fig.savefig(p, dpi=DPI, facecolor='white')
    plt.close(fig)
    # letters of 8.3 px or more (mark() sizes them for 300 dpi): readable when zoomed on a screen
    where, pt = mark(p, dpi=DPI)
    good, how = verify(p)
    ok(good, (name, how))
    # the clean copy goes out of the website (book/ is published): to clean-images/ch02/, which git ignores
    keep = IMG.parents[3] / 'clean-images' / 'ch02'
    keep.mkdir(parents=True, exist_ok=True)
    (IMG / 'clean' / name).replace(keep / name)
    MARKED.append(name)
    return name


def cells(items, x0, y, bw, bh=0.3, size=11, fill=OR3, numbers=True, back=True):
    for i, s in enumerate(items):
        ax.add_patch(Rectangle((x0 + i * bw, y), bw, bh, facecolor=fill, edgecolor=INK, lw=0.8))
        txt(x0 + i * bw + bw / 2, y + bh / 2, s, size, family=MONO, ha='center', va='center', color=INK,
            fontweight='bold')
        if numbers:
            txt(x0 + i * bw + bw / 2, y + bh + 0.13, str(i), 9, family=MONO, ha='center', va='center', color=BLUE)
        if back:
            txt(x0 + i * bw + bw / 2, y - 0.13, str(i - len(items)), 9, family=MONO, ha='center', va='center',
                color=OR)


def show(s):
    return '"' + s + '"' if isinstance(s, str) and '"' not in s else repr(s)


# ------------------------------------------------------------------ 2.1 a slice
def slice_fig(key, seq, start, stop, step):
    taken = list(range(*slice(start, stop, step).indices(len(seq))))
    got = seq[start:stop:step]
    ok((''.join(seq[i] for i in taken) if isinstance(seq, str) else [seq[i] for i in taken]) == got)
    n = len(seq)
    bw = min(0.36, 5.6 / n)
    w = max(6.3, 0.4 + n * bw + 0.3)
    fig = new(w, 1.75)
    x0 = 0.35
    items = list(seq) if isinstance(seq, str) else [show(v) for v in seq]
    cells(items, x0, 0.95, bw, size=11 if isinstance(seq, str) else 9)
    for k, i in enumerate(taken):
        ax.add_patch(Rectangle((x0 + i * bw + 0.03, 0.98), bw - 0.06, 0.24, facecolor=OR, edgecolor='none'))
        txt(x0 + i * bw + bw / 2, 1.1, items[i], 11 if isinstance(seq, str) else 9, family=MONO, ha='center',
            va='center', color='white', fontweight='bold')
        txt(x0 + i * bw + bw / 2, 0.55, str(k + 1), 8.5, ha='center', va='center', color=OR)
    real_stop = slice(start, stop, step).indices(n)[1]
    if stop is not None and 0 <= real_stop < n:
        ax.add_patch(Rectangle((x0 + real_stop * bw + 0.02, 0.92), bw - 0.04, 0.36, facecolor='none', edgecolor=OR,
                               lw=1.4, ls=(0, (2, 1.5))))
    for i, j in zip(taken, taken[1:]):
        ax.add_patch(FancyArrowPatch((x0 + i * bw + bw / 2, 0.7), (x0 + j * bw + bw / 2, 0.7),
                                     connectionstyle='arc3,rad=0.3' if step < 0 else 'arc3,rad=-0.3',
                                     arrowstyle='->', mutation_scale=8, color=OR, lw=1))
    a = '' if start is None else str(start)
    b = '' if stop is None else str(stop)
    label = f'[{a}:{b}:{step}]' if step != 1 else f'[{a}:{b}]'
    txt(x0, 1.6, f'{show(seq)}{label}  →  {show(got)}', 11, family=MONO, va='center', color=INK, fontweight='bold')
    txt(x0, 0.2, 'orange: taken, numbered in the order taken; dotted: the stop, never taken', 9, va='center',
        color=GREY)
    return save(fig, f'c02-web-slice-{key}.png'), taken


# ------------------------------------------------------------------ 2.2 split() and partition()
def split_fig(key, s, sep, how='split'):
    got = s.split(sep) if how == 'split' else s.partition(sep)
    n = len(s)
    bw = min(0.34, 5.5 / n)
    fig = new(6.3, 1.9)
    x0 = 0.35
    cells(list(s), x0, 1.05, bw, numbers=False, back=False)
    cut = []
    i = 0
    while True:
        k = s.find(sep, i)
        if k < 0 or (how == 'partition' and cut):
            break
        cut.append(k)
        i = k + len(sep)
    for k in cut:
        ax.add_patch(Rectangle((x0 + k * bw + 0.02, 1.07), len(sep) * bw - 0.04, 0.26, facecolor=OR,
                               edgecolor='none'))
        for j, ch in enumerate(sep):
            txt(x0 + (k + j) * bw + bw / 2, 1.2, ch, 11, family=MONO, ha='center', va='center', color='white',
                fontweight='bold')
    txt(x0, 1.7, f'{show(s)}.{how}({show(sep)})', 11, family=MONO, va='center', color=INK, fontweight='bold')
    txt(x0, 0.6, '→  ' + show(got), 11, family=MONO, va='center', color=OR, fontweight='bold')
    say = ('the cuts (orange) are left out; two cuts side by side leave "" between them' if how == 'split'
           else 'cut at the first one only; the separator is kept, in the middle of three')
    txt(x0, 0.22, say, 9, va='center', color=GREY)
    return save(fig, f'c02-web-split-{key}.png'), got


# ------------------------------------------------------------------ 2.2 a string built in a loop
def build_fig(key, rows, title):
    """rows: [(character, what is added, the string after)], made by the page from Python's trace"""
    h = 0.55 + 0.3 * (len(rows) + 1)
    fig = new(6.3, h)
    txt(0.2, h - 0.25, title, 11, family=MONO, va='center', color=INK, fontweight='bold')
    y = h - 0.62
    for col, x in (('character', 0.3), ('what is added', 1.6), ('the new string', 3.8)):
        txt(x, y, col, 9.5, va='center', color=GREY, fontweight='bold')
    for k, (ch, add, after) in enumerate(rows):
        y = h - 0.92 - k * 0.3
        if k % 2 == 0:
            ax.add_patch(Rectangle((0.15, y - 0.14), 6.0, 0.28, facecolor=PANEL, edgecolor='none'))
        txt(0.3, y, show(ch), 10.5, family=MONO, va='center', color=INK)
        txt(1.6, y, show(add), 10.5, family=MONO, va='center', color=OR, fontweight='bold')
        txt(3.8, y, show(after), 10.5, family=MONO, va='center', color=INK)
    return save(fig, f'c02-web-build-{key}.png')


# ------------------------------------------------------------------ 2.3 a list before and after each method
def list_fig(key, start, ops):
    """ops: [(call, what it gives back, the list after)], each made by Python on the page"""
    h = 0.55 + 0.42 * (len(ops) + 1)
    fig = new(6.3, h)
    txt(0.2, h - 0.25, 'cart = ' + show(start), 11, family=MONO, va='center', color=INK, fontweight='bold')
    for col, x in (('the call', 0.2), ('gives back', 2.55), ('cart after it', 3.6)):
        txt(x, h - 0.6, col, 9.5, va='center', color=GREY, fontweight='bold')
    for k, (call, back, after) in enumerate(ops):
        y = h - 0.95 - k * 0.42
        txt(0.2, y, call, 10, family=MONO, va='center', color=INK, fontweight='bold')
        txt(2.55, y, show(back), 10, family=MONO, va='center', color=OR, fontweight='bold')
        x = 3.6
        for item in after:
            s = show(item)
            w = 0.12 + 0.075 * len(s)
            ax.add_patch(Rectangle((x, y - 0.13), w, 0.26, facecolor=OR3, edgecolor=INK, lw=0.7))
            txt(x + w / 2, y, s, 9, family=MONO, ha='center', va='center', color=INK)
            x += w
    return save(fig, f'c02-web-list-{key}.png')


# ------------------------------------------------------------------ 2.4 += on a list, += on a tuple
def tuple_fig(key):
    a = [1, 2]
    b = a
    a += [3]
    t = (1, 2)
    u = t
    t += (3,)
    ok(a is b and b == [1, 2, 3] and t is not u and u == (1, 2) and t == (1, 2, 3))
    fig = new(6.3, 2.1)
    for x0, title, rows in ((0.2, 'a list: changed in place', [('a', 0.85), ('b', 0.85)]),
                            (3.35, 'a tuple: a new tuple is made', [('t', 1.15), ('u', 0.45)])):
        txt(x0, 1.9, title, 10.5, va='center', color=INK, fontweight='bold')
    txt(0.2, 1.58, 'a = [1, 2]; b = a; a += [3]', 9.5, family=MONO, va='center', color=GREY)
    txt(3.35, 1.58, 't = (1, 2); u = t; t += (3,)', 9.5, family=MONO, va='center', color=GREY)
    for i, v in enumerate(b):
        ax.add_patch(Rectangle((1.2 + i * 0.4, 0.7), 0.4, 0.3, facecolor=OR3, edgecolor=OR, lw=1.2))
        txt(1.4 + i * 0.4, 0.85, str(v), 11, family=MONO, ha='center', va='center', color=INK, fontweight='bold')
    for nm, y in (('a', 1.1), ('b', 0.6)):
        txt(0.6, y, nm, 11, family=MONO, ha='right', va='center', color=BLUE, fontweight='bold')
        ax.add_patch(FancyArrowPatch((0.65, y), (1.18, 0.85), arrowstyle='->', mutation_scale=9, color=BLUE, lw=1))
    for nm, y, val in (('t', 1.15, t), ('u', 0.45, u)):
        for i, v in enumerate(val):
            ax.add_patch(Rectangle((4.3 + i * 0.4, y - 0.15), 0.4, 0.3, facecolor=OR3 if nm == 't' else PANEL,
                                   edgecolor=OR if nm == 't' else GREY, lw=1.2))
            txt(4.5 + i * 0.4, y, str(v), 11, family=MONO, ha='center', va='center', color=INK, fontweight='bold')
        txt(3.75, y, nm, 11, family=MONO, ha='right', va='center', color=BLUE, fontweight='bold')
        ax.add_patch(FancyArrowPatch((3.8, y), (4.28, y), arrowstyle='->', mutation_scale=9, color=BLUE, lw=1))
    txt(0.2, 0.2, 'one list, two names: b sees the change', 9, va='center', color=GREY)
    txt(3.35, 0.2, 'two tuples: u still names the old one', 9, va='center', color=GREY)
    return save(fig, f'c02-web-tuple-{key}.png')


# ------------------------------------------------------------------ 2.5 a dictionary filled in a loop
def count_fig(key, items):
    count, rows = {}, []
    for s in items:
        old = count.get(s, 0)
        count[s] = old + 1
        rows.append((s, old, dict(count)))
    h = 0.55 + 0.3 * (len(rows) + 1)
    fig = new(6.3, h)
    txt(0.2, h - 0.25, 'count[s] = count.get(s, 0) + 1', 11, family=MONO, va='center', color=INK, fontweight='bold')
    for col, x in (('s', 0.3), ('get gives', 1.0), ('count after the line', 2.2)):
        txt(x, h - 0.6, col, 9.5, va='center', color=GREY, fontweight='bold')
    for k, (s, old, after) in enumerate(rows):
        y = h - 0.9 - k * 0.3
        if k % 2 == 0:
            ax.add_patch(Rectangle((0.15, y - 0.14), 6.0, 0.28, facecolor=PANEL, edgecolor='none'))
        txt(0.3, y, show(s), 10.5, family=MONO, va='center', color=INK)
        txt(1.0, y, str(old), 10.5, family=MONO, va='center', color=OR, fontweight='bold')
        txt(2.2, y, show(after), 10.5, family=MONO, va='center', color=INK)
    return save(fig, f'c02-web-count-{key}.png'), count


# ------------------------------------------------------------------ 2.6 the values of each turn
def turns_fig(key, turns, hi):
    """turns: [(label, call, set of values)]; hi: the largest value drawn on the number line"""
    h = 0.35 + 0.47 * len(turns)
    fig = new(6.3, h)
    x0 = 2.4
    u = min(0.3, 3.3 / (hi + 1))
    for k, (label, call, vals) in enumerate(turns):
        y = h - 0.35 - k * 0.47
        txt(0.15, y + 0.06, label, 10, va='center', color=INK, fontweight='bold')
        txt(0.15, y - 0.13, call, 9, family=MONO, va='center', color=GREY)
        ax.plot([x0 - 0.1, x0 + hi * u + 0.1], [y, y], color=GREY, lw=0.8)
        for v in range(hi + 1):
            ax.plot([x0 + v * u] * 2, [y - 0.04, y + 0.04], color=GREY, lw=0.6)
            txt(x0 + v * u, y - 0.15, str(v), 8.5, family=MONO, ha='center', va='center', color=GREY)
        for v in vals:
            ax.add_patch(Circle((x0 + v * u, y), 0.055, facecolor=OR, edgecolor=OR))
        txt(x0 + hi * u + 0.3, y, ', '.join(map(str, sorted(vals))), 9.5, family=MONO, va='center', color=OR,
            fontweight='bold')
    return save(fig, f'c02-web-turns-{key}.png')
