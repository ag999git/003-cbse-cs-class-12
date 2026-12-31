"""Chapter 7 Stack: the figures of the online pages (31 Dec 2026; online plan v1, section 4, O7-1 to O7-12 approved).
Drawn at 600 dpi in the printed chapter's style. Every stack in a picture is made here by list operations and asserted;
no value is typed into a picture.
  back_screens()    the app's Back button: four screens opened, Back pops the top one (7.1; print's old figure,
                    redrawn with "screens" and numbered in the order they were opened)
  undo()            an editor's Undo: the changes on a stack, Undo pops the last (7.1)
  recently_viewed() a shopping app's recently viewed list: pushed in order, shown from the top (7.1)
  undo_redo()       Undo and Redo with two stacks, in three frames (7.1, beyond the syllabus)
  under_over()      underflow and overflow side by side (7.2)
  height_graph()    the size of the stack through the ten steps of Table 7.3 (7.2)
  pop_ends()        pop() against pop(0): the items that move (7.3)
  two_names()       two names for one list: codes in the program, stack in the function (7.4)
  global_local()    the global list against a new local name (7.4)
  pattern_pop_one(), pattern_display()   the other two answer patterns as flowcharts, by algo_lib (Practise)
  brackets_height() the height of the parentheses stack for the two printed expressions (7.5)
  brackets_paths()  Figure 7.5 six times, the steps of one kind of character in orange (See it: matching parentheses)
  mind_map()        the chapter's mind map, for the chapter's page (O7-9): the five sections and the 3-mark answer
Every picture is marked "(c) Anurag Gupta" by 50-tools/watermark_v1.py and checked by verify(); the clean copies go to
clean-images/ch07/ (not published). Run on its own to draw them all:
    py -3.12 -X utf8 tools/ch07_figures.py"""
import sys
import tempfile
from pathlib import Path

import ch07_common as K
from ch07_common import IMG, ok

sys.path.insert(0, str(K.PROJECT / '50-tools'))
import algo_lib as A  # noqa: E402
from watermark_v1 import mark, verify  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Rectangle  # noqa: E402
from PIL import Image, ImageChops  # noqa: E402

DPI = 600
ORANGE, PALE, INK, GREY = '#C55A11', '#FBE5D6', '#262626', '#7F7F7F'
MONO = 'Consolas'
MARKED = []


def finish(p):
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


def arrow(ax, a, b, color=ORANGE, lw=1.2):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=10, color=color, lw=lw))


def stack(ax, cx, base, items, w=1.1, h=0.30, shade_top=False, mono=True, size=9.5, top_label=None, fc=None):
    """A stack standing up: items[0] at the bottom; the top shaded if asked; a label beside the top item."""
    ax.plot([cx - w / 2 - 0.08, cx + w / 2 + 0.08], [base, base], color=INK, lw=1.0)
    for i, v in enumerate(items):
        top = i == len(items) - 1
        hot = top and shade_top
        ax.add_patch(Rectangle((cx - w / 2, base + i * h), w, h, fc=(fc or (PALE if hot else 'white')),
                               ec=ORANGE if hot else INK, lw=0.9))
        ax.text(cx, base + i * h + h / 2, str(v), ha='center', va='center', fontsize=size,
                family=MONO if mono else None, color=INK)
    if top_label and items:
        ax.text(cx + w / 2 + 0.08, base + (len(items) - 0.5) * h, top_label, ha='left', va='center', fontsize=9,
                color=ORANGE)
    return base + len(items) * h


def title(ax, x, y, s, color=INK, size=10, mono=False):
    ax.text(x, y, s, ha='center', va='top', fontsize=size, weight='bold', color=color, family=MONO if mono else None)


# ------------------------------------------------------------------ 7.1 three stacks in apps
def back_run():
    screens = []
    for s in ['1 Home', '2 Kurtas', '3 Kurta K4417', '4 Size chart']:
        screens.append(s)                     # each screen opened is pushed
    before = list(screens)
    gone = screens.pop()                      # Back pops the top screen
    ok(before[-1] == '4 Size chart' and gone == '4 Size chart' and screens[-1] == '3 Kurta K4417')
    return before, gone, screens


