"""Chapter 3 Functions: the figures of the online pages (27 Dec 2026; online plan ch03-online-plan-v1.md, section 4).
Each figure is drawn from its program by the same rules as the book's figures (tools of the chapter folder
01-chapters/ch03-functions/tools/figures_v5.py to figures_v8.py), and every value it shows is made by running Python:
  flow_fig     the order in which the lines run (the form of Figure 3.2): traced by ch03_common.order()
  labels_fig   Dev's labels on the values of a call (Figure 3.3)
  pa_fig       parameters and arguments matched by place (the header above the call)
  trip_fig     the round trip of a call (Figure 3.4), also for a call inside a call
  scope_fig    the outer scope and the scope of each call (Figure 3.5), with the values traced at each return
  strip_fig    the sheet and the card in four panels (Figure 3.6)
  callchart    the flowchart of a function call
Used by ch03_pages.py. The book's own figures are copied, not redrawn (copy_print_figures)."""
import ast
import shutil
import sys
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch03_common import CH, IMG, ok, order  # noqa: E402

INK, OR, OR3, KEY, GREY, GREEN = '#262626', '#C55A11', '#FBE5D6', '#DEEAF6', '#7F7F7F', '#5A7F3A'
plt.rcParams['font.family'] = 'Calibri'
MONO = 'Consolas'
CW = 0.5498 / 72          # Consolas advance width, inches per point
SMALLEST = []
S = 10.5                  # code size on the web figures


def new(w, h):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis('off')
    return fig, ax


def txt(ax, x, y, s, size, **kw):
    SMALLEST.append(size)
    ax.text(x, y, s, fontsize=size, **kw)


def box(ax, x, y, w, h, fc, ec=INK, lw=0.8, r=0.06, **kw):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, **kw))


def arrow(ax, a, b, color=OR, rad=0.0, lw=1.1, style='-|>', ls='-'):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=10, color=color, lw=lw, linestyle=ls,
                                 connectionstyle=f'arc3,rad={rad}', shrinkA=1, shrinkB=1, zorder=6))


def disc(ax, x, y, n, hot=False):
    ax.add_patch(Circle((x, y), 0.115, fc=OR if hot else 'white', ec=OR, lw=1.0, zorder=7))
    txt(ax, x, y - 0.005, str(n), 9.5, ha='center', va='center', color='white' if hot else OR, weight='bold', zorder=8)


def save(fig, name):
    fig.savefig(IMG / name, dpi=600)          # 600 dpi (Anurag, 31 Dec 2026; it was 200)
    plt.close(fig)
    return name


def code_lines(ax, x0, ytop, lines, lh, size=S, numbers=True, comment_color=GREEN):
    """Draw numbered code lines; a comment (from #) in green, as the book prints it."""
    cw = CW * size
    for k, line in enumerate(lines):
        y = ytop - k * lh
        if numbers:
            txt(ax, x0 - 0.12, y, str(k + 1), 9, family=MONO, color=GREY, va='center', ha='right')
        if '#' in line and not line.strip().startswith(('"', "'")):
            i = line.index('#')
            txt(ax, x0, y, line[:i], size, family=MONO, color=INK, va='center')
            txt(ax, x0 + i * cw, y, line[i:], size, family=MONO, color=comment_color, va='center', style='italic')
        else:
            txt(ax, x0, y, line, size, family=MONO, color=INK, va='center')


# ------------------------------------------------------------------ flow of execution (Figure 3.2's form)
def def_lines(src):
    """The line numbers that belong to the definitions (def lines and their bodies)."""
    tree = ast.parse(src)
    out = set()
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            out.update(range(n.lineno, n.end_lineno + 1))
    return out


