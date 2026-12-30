"""The pictures of the guide page Connect Python to MySQL (30 Dec 2026; online plan
01-chapters/ch13-python-with-mysql/ch13-online-plan-v1.md, O13-1 to O13-10 approved).

Real screens of 30 Dec 2026 (Windows 10, Python 3.12.7, connector 26.10.0): the edges are cut and letters are put beside
the parts that the page explains. The raw pictures stay outside the website
(C:/Users/<user>/mysql-install-test/pictures/python). Drawn by us, so marked: the flowchart, at 600 dpi.
Run from the repository root:  py -3.12 -X utf8 tools/ch13_guide_pictures.py"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import ch10_common as C      # finds the book's folder and tools

import algo_lib as A  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402
from watermark_v1 import mark, verify  # noqa: E402

DPI = 600
_save = Figure.savefig


def _save600(self, *a, **k):
    k['dpi'] = DPI
    return _save(self, *a, **k)


Figure.savefig = _save600
RAW = Path.home() / 'mysql-install-test' / 'pictures' / 'python'
OUT = C.ROOT / 'book' / 'assets' / 'images' / 'get-started'
KEEP = C.ROOT / 'clean-images' / 'get-started'
KEEP.mkdir(parents=True, exist_ok=True)


def shot(name, raw, crop, marks, r=13):
    im = Image.open(RAW / f'{raw}.png').convert('RGB').crop(crop)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', round(r * 1.25))
    for ch, x, y in marks:
        x, y = x - crop[0], y - crop[1]
        assert r <= x <= im.width - r and r <= y <= im.height - r, (name, ch)
        d.ellipse((x - r, y - r, x + r, y + r), fill='#C55A11', outline='white', width=2)
        d.text((x, y), ch, font=f, fill='white', anchor='mm')
    d.rectangle((0, 0, im.width - 1, im.height - 1), outline='#8C8C8C')
    im.save(OUT / f'gs-pm-{name}.png', optimize=True)
    print(name, im.size)


shot('1-install', 'install', (9, 38, 1060, 285), [('A', 350, 67), ('B', 568, 87), ('C', 664, 187), ('D', 797, 237)])
shot('2-program', 'test_connection-editor', (9, 2, 770, 215), [('A', 412, 20), ('B', 450, 135), ('C', 240, 155)])
shot('3-connected', 'test_connection-shell', (9, 2, 770, 225), [('A', 300, 157), ('B', 215, 195)])
shot('4-products', 'show_products-shell', (9, 2, 770, 345), [('A', 290, 195), ('B', 240, 315)])
shot('5-denied', 'test_wrong-shell', (9, 2, 770, 435), [('A', 660, 365), ('B', 580, 405)])


def flow(name, nodes, edges):
    a = A.Algo(name, name, [A.Node(*n[:4], size=n[4] if len(n) > 4 else None, test='True', show='1', do='pass') for n in nodes],
               [A.Edge(*e[:2], **(e[2] if len(e) > 2 else {})) for e in edges])
    for e in a.edges:
        n, to = a.node(e.src), e.goes_to or e.dst
        if e.label:
            setattr(n, e.label.lower(), to)
        else:
            n.next = to
    a.check()
    a.draw(OUT)
    p = OUT / f'{name}.png'
    p.with_name(p.stem + '-grey.png').unlink(missing_ok=True)
    mark(p, dpi=DPI)
    good, how = verify(p)
    assert good and round(Image.open(p).info['dpi'][0]) == DPI, (p.name, how)
    (p.parent / 'clean' / p.name).replace(KEEP / p.name)
    if not any((p.parent / 'clean').iterdir()):
        (p.parent / 'clean').rmdir()
    print(name, Image.open(p).size)


B, IO, DEC = (1.8, 0.55), (1.9, 0.55), (1.75, 1.0)
flow('gs-flow-python-mysql',
     [(1, 'start', 'Start', (0, 0)), (2, 'process', 'See that Python and\nMySQL are ready', (0, -0.85), B),
      (3, 'process', 'Install the connector\nwith pip', (0, -1.7), B), (4, 'process', 'Run the test program', (0, -2.55), B),
      (5, 'decision', 'Connected:\nTrue?', (0, -3.65), DEC), (6, 'output', 'Show the products\nof the store', (0, -4.8), IO),
      (7, 'output', 'Read the last line;\nfind the cure', (2.3, -4.8), IO), (8, 'stop', 'Stop', (0, -5.9))],
     [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6, dict(label='Yes')), (5, 7, dict(label='No', out='right', into='top', via=[(2.3, -3.65)])),
      (6, 8), (7, (0, -5.4), dict(out='bottom', via=[(2.3, -5.4)], goes_to=8))])