def back_screens():
    before, gone, after = back_run()
    fig, ax = canvas(6.6, 2.35)
    title(ax, 1.30, 2.30, 'Four screens opened: four pushes')
    stack(ax, 1.30, 0.45, before, w=1.55, h=0.38, shade_top=True, mono=False, size=10, top_label='on the screen')
    arrow(ax, (2.95, 1.10), (3.65, 1.10))
    ax.text(3.30, 1.20, 'Back', ha='center', va='bottom', fontsize=10, weight='bold', color=ORANGE)
    ax.text(3.30, 1.00, f'pops "{gone[2:]}"', ha='center', va='top', fontsize=9, color=ORANGE)
    title(ax, 4.65, 2.30, 'After Back: one pop')
    stack(ax, 4.65, 0.45, after, w=1.55, h=0.38, mono=False, size=10, top_label='on the screen')
    ax.text(3.2, 0.12, 'The numbers give the order the screens were opened in: 1 first, 4 last.', ha='center',
            va='bottom', fontsize=9, color=GREY)
    return save(fig, 'c07-back-screens.png'), (before, gone, after)


def undo_run():
    changes = []
    for ch in ['type "Sale"', 'make it bold', 'colour it red']:
        changes.append(ch)
    before = list(changes)
    undone = changes.pop()
    ok(undone == 'colour it red' and changes == ['type "Sale"', 'make it bold'])
    return before, undone, changes


def undo():
    before, undone, after = undo_run()
    fig, ax = canvas(6.4, 1.95)
    title(ax, 1.45, 1.90, 'Three changes made')
    stack(ax, 1.45, 0.35, before, w=1.6, h=0.36, shade_top=True, mono=False, size=10, top_label='the last change')
    arrow(ax, (3.10, 0.90), (3.85, 0.90))
    ax.text(3.47, 1.00, 'Undo', ha='center', va='bottom', fontsize=10, weight='bold', color=ORANGE)
    ax.text(3.47, 0.80, 'pops the last change', ha='center', va='top', fontsize=9, color=ORANGE)
    title(ax, 5.0, 1.90, 'After Undo')
    stack(ax, 5.0, 0.35, after, w=1.6, h=0.36, mono=False, size=10)
    return save(fig, 'c07-undo.png'), (before, undone, after)


def viewed_run():
    viewed = []
    for p in ['Kurta', 'Jeans', 'Sneakers', 'Cap']:
        viewed.append(p)
    shown = viewed[::-1][:3]
    ok(shown == ['Cap', 'Sneakers', 'Jeans'])
    return viewed, shown


def recently_viewed():
    viewed, shown = viewed_run()
    fig, ax = canvas(6.4, 2.05)
    title(ax, 1.45, 2.00, 'Viewed in this order (pushed)')
    stack(ax, 1.45, 0.35, viewed, w=1.4, h=0.34, shade_top=True, mono=False, size=10, top_label='viewed last')
    arrow(ax, (3.0, 0.95), (3.75, 0.95))
    ax.text(3.37, 1.05, 'viewed[::-1]', ha='center', va='bottom', fontsize=9, family=MONO, color=ORANGE)
    title(ax, 5.0, 2.00, '"Recently viewed" in the app')
    for i, s in enumerate(shown):
        y = 1.45 - i * 0.40
        ax.add_patch(Rectangle((4.2, y), 1.6, 0.32, fc=PALE if i == 0 else 'white', ec=ORANGE if i == 0 else INK,
                               lw=0.9))
        ax.text(5.0, y + 0.16, s, ha='center', va='center', fontsize=10)
    ax.text(5.0, 0.18, 'the top first; the first three shown', ha='center', va='bottom', fontsize=9, color=GREY)
    return save(fig, 'c07-recently-viewed.png'), (viewed, shown)


def undo_redo_run():
    undo_s, redo_s, frames = [], [], []
    for ch in ['A', 'B', 'C']:                   # typing pushes on the Undo stack
        undo_s.append(ch)
    frames.append(('typed A, B, C', list(undo_s), list(redo_s)))
    for _ in range(2):                           # Undo: pop from Undo, push on Redo
        redo_s.append(undo_s.pop())
    frames.append(('Undo, Undo', list(undo_s), list(redo_s)))
    undo_s.append(redo_s.pop())                  # Redo: pop from Redo, push on Undo
    frames.append(('Redo', list(undo_s), list(redo_s)))
    ok(frames[1][1:] == (['A'], ['C', 'B']) and frames[2][1:] == (['A', 'B'], ['C']))
    return frames