def flow_fig(name, src, note=''):
    """The program with its definitions above a dashed line, a grey 'read' box beside them, and the step numbers of
    the order in which the lines run in orange discs (a call in full orange). Returns (file name, order)."""
    lines = src.rstrip('\n').split('\n')
    seq = order(src)
    dl = def_lines(src)
    ok(sorted(dl) == list(range(1, max(dl) + 1)), (name, 'definitions first'))
    lh, cw = 0.3, CW * S
    width = max(len(s) for s in lines) * cw
    per = {}
    for step, ln in enumerate(seq, 1):
        per.setdefault(ln, []).append(step)
    most = max(len(v) for v in per.values())
    W = 0.7 + width + 0.25 + 0.75 + max(3, most) * 0.3 + 0.2
    H = len(lines) * lh + (1.05 if note else 0.8)
    fig, ax = new(W, H)
    x0, ytop = 0.55, H - 0.35
    box(ax, x0 - 0.42, ytop - (len(lines) - 1) * lh - 0.18, 0.42 + width + 0.2, len(lines) * lh + 0.06, '#F7F7F7',
        ec=GREY, lw=0.6)
    code_lines(ax, x0, ytop, lines, lh)
    nd = max(dl)
    ysep = ytop - (nd - 0.5) * lh
    ax.plot([x0 - 0.42, x0 + width + 0.2], [ysep, ysep], color=OR, lw=1.0, ls=(0, (4, 2)))
    xr = x0 + width + 0.35
    box(ax, xr, ysep + 0.04, 0.62, nd * lh - 0.1, '#EDEDED', ec=GREY, lw=0.6, r=0.05)
    txt(ax, xr + 0.31, ysep + nd * lh / 2, 'read', 9.5, ha='center', va='center', color=GREY, weight='bold')
    calls = {ln for ln in per if ln > nd and any(seq[s] <= nd for s in [k for k in per[ln] if k < len(seq)])}
    for ln, steps in per.items():
        y = ytop - (ln - 1) * lh
        xs = xr + 0.82 if ln <= nd else xr
        for j, st in enumerate(steps):
            disc(ax, xs + 0.12 + j * 0.3, y, st, hot=(ln in calls))
    txt(ax, x0 - 0.42, ytop - len(lines) * lh - 0.15, 'the order in which the lines run: ' + ', '.join(map(str, seq)),
        10, va='center', color=INK, weight='bold')
    if note:
        txt(ax, x0 - 0.42, ytop - len(lines) * lh - 0.42, note, 9.5, va='center', color=GREY)
    return save(fig, name), seq


# ------------------------------------------------------------------ Dev's labels (Figure 3.3's form)
def tag(ax, x, y, s, local, size=10):
    w = len(s) * CW * size + 0.19
    h = 0.24
    pts = [(x, y + h / 2), (x + 0.1, y + h), (x + w, y + h), (x + w, y), (x + 0.1, y)]
    ax.add_patch(Polygon(pts, closed=True, fc=OR3 if local else KEY, ec=OR if local else INK, lw=0.7, zorder=4))
    ax.add_patch(Circle((x + 0.09, y + h / 2), 0.024, fc='white', ec=INK, lw=0.5, zorder=5))
    txt(ax, x + 0.16, y + h / 2, s, size, family=MONO, va='center', zorder=6)
    return x, y + h / 2, x + w


def card(ax, x, y, s, w=0.7, h=0.42, faded=False, size=10.5, laminated=True):
    ec = GREY if faded else INK
    box(ax, x, y, w, h, '#EEF5FB' if laminated else 'white', ec=ec, lw=1.4 if laminated else 0.7, r=0.04)
    if laminated:
        ax.plot([x + 0.06, x + 0.2], [y + h - 0.07, y + 0.07], color='white', lw=2.2, zorder=3)
    txt(ax, x + w / 2, y + h / 2, s, size, ha='center', va='center', color=GREY if faded else INK, zorder=4,
        family=MONO)


def call_parts(call):
    """'line_total(499, 2)' -> ('line_total', ['499', '2'])."""
    e = ast.parse(call, mode='eval').body
    return e.func.id, [ast.get_source_segment(call, a) for a in e.args], [k.arg for k in e.keywords]


