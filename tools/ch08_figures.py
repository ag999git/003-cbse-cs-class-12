"""Chapter 8 online: the pictures in full colour (31 Dec 2026). Our own drawings, 600 dpi, marked "(c) Anurag Gupta" and verified;
the clean copies go to clean-images/ch08 (never committed).
  c08-col-first-message   1969: the first message, L and O
  c08-col-duplex          three ways of using a line
  c08-col-cables          the three cables cut open, with their connectors
  c08-col-devices         the nine devices with their sockets
Run:  py -3.12 -X utf8 tools/ch08_figures.py [name ...]   (from the repository folder)."""
import shutil
import sys

from ch08_common import CH, CLEAN, IMG

sys.path.insert(0, str(CH / 'tools'))
import figures_sample_v1 as F  # noqa: E402
from figures_sample_v1 import INK, GREY, canvas, line, txt  # noqa: E402
from figures_v1 import phone  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Arc, Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

F.IMG = IMG
BLUE, BLUE2, GREEN, GREEN2, RED, YEL = '#1F5FA8', '#D6E6F5', '#2E7D32', '#DDEFDD', '#B71C1C', '#FFF3C4'


def save(fig, name):
    F.save(fig, name)
    c = IMG / 'clean' / f'{name}.png'
    if c.exists():
        shutil.move(c, CLEAN / c.name)
        if not any(c.parent.iterdir()):
            c.parent.rmdir()


def arrow(ax, a, b, color, lw=2.6):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=16, color=color, lw=lw, shrinkA=0, shrinkB=0, zorder=3))


def first_message():
    fig, ax = canvas(6.3, 2.3)
    for x, name, place, c, c2 in ((1.0, 'UCLA', 'Los Angeles', BLUE, BLUE2), (5.3, 'SRI', 'near San Francisco', GREEN, GREEN2)):
        for i in range(3):                                       # a computer as large as a cupboard
            ax.add_patch(Rectangle((x - 0.66 + 0.44 * i, 0.75), 0.42, 1.15, facecolor=c2, edgecolor=c, lw=1.4, zorder=3))
            ax.add_patch(Rectangle((x - 0.6 + 0.44 * i, 1.5), 0.3, 0.25, facecolor='white', edgecolor=c, lw=1, zorder=4))
            for k in range(3):
                line(ax, (x - 0.6 + 0.44 * i, 1.32 - 0.14 * k), (x - 0.3 + 0.44 * i, 1.32 - 0.14 * k), c, 1.2, z=4)
        txt(ax, x, 0.55, name, 12, fontweight='bold', color=c)
        txt(ax, x, 0.35, place, 10)
    txt(ax, 3.15, 2.1, '29 October 1969: the word was to be LOGIN', 11, fontweight='bold')
    arrow(ax, (1.85, 1.3), (4.45, 1.3), BLUE)
    for x, s, ok_ in ((2.35, 'L', 1), (2.85, 'O', 1), (3.35, 'G', 0)):
        ax.add_patch(FancyBboxPatch((x - 0.14, 1.46), 0.28, 0.28, boxstyle='round,pad=0.02', facecolor=YEL if ok_ else 'white',
                                    edgecolor=INK if ok_ else RED, lw=1.3, ls='-' if ok_ else '--', zorder=5))
        txt(ax, x, 1.6, s, 13, fontweight='bold', color=INK if ok_ else RED)
    txt(ax, 3.6, 1.6, 'then a crash', 10, ha='left', color=RED)
    txt(ax, 3.15, 1.05, 'about 500 km', 10)
    txt(ax, 3.15, 0.12, 'The first message that ever crossed the ARPANET was “LO”.', 10.5)
    save(fig, 'c08-col-first-message')


