"""Chapter 4 Exception handling: the figures of the online pages (28 Dec 2026, late night; online plan v1, section 4,
O4-1 to O4-9 approved). Drawn at 600 dpi in the printed chapter's style (Calibri and Consolas, deep orange):
  try_path(case)        Figure 4.1 with one run in orange: 'else' (nothing fails), 'caught', 'not-caught' (4.5, See it)
  family()              the family of exceptions, each line checked by issubclass() and __bases__ (4.2, Beyond)
  ask_again_flow()      the flowchart of "Ask again" (4.3), numbered as its steps
  app_flow()            the flowchart of the bill-split app (4.6)
  step_panels()         "The app catches 0" at three moments: the line that runs, and what is printed so far (4.3)
Figure 4.1 itself comes from the chapter (01-chapters/ch04-exception-handling/tools/figures_v1.py, its FLOW): the same
boxes and numbers, never redrawn by hand. Every picture is marked "© Anurag Gupta" by 50-tools/watermark_v1.py and
checked by verify(); the clean pictures go to clean-images/ch04/ (not published; git ignores it).
Imported by the page generators; run on its own to draw them all:  py -3.12 -X utf8 tools/ch04_figures.py"""
import sys

import ch04_common as K
from ch04_common import IMG, ok

sys.path.insert(0, str(K.CH / 'tools'))
sys.path.insert(0, str(K.PROJECT / '50-tools'))
import figures_v1 as F41  # noqa: E402  (the chapter's Figure 4.1; importing it sets 600 dpi for every figure)
import algo_lib as A  # noqa: E402
from watermark_v1 import mark, verify  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

INK, OR, OR2, OR3, GREY, PANEL = '#262626', '#C55A11', '#F8CBAD', '#FBE5D6', '#7F7F7F', '#F7F7F7'
for f in ('calibri.ttf', 'calibrib.ttf', 'consola.ttf', 'consolab.ttf'):
    font_manager.fontManager.addfont('C:/Windows/Fonts/' + f)
plt.rcParams['font.family'] = 'Calibri'
MONO = 'Consolas'
DPI = F41.DPI
MARKED = []
KEEP = K.ROOT / 'clean-images' / 'ch04'


def finish(p):
    """Mark the picture, check the mark, and move its clean copy out of the published folder."""
    p.with_name(p.stem + '-grey.png').unlink(missing_ok=True)      # algo_lib's grey copy is not used online
    mark(p, dpi=DPI)
    good, how = verify(p)
    ok(good, (p.name, how))
    KEEP.mkdir(parents=True, exist_ok=True)
    (p.parent / 'clean' / p.name).replace(KEEP / p.name)
    MARKED.append(p.name)
    return p.name


# ------------------------------------------------------------------ Figure 4.1 with one run in orange
PATHS = {'else': [1, 2, 3, 6, 7, 10, 11], 'caught': [1, 2, 3, 4, 5, 7, 10, 11], 'not-caught': [1, 2, 3, 4, 8, 9, 11]}


def try_path(case):
    flow = F41.FLOW
    flow.check()
    path = PATHS[case]
    for a, b in zip(path, path[1:]):          # every step of the path is a real arrow of Figure 4.1
        ok(any(e.src == a and e.dst == b for e in flow.edges), (case, a, b))
    p, _, _ = flow.draw(IMG, suffix=f'-path-{case}', path=path)
    return finish(p)


# ------------------------------------------------------------------ the family of exceptions
TREE = [('BaseException', None), ('KeyboardInterrupt', 'BaseException'), ('Exception', 'BaseException'),
        ('ArithmeticError', 'Exception'), ('ZeroDivisionError', 'ArithmeticError'), ('OverflowError', 'ArithmeticError'),
        ('LookupError', 'Exception'), ('IndexError', 'LookupError'), ('KeyError', 'LookupError'),
        ('ValueError', 'Exception'), ('TypeError', 'Exception'), ('NameError', 'Exception'),
        ('OSError', 'Exception'), ('FileNotFoundError', 'OSError'), ('ImportError', 'Exception'),
        ('ModuleNotFoundError', 'ImportError'), ('EOFError', 'Exception'), ('SyntaxError', 'Exception'),
        ('IndentationError', 'SyntaxError')]