def labels_fig(name, header, call, caption=''):
    """The call (Meera's desk) and the header (Dev's labels); each value a card with Dev's label tied on."""
    hd = ast.parse(header + '\n    pass').body[0]
    params = [a.arg for a in hd.args.args]
    fname, args, kws = call_parts(call)
    ok(not kws and len(args) == len(params), (name, 'a positional call with every argument'))
    cw = CW * S
    W = max(6.8, 0.2 + len(call) * cw + 0.6 + len(header) * cw + 0.2)
    H = 2.2
    fig, ax = new(W, H)
    hx = W - 0.15 - len(header) * cw
    txt(ax, 0.15, H - 0.2, "Meera's desk: the call", 10, weight='bold', color=INK, va='center')
    txt(ax, 0.15, H - 0.5, call, S, family=MONO, va='center')
    txt(ax, hx, H - 0.2, "Dev's labels: the header", 10, weight='bold', color=OR, va='center')
    txt(ax, hx, H - 0.5, header, S, family=MONO, va='center')
    n = len(args)
    span = (W - 0.6) / n
    for k, (a, p) in enumerate(zip(args, params)):
        xa = 0.15 + (call.index(a, len(fname)) + len(a) / 2) * cw
        i = header.index(p, header.index('('))
        xp = hx + (i + len(p) / 2) * cw
        ax.add_patch(plt.Rectangle((hx + i * cw - 0.02, H - 0.61), len(p) * cw + 0.04, 0.22, fc=OR3, ec='none', zorder=0))
        cx = 0.4 + k * span
        cwid = max(0.7, len(a) * CW * 10.5 + 0.3)
        card(ax, cx, 0.5, a, w=cwid)
        arrow(ax, (xa, H - 0.64), (cx + cwid / 2, 0.95), color=INK, lw=1.0)
        x1, ym, x2 = tag(ax, cx + cwid + 0.15, 0.82, p, local=True)
        ax.plot([cx + cwid, x1 + 0.09], [0.71, ym], color=GREY, lw=0.7, zorder=3)
        arrow(ax, (xp, H - 0.64), ((x1 + x2) / 2 + 0.05, ym + 0.13), color=OR, lw=1.0)
    txt(ax, 0.15, 0.15, caption or 'The first value gets the first label, the second the second. They come off when the job ends.',
        9.5, va='center')
    return save(fig, name)


# ------------------------------------------------------------------ parameters and arguments
def pa_fig(name, header, call):
    """The header above the call, each parameter joined to the argument in its place."""
    hd = ast.parse(header + '\n    pass').body[0]
    params = [a.arg for a in hd.args.args]
    fname, args, kws = call_parts(call)
    cw = CW * 11.5
    W = max(5.6, 1.9 + max(len(header), len(call)) * cw + 0.3)
    fig, ax = new(W, 1.6)
    x0 = 1.75
    txt(ax, 0.12, 1.22, 'header:', 10, va='center', color=OR, weight='bold')
    txt(ax, 0.12, 0.98, 'parameters', 9.5, va='center', color=OR)
    txt(ax, 0.12, 0.5, 'call:', 10, va='center', color=INK, weight='bold')
    txt(ax, 0.12, 0.26, 'arguments', 9.5, va='center', color=INK)
    txt(ax, x0, 1.1, header, 11.5, family=MONO, va='center')
    txt(ax, x0, 0.38, call, 11.5, family=MONO, va='center')
    pos = len(fname) + 1
    for k, (p, a) in enumerate(zip(params, args)):
        i = header.index(p, header.index('('))
        j = call.index(a, pos)
        pos = j + len(a)
        ax.add_patch(plt.Rectangle((x0 + i * cw - 0.02, 0.98), len(p) * cw + 0.04, 0.25, fc=OR3, ec='none', zorder=0))
        ax.add_patch(plt.Rectangle((x0 + j * cw - 0.02, 0.26), len(a) * cw + 0.04, 0.25, fc=KEY, ec='none', zorder=0))
        ax.plot([x0 + (j + len(a) / 2) * cw, x0 + (i + len(p) / 2) * cw], [0.53, 0.96], color=OR, lw=1.1)
        txt(ax, x0 + (i + len(p) / 2) * cw, 1.42, f'{k + 1}', 9.5, ha='center', va='center', color=OR, weight='bold')
    return save(fig, name)


