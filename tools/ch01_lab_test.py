"""Test of the Chapter 1 operator lab (book/assets/javascripts/ch01-operator-lab.js), 28 Dec 2026 (online plan O1-4).
Made from the Class XI test tools/ch08_stepper_test.py (002-cbse-cs-class-11, read only), against the Class XI book's
stepper (C:/One-Drive-2025/OneDrive/Python-CBSE/01-all-chapters-of-cbse-11/ch08-.../tools/stepper_v2.py, read only)
and Python itself. Added for Class XII: the twelve expressions of Chapter 1 and its fifty "Evaluate it yourself", and a
check of the marks: each step's "before" is the line before it with exactly one part marked.
Original header:
  - fixed cases: every step list printed in the book, and the cases that showed faults in stepper_v1;
  - N random expressions of the chapter's operators and values (seeded, so the run can be repeated);
  For each: Python's steps (stepper_v2) and value, or Python's error name; then Node runs the JavaScript stepper on the
  same text, and every step text, the value and its type must be the same (or the same error name).
Run from the repository root:  python tools/ch08_stepper_test.py [N]"""
import importlib.util
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent.parent / 'Python-CBSE'
_s = importlib.util.spec_from_file_location(
    'stepper_v2', PROJECT / '01-all-chapters-of-cbse-11' / 'ch08-operators-and-expressions' / 'tools' / 'stepper_v2.py')
S = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S)
JS = ROOT / 'book' / 'assets' / 'javascripts' / 'ch01-operator-lab.js'
EXTRA = ROOT / 'tools' / 'ch01_lab_cases.json'   # written by ch01_pages.py: the chapter's expressions
NODE = shutil.which('node')
warnings.simplefilter('ignore')

FIXED = ['not (5 > 3) or 2 == 2', '5 + 3 * 2 ** 2 // 4 - 1', '(9 >= 8) and (not False) or (7 < 3)', '10 - 6 // 4 * 2 ** 2',
         '63 // 5 * 2 ** 2', '2 ** 3 ** 2', '5 // 4 * 8 + 6', '(3 + 3) ** (3 - 1) / 4', '7 and not 7 or 0',
         '(4 + 6) * (3 and 0)', '0 or 9', '4 and 9', '-7 // 2', '1 < 5 < 10', '(1 - 5) ** 2', '-(3 - 5)', '-2 ** 2',
         '7.0 // 2', '7.5 % 2', '-7.5 // 2', '7 % -2', '"Size " + "M"', '"ab" * 2 + "c"', '"10" < "9"', '"ya" in "Riya"',
         '"M" in ["S", "M", "L"]', 'None is None', 'True is not False', '1 / 0', '"5" + 3', '0.1 + 0.2 == 0.3',
         '2 ** -1', '3 + 2.5 * 2', '19 // 2 * 3 + 1.0', 'not ((True or False) and False)', '0 or "None"', '8 % 3 * 2',
         '10 - 4 - 3', '[1, 2 + 3] == [1, 5]', '1e16 + 1', '0.0001 * 1', '1 / 3', '-0.0', '2 ** 100', '"it\'s" + "a"']


def rnd_leaf(r):
    return r.choice(['0', '1', '2', '3', '5', '7', '9', '10', '12', '0.5', '2.5', '1.0', '0.1', '3.75', '"a"', '"ab"',
                     '""', '"Riya"', 'True', 'False', 'None', '[1, 2]', '[]'])


OPS = ['+', '-', '*', '/', '//', '%', '**', '<', '>', '<=', '>=', '==', '!=', 'and', 'or', 'in', 'not in']


def rnd_expr(r, d):
    if d == 0 or r.random() < 0.25:
        e = rnd_leaf(r)
    else:
        k = r.random()
        if k < 0.12:
            e = ('-' if r.random() < 0.8 else 'not ') + rnd_expr(r, d - 1)
        else:
            op = r.choice(OPS)
            if op == '**':       # only small numbers, so that no value has millions of digits or characters
                b, x = r.choice(['2', '3', '-2', '0.5', '1.5', '10', '(1 - 5)']), r.choice(['0', '1', '2', '3', '-1', '0.5'])
                if x == '0.5' and b in ('-2', '(1 - 5)'):
                    x = '2'          # a negative number to a fractional power is complex: the page stops there on purpose
                e = f'{b} ** {x}'
            elif op == '%' and r.random() < 0.5:
                e = f"{r.choice(['7', '29', '-7', '7.5', '10'])} % {r.choice(['2', '6', '-2', '0.5'])}"   # no string formatting
            else:
                e = f'{rnd_expr(r, d - 1)} {op} {rnd_expr(r, d - 1)}'
    return f'({e})' if r.random() < 0.3 else e


