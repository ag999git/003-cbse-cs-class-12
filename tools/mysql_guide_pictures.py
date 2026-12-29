"""The pictures of the MySQL guide (Get started), 29 Dec 2026; online plan
01-chapters/ch11-sql-1/ch11-online-plan-v1.md, O11-1 to O11-10 approved.

Real screens of the test installation of 29 Dec 2026 (MySQL 8.4.13, Workbench 26.10, Windows 10): the edges are cut,
letters are put beside the parts that the page explains, the Windows user name is covered, and of the Services window
only the MySQL part is kept. The raw pictures stay outside the website (C:/Users/<user>/mysql-install-test/pictures).
Drawn by us, so marked: the Windows permission window and the three flowcharts.
Run from the repository root:  py -3.12 -X utf8 tools/mysql_guide_pictures.py"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import ch10_common as C      # finds the book's folder

sys.path.insert(0, str(C.PROJECT / '50-tools'))
import algo_lib as A  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from watermark_v1 import mark, verify  # noqa: E402

DPI = 600                                   # every picture that we draw (Anurag, P-1a); a screenshot keeps the pixels of the screen
_save = Figure.savefig


def _save600(self, *a, **k):                # algo_lib asks for 300
    k['dpi'] = DPI
    return _save(self, *a, **k)


Figure.savefig = _save600

RAW = Path.home() / 'mysql-install-test' / 'pictures'
OUT = C.ROOT / 'book' / 'assets' / 'images' / 'get-started'
KEEP = C.ROOT / 'clean-images' / 'get-started'
KEEP.mkdir(parents=True, exist_ok=True)
OR, INK = '#C55A11', '#262626'
F = lambda size, bold=False: ImageFont.truetype('C:/Windows/Fonts/' + ('segoeuib.ttf' if bold else 'segoeui.ttf'), size)
made = []


def raw(n):
    return Image.open(RAW / (f'{n:03d}.png' if isinstance(n, int) else n + '.png')).convert('RGB')


def letters(im, marks, r):
    d = ImageDraw.Draw(im)
    for ch, x, y in marks:
        assert r <= x <= im.width - r and r <= y <= im.height - r, ('letter outside', ch, x, y, im.size)
        d.ellipse((x - r, y - r, x + r, y + r), fill=OR, outline='white', width=2)
        d.text((x, y), ch, font=F(round(r * 1.25), True), fill='white', anchor='mm')
    return im


def shot(name, n, crop, marks=(), r=13, im=None):
    """marks are in the pixels of the raw picture"""
    im = (im or raw(n)).crop(crop)
    im = letters(im, [(c, x - crop[0], y - crop[1]) for c, x, y in marks], r)
    ImageDraw.Draw(im).rectangle((0, 0, im.width - 1, im.height - 1), outline='#8C8C8C')
    im.save(OUT / f'gs-my-{name}.png', optimize=True)
    made.append((name, im.size))


# ------------------------------------------------------------------ the download pages
shot('01-download', 'web-server', (40, 172, 790, 830), [('A', 562, 354), ('B', 562, 413), ('C', 628, 482), ('D', 352, 556)], 14)
shot('02-no-account', 'web-file', (40, 80, 660, 560), [('A', 590, 328), ('B', 342, 511)], 14)
shot('20-wb-download', 'web-workbench', (40, 132, 790, 720), [('A', 412, 237), ('B', 562, 461), ('C', 628, 529)], 14)

# ------------------------------------------------------------------ the server's installer
S = (0, 3, 614, 478)
shot('03-welcome', 1, S, [('A', 413, 424)])
shot('04-licence', 5, S, [('A', 326, 392), ('B', 440, 424)])
shot('05-setup-type', 6, S, [('A', 46, 154), ('B', 46, 242), ('C', 46, 331)])
shot('06-ready', 8, S, [('A', 420, 424)])
shot('07-installing', 12, S, [('A', 570, 205)])
shot('08-completed', 13, S, [('A', 405, 451), ('B', 548, 424)])

# ------------------------------------------------------------------ the Configurator
G = (0, 6, 978, 748)
shot('09-conf-welcome', 15, G, [('A', 252, 210), ('B', 796, 680)], 15)
shot('10-conf-data', 17, G, [('A', 940, 233)], 15)
shot('11-conf-network', 20, G, [('A', 952, 209), ('B', 722, 311), ('C', 738, 343), ('D', 322, 392), ('E', 645, 523)], 15)
shot('12-conf-password', 22, G, [('A', 902, 199), ('B', 872, 235), ('C', 908, 435)], 15)
shot('13-conf-service', 30, G, [('A', 668, 134), ('B', 752, 257), ('C', 657, 292), ('D', 556, 440)], 15)
shot('14-conf-permissions', 32, G, [('A', 296, 270), ('B', 296, 343)], 15)
shot('15-conf-samples', 35, G, [('A', 520, 257)], 15)
shot('16-conf-apply', 36, G, [('A', 858, 309), ('B', 683, 678)], 15)
shot('17-conf-applied', 41, G, [('A', 860, 309), ('B', 725, 608), ('C', 913, 678)], 15)
shot('18-conf-complete', 42, G, [('A', 912, 678)], 15)

# ------------------------------------------------------------------ the prompt
shot('30-first-prompt', 49, (0, 0, 1098, 345), [('A', 262, 48), ('B', 540, 68), ('C', 112, 309)], 14)
shot('31-result', 95, (0, 96, 700, 345), [('A', 290, 109), ('B', 505, 149), ('C', 505, 229), ('D', 242, 329)])
shot('32-signs', 105, (0, 438, 1086, 621), [('A', 112, 469), ('B', 206, 489), ('C', 552, 569), ('D', 112, 606)])

# ------------------------------------------------------------------ the Workbench installer
shot('21-wb-welcome', 110, S, [('A', 441, 424)])
im = raw(111)                                       # "Install just for you (<Windows user name>)": the name is covered
d = ImageDraw.Draw(im)
bg = im.getpixel((400, 136))
d.rectangle((196, 126, 340, 147), fill=bg)
d.text((204, 136), '(your name)', font=F(13, True), fill=INK, anchor='lm')
shot('22-wb-scope', None, S, [('A', 306, 136), ('B', 346, 236)], im=im)
shot('23-wb-folder', 113, S, [('A', 588, 211)])
shot('24-wb-ready', 114, S, [('A', 420, 424)])
shot('25-wb-completed', 126, S, [('A', 402, 382), ('B', 440, 424)])
W = (0, 4, 1728, 1016)
shot('26-wb-first', 133, W, [('A', 160, 143), ('B', 1580, 615)], 22)
shot('27-wb-connection', 163, (362, 148, 1366, 947),
     [('A', 484, 214), ('B', 762, 358), ('C', 530, 408), ('D', 846, 408), ('E', 1085, 408), ('F', 1024, 729), ('G', 580, 910),
      ('H', 1278, 872)], 15)
shot('28-wb-password', 158, (545, 395, 1187, 702), [('A', 1163, 558), ('B', 1090, 624)])
shot('29-wb-save-password', 160, (545, 438, 1187, 656), [('A', 865, 586), ('B', 991, 586), ('C', 1115, 586)])
shot('29b-wb-succeeded', 162, (700, 880, 1728, 1010), [('A', 1390, 975), ('B', 1352, 910)], 15)

# ------------------------------------------------------------------ the Workbench window
shot('40-window', 185, W, [('A', 415, 55), ('B', 1440, 112), ('C', 535, 175), ('D', 1100, 260), ('E', 1583, 74), ('F', 570, 669),
                           ('G', 1230, 850), ('H', 702, 990), ('I', 130, 391), ('J', 200, 140)], 22)
shot('41-run', 182, (1130, 60, 1728, 430), [('A', 1290, 149), ('B', 1290, 183), ('C', 1290, 218), ('D', 1290, 327)])
shot('42-schemas', 186, (0, 372, 312, 790), [('A', 252, 391), ('B', 160, 475), ('C', 160, 503), ('D', 185, 585), ('E', 205, 613)])
shot('43-update', 194, (312, 150, 1200, 730), [('A', 1045, 204), ('B', 668, 701)], 15)
shot('44-error', 214, (312, 150, 1728, 740), [('A', 720, 204), ('B', 420, 668)], 18)
shot('29c-wb-denied', 'test-password', (10, 735, 1373, 871), [('A', 1310, 846)], 15)      # the two tests after the guide was approved
shot('49-server-stopped', 'test-2013', (307, 72, 1722, 722), [('A', 1085, 103), ('B', 842, 203), ('C', 1015, 698)], 17)
shot('45-file-menu', 222, (0, 34, 700, 520), [('A', 306, 101), ('B', 306, 264), ('C', 306, 355), ('D', 306, 447)], 14)
shot('46-save-as', 231, (0, 2, 940, 588), [('A', 430, 58), ('B', 330, 465), ('C', 742, 530)], 14)
shot('47-saved-tab', 232, (312, 80, 1200, 260), [('A', 545, 175)], 14)

menus = [(199, (0, 40, 285, 520)), (200, (39, 40, 308, 575)), (201, (75, 40, 388, 545)), (203, (125, 40, 520, 505)),
         (204, (167, 40, 595, 470)), (206, (245, 40, 418, 168)), (207, (315, 40, 665, 275))]
rows = [menus[:4], menus[4:]]
canvas = Image.new('RGB', (1330, 1060), 'white')
y = 10
for row in rows:
    x, high = 10, 0
    for n, box in row:
        im = raw(n).crop(box)
        canvas.paste(im, (x, y))
        ImageDraw.Draw(canvas).rectangle((x, y, x + im.width, y + im.height), outline='#8C8C8C')
        x, high = x + im.width + 16, max(high, im.height)
    y += high + 20
canvas = canvas.crop((0, 0, canvas.width, y))
canvas.save(OUT / 'gs-my-48-menus.png', optimize=True)
made.append(('48-menus', canvas.size))


# ------------------------------------------------------------------ Services: only the MySQL part
def services(name, n, marks):
    src = raw(n)
    c = Image.new('RGB', (850, 130), 'white')
    c.paste(src.crop((160, 142, 420, 246)), (6, 12))
    c.paste(src.crop((425, 144, 985, 166)), (280, 12))
    c.paste(src.crop((425, 526, 985, 548)), (280, 44))
    shot(name, None, (0, 0, 850, 130), marks, im=c)


services('50-service-running', 240, [('A', 480, 88), ('B', 640, 88), ('C', 150, 100)])
services('51-service-stopped', 244, [('A', 640, 88), ('B', 150, 60)])
shot('52-service-startup', 264, (2, 4, 502, 581), [('A', 420, 280), ('B', 230, 333), ('C', 248, 532)])


# ------------------------------------------------------------------ drawn by us, and marked
def finish(p):
    p.with_name(p.stem + '-grey.png').unlink(missing_ok=True)
    mark(p, dpi=DPI)
    good, how = verify(p)
    assert good, (p.name, how)
    assert round(Image.open(p).info['dpi'][0]) == DPI, p.name
    (p.parent / 'clean' / p.name).replace(KEEP / p.name)
    if not any((p.parent / 'clean').iterdir()):
        (p.parent / 'clean').rmdir()
    made.append((p.name, Image.open(p).size))


def permission():
    im = Image.new('RGB', (2000, 1720), 'white')
    d = ImageDraw.Draw(im)
    d.rectangle((80, 80, 1920, 1640), fill='white', outline=INK, width=8)
    d.rectangle((84, 84, 1916, 460), fill='#FDF1E9')
    d.text((160, 132), 'User Account Control', font=F(56), fill=INK)
    d.text((160, 232), 'Do you want to allow this app to make', font=F(76), fill=INK)
    d.text((160, 328), 'changes to your device?', font=F(76), fill=INK)
    d.rectangle((160, 540, 300, 680), fill='#F8CBAD', outline=INK, width=6)
    d.text((360, 560), 'the name of the installer', font=F(72, True), fill=INK)
    d.text((160, 780), 'Verified publisher: Oracle America, Inc.', font=F(68), fill=INK)
    d.text((160, 900), 'File origin: Hard drive on this computer', font=F(68), fill=INK)
    d.text((160, 1080), 'Show more details', font=F(60), fill='#1F5FA8')
    for x, t in ((160, 'Yes'), (1040, 'No')):
        d.rectangle((x, 1320, x + 800, 1480), fill='#EDEDED', outline=INK, width=6)
        d.text((x + 400, 1400), t, font=F(72), fill=INK, anchor='mm')
    letters(im, [('A', 1600, 820), ('B', 240, 1400)], 52)
    p = OUT / 'gs-my-19-permission.png'
    im.save(p, dpi=(DPI, DPI))
    finish(p)


def flow(name, nodes, edges):
    a = A.Algo(name, name, [A.Node(*n[:4], size=n[4] if len(n) > 4 else None, test='True', show='1', do='pass') for n in nodes],
               [A.Edge(*e[:2], **(e[2] if len(e) > 2 else {})) for e in edges])
    for e in a.edges:                       # the way out of every box, from the arrows
        n, to = a.node(e.src), e.goes_to or e.dst
        if e.label:
            setattr(n, e.label.lower(), to)
        else:
            n.next = to
    a.check()
    a.draw(OUT)
    finish(OUT / f'{name}.png')


permission()
B, IO, DEC = (1.7, 0.55), (1.9, 0.55), (1.75, 1.0)
flow('gs-flow-mysql-where',
     [(1, 'start', 'Start', (0, 0)), (2, 'decision', 'May you\ninstall programs on\nthis computer?', (0, -1.0), (2.0, 1.1)),
      (3, 'output', 'Install MySQL', (2.3, -1.0), IO),
      (4, 'decision', 'Does the school\nlab have MySQL?', (0, -2.6), (2.0, 1.1)),
      (5, 'output', 'Nothing to install:\ntype in the lab', (2.3, -2.6), IO),
      (6, 'output', 'Try a SELECT query\nin the browser', (0, -3.9), IO), (7, 'stop', 'Stop', (0, -4.9))],
     [(1, 2), (2, 3, dict(label='Yes', out='right', into='left')), (2, 4, dict(label='No')),
      (4, 5, dict(label='Yes', out='right', into='left')), (4, 6, dict(label='No')), (6, 7),
      (3, 7, dict(out='right', into='right', via=[(3.6, -1.0), (3.6, -4.9)])),
      (5, (3.6, -2.6), dict(out='right', goes_to=7))])
flow('gs-flow-mysql-install',
     [(1, 'start', 'Start', (0, 0)), (2, 'process', 'Download the\nMySQL installer', (0, -0.85), B),
      (3, 'process', 'Run the installer', (0, -1.7), B), (4, 'process', 'Run the Configurator\nto its last screen', (0, -2.55), B),
      (5, 'decision', 'Does the mysql>\nsign come?', (0, -3.65), DEC), (6, 'output', 'Ready: the first\nten minutes', (0, -4.8), IO),
      (7, 'output', 'When things\ngo wrong', (2.2, -4.8), IO), (8, 'stop', 'Stop', (0, -5.9))],
     [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6, dict(label='Yes')), (5, 7, dict(label='No', out='right', into='top', via=[(2.2, -3.65)])),
      (6, 8), (7, (0, -5.4), dict(out='bottom', via=[(2.2, -5.4)], goes_to=8))])
flow('gs-flow-mysql-workbench',
     [(1, 'start', 'Start', (0, 0)), (2, 'process', 'Download\nWorkbench', (0, -0.85), B),
      (3, 'process', 'Run the installer', (0, -1.7), B), (4, 'process', 'Make the connection\nMy MySQL', (0, -2.55), B),
      (5, 'decision', 'Test Connection:\nsucceeded?', (0, -3.65), DEC), (6, 'output', 'Ready: the window\nof Workbench', (0, -4.8), IO),
      (7, 'output', 'When things\ngo wrong', (2.2, -4.8), IO), (8, 'stop', 'Stop', (0, -5.9))],
     [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6, dict(label='Yes')), (5, 7, dict(label='No', out='right', into='top', via=[(2.2, -3.65)])),
      (6, 8), (7, (0, -5.4), dict(out='bottom', via=[(2.2, -5.4)], goes_to=8))])
print(len(made), 'pictures', round(sum(p.stat().st_size for p in OUT.glob('gs-*my*')) / 1e6, 1), 'MB')