# ------------------------------------------------------------------ the round trip (Figure 3.4's form)
def trip_fig(name, defs, line, stages):
    """defs: {function name: its definition lines}; line: the calling line; stages: one dict per call, in the order
    Python makes them: {'fn', 'call' (the text of the call in the line as it then stands), 'arg', 'result', 'notes'
    (two lines of what the body does)}. Drawn as one row per stage: the line with the call boxed, the definition at the
    right, the argument going in and the value coming back; under the rows, the line as it finally stands."""
    cw = CW * S
    rows = len(stages)
    rh = 1.7
    W = 7.0
    H = rows * rh + 0.7
    fig, ax = new(W, H)
    cur = line
    for r, st in enumerate(stages):
        ytop = H - 0.3 - r * rh
        txt(ax, 0.12, ytop, f'Call {r + 1}' if rows > 1 else "The call: Meera's desk", 10, weight='bold', color=OR,
            va='center')
        y = ytop - 0.38
        txt(ax, 0.2, y, cur, S, family=MONO, va='center', zorder=3)
        i = cur.index(st['call'])
        c0, c1 = 0.2 + i * cw, 0.2 + (i + len(st['call'])) * cw
        ax.add_patch(FancyBboxPatch((c0 - 0.015, y - 0.15), c1 - c0 + 0.03, 0.3, boxstyle='round,pad=0,rounding_size=0.04',
                                    fc='none', ec=OR, lw=1.0, zorder=4))
        dl = defs[st['fn']]
        dx = 3.75
        dw = max(len(s) for s in dl) * cw + 0.3
        lh = 0.26
        box(ax, dx - 0.15, y - (len(dl) - 1) * lh - 0.17, dw, len(dl) * lh + 0.12, '#F7F7F7', ec=GREY, lw=0.6)
        for k, s in enumerate(dl):
            txt(ax, dx, y - k * lh, s, S, family=MONO, va='center', zorder=3)
        a = st['arg']
        ai = cur.index(a, i)
        arrow(ax, (0.2 + (ai + len(a) / 2) * cw, y + 0.16), (dx + 0.6, y + 0.15), rad=-0.15, lw=1.1)
        txt(ax, (c1 + dx) / 2 - 0.2, y + 0.5, f'{a} goes in', 9.5, va='center', color=OR)
        arrow(ax, (dx - 0.17, y - (len(dl) - 1) * lh), ((c0 + c1) / 2 + 0.2, y - 0.17), rad=-0.25, color=INK, lw=1.1)
        txt(ax, 0.2, y - 0.5, f'{st["result"]} comes back', 9.5, va='center', color=INK)
        for k, s in enumerate(st['notes']):
            txt(ax, dx - 0.1, y - (len(dl) - 1) * lh - 0.38 - k * 0.2, s, 9.5, va='center', color=INK)
        cur = cur[:i] + str(st['result']) + cur[i + len(st['call']):]
    yb = H - 0.3 - rows * rh + 0.35
    box(ax, 0.14, yb - 0.15, len(cur) * cw + 0.14, 0.3, 'white', ec=OR, lw=1.0, r=0.04)
    txt(ax, 0.2, yb, cur, S, family=MONO, va='center')
    txt(ax, 0.14, yb - 0.38, 'the line once every call is replaced by its value', 9.5, va='center', color=GREY)
    return save(fig, name)