def family():
    import builtins
    level = {}
    for name, parent in TREE:
        cls = getattr(builtins, name)
        if parent:
            ok(cls.__bases__[0] is getattr(builtins, parent), (name, parent))   # the drawn parent is Python's own
        level[name] = 0 if parent is None else level[parent] + 1
    ok(builtins.IOError is builtins.OSError)
    rows = [n for n, _ in TREE[1:]]
    w, h = 7.2, 0.34 * len(rows) + 0.6
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis('off')
    X = {0: 0.15, 1: 1.75, 2: 3.35, 3: 5.15}
    bw = {0: 1.4, 1: 1.45, 2: 1.6, 3: 1.85}
    y = {'BaseException': h - 0.4}
    for i, n in enumerate(rows):
        y[n] = h - 0.4 - 0.34 * i
    parent = dict(TREE)
    for n, _ in TREE:
        lv = level[n]
        x0 = X[lv]
        fill = OR2 if n == 'Exception' else (OR3 if lv >= 2 else PANEL)
        ax.add_patch(FancyBboxPatch((x0, y[n] - 0.12), bw[lv], 0.24, boxstyle='round,pad=0.02,rounding_size=0.05',
                                    facecolor=fill, edgecolor=OR if n == 'Exception' else INK, lw=0.8))
        label = n + ('  (IOError)' if n == 'OSError' else '')
        ax.text(x0 + 0.08, y[n], label, fontsize=9.5, family=MONO, va='center', color=INK,
                fontweight='bold' if lv <= 1 or n == 'Exception' else 'normal')
        p = parent[n]
        if p:
            px = X[level[p]] + 0.25
            ax.plot([px, px, x0], [y[p] - 0.12, y[n], y[n]], color=GREY, lw=0.8)
    ax.text(w - 0.1, 0.12, 'A handler for a name catches it and everything under it.', fontsize=9, ha='right',
            color=OR, style='italic')
    p = IMG / 'c04-family-of-exceptions.png'
    fig.savefig(p, dpi=DPI, facecolor='white')
    plt.close(fig)
    return finish(p)


# ------------------------------------------------------------------ two program flowcharts
def ask_again_flow():
    N, E = A.Node, A.Edge
    M, R = 1.6, 3.6
    nodes = [N(1, 'start', 'Start', (M, 4.1), next=2),
             N(2, 'process', 'bill = 1200', (M, 3.5), next=3),
             N(3, 'input', 'Read friends;\nint() of it', (M, 2.85), next=4, size=(1.35, 0.55)),
             N(4, 'decision', 'Did int()\nwork?', (M, 2.0), test='worked', yes=5, no=6),
             N(5, 'output', 'Print each\nshare', (M, 1.1), next=7),
             N(6, 'output', 'Print "Type a\nwhole number"', (R, 2.0), next=3, size=(1.4, 0.55)),
             N(7, 'stop', 'End', (M, 0.4))]
    edges = [E(1, 2), E(2, 3), E(3, 4), E(4, 5, 'Yes', out='bottom', into='top'),
             E(4, 6, 'No', out='right', into='left'), E(6, 3, out='top', into='right', via=[(R, 2.85)]),
             E(5, 7)]
    flow = A.Algo('c04-ask-again-flow', 'Ask again', nodes, edges)
    flow.check()
    p, _, _ = flow.draw(IMG)
    return finish(p)


def app_flow():
    N, E = A.Node, A.Edge
    L, M, R = 0.9, 2.8, 4.7
    nodes = [N(1, 'start', 'Start', (M, 5.0), next=2),
             N(2, 'input', 'Read the bill\nand the friends', (M, 4.35), next=3, size=(1.45, 0.55)),
             N(3, 'decision', 'A word\ntyped?', (M, 3.45), test='word', yes=4, no=5),
             N(4, 'output', 'except ValueError:\n"Type numbers only"', (R, 3.45), next=8, size=(1.75, 0.55)),
             N(5, 'decision', '0 friends?', (M, 2.45), test='zero', yes=6, no=7),
             N(6, 'output', 'except ZeroDivisionError:\n"At least one friend"', (L, 2.45), next=8, size=(1.75, 0.55)),
             N(7, 'output', 'else:\nprint each share', (M, 1.5), next=8, size=(1.45, 0.55)),
             N(8, 'output', 'finally:\n"Split over"', (M, 0.8), next=9, size=(1.45, 0.55)),
             N(9, 'stop', 'End', (M, 0.2))]
    edges = [E(1, 2), E(2, 3), E(3, 4, 'Yes', out='right', into='left'), E(3, 5, 'No', out='bottom', into='top'),
             E(5, 6, 'Yes', out='left', into='right'), E(5, 7, 'No', out='bottom', into='top'),
             E(4, 8, out='bottom', into='right', via=[(R, 0.8)]), E(6, 8, out='bottom', into='left', via=[(L, 0.8)]),
             E(7, 8), E(8, 9)]
    flow = A.Algo('c04-bill-split-app-flow', 'The bill-split app', nodes, edges)
    flow.check()
    p, _, _ = flow.draw(IMG)
    return finish(p)