def undo_redo():
    frames = undo_redo_run()
    fig, ax = canvas(6.6, 2.05)
    for k, (lab, u, r) in enumerate(frames):
        x0 = 0.25 + k * 2.2
        title(ax, x0 + 1.0, 2.0, f'{k + 1}. {lab}', color=ORANGE if k else INK)
        stack(ax, x0 + 0.45, 0.45, u, w=0.6, h=0.30, shade_top=bool(u))
        stack(ax, x0 + 1.55, 0.45, r, w=0.6, h=0.30, shade_top=bool(r))
        ax.text(x0 + 0.45, 0.38, 'Undo', ha='center', va='top', fontsize=9, color=GREY)
        ax.text(x0 + 1.55, 0.38, 'Redo', ha='center', va='top', fontsize=9, color=GREY)
    return save(fig, 'c07-undo-redo.png'), frames


# ------------------------------------------------------------------ 7.2
def under_over():
    MAX = 3
    empty, full = [], [2400, 3100, 1800]
    ok(len(empty) == 0 and len(full) == MAX)
    fig, ax = canvas(6.4, 2.1)
    title(ax, 1.55, 2.05, 'Underflow: a pop on an empty stack')
    ax.plot([0.95, 2.15], [0.55, 0.55], color=INK, lw=1.0)
    ax.text(1.55, 0.95, '(nothing here)', ha='center', va='center', fontsize=9, color=GREY)
    ax.text(1.55, 0.45, 'pop()  →  nothing to give', ha='center', va='top', fontsize=9.5, color=ORANGE)
    title(ax, 4.85, 2.05, f'Overflow: a push on a full stack (MAX = {MAX})')
    top = stack(ax, 4.85, 0.55, full, w=1.1, h=0.30)
    ax.add_patch(Rectangle((4.30, top + 0.05), 1.1, 0.30, fc='white', ec=ORANGE, lw=0.9, ls=(0, (2, 2))))
    ax.text(4.85, top + 0.20, '2750 ?', ha='center', va='center', fontsize=9.5, family=MONO, color=ORANGE)
    ax.text(4.85, 0.45, 'push(2750)  →  no room', ha='center', va='top', fontsize=9.5, color=ORANGE)
    return save(fig, 'c07-under-over.png')


TABLE_STEPS = [('push', 2400), ('push', 3100), ('push', 1800), ('pop', None), ('push', 2750), ('pop', None),
               ('peek', None), ('pop', None), ('pop', None), ('pop', None)]


def height_run():
    s, sizes = [], [0]
    for op, x in TABLE_STEPS:
        if op == 'push':
            s.append(x)
        elif op == 'pop' and s:
            s.pop()
        sizes.append(len(s))
    ok(sizes == [0, 1, 2, 3, 2, 3, 2, 2, 1, 0, 0], sizes)
    return sizes


def height_graph():
    sizes = height_run()
    fig = Figure(figsize=(6.4, 2.6))
    ax = fig.add_axes([0.08, 0.2, 0.9, 0.72])
    ax.step(range(len(sizes)), sizes, where='post', color=ORANGE, lw=2)
    ax.plot(range(len(sizes)), sizes, 'o', color=ORANGE, ms=4)
    ax.set_xticks(range(len(sizes)))
    labels = ['start'] + [f'{k}\n{op}' for k, (op, _) in enumerate(TABLE_STEPS, 1)]
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_yticks([0, 1, 2, 3])
    ax.set_ylabel('items on the stack', fontsize=9)
    ax.tick_params(axis='y', labelsize=9)
    ax.set_ylim(-0.2, 3.5)
    ax.grid(axis='y', color='#DDDDDD', lw=0.6)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.annotate('underflow', (10, 0), (8.6, 1.3), fontsize=9, color=ORANGE,
                arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=0.9))
    return save(fig, 'c07-height-graph.png'), sizes


