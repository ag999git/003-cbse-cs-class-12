"""Does every "Online for 8.x" promise of the printed chapter stand on its page, with its printed number? (31 Dec 2026)
Run from the repository root:  py -3.12 -X utf8 tools/ch08_promises.py"""
import re

from ch08_common import D, MD
from ch08_index import LINES

W = dict(eight=8, ten=10, twelve=12, twenty=20)
OPEN = {('8.8', 'Which medium?'): 10, ('8.9', 'Which device?'): 15}        # no number in print; the plan's
PAGES = {r[2]: r[0] for r in LINES[0][1]}
n, bad = 0, []
for sec, page in PAGES.items():
    promise = re.search(rf'^\*\*Online for {re.escape(sec)}\.\*\* (.*)$', MD, re.M)[1]
    t = (D / page).read_text(encoding='utf-8')
    found = re.findall(r'\*([A-Z][^*]+?):?\*:? (.*?)(?= \*[A-Z]|$)', promise)
    print(sec, [a for a, _ in found])
    for name, what in found:
        n += 1
        h = re.search(rf'^## {re.escape(name)}.*$', t, re.M)
        if not h:
            bad.append((sec, name))
            continue
        part = re.split(r'\n## ', t[h.start() + 3:])[0]
        want = OPEN.get((sec, name)) or next((W[w.lower()] for w in re.findall(r'\w+', what) if w.lower() in W), None)
        got = [int(x) for x in re.findall(r'^\*\*(\d+)\.', part, re.M)]
        if want and got != list(range(1, want + 1)):
            bad.append((sec, name, want, got))
if 'still to come' in (D / PAGES['8.7']).read_text(encoding='utf-8'):
    bad.append(('8.7', 'real photographs'))
print(n, 'promises; not kept:', bad)
raise SystemExit(bool(bad))
