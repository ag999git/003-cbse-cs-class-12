"""Mark the website pictures of Chapters 1 and 3, the Class XI figures of Chapter 1 and the five get-started flowcharts
with "© Anurag Gupta"
(28 Dec 2026; Anurag: "yes, mark them and push"; W-1 to W-5, W-4: the website pictures in one pass).

- Only pictures not yet marked are marked, so the script can be run again at any time: run it after any
  ch01_*.py or ch03_*.py generator that draws pictures (those generators draw them unmarked).
- PNG: 50-tools/watermark_v1.py mark() and verify(). JPG (the colour picture): marked through a PNG copy, then saved
  again as JPEG at quality 95 with the EXIF Artist and Copyright fields ("(c) Anurag Gupta": EXIF is ASCII only) (mark() itself would save it at quality 75).
- The clean copies go out of the published folder book/, to clean-images/<folder>/ (git ignores it).
- QR codes are never marked (mark() refuses them; none are in these folders).
Run from the repository root:  py -3.12 -X utf8 tools/mark_site_pictures.py"""
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parents[1] / '50-tools'))
from watermark_v1 import TEXT, OWNER, mark, verify  # noqa: E402

IMG = ROOT / 'book' / 'assets' / 'images'
KEEP = ROOT / 'clean-images'
FOLDERS = ['ch01', 'ch03', 'ch04', 'ch05', 'ch06', 'ch07', 'ch14', 'ch15', 'class-xi', 'get-started']   # ch05: 29 Dec 2026 (Chapter 5 online plan, section 4); ch06: 30 Dec 2026 (Chapter 6 online plan, section 4); ch07: 31 Dec 2026 (Chapter 7 online plan, section 4); ch14: 31 Dec 2026 (Part D online plan, step 5b); ch15: 31 Dec 2026 (Chapter 15 v4, P15-1 and P15-3)
# which pictures of each folder are ours to mark; get-started: only the five drawn flowcharts and their grey copies
# (Anurag, 28 Dec 2026: "yes please"); its screenshots of installers and other programs are not marked
WHICH = {'get-started': ['gs-flow-*', 'where-code-runs.png']}   # + where-code-runs (Anurag, 28 Dec: "yes, mark where-code-runs")
EXIF_ARTIST, EXIF_COPYRIGHT = 0x013B, 0x8298
JPG_COPYRIGHT = '(c) ' + OWNER          # EXIF text is ASCII only: the sign would become '?'
checks = 0


def ok(cond, what):
    global checks
    assert cond, what
    checks += 1


def pictures(f):
    return sorted({p for pat in WHICH.get(f, ['*']) for p in (IMG / f).glob(pat)})


def is_marked(p):
    im = Image.open(p)
    if p.suffix.lower() == '.png':
        return im.info.get('Copyright') == TEXT
    return im.getexif().get(EXIF_COPYRIGHT) == JPG_COPYRIGHT


def mark_jpg(p, keep):
    clean = keep / p.name
    shutil.copy2(p, clean)
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t) / (p.stem + '.png')
        Image.open(p).convert('RGB').save(tmp)
        where, pt = mark(tmp, dpi=300)
        marked = Image.open(tmp).convert('RGB')
    exif = Image.Exif()
    exif[EXIF_ARTIST] = OWNER
    exif[EXIF_COPYRIGHT] = JPG_COPYRIGHT
    marked.save(p, quality=95, exif=exif)
    # the mark is the only strong change; JPEG itself moves every pixel a little
    a = np.asarray(Image.open(p).convert('L')).astype(int)
    b = np.asarray(Image.open(clean).convert('L')).astype(int)
    big = np.argwhere(np.abs(a - b) > 40)
    h, w = a.shape
    if len(big):
        (y1, x1), (y2, x2) = big.min(0), big.max(0)
        ok(min(y2 - y1, x2 - x1) <= 40 and (y2 - y1) * (x2 - x1) <= 0.02 * w * h, ('jpg mark too large', p.name))
    ok(is_marked(p), ('jpg not marked', p.name))
    return where, pt


def main():
    done = {f: 0 for f in FOLDERS}
    skipped = {f: 0 for f in FOLDERS}
    for f in FOLDERS:
        keep = KEEP / f
        keep.mkdir(parents=True, exist_ok=True)
        for p in pictures(f):
            if p.suffix.lower() not in ('.png', '.jpg', '.jpeg'):
                continue
            if is_marked(p):
                skipped[f] += 1
                continue
            if p.suffix.lower() == '.png':
                dpi = round(Image.open(p).info.get('dpi', (300, 300))[0])   # 31 Dec: 600 for Chapter 15's charts
                mark(p, dpi=dpi)
                good, why = verify(p)
                ok(good, (p.name, why))
                (p.parent / 'clean' / p.name).replace(keep / p.name)
            else:
                mark_jpg(p, keep)
            done[f] += 1
        cl = IMG / f / 'clean'
        if cl.exists():
            ok(not any(cl.iterdir()), ('clean copies left in the site', f))
            try:
                cl.rmdir()
            except PermissionError:                   # OneDrive may hold the empty folder; git never commits it
                pass
    for f in FOLDERS:
        for p in pictures(f):
            if p.suffix.lower() in ('.png', '.jpg', '.jpeg'):
                ok(is_marked(p), ('unmarked', p))
        ok(not (IMG / f / 'clean').exists() or not any((IMG / f / 'clean').iterdir()), f)
    print('marked now:', done, '; already marked:', skipped, f'; {checks} checks passed')


if __name__ == '__main__':
    main()