# ------------------------------------------------------------------ 7.3
def pop_ends():
    a = [2400, 3100, 1800, 2750]
    b = list(a)
    top = b.pop()
    c_ = list(a)
    bottom = c_.pop(0)
    ok(top == 2750 and b == [2400, 3100, 1800] and bottom == 2400 and c_ == [3100, 1800, 2750])
    fig, ax = canvas(6.6, 2.45)
    B = 0.65
    title(ax, 1.55, 2.40, 'pop(): the top leaves', mono=False)
    stack(ax, 0.8, B, a, w=0.9, h=0.32)
    arrow(ax, (1.35, B + 3.5 * 0.32), (1.80, B + 3.5 * 0.32))
    stack(ax, 2.35, B, b, w=0.9, h=0.32)
    ax.text(1.57, B + 3.5 * 0.32 + 0.08, f'{top} leaves', ha='center', va='bottom', fontsize=9, color=ORANGE)
    ax.text(1.57, B - 0.10, 'nothing else moves', ha='center', va='top', fontsize=9, color=GREY)
    title(ax, 4.85, 2.40, 'pop(0): the bottom leaves', mono=False)
    stack(ax, 4.1, B, a, w=0.9, h=0.32)
    stack(ax, 5.6, B, c_, w=0.9, h=0.32)
    for i in range(3):
        arrow(ax, (4.6, B + (i + 1.5) * 0.32), (5.1, B + (i + 0.5) * 0.32), color=GREY, lw=0.9)
    ax.text(4.85, B - 0.10, f'{bottom} leaves from the bottom;', ha='center', va='top', fontsize=9, color=ORANGE)
    ax.text(4.85, B - 0.30, 'every other item moves down', ha='center', va='top', fontsize=9, color=GREY)
    return save(fig, 'c07-pop-ends.png'), (top, b, bottom, c_)


# ------------------------------------------------------------------ 7.4
def name_tag(ax, x, y, s):
    ax.add_patch(Rectangle((x - 0.45, y - 0.15), 0.9, 0.30, fc=PALE, ec=ORANGE, lw=0.9))
    ax.text(x, y, s, ha='center', va='center', fontsize=10, family=MONO, color=INK)


def list_box(ax, x, y, s, w=1.9):
    ax.add_patch(Rectangle((x - w / 2, y - 0.17), w, 0.34, fc='white', ec=INK, lw=1.0))
    ax.text(x, y, s, ha='center', va='center', fontsize=10, family=MONO, color=INK)


def two_names():
    codes = ['K4417']

    def push(stack, item):
        stack.append(item)
        return stack is codes
    same = push(codes, 'K2210')
    ok(same and codes == ['K4417', 'K2210'])
    fig, ax = canvas(6.2, 1.9)
    title(ax, 3.1, 1.85, 'push(codes, "K2210"): two names, one list')
    name_tag(ax, 1.0, 1.25, 'codes')
    ax.text(1.0, 0.95, 'in the program', ha='center', va='top', fontsize=9, color=GREY)
    name_tag(ax, 1.0, 0.45, 'stack')
    ax.text(1.0, 0.15, 'in push()', ha='center', va='bottom', fontsize=9, color=GREY)
    list_box(ax, 4.3, 0.85, repr(codes), w=2.4)
    arrow(ax, (1.45, 1.25), (3.1, 0.95), color=INK, lw=1.0)
    arrow(ax, (1.45, 0.45), (3.1, 0.75), color=INK, lw=1.0)
    return save(fig, 'c07-two-names.png'), codes


