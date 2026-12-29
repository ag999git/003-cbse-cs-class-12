"""Chapter 4 Exception handling: the See it page "which blocks run" (28 Dec 2026; online plan
ch04-online-plan-v1.md, section 6; O4-3: every result is made by Python when the page is built, nothing runs in the
browser as Python).

  see-it-which-blocks-run.md  choose a program (the function split() of section 4.5, or the bill-split app of 4.6),
                              the bill and the number of friends, and press Run: the program with the lines that ran
                              lit, the line that threw in red, the path through Figure 4.1 (one of the three path
                              pictures), the steps by number, the blocks that ran, and the screen or Python's message.

The script that shows it is book/assets/javascripts/ch04-blocks.js; tools/ch04_page_test.js presses every choice.
Run:  py -3.12 -X utf8 tools/ch04_seeit.py            (from the repository folder)
      py -3.12 -X utf8 tools/ch04_seeit.py --out DIR  (a draft: the page is written into DIR, the site is not touched)
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = Path(sys.argv[sys.argv.index('--site') + 1]) if '--site' in sys.argv else HERE.parent
sys.path.insert(0, str(SITE / 'tools'))

import ch04_common as K  # noqa: E402
from ch04_common import block, checks, ok  # noqa: E402
from ch04_figures import PATHS  # noqa: E402
from ch04_pagekit import path_text, rounds, site_fig, try_of, whole, write  # noqa: E402

if '--out' in sys.argv:
    K.D = Path(sys.argv[sys.argv.index('--out') + 1])

STEP_NAMES = {1: 'start', 2: 'run the lines of `try`', 3: 'did a line fail?', 4: 'is there an `except` for it?',
              5: 'run that `except` block', 6: 'run `else`', 7: 'run `finally`', 8: 'run `finally`',
              9: "stop with Python's message", 10: 'go on after the statement', 11: 'end'}
CASE_WORDS = {'else': 'nothing fails', 'caught': 'an exception is thrown and caught',
              'not-caught': 'an exception is thrown and not caught'}


def case_of(r):
    if r['stops']:
        return 'not-caught'
    return 'caught' if any(b.startswith('except') for b in r['blocks']) else 'else'


def lit_lines(src, r, events):
    """The lines to light: every line that ran, but a handler's header only when that handler ran (Python also
    reports the header of a handler it only checked)."""
    bl, head_line, _ = try_of(src)
    headers = {min(sp) - 1: name for name, sp in bl if name != 'try'}
    ran = []
    for e in events:
        if e[0] != 'line':
            continue
        n = e[1]
        if n in headers and headers[n] not in r['blocks']:
            continue
        if n not in ran:
            ran.append(n)
    for n, name in headers.items():          # else: and finally: give no line event of their own
        if name in r['blocks'] and n not in ran:
            ran.append(n)
    return sorted(ran)


def result(src, typed, label):
    from ch04_pagekit import trace
    rs, _, failed = rounds(src, typed)
    ok(len(rs) == 1, (label, len(rs)))
    r = rs[0]
    events, _, _ = trace(src, typed)
    case = case_of(r)
    screen, last = whole(src, typed)
    bl, _, _ = try_of(src)
    names = [n for n, _ in bl]
    lit = lit_lines(src, r, events)
    ok(r['line'] is None or r['line'] in lit)
    ok(bool(r['stops']) == bool(failed) == bool(last), (label, r['stops'], failed, last))
    steps = PATHS[case]
    ok(('else' in r['blocks']) == (case == 'else') and ('finally' in r['blocks']))
    ok((6 in steps) == (case == 'else') and (9 in steps) == (case == 'not-caught'))
    return {'label': label,
            'lit': lit,
            'throw': r['line'] or 0,
            'exc': r['exc'] or '',
            'case': case,
            'caseWords': CASE_WORDS[case],
            'steps': [[n, STEP_NAMES[n]] for n in steps],
            'cells': (['line %d throws `%s`' % (r['line'], r['exc']) if r['line'] else 'nothing fails']
                      + ['runs' if n in r['blocks'] else '—' for n in names[1:]]
                      + ['stops with `%s`' % r['stop_exc'] if r['stops'] else 'goes on']),
            'path': path_text(r),
            'screen': screen,
            'stops': bool(r['stops'])}


def split_program():
    book = block('Split a bill three times')
    head = book.split('\nsplit(1200, 4)')[0].rstrip('\n').split('\n')
    ok(len(head) == 10 and head[1] == 'def split(bill, friends):')
    lines = head + ['', 'split(BILL, FRIENDS)', 'print("Next customer")']
    bills = [['1200', '1200'], ['"1200"', '"1200" (a string)']]
    friends = [['4', '4'], ['3', '3'], ['0', '0'], ['"four"', '"four" (a string)']]
    results = {}
    for bv, _ in bills:
        for fv, _ in friends:
            src = '\n'.join(lines).replace('BILL', bv).replace('FRIENDS', fv) + '\n'
            results[f'{bv}|{fv}'] = result(src, (), f'split({bv}, {fv})')
    # the three calls of the book, as its table says
    ok(results['1200|4']['case'] == 'else' and results['1200|4']['screen'].startswith('Each pays 300.0\nSplit closed'))
    ok(results['1200|0']['case'] == 'caught' and results['1200|0']['throw'] == 4)
    ok(results['"1200"|4']['case'] == 'not-caught' and results['"1200"|4']['exc'] == 'TypeError')
    ok('Next customer' in results['1200|0']['screen'] and 'Next customer' not in results['"1200"|4']['screen'])
    ok(results['1200|3']['screen'].startswith('Each pays 400.0'))
    ok(results['"1200"|0']['exc'] == 'TypeError')        # the string is found out before the 0
    return {'title': 'split(): the function of section 4.5', 'note': 'The function of section 4.5, called once. '
            'Line 12 is the call you choose; line 13 shows whether the program goes on after it.',
            'lines': lines, 'callLine': 12, 'billName': 'Bill (the first argument)',
            'friendsName': 'Friends (the second argument)', 'bills': bills, 'friends': friends,
            'results': results, 'typed': False}


def app_program():
    app = block('The bill-split app')
    lines = app.rstrip('\n').split('\n')
    bills = [['1200', '1200'], ['1250', '1250'], ['twelve hundred', 'twelve hundred']]
    friends = [['4', '4'], ['3', '3'], ['0', '0'], ['four', 'four']]
    results = {}
    for bv, _ in bills:
        for fv, _ in friends:
            results[f'{bv}|{fv}'] = result(app, [bv, fv], f'typed {bv} and {fv}')
    ok(results['1250|3']['screen'] == 'Bill: 1250\nFriends: 3\nEach pays 416.67\nSplit over')    # as printed
    ok(results['1250|four']['throw'] == 4 and results['1250|0']['throw'] == 5)
    for fv, _ in friends:                     # a word for the bill: line 3 throws, the friends are never asked
        r = results[f'twelve hundred|{fv}']
        ok(r['throw'] == 3 and 'Friends:' not in r['screen'] and 4 not in r['lit'])
    ok(not any(r['stops'] for r in results.values()))       # every failure here is caught
    return {'title': 'The bill-split app of section 4.6', 'note': 'The app of section 4.6. It asks for the bill on '
            'line 3 and for the number of friends on line 4; choose what the user types.',
            'lines': lines, 'callLine': 0, 'billName': 'The user types the bill', 'friendsName':
            'then the friends', 'bills': bills, 'friends': friends, 'results': results, 'typed': True}


def page():
    progs = [split_program(), app_program()]
    n = sum(len(p['results']) for p in progs)
    ok(n == 8 + 12)
    cases = {r['case'] for p in progs for r in p['results'].values()}
    ok(cases == {'else', 'caught', 'not-caught'})
    for p in progs:
        bl = try_of('\n'.join(p['lines']).replace('BILL', '1').replace('FRIENDS', '1') + '\n')[0]
        p['blocks'] = [n for n, _ in bl]
    data = json.dumps(progs, ensure_ascii=False)
    ok('</' not in data)
    pics = ''
    for case in ('else', 'caught', 'not-caught'):
        pics += (f'<div class="c04-pic" id="b04-pic-{case}" markdown="1">\n\n'
                 + site_fig(f'c04-try-blocks-v1-path-{case}.png', f'Figure 4.1: the path when {CASE_WORDS[case]}',
                            f'Figure 4.1, the path when {CASE_WORDS[case]}.', width=520)
                 + '</div>\n\n')
    md = K.head('See it: which blocks run', 'See it, section 4.5',
                f'The function `split()` of 4.5 and the bill-split app of 4.6, with {n} choices of input; for each, '
                'the path through Figure 4.1, made by running Python when this page was made')
    md += ('**How to use it.** Choose a program, the bill and the number of friends. **Before you press Run,** say '
           'which blocks will run and what the screen will show: that is an output question of the exam. Then press '
           '**Run**. You see:\n\n'
           '- the program, with the lines that ran lit in orange and the line that threw an exception in red '
           '(the lines skipped stay plain);\n'
           '- the path through Figure 4.1, drawn in orange, and its steps by number, as the book numbers them;\n'
           '- the blocks that ran, in the table of the book;\n'
           '- the screen, or Python\'s whole message when the program stops.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p><label>Program: <select id="b04-prog"></select></label></p>\n'
           '<p><label><span id="b04-billname"></span>: <select id="b04-bill"></select></label> '
           '<label><span id="b04-friendsname"></span>: <select id="b04-friends"></select></label> '
           '<button type="button" id="b04-run">Run ▶</button></p>\n'
           '<div id="b04-answer"></div>\n<div id="b04-pics"></div>\n</div>\n\n'
           + pics
           + f'<script id="b04-data" type="application/json">{data}</script>\n'
           '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
           'document.getElementById("b04-data").textContent); Ch04.blocksPage(d); });</script>\n\n'
           '*Only three paths exist: nothing fails, an exception is caught, an exception is not caught. Every '
           'choice above takes one of them. `finally` is on all three.*\n\n'
           '*Back to [Online for 4.5](more-4-5-else-and-finally.md).*\n')
    write('see-it-which-blocks-run.md', md)
    return n


if __name__ == '__main__':
    n = page()
    test = SITE / 'tools' / 'ch04_page_test.js'
    if '--test' in sys.argv:
        test = Path(sys.argv[sys.argv.index('--test') + 1])
    js = SITE / 'book' / 'assets' / 'javascripts' / 'ch04-blocks.js'
    if '--js' in sys.argv:
        js = Path(sys.argv[sys.argv.index('--js') + 1])
    r = subprocess.run(['node', str(test), str(K.D), str(js)], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(n, 'choices;', checks[0], 'checks passed')