# ------------------------------------------------------------------ scopes (Figure 3.5's form)
def trace_scopes(src):
    """Run src and record, for each call, the local names and their values when the call ends (or fails); and the
    global names at the end. Returns (calls [(function, {name: repr})], globals {name: repr}, error last line)."""
    calls, glb = [], {}
    err = ''

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        if event == 'return' and frame.f_code.co_name != '<module>':
            loc = {k: repr(v) for k, v in frame.f_locals.items()}
            for v in frame.f_code.co_varnames:
                loc.setdefault(v, None)
            calls.append((frame.f_code.co_name, loc))
        return tr
    g = {'print': lambda *a, **k: None}
    sys.settrace(tr)
    try:
        exec(compile(src, '<prog>', 'exec'), g)
    except Exception as e:  # noqa: BLE001
        err = f'{type(e).__name__}: {e}'
    finally:
        sys.settrace(None)
    for k, v in g.items():
        if k.startswith('__') or k == 'print':
            continue
        glb[k] = 'function' if callable(v) else repr(v)
    return calls, glb, err


def scope_fig(name, src, title='Where each name can be used'):
    """The program at the left; at the right the outer scope with the global names (their values at the end), and
    inside it one box per call with its local names (their values when the call ended). A `global x` in a function is
    shown as: x is the outer x."""
    lines = src.rstrip('\n').split('\n')
    calls, glb, err = trace_scopes(src)
    tree = ast.parse(src)
    fns = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    gl = {f: [x for n in ast.walk(fns[f]) if isinstance(n, ast.Global) for x in n.names] for f in fns}
    lh, cw = 0.28, CW * 10
    cwid = max(len(s) for s in lines) * cw
    BX = 0.5 + cwid + 0.15
    n_calls = max(1, len(calls))
    RW = 3.3
    W = BX + 0.4 + RW + 0.15
    elines = textwrap.wrap(err, 46) if err else []
    H = max(len(lines) * lh + 0.9 + len(elines) * 0.19, 1.3 + n_calls * 0.95)
    fig, ax = new(W, H)
    ytop = H - 0.55
    box(ax, 0.1, ytop - (len(lines) - 1) * lh - 0.18, BX - 0.05, len(lines) * lh + 0.06, '#F7F7F7', ec=GREY, lw=0.6)
    code_lines(ax, 0.45, ytop, lines, lh, size=10)
    if err:
        for k, s_ in enumerate(elines):
            txt(ax, 0.1, ytop - len(lines) * lh - 0.12 - k * 0.19, s_, 9, va='center', color=OR)
    RX = BX + 0.35
    RT = H - 0.12
    RY = 0.12
    box(ax, RX, RY, RW, RT - RY, KEY, ec=INK, lw=1.4, r=0.04)
    txt(ax, RX + 0.1, RT - 0.18, 'outer scope (global)', 10, weight='bold', va='center')
    gnames = [f'{k} = {v}' for k, v in glb.items() if v != 'function']
    fnames = [k for k, v in glb.items() if v == 'function']
    txt(ax, RX + 0.12, RT - 0.43, ',  '.join(gnames) if gnames else '(no other names)', 10, family=MONO, va='center')
    txt(ax, RX + 0.12, RT - 0.65, 'and the function name' + ('s ' if len(fnames) > 1 else ' ') + ', '.join(fnames), 9,
        va='center', color=GREY)
    ih = 0.78
    y = RT - 0.95
    seen = {}
    for f, loc in calls:
        seen[f] = seen.get(f, 0) + 1
        y -= ih
        box(ax, RX + 0.12, y, RW - 0.24, ih - 0.1, 'white', ec=OR, lw=1.3, r=0.04)
        nth = f', call {seen[f]}' if sum(1 for g_, _ in calls if g_ == f) > 1 else ''
        txt(ax, RX + 0.2, y + ih - 0.25, f'scope of {f}(){nth}', 9.5, weight='bold', va='center', color=OR)
        parts = [f'{k} = {v}' if v is not None else f'{k} (no value yet)' for k, v in loc.items() if k not in gl[f]]
        txt(ax, RX + 0.2, y + 0.2, ',  '.join(parts) if parts else '(no local names)', 9.5, family=MONO, va='center')
        if gl[f]:
            txt(ax, RX + 0.2 + 0.01, y + ih - 0.45, 'global ' + ', '.join(gl[f]) + ': the outer one is used', 9,
                va='center', color=INK)
        fn = fns[f]
        ya, yb = ytop - (fn.lineno - 1) * lh + 0.1, ytop - (fn.end_lineno - 1) * lh - 0.1
        bx = BX + 0.12
        ax.plot([bx - 0.05, bx, bx, bx - 0.05], [ya, ya, yb, yb], color=OR, lw=0.9)
        arrow(ax, (bx, (ya + yb) / 2), (RX + 0.12, y + (ih - 0.1) / 2), color=OR, lw=0.9)
    txt(ax, RX + 0.12, RY + 0.12, 'a call\'s local names are wiped out when it ends', 9, va='center', color=GREY)
    txt(ax, 0.1, H - 0.2, title, 10.5, weight='bold', va='center')
    return save(fig, name), calls, glb, err