def global_local():
    g = {}
    exec('big_orders = [2400, 3100]\ndef clear_stack():\n    big_orders = []\n    return big_orders\n'
         'inside = clear_stack()\n', g)
    ok(g['big_orders'] == [2400, 3100] and g['inside'] == [])
    fig, ax = canvas(6.2, 2.0)
    title(ax, 3.1, 1.95, 'Inside clear_stack(), big_orders = [] makes a new local name')
    name_tag(ax, 0.95, 1.20, 'big_orders')
    ax.text(0.95, 0.95, 'global', ha='center', va='top', fontsize=9, color=GREY)
    list_box(ax, 3.6, 1.20, repr(g['big_orders']), w=2.0)
    arrow(ax, (1.42, 1.20), (2.58, 1.20), color=INK, lw=1.0)
    name_tag(ax, 0.95, 0.45, 'big_orders')
    ax.text(0.95, 0.24, 'local, in clear_stack()', ha='center', va='top', fontsize=9, color=GREY)
    list_box(ax, 3.6, 0.45, '[]', w=2.0)
    arrow(ax, (1.42, 0.45), (2.58, 0.45), color=INK, lw=1.0)
    ax.text(4.75, 1.20, '← unchanged', ha='left', va='center', fontsize=9, color=ORANGE)
    ax.text(4.75, 0.45, '← gone when the\n    function ends', ha='left', va='center', fontsize=9, color=ORANGE)
    return save(fig, 'c07-global-local.png'), g['big_orders']


# ------------------------------------------------------------------ Practise: the other two patterns
N, E = A.Node, A.Edge
DEC, BOX = (1.45, 0.66), (1.40, 0.44)
POP_ONE = A.Algo('c07-pattern-pop-one', 'Pop one and return it', [
    N(1, 'start', 'def pop_...(stack):', (1.0, 2.55), next=2, size=(1.45, 0.34)),
    N(2, 'decision', 'Is the stack\nempty?', (1.0, 1.80), test='len(stack) == 0', yes=3, no=4, size=DEC),
    N(3, 'process', 'print the message\nreturn None', (2.75, 1.80), next=5, size=BOX),
    N(4, 'process', 'return stack.pop()', (1.0, 0.95), next=5, size=BOX),
    N(5, 'stop', 'End', (2.75, 0.95)),
], [E(1, 2), E(2, 3, 'Yes', out='right', into='left'), E(2, 4, 'No', out='bottom', into='top'),
    E(3, 5, out='bottom', into='top'), E(4, 5, out='right', into='left')])

DISPLAY = A.Algo('c07-pattern-display', 'Display without deleting', [
    N(1, 'start', 'def display_...(stack):', (1.0, 3.35), next=2, size=(1.55, 0.34)),
    N(2, 'decision', 'Is the stack\nempty?', (1.0, 2.60), test='len(stack) == 0', yes=3, no=4, size=DEC),
    N(3, 'process', 'print the message', (2.85, 2.60), next=6, size=BOX),
    N(4, 'decision', 'Another item?\n(stack[::-1])', (1.0, 1.55), test='more', yes=5, no=6, size=DEC),
    N(5, 'process', 'print(item)', (1.0, 0.65), next=4, size=BOX),
    N(6, 'stop', 'End', (2.85, 1.55)),
], [E(1, 2), E(2, 3, 'Yes', out='right', into='left'), E(2, 4, 'No', out='bottom', into='top'),
    E(3, 6, out='bottom', into='top'), E(4, 6, 'No', out='right', into='left'),
    E(4, 5, 'Yes', out='bottom', into='top'),
    E(5, 4, out='left', into='left', via=[(0.12, 0.65), (0.12, 1.55)])])


def flow_png(flow, path=None, suffix=''):
    from matplotlib.figure import Figure as F
    fs = F.savefig

    def s600(self, *a, **k):
        k['dpi'] = DPI
        return fs(self, *a, **k)
    flow.check()
    F.savefig = s600
    try:
        with tempfile.TemporaryDirectory() as tmp:
            p, _, _ = flow.draw(Path(tmp), path=path)
            im = Image.open(p).convert('RGB')
    finally:
        F.savefig = fs
    box = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox()
    pad = int(0.05 * DPI)
    im = im.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(im.width, box[2] + pad), min(im.height, box[3] + pad)))
    out = IMG / f'{flow.name}{suffix}.png'
    out.parent.joinpath('clean').mkdir(parents=True, exist_ok=True)
    im.save(out, dpi=(DPI, DPI))
    return finish(out)


def pattern_pop_one():
    return flow_png(POP_ONE)


def pattern_display():
    return flow_png(DISPLAY)