def duplex():
    fig, ax = canvas(6.3, 3.05)
    rows = [('Simplex', 'one direction only', 'Keyboard', 'Computer', 'the data goes this way only'),
            ('Half duplex', 'both directions, one at a time', 'Walkie-talkie', 'Walkie-talkie', 'one speaks; the other must wait'),
            ('Full duplex', 'both directions, at the same time', 'Phone', 'Phone', 'both can speak at once')]
    for i, (n, what, a, b, note) in enumerate(rows):
        y = 2.52 - i * 1.0
        ax.add_patch(Rectangle((0.03, y - 0.46), 6.24, 0.94, facecolor='white', edgecolor=GREY, lw=0.8))
        txt(ax, 0.14, y + 0.12, n, 12, ha='left', fontweight='bold')
        txt(ax, 0.14, y - 0.14, what.split(',')[0] + (',' if ',' in what else ''), 9.5, ha='left')
        if ',' in what:
            txt(ax, 0.14, y - 0.31, what.split(', ')[1], 9.5, ha='left')
        for x, s, c, c2 in ((2.6, a, BLUE, BLUE2), (5.6, b, GREEN, GREEN2)):
            ax.add_patch(FancyBboxPatch((x - 0.5, y - 0.12), 1.0, 0.32, boxstyle='round,pad=0.03', facecolor=c2, edgecolor=c, lw=1.4, zorder=4))
            txt(ax, x, y + 0.04, s, 10, fontweight='bold')
        l, r = 3.2, 5.0
        if i == 0:
            arrow(ax, (l, y + 0.04), (r, y + 0.04), BLUE)
        elif i == 1:
            arrow(ax, (l, y + 0.14), (r, y + 0.14), BLUE)
            ax.add_patch(FancyArrowPatch((r, y - 0.06), (l, y - 0.06), arrowstyle='-|>', mutation_scale=16, color=GREEN, lw=1.6, ls=(0, (3, 2)), shrinkA=0, shrinkB=0, zorder=3))
        else:
            arrow(ax, (l, y + 0.14), (r, y + 0.14), BLUE)
            arrow(ax, (r, y - 0.06), (l, y - 0.06), GREEN)
        txt(ax, 4.1, y - 0.32, note, 9.5)
    save(fig, 'c08-col-duplex')


def rect(ax, x, y, w, h, fill, edge=INK, lw=1, z=3, **kw):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=edge, lw=lw, zorder=z, **kw))


def lab(ax, x, y, s, tx, ty):
    line(ax, (x, y), (tx, ty + 0.09), GREY, 0.8, z=8)
    txt(ax, tx, ty, s, 10)


def plug(ax, x, y, s=1.0):
    """the RJ45 plug, seen from the side of its eight pins; its cable goes to the left"""
    rect(ax, x, y - 0.17 * s, 0.5 * s, 0.34 * s, '#E8F1F8', '#5B7C99', 1.1, 5)
    for i in range(8):
        line(ax, (x + 0.3 * s, y + (0.13 - 0.037 * i) * s), (x + 0.48 * s, y + (0.13 - 0.037 * i) * s), '#C9971C', 1.7 * s, z=6)


def cables():
    fig, ax = canvas(6.3, 3.9)
    x0 = 1.35
    for y, a, b in ((3.35, 'Twisted pair', 'four pairs of copper wires'), (2.05, 'Coaxial', 'one copper core'), (0.75, 'Optical fibre', 'a thread of glass')):
        txt(ax, 0.05, y + 0.1, a, 12, ha='left', fontweight='bold', color='#A5480D')
        txt(ax, 0.05, y - 0.1, b.split(' of ')[0] + (' of' if ' of ' in b else ''), 9.5, ha='left')
        if ' of ' in b:
            txt(ax, 0.05, y - 0.26, b.split(' of ')[1], 9.5, ha='left')
    y = 3.35                                                      # twisted pair: four pairs, blue, orange, green, brown
    rect(ax, x0, y - 0.24, 1.0, 0.48, '#9FB3C8', z=6)
    t = np.linspace(0, 1, 240)
    for k, (c, turns) in enumerate((('#1F5FA8', 5), ('#E07B1A', 6), ('#2E7D32', 5.5), ('#7A4B2A', 4.5))):
        yy = y + 0.27 - 0.18 * k
        for ph, col in ((0, c), (np.pi, 'white')):
            ax.plot(x0 + 1.0 + t * 1.75, yy + 0.05 * np.sin(t * turns * 2 * np.pi + ph), color=INK, lw=4, zorder=3)
            ax.plot(x0 + 1.0 + t * 1.75, yy + 0.05 * np.sin(t * turns * 2 * np.pi + ph), color=col, lw=2.8, zorder=4)
    lab(ax, x0 + 0.5, y - 0.24, 'plastic cover', x0 + 0.5, y - 0.52)
    lab(ax, x0 + 2.0, y - 0.32, 'two wires in each pair, twisted', x0 + 2.0, y - 0.52)
    rect(ax, 4.75, y - 0.09, 0.45, 0.18, '#9FB3C8', z=4)
    plug(ax, 5.2, y, 1.25)
    txt(ax, 5.35, y - 0.52, 'RJ45 plug, eight pins', 10)
    y = 2.05                                                      # coaxial
    rect(ax, x0 + 1.9, y - 0.045, 0.95, 0.09, '#C46A2B', z=3)
    rect(ax, x0 + 1.4, y - 0.14, 0.9, 0.28, '#F7F7F2', z=4)
    rect(ax, x0 + 0.85, y - 0.19, 0.8, 0.38, '#D9A27A', z=5, hatch='xxxx')
    rect(ax, x0, y - 0.25, 0.95, 0.5, '#4A4A4A', z=6)
    lab(ax, x0 + 0.4, y - 0.25, 'plastic cover', x0 + 0.35, y - 0.52)
    lab(ax, x0 + 1.3, y - 0.19, 'copper mesh', x0 + 1.2, y - 0.52)
    lab(ax, x0 + 1.98, y - 0.14, 'insulation', x0 + 1.98, y - 0.52)
    lab(ax, x0 + 2.65, y - 0.045, 'copper core', x0 + 2.75, y - 0.52)
    rect(ax, 4.75, y - 0.12, 0.45, 0.24, '#4A4A4A', z=4)
    rect(ax, 5.2, y - 0.2, 0.42, 0.4, '#D5D8DC', z=5)
    for i in range(1, 5):
        line(ax, (5.2 + 0.084 * i, y - 0.2), (5.2 + 0.084 * i, y + 0.2), '#7F868C', 0.9, z=6)
    rect(ax, 5.62, y - 0.02, 0.2, 0.04, '#C46A2B', z=5)
    txt(ax, 5.35, y - 0.52, 'round metal plug', 10)
    y = 0.75                                                      # optical fibre
    rect(ax, x0 + 1.35, y - 0.075, 1.5, 0.15, '#FFFDE7', z=3)
    rect(ax, x0 + 0.9, y - 0.17, 0.75, 0.34, '#CFE8F7', z=4)
    rect(ax, x0, y - 0.25, 0.95, 0.5, '#F2C230', z=6)
    xs = np.arange(x0 + 1.68, x0 + 2.85, 0.13)
    ax.plot(xs, [y + (0.055 if i % 2 else -0.055) for i in range(len(xs))], color='#D32F2F', lw=1.7, zorder=7)
    lab(ax, x0 + 0.45, y - 0.25, 'outer jacket', x0 + 0.4, y - 0.52)
    lab(ax, x0 + 1.3, y - 0.17, 'cladding (glass)', x0 + 1.4, y - 0.52)
    lab(ax, x0 + 2.4, y - 0.075, 'glass core with light', x0 + 2.65, y - 0.52)
    rect(ax, 4.75, y - 0.06, 0.4, 0.12, '#F2C230', z=4)
    rect(ax, 5.15, y - 0.17, 0.5, 0.34, '#2F6DB5', z=5)
    rect(ax, 5.65, y - 0.05, 0.16, 0.1, 'white', z=5)
    txt(ax, 5.35, y - 0.52, 'small square plug', 10)
    save(fig, 'c08-col-cables')


