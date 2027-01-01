"""The page "QR codes, section by section" (book/qr/index.md, address .../qr/): every QR code printed in the book,
under the label printed beneath it, with a link to the page it opens. For readers who open the pages without a phone.
(1 Jan 2027, by Anurag's daughter, with F9 of the front matter; adapted from the Class XI site's qr_index_page.py.)

Made from qr/register.md (the same table that makes the codes) and from the printed chapters: a code is listed only
if its {qr:ID} is in the current version of a chapter (50-tools/build-and-check/chapters-v1.txt in the book folder)
or of a back-matter piece (BACK; 1801 added 1 Jan 2027; the last page's 1901 and 1902 the same day),
and every code printed must be in the register, its target page must exist.
Run from the repository root:  py -3.10 tools/qr_index_page.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'book'
PROJECT = ROOT.parent.parent
SITE = 'ag999git.github.io/003-cbse-cs-class-12'
# the back-matter pieces that print a QR code: number (after the chapters), heading, file in 01-chapters
BACK = [(18, 'Appendix A · Get Python and MySQL ready', 'back-matter/get-ready-v1.md'),
        (19, 'The last page · More than a book', 'back-matter/last-page-v1-orange.html')]   # 1901, 1902 (1 Jan 2027)


def sources():
    out = []
    for line in (PROJECT / '50-tools' / 'build-and-check' / 'chapters-v1.txt').read_text(encoding='utf-8').splitlines():
        if line.strip():
            folder, name, head, num = line.split('|')
            f = PROJECT / '01-chapters' / folder / f'{name}.md'
            assert f.exists(), f
            out.append((int(num), head, f))
    for num, head, rel in BACK:                  # the back matter (not in chapters-v1.txt)
        f = PROJECT / '01-chapters' / rel
        assert f.exists(), f
        out.append((num, head, f))
    return sorted(out)


def register():
    rows = []
    for ln in (ROOT / 'qr' / 'register.md').read_text(encoding='utf-8').splitlines():
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) == 6 and re.fullmatch(r'\d{4}', c[0]):
            rows.append(dict(id=c[0], kind=c[1], name=c[2], section=c[3], target=c[5]))
    return rows


def order(r):
    m = re.match(r'(\d+)\.(\d+)', r['section'])
    return ((int(m[1]), int(m[2])) if m else (99, 0), r['id'])


def page_title(target):
    t = (BOOK / target.split('#')[0]).read_text(encoding='utf-8')
    m = re.search(r'^# (.+)$', t, re.M)
    return m.group(1).strip() if m else target


def main():
    reg = {r['id']: r for r in register()}
    out = ['# QR codes, section by section', '',
           'Every QR code in the book opens a page of this site. **Without a phone?** You can open the same pages here, '
           'on any computer or laptop: find the chapter, then the label printed under the code (for example '
           '*More on 5.1*), and click it.', '',
           f'The address of this page, as printed in the book: **{SITE}/qr**. Each code also has a short address of its '
           f'own: {SITE}/q/ followed by the four digits in the first column (the code labelled *More on 5.1* is '
           f'{SITE}/q/0501).', '']
    total = 0
    for num, head, f in sources():
        ids = list(dict.fromkeys(re.findall(r'\{qr:(\d{4})\}', f.read_text(encoding='utf-8'))))
        if not ids:
            continue
        missing = [i for i in ids if i not in reg]
        assert not missing, (f.name, missing)
        out += [f'## {head.replace(" · ", ": ")}', '', '| Code | Label printed under the code | Opens |', '|---|---|---|']
        for r in sorted((reg[i] for i in ids), key=order):
            assert (BOOK / r['target'].split('#')[0]).exists(), r
            out.append(f"| {r['id']} | **{r['name']}** ({r['kind'].lower()}) | [{page_title(r['target'])}](../{r['target']}) |")
            total += 1
        out.append('')
    assert reg['0501']['name'] == 'More on 5.1'
    out += [f'{total} codes in all.', '']
    (BOOK / 'qr' / 'index.md').write_text('\n'.join(out), encoding='utf-8')
    print(total, 'codes listed')
    return total


if __name__ == '__main__':
    main()