# ------------------------------------------------------------------ 7.5
def heights(expr):
    st, hs = [], []
    for ch in expr:
        if ch == '(':
            st.append(ch)
        elif ch == ')':
            if not st:
                hs.append(None)
                return hs
            st.pop()
        hs.append(len(st))
    return hs


EXPRS = ['((2+3)*(4/2))+2', '(2+3))']


def brackets_height():
    fig = Figure(figsize=(6.6, 2.4))
    res = []
    for k, ex in enumerate(EXPRS):
        hs = heights(ex)
        res.append(hs)
        ax = fig.add_axes([0.07 + k * 0.5, 0.25, 0.4, 0.6])
        xs = list(range(len(hs)))
        ys = [h if h is not None else 0 for h in hs]
        ax.step(xs, ys, where='mid', color=ORANGE, lw=2)
        ax.set_xticks(xs)
        ax.set_xticklabels(list(ex[:len(hs)]), fontsize=9, family=MONO)
        ax.set_yticks([0, 1, 2])
        ax.tick_params(axis='y', labelsize=9)
        ax.set_ylim(-0.3, 2.6)
        ax.grid(axis='y', color='#DDDDDD', lw=0.6)
        for s in ('top', 'right'):
            ax.spines[s].set_visible(False)
        ax.set_title(ex, fontsize=9.5, family=MONO)
        if hs[-1] is None:
            ax.annotate('nothing to pop', (len(hs) - 1, 0), (len(hs) - 3.2, 1.6), fontsize=9, color=ORANGE,
                        arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=0.9))
        else:
            ax.annotate('empty at the end', (len(hs) - 1, 0), (len(hs) - 4.5, 2.35), fontsize=9, color=ORANGE,
                        arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=0.9))
    fig.text(0.02, 0.55, 'items', rotation=90, fontsize=9, va='center')
    ok(res[0][-1] == 0 and max(res[0]) == 2 and res[1][-1] is None)
    return save(fig, 'c07-brackets-height.png'), res


# ------------------------------------------------------------------ See it: matching parentheses
# Figure 7.5 of the chapter (its BRACKETS, never redrawn by hand) with the steps of one character in orange
sys.path.insert(0, str(K.CH / 'tools'))
BRACKET_PATHS = {'start': [1, 2, 3], 'open': [3, 4, 5, 3], 'other': [3, 4, 6, 3], 'close': [3, 4, 6, 7, 9, 3],
                 'empty': [3, 4, 6, 7, 8, 11], 'end': [3, 10, 11]}


def brackets_paths():
    import figures_v4 as F75
    flow = F75.BRACKETS
    names = []
    for case, path in BRACKET_PATHS.items():
        for a, b in zip(path, path[1:]):           # every step of a path is a real arrow of Figure 7.5
            ok(any(e.src == a and (e.dst if isinstance(e.dst, int) else e.goes_to) == b for e in flow.edges), (case, a, b))
        names.append(flow_png(flow, path, f'-path-{case}'))
    return names


# ------------------------------------------------------------------ the mind map of the chapter (O7-9)
MAP = [
    ('7.1 Data structures and the stack', ['a linear data structure', 'added and removed at one end: the top',
                                           'LIFO: last in, first out']),
    ('7.2 The operations', ['push: on the top; gives nothing', 'pop: the top item off, and gives it',
                            'peek: only looks at the top', 'underflow: pop on empty · overflow: push on full']),
    ('7.3 A stack with a list', ['stack.append(x)', 'stack.pop()', 'stack[-1]', 'len(stack) == 0']),
    ('7.4 The stack as functions', ['push, pop, peek, display: small functions', 'test for empty before a pop',
                                    'display from the top: stack[::-1]']),
    ("7.5 The papers' programs", ['push the items that pass a test', 'pop all, pop one, or display',
                                  'brackets: ( pushed, ) pops one']),
]
CODE_LINES = {'stack.append(x)', 'stack.pop()', 'stack[-1]', 'len(stack) == 0'}
MAP_CHECK = ['stack.append(', 'stack.pop()', 'stack[-1]', 'len(stack) == 0', 'stack[::-1]', 'LIFO', 'Underflow',
             'Overflow', 'Stack Empty', 'pop all', 'pop one', 'display']