def python_side(e):
    if re.search(r'"\)* % ', e):        # string % ... is string formatting: not taught, refused by the page
        return None
    try:
        v = eval(e)
    except Exception as x:  # noqa: BLE001
        return {'expr': e, 'error': type(x).__name__}
    if isinstance(v, complex) or (isinstance(v, float) and (v != v or v in (float('inf'), float('-inf')))):
        return None
    if isinstance(v, int) and not isinstance(v, bool) and abs(v) > 10 ** 300:
        return None
    if isinstance(v, (str, list)) and len(repr(v)) > 400:
        return None
    try:
        st = S.steps(e)
    except Exception:  # noqa: BLE001
        return None
    if any(len(s) > 600 for s in st):
        return None
    return {'expr': e, 'steps': st, 'value': repr(v), 'type': type(v).__name__}


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    r = random.Random(81)
    cases, seen = [], set()
    fixed = FIXED + (json.loads(EXTRA.read_text(encoding='utf-8')) if EXTRA.exists() else [])
    print(len(fixed), 'fixed expressions,', len(fixed) - len(FIXED), 'of them from Chapter 1')
    for e in fixed:
        c = python_side(e)
        assert c is not None, e
        cases.append(c)
        seen.add(e)
    tries = 0
    while len(cases) < n + len(FIXED) and tries < n * 20:
        tries += 1
        e = rnd_expr(r, r.choice([2, 3, 3, 4]))
        if e in seen or e.count('**') > 1 or e.count('*') > 3:      # no towers of powers (numbers with millions of digits)
            continue
        seen.add(e)
        c = python_side(e)
        if c is not None:
            cases.append(c)
    for c in cases[:len(fixed)]:
        c['fixed'] = True
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'cases.json').write_text(json.dumps(cases), encoding='utf-8')
        test = (f"const S = require({json.dumps(str(JS))});\nconst cases = require('./cases.json');\nlet bad = 0;\n"
                "for (const c of cases) {\n  const r = S.stepAll(c.expr);\n  let ok;\n"
                "  if (c.error) ok = !!r.error && (r.error.pyName === c.error);\n"
                "  else ok = !r.error && r.value === c.value && r.type === c.type && JSON.stringify(r.steps.map(s => s.expr)) === JSON.stringify(c.steps);\n"
                "  if (ok && r.steps.length) {\n"
                "    let prev = S.unparse(S.parse(c.expr.trim()));\n"
                "    for (const s of r.steps) {\n"
                "      const one = (s.before.match(/\\u27E6/g) || []).length === 1 && (s.before.match(/\\u27E7/g) || []).length === 1;\n"
                "      if (!one || s.before.replace(/[\\u27E6\\u27E7]/g, '') !== prev) { ok = false; console.log('MARK', c.expr, s.before, prev); break; }\n"
                "      prev = s.expr;\n"
                "    }\n"
                "  }\n"
                "  if (!ok) { bad++; if (bad <= 12) console.log('MISMATCH', JSON.stringify(c), '\\n   JS:', JSON.stringify({steps: r.steps.map(s => s.expr), value: r.value, type: r.type, error: r.error && (r.error.pyName + ': ' + r.error.message)})); }\n"
                "}\nconsole.log(cases.length + ' expressions, ' + cases.filter(c => c.error).length + ' with an error, ' + bad + ' mismatches');\n"
                "process.exit(bad ? 1 : 0);\n")
        (Path(d) / 'test.js').write_text(test, encoding='utf-8')
        p = subprocess.run([NODE, 'test.js'], cwd=d, capture_output=True, text=True, encoding='utf-8')
        print(p.stdout.strip(), p.stderr.strip()[-2000:])
        sys.exit(p.returncode)


if __name__ == '__main__':
    main()