# ------------------------------------------------------------------ the sheet and the card (Figure 3.6's form)
def sheet(ax, x, y, lines, w=1.05, h=0.62, new=()):
    pts = [(x, y), (x + w, y), (x + w, y + h - 0.1), (x + w - 0.1, y + h), (x, y + h)]
    ax.add_patch(Polygon(pts, closed=True, fc='white', ec=INK, lw=0.7, zorder=2))
    for k, s in enumerate(lines):
        txt(ax, x + 0.07, y + h - 0.14 - k * 0.16, s, 9, va='center', color=OR if s in new else INK, zorder=4,
            family=MONO)


def binicon(ax, x, y):
    ax.add_patch(Polygon([(x, y + 0.3), (x + 0.36, y + 0.3), (x + 0.31, y), (x + 0.05, y)], closed=True, fc='#F2F2F2',
                         ec=GREY, lw=0.8, zorder=2))
    ax.plot([x - 0.03, x + 0.39], [y + 0.32, y + 0.32], color=GREY, lw=1.0)


def strip_fig(name, panels, title=''):
    """panels: four dicts {'head', 'things': [{'kind': 'sheet'|'card', 'lines' or 'value', 'new': (), 'tags':
    [(name, is_local)], 'faded', 'bin'}], 'cap': (line 1, line 2)}. One row of four panels."""
    pw, ph = 1.72, 2.05
    W, H = 4 * pw + 0.2, ph + (0.55 if title else 0.35)
    fig, ax = new(W, H)
    if title:
        txt(ax, 0.1, H - 0.18, title, 10.5, weight='bold', va='center')
    top = ph + 0.05
    for j, p in enumerate(panels):
        x0 = 0.1 + j * pw
        box(ax, x0 + 0.02, 0.05, pw - 0.04, ph - 0.05, '#F7F7F7', ec=GREY, lw=0.6, r=0.04)
        txt(ax, x0 + pw / 2, top + 0.13, p['head'], 9.5, ha='center', va='center', weight='bold')
        yy = ph - 0.75
        for t in p['things']:
            x = x0 + 0.12
            if t.get('bin'):
                binicon(ax, x + 0.05, 0.42)
                card(ax, x + 0.08, 0.5, t['value'], w=0.32, h=0.18, faded=True, size=8.5)
                yy -= 0.6
                continue
            if t['kind'] == 'sheet':
                sheet(ax, x, yy - 0.1, t['lines'], new=t.get('new', ()), h=0.24 + 0.16 * len(t['lines']))
                ty = yy - 0.1 + 0.24 + 0.16 * len(t['lines'])
            else:
                card(ax, x, yy, t['value'], w=0.72, h=0.36, faded=t.get('faded', False))
                ty = yy + 0.36
            tx = x + 0.85
            for k, (nm, local) in enumerate(t.get('tags', [])):
                a, b, _ = tag(ax, tx, ty - 0.28 - k * 0.34, nm, local, size=9)
                ax.plot([x + 0.7, a + 0.09], [ty - 0.12, b], color=GREY, lw=0.7, zorder=3)
            yy -= 0.72
        for k, s in enumerate(p['cap']):
            txt(ax, x0 + 0.1, 0.35 - k * 0.17, s, 9, va='center', family=MONO if s.startswith('`') else None)
    return save(fig, name)