def jack(ax, x, y, s=1.0, fill='#2B2B2B'):
    """a socket for an RJ45 plug"""
    rect(ax, x - 0.075 * s, y - 0.065 * s, 0.15 * s, 0.13 * s, fill, INK, 0.7, 6)
    rect(ax, x - 0.035 * s, y - 0.1 * s, 0.07 * s, 0.045 * s, fill, INK, 0.5, 6)
    for i in range(4):
        line(ax, (x + (-0.045 + 0.03 * i) * s, y + 0.02 * s), (x + (-0.045 + 0.03 * i) * s, y + 0.06 * s), '#D9A520', 0.9, z=7)


def box(ax, x, y, w, h, fill, edge=INK):
    ax.add_patch(FancyBboxPatch((x - w / 2 + 0.03, y - h / 2 + 0.03), w - 0.06, h - 0.06, boxstyle='round,pad=0.03', facecolor=fill, edgecolor=edge, lw=1.2, zorder=4))


def devices():
    W, H = 2.08, 1.34
    fig, ax = canvas(6.3, 3 * H + 0.06)
    NAMES = ('Ethernet card', 'RJ45', 'Wi-Fi card', 'Hub', 'Switch', 'Repeater', 'Router', 'Gateway', 'Modem')
    NOTES = ('one socket; sits inside the computer', 'the plug; eight pins', 'an antenna; no socket for a cable', 'many sockets; sends to all', 'many sockets; sends to one',
             'one cable in, one cable out', 'one socket for outside, some for inside', 'the door between two networks', 'one side line, one side computer')
    for i, (n, note) in enumerate(zip(NAMES, NOTES)):
        cx, top = 0.03 + W * (i % 3) + W / 2, 3 * H + 0.03 - H * (i // 3)
        y = top - 0.66
        rect(ax, cx - W / 2 + 0.03, top - H + 0.03, W - 0.06, H - 0.06, 'white', '#B8B8B8', 0.8, 1)
        txt(ax, cx, top - 0.17, f'{i + 1}. {n}', 11.5, fontweight='bold', color='#A5480D')
        txt(ax, cx, top - H + 0.14, note, 9)
        if i in (0, 2):                                           # a card
            rect(ax, cx - 0.5, y - 0.24, 1.0, 0.48, '#3C8D5A', z=3)
            rect(ax, cx - 0.3, y - 0.31, 0.62, 0.08, '#D9A520', z=2)
            rect(ax, cx - 0.12, y - 0.1, 0.26, 0.22, '#2B2B2B', z=5)
            rect(ax, cx - 0.6, y - 0.3, 0.1, 0.62, '#C8CCD0', z=4)
            if i == 0:
                rect(ax, cx - 0.52, y - 0.12, 0.25, 0.25, '#C8CCD0', z=5)
                jack(ax, cx - 0.39, y + 0.01, 1.2)
            else:
                line(ax, (cx - 0.55, y + 0.15), (cx - 0.86, y + 0.15), INK, 3.2, z=5)
                line(ax, (cx - 0.86, y + 0.13), (cx - 0.86, y + 0.4), INK, 5, z=5)
                for r in (0.12, 0.2, 0.28):
                    ax.add_patch(Arc((cx - 0.86, y + 0.36), 2 * r, 2 * r, theta1=-20, theta2=50, color=BLUE, lw=1.5, zorder=5))
        elif i == 1:
            line(ax, (cx - 0.75, y), (cx - 0.25, y), '#6E8FB0', 8, z=3)
            plug(ax, cx - 0.25, y, 1.6)
        elif i in (3, 4):                                         # hub and switch
            box(ax, cx, y, 1.6, 0.44, '#DADFE4' if i == 3 else '#C9DDF2')
            for k in range(5 if i == 3 else 8):
                step = 0.28 if i == 3 else 0.185
                x = cx + (k - (2 if i == 3 else 3.5)) * step
                jack(ax, x, y - 0.03)
                ax.add_patch(Circle((x, y + 0.13), 0.022, facecolor='#43A047', edgecolor=INK, lw=0.4, zorder=7))
        elif i == 5:
            line(ax, (cx - 0.95, y), (cx + 0.95, y), '#6E8FB0', 5, z=2)
            box(ax, cx, y, 0.8, 0.44, '#F6D9B8')
            jack(ax, cx - 0.24, y)
            jack(ax, cx + 0.24, y)
            t = np.linspace(0, 1, 80)
            ax.plot(cx - 0.9 + t * 0.42, y + 0.2 + 0.03 * np.sin(t * 6 * np.pi), color=RED, lw=1.3, zorder=5)
            ax.plot(cx + 0.48 + t * 0.42, y + 0.24 + 0.09 * np.sin(t * 6 * np.pi), color=GREEN, lw=1.6, zorder=5)
        elif i == 6:
            box(ax, cx, y - 0.06, 1.5, 0.4, '#E4E8EB')
            for x in (cx - 0.62, cx + 0.62):
                line(ax, (x, y + 0.13), (x, y + 0.42), INK, 4.5, z=3)
            jack(ax, cx - 0.5, y - 0.07, fill='#1F5FA8')
            for k in range(4):
                jack(ax, cx - 0.12 + 0.19 * k, y - 0.07)
        elif i == 7:
            for x, c, c2, s in ((cx - 0.68, BLUE, BLUE2, 'network 1'), (cx + 0.68, GREEN, GREEN2, 'network 2')):
                ax.add_patch(Ellipse((x, y), 0.62, 0.6, facecolor=c2, edgecolor=c, lw=1.3, zorder=3))
                txt(ax, x, y, s, 8.5)
            rect(ax, cx - 0.17, y - 0.3, 0.34, 0.6, '#B9783F', z=5)
            rect(ax, cx - 0.12, y - 0.25, 0.24, 0.5, '#E3B27C', z=5)
            ax.add_patch(Circle((cx + 0.07, y), 0.022, facecolor=INK, zorder=7))
        else:
            box(ax, cx, y, 0.86, 0.44, '#DDD6EC')
            rect(ax, cx - 0.3, y - 0.06, 0.13, 0.11, '#2B2B2B', z=6)
            jack(ax, cx + 0.23, y)
            t = np.linspace(0, 1, 120)
            ax.plot(cx - 0.95 + t * 0.48, y + 0.09 * np.sin(t * 5 * np.pi), color=RED, lw=1.6, zorder=5)
            u = np.array([0, 0, 1, 1, 2, 2, 3, 3, 4, 4]) / 4
            v = np.array([0, 1, 1, 0, 0, 1, 1, 0, 0, 1])
            ax.plot(cx + 0.47 + u * 0.46, y - 0.08 + 0.16 * v, color=BLUE, lw=1.6, zorder=5)
            txt(ax, cx - 0.71, y - 0.23, 'analog', 8.5)
            txt(ax, cx + 0.71, y - 0.23, 'digital', 8.5)
    save(fig, 'c08-col-devices')


if __name__ == '__main__':
    todo = dict(zip(('c08-col-first-message', 'c08-col-duplex', 'c08-col-cables', 'c08-col-devices'), (first_message, duplex, cables, devices)))
    for n in sys.argv[1:] or todo:
        todo[n]()