HALVES = [('Push the items that pass a test', ['for each item of the data', 'if it passes the test: append()']),
          ('Pop until empty, then the message', ['while stack: print(stack.pop())', 'then "Stack Empty", once'])]
PATTERNS = 'Four patterns: push the items that pass · pop one · pop all · display without deleting'


def mind_map():
    for head, _ in MAP:
        ok(('## ' + head + '\n') in K.MD, ('not a heading of the chapter', head))
    for s in MAP_CHECK:
        ok(s in K.MD, ('not in the chapter', s))
    for h, _ in HALVES:
        ok(h in K.MD, ('not a half of Figure 7.6', h))
    from matplotlib.patches import Ellipse, FancyBboxPatch
    W, H = 11.0, 8.1                     # the lowest 0.3 in is left clear for the watermark
    fig, ax = canvas(W, H)
    bw, bh = 3.45, 1.55
    left = [(0.25, y) for y in (6.3, 4.5, 2.7)]
    right = [(W - 0.25 - bw, y) for y in (5.65, 3.35)]
    cx, cy = W / 2, 4.5 + bh / 2
    ax.add_patch(Ellipse((cx, cy), 2.5, 1.2, facecolor=ORANGE, edgecolor=ORANGE))
    ax.text(cx, cy, 'Chapter 7\nStack', ha='center', va='center', fontsize=15, color='white', weight='bold')
    for (x, y), (head, points) in zip(left + right, MAP):
        on_left = x < cx
        ex, ey = (x + bw, y + bh / 2) if on_left else (x, y + bh / 2)
        ax.plot([cx + (-1.12 if on_left else 1.12), ex], [cy, ey], color=ORANGE, lw=1.6, zorder=0)
        ax.add_patch(FancyBboxPatch((x, y), bw, bh, boxstyle='round,pad=0.02,rounding_size=0.12',
                                    facecolor=PALE, edgecolor=ORANGE, lw=1.4))
        ax.text(x + 0.15, y + bh - 0.17, head, ha='left', va='top', fontsize=11.5, weight='bold', color=ORANGE)
        for k, s in enumerate(points):
            ax.text(x + 0.22, y + bh - 0.55 - k * 0.25, '• ' + s, ha='left', va='top', fontsize=9.5, color=INK,
                    family=MONO if s in CODE_LINES else None)
    # the band at the foot: the 3-mark answer's two halves (Figure 7.6) and its four patterns
    bx, by, bwid, bht = 0.25, 0.5, W - 0.5, 1.85
    ax.add_patch(FancyBboxPatch((bx, by), bwid, bht, boxstyle='round,pad=0.02,rounding_size=0.12',
                                facecolor='white', edgecolor=ORANGE, lw=1.4))
    ax.text(bx + 0.15, by + bht - 0.15, 'The 3-mark stack answer: two halves', ha='left', va='top', fontsize=11.5,
            weight='bold', color=ORANGE)
    ax.plot([bx + 0.2, bx + bwid - 0.2], [by + bht - 0.5, by + bht - 0.5], color=INK, lw=0.8)   # a dark rule: the watermark's line
    for k, (h, pts) in enumerate(HALVES):
        x = bx + 0.25 + k * (bwid / 2)
        ax.text(x, by + bht - 0.6, f'{k + 1}. {h}', ha='left', va='top', fontsize=10.5, weight='bold', color=INK)
        for j, s in enumerate(pts):
            ax.text(x + 0.2, by + bht - 0.95 - j * 0.27, '• ' + s, ha='left', va='top', fontsize=9.5, color=INK,
                    family=MONO if s.startswith('while') else None)
    ax.text(bx + 0.25, by + 0.2, PATTERNS, ha='left', va='center', fontsize=10, color=ORANGE, style='italic')
    return save(fig, 'c07-mind-map.png')


ALL = [back_screens, undo, recently_viewed, undo_redo, under_over, height_graph, pop_ends, two_names, global_local,
       pattern_pop_one, pattern_display, brackets_height, brackets_paths, mind_map]

if __name__ == '__main__':
    for f in ALL:
        r = f()
        print(f.__name__, r if isinstance(r, str) else r[0])
    print(len(MARKED), 'pictures marked;', K.checks[0], 'checks')
