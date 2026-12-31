"""Does every "Online for 9.x" promise of the printed chapter stand on its page, with its printed number? (31 Dec 2026)
Only the sections whose page is listed in ch09_index.py.  py -3.12 -X utf8 tools/ch09_promises.py"""
import re

from ch09_common import D, MD
from ch09_index import LINES

W = dict(six=6, ten=10, twenty=20)
ID = {('9.2', 'Interactive'): 'Break a cable', ('9.4', 'Interactive'): 'Interactive: take a URL apart', ('9.4', 'Visualise'): 'Visualise: from the click to the page',
      ('9.4', 'Read'): 'Read: the Internet of Things'}                # the kind of page is printed; its name follows it
PAGES = {r[2]: r[0] for r in LINES[0][1] if r[1].startswith('Online for')}
n, bad = 0, []
for sec, page in PAGES.items():
    promise = re.search(rf'^\*\*Online for {re.escape(sec)}\.\*\* (.*)$', MD, re.M)[1]
    t = (D / page).read_text(encoding='utf-8')
    found = re.findall(r'\*([A-Z][^*]+?):\* (.*?)(?= \*[A-Z]|$)', promise)
    print(sec, [a for a, _ in found])
    for name, what in found:
        n += 1
        h = re.search(rf'^## {re.escape(ID.get((sec, name), name))}.*$', t, re.M)
        if not h:
            bad.append((sec, name))
            continue
        part = re.split(r'\n## ', t[h.start() + 3:])[0]
        want = next((W[w.lower()] for w in re.findall(r'\w+', what) if w.lower() in W), None)
        got = [int(x) for x in re.findall(r'^\*\*(\d+)\.', part, re.M)]
        if want and got != list(range(1, want + 1)):
            bad.append((sec, name, want, got))
print(n, 'promises; not kept:', bad)
raise SystemExit(bool(bad))