# ------------------------------------------------------------------ "The app catches 0" at three moments
def steps_of(src, typed):
    """[(line, printed so far)] for each line run, by Python's own tracer; input() echoes what is typed."""
    import io
    import contextlib
    feed = iter(typed)
    out = io.StringIO()
    steps = []

    def fake_input(prompt=''):
        v = next(feed)
        print(prompt + v)
        return v

    def tr(frame, event, arg):
        if frame.f_code.co_filename == '<app>' and event == 'line':
            steps.append((frame.f_lineno, out.getvalue()))
        return tr
    code = compile(src, '<app>', 'exec')
    with contextlib.redirect_stdout(out):
        sys.settrace(tr)
        try:
            exec(code, {'input': fake_input})
        finally:
            sys.settrace(None)
    return steps, out.getvalue()


def step_panels():
    src = K.block('The app catches 0')
    lines = src.rstrip('\n').split('\n')
    steps, final = steps_of(src, ['0'])
    ok([n for n, _ in steps] == [2, 3, 4, 5, 7, 8, 9], [n for n, _ in steps])   # line 6 is skipped: line 5 failed;
    # line 7 is where Python checks whether the handler names the exception
    moments = [((5,), 'Line 5: 1200 / 0 throws ZeroDivisionError, so line 6 is skipped'),
               ((7, 8), 'Line 7 names ZeroDivisionError, so its block, line 8, runs'),
               ((9,), 'The program goes on after the try statement')]
    names = []
    for k, (line, words) in enumerate(moments, 1):
        before = dict(steps)                    # what was printed before each line ran
        printed_after = final if line[-1] == 9 else before[{5: 5, 8: 9}[line[-1]]]
        w, h = 7.0, 0.27 * len(lines) + 1.0
        fig = plt.figure(figsize=(w, h))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, w)
        ax.set_ylim(0, h)
        ax.axis('off')
        ax.text(0.15, h - 0.25, f'Step {k}: {words}', fontsize=11, color=OR, fontweight='bold', va='center')
        for i, ln in enumerate(lines, 1):
            yy = h - 0.6 - 0.27 * (i - 1)
            if i in line:
                ax.add_patch(Rectangle((0.15, yy - 0.12), 4.25, 0.24, facecolor=OR2, edgecolor=OR, lw=1))
            ax.text(0.22, yy, f'{i:>2}', fontsize=9, family=MONO, color=GREY, va='center')
            ax.text(0.55, yy, ln, fontsize=9.5, family=MONO, color=INK if i != 6 else GREY, va='center')
        ax.add_patch(Rectangle((4.6, 0.3), 2.25, h - 0.75, facecolor=PANEL, edgecolor=INK, lw=0.6))
        ax.text(4.7, h - 0.6, 'Printed so far', fontsize=9.5, color=OR, fontweight='bold', va='center')
        for j, pl in enumerate(printed_after.rstrip('\n').split('\n') if printed_after.strip() else []):
            ax.text(4.7, h - 0.95 - 0.25 * j, pl, fontsize=9, family=MONO, color=INK, va='center')
        p = IMG / f'c04-step-{k}.png'
        fig.savefig(p, dpi=DPI, facecolor='white')
        plt.close(fig)
        names.append(finish(p))
    return names, steps, final


if __name__ == '__main__':
    for c_ in PATHS:
        print('drew', try_path(c_))
    print('drew', family())
    print('drew', ask_again_flow())
    print('drew', app_flow())
    print('drew', step_panels()[0])
    print(len(MARKED), 'pictures marked; checks', K.checks[0])