# ------------------------------------------------------------------ the flowchart of a function call
def callchart(name):
    """Two flowcharts side by side: the main program with a call box (a box with double sides, the flowchart symbol of
    a predefined process), and the function's own flowchart, which starts at its header and ends with Return; the call
    jumps across and the value comes back."""
    W, H = 6.8, 4.3
    fig, ax = new(W, H)

    def term(x, y, s):
        ax.add_patch(FancyBboxPatch((x - 0.7, y - 0.19), 1.4, 0.38, boxstyle='round,pad=0,rounding_size=0.19',
                                    fc=OR3, ec=INK, lw=1.0))
        txt(ax, x, y, s, 10, ha='center', va='center')

    def proc(x, y, s, w=2.1, double=False, io=False):
        if io:
            ax.add_patch(Polygon([(x - w / 2 + 0.12, y + 0.22), (x + w / 2 + 0.12, y + 0.22), (x + w / 2 - 0.12, y - 0.22),
                                  (x - w / 2 - 0.12, y - 0.22)], closed=True, fc='white', ec=INK, lw=1.0))
        else:
            ax.add_patch(plt.Rectangle((x - w / 2, y - 0.22), w, 0.44, fc='white', ec=INK, lw=1.0))
        if double:
            for dx in (-w / 2 + 0.1, w / 2 - 0.1):
                ax.plot([x + dx, x + dx], [y - 0.22, y + 0.22], color=INK, lw=1.0)
        txt(ax, x, y, s, 10, ha='center', va='center', family=MONO if '(' in s or '=' in s else None)

    xm, xf = 1.55, 5.0
    txt(ax, xm, H - 0.18, 'The main program', 10.5, ha='center', va='center', weight='bold')
    txt(ax, xf, H - 0.18, 'The function', 10.5, ha='center', va='center', weight='bold', color=OR)
    ys = [3.65, 2.95, 2.2, 1.45, 0.75]
    term(xm, ys[0], 'Start')
    proc(xm, ys[1], 'print("Checkout starts")', w=2.55, io=True)
    proc(xm, ys[2], 'a = line_total(499, 2)', w=2.55, double=True)
    proc(xm, ys[3], 'print("T-shirts:", a)', w=2.55, io=True)
    term(xm, ys[4], 'Stop')
    for a, b in zip(ys, ys[1:]):
        arrow(ax, (xm, a - 0.2), (xm, b + 0.23), color=INK, lw=1.0)
    term(xf, 3.65, 'line_total(price, qty)')
    proc(xf, 2.95, 'price = 499, qty = 2', w=2.2)
    proc(xf, 2.2, 'total = price * qty', w=2.2)
    proc(xf, 1.45, 'Return total', w=2.2, io=True)
    for a, b in ((3.65, 2.95), (2.95, 2.2), (2.2, 1.45)):
        arrow(ax, (xf, a - 0.2), (xf, b + 0.23), color=INK, lw=1.0)
    arrow(ax, (xm + 1.3, ys[2] + 0.12), (xf - 0.72, 3.6), color=OR, lw=1.3)
    txt(ax, 2.9, 3.45, 'the call jumps', 9.5, color=OR, va='center')
    arrow(ax, (xf - 1.2, 1.45), (xm + 1.3, ys[2] - 0.12), color=OR, lw=1.3, ls='--')
    txt(ax, 2.9, 1.05, '998 comes back', 9.5, color=OR, va='center')
    txt(ax, 0.1, 0.18, 'A call box has double sides. The function has a flowchart of its own: it starts at its header '
        'and ends with Return.', 9.5, va='center')
    return save(fig, name)


# ------------------------------------------------------------------ the book's own figures
PRINT_FIGS = ['c03-anatomy-v5.png', 'c03-flow-v8.png', 'c03-labels-v6.png', 'c03-round-trip-v7.png', 'c03-scope-v5.png',
              'c03-strip-v6.png']


def copy_print_figures():
    for f in PRINT_FIGS:
        shutil.copyfile(CH / 'images' / f, IMG / ('print-' + f))
    return ['print-' + f for f in PRINT_FIGS]
