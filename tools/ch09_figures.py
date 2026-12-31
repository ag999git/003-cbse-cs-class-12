"""Chapter 9 online: the pictures in full colour (31 Dec 2026). The drawings of the printed chapter with other colours, 600 dpi,
marked "(c) Anurag Gupta" and verified; the clean copies go to clean-images/ch09 (never committed).
  c09-col-types, c09-col-topologies, c09-col-email, c09-col-url, c09-col-html-xml
  c09-col-case-1 to -6: the answer drawings of the six online case studies (tools/ch09_cases.py)
Run:  py -3.12 -X utf8 tools/ch09_figures.py [name ...]   (from the repository folder)."""
import shutil
import sys

from ch09_common import CH, CLEAN, IMG

sys.path.insert(0, str(CH / 'tools'))
import figures_v1 as V  # noqa: E402
import figures_v2 as W  # noqa: E402

F = V.F
F.IMG = IMG
BLUE, BLUE2, GREEN, GREEN2, RED, YEL = '#1F5FA8', '#D6E6F5', '#2E7D32', '#DDEFDD', '#B71C1C', '#FFF3C4'
draw_save, pc0, device0, box0, patch0 = F.save, F.pc, F.device, V.box, V.FancyBboxPatch


def paint(name, draw):
    def save(fig, _):
        draw_save(fig, name)
        c = IMG / 'clean' / f'{name}.png'
        if c.exists():
            shutil.move(c, CLEAN / c.name)
            if not any(c.parent.iterdir()):
                c.parent.rmdir()
    F.save = save
    draw()


def types():
    fills = iter((BLUE2, GREEN2, YEL, '#FBD5C0'))            # WAN, MAN, LAN, PAN
    V.OR = V.INK
    V.FancyBboxPatch = lambda *a, **k: patch0(*a, **{**k, 'facecolor': next(fills)})
    paint('c09-col-types', V.types)
    V.FancyBboxPatch = patch0


def topologies():
    V.OR, V.INK, W.OR, W.OR3 = BLUE, RED, BLUE, YEL           # title, cross, main cable, computers A, B, C
    W.pc = lambda ax, x, y: pc0(ax, x, y, BLUE2)
    W.device = lambda ax, x, y, w, h, s: device0(ax, x, y, w, h, s, GREEN2)
    paint('c09-col-topologies', W.topologies)


def email():
    V.INK, W.OR, W.OR2, W.INK = F.INK, BLUE, YEL, GREEN      # SMTP blue, POP3 green, mail servers yellow
    txt0 = W.txt
    W.txt = lambda ax, x, y, s, *a, **k: txt0(ax, x, y, s, *a, **({**k, 'color': GREEN} if s == 'POP3' else k))
    paint('c09-col-email', W.email)
    W.txt = txt0


def web():
    """the URL: the colours of the page's own boxes; HTML and XML"""
    keep = V.OR, V.OR2, V.OR3
    V.INK, V.OR, V.OR2, V.OR3 = F.INK, BLUE, BLUE2, YEL
    rect = V.Rectangle
    fills = iter((YEL, 'white', BLUE2, GREEN2))
    V.Rectangle = lambda *a, **k: rect(*a, **{**k, 'facecolor': next(fills)})
    paint('c09-col-url', V.url)
    V.Rectangle = rect
    paint('c09-col-html-xml', V.html_xml)
    V.OR, V.OR2, V.OR3 = keep


def cases():
    from ch09_cases import CASES
    keep = F.OR, F.OR2, F.OR3, F.device
    F.OR, F.OR2, F.OR3 = BLUE, YEL, BLUE2
    for i, c in enumerate(CASES, 1):
        s, others = c['star'], [q for q in c['pcs'] if q != c['star']]
        if not c.get('repeater'):
            F.device = lambda *a, **k: None                  # not asked in this paper, or optical fibre is used

        def one():
            fig, ax = F.canvas(6.3, 1.2 if len(others) == 3 else 0.62)
            at = {others[0]: (0.95, 0.27), s: (3.0, 0.27), others[1]: (5.35, 0.27)}
            side = [V.FLAT, V.FLAT]
            if len(others) == 3:
                at[others[2]] = (3.0, 0.98)
                side.append(V.UP)
            side = [V.REP if c.get('repeater') and V.metres(c, s, q) > 100 else d for q, d in zip(others, side)]
            V.S.draw(ax, c, at, [(s, q) for q in others], s, side)
            F.save(fig, '')
        paint(f'c09-col-case-{i}', one)
        F.device = keep[3]
    F.OR, F.OR2, F.OR3, F.device = keep


if __name__ == '__main__':
    for f in (types, topologies, email, web, cases):
        if not sys.argv[1:] or f.__name__ in sys.argv[1:]:
            f()
