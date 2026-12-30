"""Chapter 6 Binary files and CSV files: the two See it pages (30 Dec 2026; online plan ch06-online-plan-v1.md,
section 6; O6-4: nothing runs in the browser as Python, every result is made by Python when the page is built).

  see-it-the-binary-file.md  part 1, dump and load: the book's two programs of 6.2 ("Writing three records" and
                             "load() four times") a line at a time, with Customers.dat drawn to scale, the pointer,
                             the variables and the screen after each line;
                             part 2, add records: add Nisha or Kabir with ab, or open with wb by mistake, in any
                             order: the file after each press (every reachable file found by Python, on real files);
                             part 3, change a record: three changes (Ravi 80 -> 130, Asha 250 -> 300, Asha -> "Asa"),
                             each the right way (read all, change, write all back) or in place with rb+, step by step,
                             with the list, the bytes of the file and what the reading loop gives.
  see-it-the-csv-reader.md   the count and total of 6.7 a line at a time, for a file with or without a header and
                             a program with or without next(reader) (the four rows of Table 6.8), with the file, the
                             row the reader has reached, count, total and the screen.

Each program is run by a fresh Python 3.12 under sys.settrace (TRACER below): after each line it notes the screen, the
variables, the file's tell() and size, and the reader's line_num. The script that shows them is
book/assets/javascripts/ch06-seeit.js; tools/ch06_page_test.js presses every choice and checks it against these data.
Run:  py -3.12 -X utf8 tools/ch06_seeit.py   (from the repository folder)."""
import ast
import json
import pickle
import subprocess

import ch06_common as K
from ch06_common import CUSTOMERS, SALES_CSV, block, checks, head, ok, run, write

TRACER = r'''
import io, json, os, sys
SRC = open("target.py", encoding="utf-8").read()
FILEVAR, FILENAME, VARS = %r, %r, %r
buf, real = io.StringIO(), sys.stdout
events = []

def snap(names):
    st = {"screen": buf.getvalue(), "vars": {}, "tell": None, "size": None, "line_num": None}
    f = names.get(FILEVAR)
    if f is not None and hasattr(f, "closed") and not f.closed:
        if f.writable():
            f.flush()
        try:
            st["tell"] = f.tell()
        except OSError:              # a text file read by a for loop cannot tell (the CSV page does not need it)
            st["tell"] = None
    if os.path.exists(FILENAME):
        st["size"] = os.path.getsize(FILENAME)
    rd = names.get("reader")
    if rd is not None and hasattr(rd, "line_num"):
        st["line_num"] = rd.line_num
    for v in VARS:
        if v in names:
            st["vars"][v] = repr(names[v])
    return st

def tr(frame, event, arg):
    if frame.f_code.co_filename != "target.py":
        return None
    if event == "line":
        events.append([frame.f_lineno, snap(frame.f_locals)])
    elif event == "exception":      # the first moment each exception is raised (one key for each error)
        k = (arg[0].__name__, str(arg[1]))
        if k not in raised:
            raised[k] = (frame.f_lineno, len(events), snap(frame.f_locals))
    return tr

g = {"__name__": "__main__"}
err, last, raised = "", None, {}
sys.stdout = buf
sys.settrace(tr)
try:
    exec(compile(SRC, "target.py", "exec"), g)
except Exception as e:
    err = type(e).__name__ + ": " + str(e)
    uncaught = (type(e).__name__, str(e))
    tb = e.__traceback__
    while tb.tb_next:
        tb = tb.tb_next
    last = dict(tb.tb_frame.f_locals)
finally:
    sys.settrace(None)
    sys.stdout = real
end = snap(last if last is not None else g)
if err:                          # the state when the uncaught error was raised, before any with block closed
    line, n, end = raised[uncaught]
    events = events[:n]          # the with blocks that close after the error are not steps of the program
end["err"] = err
print(json.dumps({"events": events, "end": end}))
'''


def trace(src, files, filevar, filename, names=()):
    """Run src under the tracer: [(the line run, the state after it)], the end state, and the plain run's result."""
    r = run(TRACER % (filevar, filename, list(names)), {**files, 'target.py': src}, show=[])
    data = json.loads(r.out)
    ev, end = data['events'], data['end']
    plain = K.run_f(src, files)
    ok(end['screen'].rstrip('\n') == plain.out.rstrip('\n'), (end['screen'], plain.out))     # the same screen
    ok((end['err'] == '') == (plain.msg == ''), (end['err'], plain.msg))
    lines = src.rstrip('\n').split('\n')
    # one statement over several lines (a list written over three lines) is traced once for each of its lines:
    # each is put back to the statement's first line, and the repeats next to each other are one step
    first, last = {}, {}
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.stmt) and not hasattr(node, 'body'):
            for k in range(node.lineno, node.end_lineno + 1):
                first[k], last[node.lineno] = node.lineno, node.end_lineno
    merged = []
    for ln, st in ev:
        ln = first.get(ln, ln)
        if merged and merged[-1][0] == ln and ln in last and last[ln] > ln:
            merged[-1] = [ln, st]
        else:
            merged.append([ln, st])
    ev = merged
    steps, seen, carry = [], set(), {}
    for i, (ln, _) in enumerate(ev):
        after = ev[i + 1][1] if i + 1 < len(ev) else end
        carry = {**carry, **after['vars']}
        text = lines[ln - 1].strip()
        note = ''
        if text.startswith('with ') and ln in seen:
            note = 'The `with` block ends: the file is closed.'
        if text.startswith(('for ', 'while ')) and ln in seen:
            goes_on = i + 1 < len(ev) and ev[i + 1][0] == ln + 1         # the next line run is the loop's body
            note = ('Back to the loop for the next turn.' if goes_on else
                    'Back to the loop: nothing is left, so the loop ends.')
        seen.add(ln)
        err = after.get('err', '') if i + 1 == len(ev) else ''
        steps.append({'line': ln, 'upto': last.get(ln, ln), 'note': note, 'vars': dict(carry), 'screen': after['screen'].rstrip('\n'),
                      'tell': after['tell'], 'size': after['size'], 'line_num': after['line_num'], 'err': err})
    return lines, steps, plain


# ================================================================== See it: the binary file
def rec_sizes(recs):
    return [len(pickle.dumps(r)) for r in recs]


def part1():
    out = []
    w_src = block('Writing three records')
    lines, steps, plain = trace(w_src, {}, 'cust_file', 'Customers.dat', ['record'])
    ok(plain.out == '0\n27\n54\n82', plain.out)
    ok([s['tell'] for s in steps if s['line'] == 10] == [27, 54, 82], steps)
    out.append({'title': 'Writing three records (section 6.2)', 'lines': lines, 'steps': steps,
                'note': 'The file starts new (`wb`). Watch the size grow after each `dump()`.'})
    l_src = block('load() four times')
    lines, steps, plain = trace(l_src, {'Customers.dat': CUSTOMERS}, 'cust_file', 'Customers.dat')
    ok(plain.msg == 'EOFError: Ran out of input', plain.msg)
    ok([s['tell'] for s in steps if s['line'] in (4, 5, 6)] == [27, 54, 82], steps)
    ok(steps[-1]['err'] == 'EOFError: Ran out of input' and steps[-1]['line'] == 7, steps[-1])
    out.append({'title': 'load() four times (section 6.2)', 'lines': lines, 'steps': steps,
                'note': 'The file holds the three records. Watch the pointer move to the end of each one.'})
    return out


NEW = {'Nisha': [104, 'Nisha', 60], 'Kabir': [105, 'Kabir', 0]}
ACTIONS = [('ab-Nisha', 'ab', 'Nisha'), ('ab-Kabir', 'ab', 'Kabir'), ('wb-Nisha', 'wb', 'Nisha')]
MAXREC = 6
EXPLORE_ADD = '''import json, pickle
NEW = %r
ACTIONS = %r
START = %r
MAXREC = %d
def records():
    out = []
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                out.append(pickle.load(f))
        except EOFError:
            pass
    return out
def put(recs):
    with open("Customers.dat", "wb") as f:
        for r in recs:
            pickle.dump(r, f)
states, todo = {}, [START]
while todo:
    recs = todo.pop()
    key = json.dumps(recs)
    if key in states:
        continue
    put(recs)
    size = len(open("Customers.dat", "rb").read())
    nxt = {}
    for name, mode, who in ACTIONS:
        put(recs)
        with open("Customers.dat", mode) as f:
            pickle.dump(NEW[who], f)
        after = records()
        nxt[name] = json.dumps(after) if len(after) <= MAXREC else None
        if nxt[name] is not None:
            todo.append(after)
    states[key] = {"recs": recs, "size": size, "next": nxt}
print(json.dumps(states))
'''


def part2():
    r = run(EXPLORE_ADD % (NEW, ACTIONS, CUSTOMERS, MAXREC))
    states = json.loads(r.out)
    start = json.dumps(CUSTOMERS)
    ok(start in states, 'start')
    for k, st in states.items():
        ok(st['size'] == sum(rec_sizes(st['recs'])), (k, st['size']))
        st['sizes'], st['reprs'] = rec_sizes(st['recs']), [repr(r) for r in st['recs']]
        for a, nk in st['next'].items():
            ok(nk is None or nk in states, (k, a))
    ab = json.loads(states[start]['next']['ab-Nisha'])
    ok(ab == CUSTOMERS + [NEW['Nisha']], ab)
    ok(json.loads(states[start]['next']['wb-Nisha']) == [NEW['Nisha']], 'wb')
    progs = {}
    for name, mode, who in ACTIONS:
        progs[name] = [f'with open("Customers.dat", "{mode}") as cust_file:',
                       f'    pickle.dump({NEW[who]!r}, cust_file)'.replace("'", '"')]
        # the shown lines, run on the start file, give the explored file
        rr = run('import pickle\n' + '\n'.join(progs[name]) + '\n', {'Customers.dat': CUSTOMERS},
                 show=['Customers.dat'])
        ok(json.dumps(rr.files['Customers.dat']) == states[start]['next'][name], name)
    return {'start': start, 'states': states, 'progs': progs,
            'labels': {'ab-Nisha': 'Add Nisha (ab)', 'ab-Kabir': 'Add Kabir (ab)',
                       'wb-Nisha': 'Add Nisha with wb (the mistake)'}}


CHANGES = [('ravi', 102, 'Ravi', 130, 'Ravi: 80 to 130'), ('asha300', 101, 'Asha', 300, 'Asha: 250 to 300'),
           ('asa', 101, 'Asa', 250, 'Asha to "Asa"')]
EXPLORE_CHANGE = '''import json, pickle
START = %r
CID, NAME, POINTS = %r, %r, %r
METHOD = %r
def raw():
    return list(open("Customers.dat", "rb").read())
def reading_loop():
    out = []
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                out.append(pickle.load(f))
        except EOFError:
            return {"recs": out, "err": ""}
        except Exception as e:
            return {"recs": out, "err": type(e).__module__.replace("_pickle", "pickle") + "." + type(e).__name__ + ": " + str(e)}
with open("Customers.dat", "wb") as f:
    for r in START:
        pickle.dump(r, f)
steps = []
def snap(text, lines, memory):
    steps.append({"text": text, "lines": lines, "memory": memory, "bytes": raw()})
snap("The file holds the three records.", [], None)
if METHOD == "right":
    customers = []
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                customers.append(pickle.load(f))
        except EOFError:
            pass
    snap("Step 1, read all: every record is now in the list.", [1, 2, 3, 4, 5, 6, 7], json.loads(json.dumps(customers)))
    for rec in customers:
        if rec[0] == CID:
            rec[1], rec[2] = NAME, POINTS
    snap("Step 2, change: the record changes in the list; the file is not touched.", [8, 9, 10],
         json.loads(json.dumps(customers)))
    f = open("Customers.dat", "wb")
    f.flush()
    snap("Step 3 begins: wb empties the file the moment it opens it.", [11], json.loads(json.dumps(customers)))
    for rec in customers:
        pickle.dump(rec, f)
    f.close()
    snap("Step 3, write all: every record of the list is dumped back.", [12, 13], json.loads(json.dumps(customers)))
else:
    with open("Customers.dat", "rb+") as f:
        while True:
            place = f.tell()
            rec = pickle.load(f)
            if rec[0] == CID:
                break
        snap("rb+ opens the file without emptying it; tell() notes where the record starts, and load() reads it.",
             [1, 2, 3, 4, 5], [rec])
        rec[1], rec[2] = NAME, POINTS
        snap("The record changes in memory.", [6, 7], [rec])
        f.seek(place)
        pickle.dump(rec, f)
        f.flush()
        snap("seek() goes back to where the record started, and dump() writes the changed record over the old bytes.",
             [8, 9], [rec])
loop = reading_loop()
print(json.dumps({"steps": steps, "loop": loop, "place": 0}))
'''
RIGHT_LINES = ['customers = []', 'with open("Customers.dat", "rb") as f:', '    try:', '        while True:',
               '            customers.append(pickle.load(f))', '    except EOFError:', '        pass',
               'for rec in customers:', '    if rec[0] == {cid}:', '        rec[1], rec[2] = "{name}", {points}',
               'with open("Customers.dat", "wb") as f:', '    for rec in customers:', '        pickle.dump(rec, f)']
PLACE_LINES = ['with open("Customers.dat", "rb+") as f:', '    while True:', '        place = f.tell()',
               '        rec = pickle.load(f)', '        if rec[0] == {cid}:', '            rec[1], rec[2] = "{name}", '
               '{points}', '            f.seek(place)', '            pickle.dump(rec, f)', '            break']


def part3():
    starts = [0]
    for n in rec_sizes(CUSTOMERS):
        starts.append(starts[-1] + n)
    out = {}
    for key, cid, name, pts, label in CHANGES:
        for method in ('right', 'place'):
            r = run(EXPLORE_CHANGE % (CUSTOMERS, cid, name, pts, method))
            d = json.loads(r.out)
            tmpl = RIGHT_LINES if method == 'right' else PLACE_LINES
            lines = [t.format(cid=cid, name=name, points=pts) for t in tmpl]
            if method == 'place':        # the shown order: change, seek, dump, then stop the loop
                d['steps'][1]['lines'], d['steps'][2]['lines'], d['steps'][3]['lines'] = [1, 2, 3, 4, 5], [6], [7, 8]
            # the shown program, run for real, leaves the file the explorer found
            prog = 'import pickle\n' + '\n'.join(lines) + '\n'
            rr = run(prog, {'Customers.dat': CUSTOMERS}, show=['Customers.dat'])
            ok(list(rr.raw['Customers.dat']) == d['steps'][-1]['bytes'], (key, method))
            got = K.loads(rr.raw['Customers.dat'])
            want_recs = [[cid, name, pts] if x[0] == cid else x for x in CUSTOMERS]
            if method == 'right':
                ok(got == want_recs and d['loop']['err'] == '', (key, got))
            else:
                same = len(pickle.dumps([cid, name, pts])) == len(pickle.dumps(next(x for x in CUSTOMERS
                                                                                      if x[0] == cid)))
                ok((got == want_recs) == same and (d['loop']['err'] == '') == same, (key, got, d['loop']))
            orig = d['steps'][0]['bytes']
            for s in d['steps']:
                s['changed'] = [i for i, b in enumerate(s['bytes']) if i >= len(orig) or b != orig[i]]
            if method == 'right':
                bounds = [0]
                for n in rec_sizes(d['steps'][-1]['memory']):
                    bounds.append(bounds[-1] + n)
            else:
                bounds = starts
            for s in d['steps']:          # the record boundaries of the file as it is at that step
                s['bounds'] = (bounds if s['bytes'] == d['steps'][-1]['bytes'] and method == 'right'
                               else [] if not s['bytes'] else starts)
            ok(sum(1 for s in d['steps'] if s['bounds'] == []) == (1 if method == 'right' else 0), (key, method))
            out[f'{key}-{method}'] = {'label': label, 'method': method, 'lines': lines, 'steps': d['steps'],
                                      'loop': d['loop']}
    ok(out['ravi-place']['loop']['err'] == '' and 'UnpicklingError' in out['asha300-place']['loop']['err'], 'place')
    ok('UnpicklingError' in out['asa-place']['loop']['err'], out['asa-place']['loop'])
    ok(len(out['asha300-right']['steps'][-1]['bytes']) == 83, 'the rewritten file is one byte longer')
    return out


def binary_page():
    data = {'recs': [repr(r) for r in CUSTOMERS], 'sizes': rec_sizes(CUSTOMERS),
            'newsizes': {k: len(pickle.dumps(v)) for k, v in NEW.items()},
            'p1': part1(), 'p2': part2(), 'p3': part3()}
    js = json.dumps(data, ensure_ascii=False)
    ok('</' not in js)
    md = head('See it: the binary file', 'See it, sections 6.2, 6.3 and 6.5', 'Step through the book\'s programs a '
              'line at a time and watch `Customers.dat`, the pointer and the screen; add records with `ab` or `wb`; '
              'change a record the right way and in place. Every result was made by running Python when this page '
              'was made')
    md += ('`Customers.dat` is drawn as a strip, **to scale**: each record is as wide as its bytes (27, 27 and 28). The '
           'orange bar is the **pointer**: the next `dump()` writes there, the next `load()` reads from there.\n\n'
           '## Part 1: dump and load\n\n'
           'Choose one of the two programs of section 6.2 and press **Next line** to run it a line at a time. The line '
           'just run is lit; below it are the file, the pointer, the variables and the screen after that line. '
           'Before each press, say what will happen.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p><label>Program: <select id="b06-prog"></select></label> '
           '<button type="button" id="b06-next">Next line ▶</button> '
           '<button type="button" id="b06-reset">Start again</button></p>\n'
           '<div id="b06-program"></div>\n<div id="b06-file"></div>\n<div id="b06-vars"></div>\n'
           '<div id="b06-screen"></div>\n</div>\n\n'
           '## Part 2: add records\n\n'
           'The file starts with the three customers. Press the buttons in any order: each opens the file in its mode '
           'and dumps one record. The file can grow to six records here; **Start again** puts back the three.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p id="a06-buttons"></p>\n<div id="a06-program"></div>\n<div id="a06-file"></div>\n'
           '<div id="a06-log"></div>\n</div>\n\n'
           '## Part 3: change a record\n\n'
           'Choose a change and a way to make it, then press **Next step**. The bytes of the file are shown as boxes, '
           'each record in its own shade; a byte that is not what it was at the start is orange. The last step reads '
           'the file with the reading loop, as every later program would.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p><label>Change: <select id="c06-change"></select></label> '
           '<label>Way: <select id="c06-method"><option value="right">read all, change, write all back</option>'
           '<option value="place">in place, with rb+</option></select></label> '
           '<button type="button" id="c06-next">Next step ▶</button> '
           '<button type="button" id="c06-reset">Start again</button></p>\n'
           '<div id="c06-program"></div>\n<p id="c06-text"></p>\n<div id="c06-memory"></div>\n'
           '<div id="c06-bytes"></div>\n<div id="c06-loop"></div>\n</div>\n\n'
           f'<script id="b06-data" type="application/json">{js}</script>\n'
           '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
           'document.getElementById("b06-data").textContent); Ch06.binaryPage(d); });</script>\n\n'
           '*In part 3, only Ravi\'s change keeps every byte count, so only it survives in place. The right way works '
           'for all three, because the whole file is written again.*\n\n'
           '*Back to [Online for 6.2](more-6-2-dump-and-load.md), [6.3](more-6-3-create-add-show.md) or '
           '[6.5](more-6-5-update.md).*\n')
    write('see-it-the-binary-file.md', md)
    return (sum(len(p['steps']) for p in data['p1']), len(data['p2']['states']), len(data['p3']))


# ================================================================== See it: the CSV reader
NO_HEAD = SALES_CSV.split('\n', 1)[1]
WANT = {('head', 'next'): ('3 orders, total 5294', ''), ('head', 'nonext'): ('', "ValueError: invalid literal for "
                                                                               "int() with base 10: 'amount'"),
        ('nohead', 'nonext'): ('3 orders, total 5294', ''), ('nohead', 'next'): ('2 orders, total 3696', '')}


def csv_page():
    src = block('Count and total')
    ok('        next(reader)\n' in src, src)
    combos = {}
    for fk, text in (('head', SALES_CSV), ('nohead', NO_HEAD)):
        for nk in ('next', 'nonext'):
            prog = src if nk == 'next' else src.replace('        next(reader)\n', '')
            lines, steps, plain = trace(prog, {'Sales.csv': text}, 'sales_file', 'Sales.csv',
                                        ['count', 'total', 'row'])
            want_out, want_err = WANT[(fk, nk)]
            ok(plain.out == want_out and plain.msg == want_err, (fk, nk, plain.out, plain.msg))
            ok(steps[-1]['err'] == want_err, (fk, nk, steps[-1]))
            combos[f'{fk}-{nk}'] = {'lines': lines, 'steps': steps, 'file': text.rstrip('\n').split('\n')}
    # the reader's line_num is the number of lines it has read: the lit line of the file
    s = combos['head-next']['steps']
    ok(max(x['line_num'] or 0 for x in s) == 4, 'line_num')
    data = {'combos': combos}
    js = json.dumps(data, ensure_ascii=False)
    ok('</' not in js)
    md = head('See it: the CSV reader', 'See it, section 6.7', 'Step through the count and total of section 6.7 a '
              'line at a time, for a file with or without a header and a program with or without `next(reader)`; '
              'every result was made by running Python when this page was made')
    md += ('The program is `total_sales()` of section 6.7. Choose the file and the program, then press **Next line**. '
           'The file is shown with the lines the reader has read so far marked; beside it are `row`, `count` and '
           '`total` after the line just run, and the screen.\n\n'
           '**The four choices are the four rows of Table 6.8.** Before you press, say which ones end with the right '
           'answer, which one stops with an error, and which one loses an order.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p><label>The file: <select id="r06-file"><option value="head">has a header</option>'
           '<option value="nohead">has no header</option></select></label> '
           '<label>The program: <select id="r06-next"><option value="next">uses next(reader)</option>'
           '<option value="nonext">has no next(reader)</option></select></label> '
           '<button type="button" id="r06-step">Next line ▶</button> '
           '<button type="button" id="r06-reset">Start again</button></p>\n'
           '<div id="r06-program"></div>\n<div id="r06-file-view"></div>\n<div id="r06-vars"></div>\n'
           '<div id="r06-screen"></div>\n</div>\n\n'
           f'<script id="r06-data" type="application/json">{js}</script>\n'
           '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
           'document.getElementById("r06-data").textContent); Ch06.csvPage(d); });</script>\n\n'
           '*`next(reader)` throws away the first line, whatever it holds: skip it only when the file has a '
           'header.*\n\n'
           '*Back to [Online for 6.7](more-6-7-csv-reader.md).*\n')
    write('see-it-the-csv-reader.md', md)
    return sum(len(c['steps']) for c in combos.values())


if __name__ == '__main__':
    n1, n2, n3 = binary_page()
    n4 = csv_page()
    r = subprocess.run(['node', str(K.ROOT / 'tools' / 'ch06_page_test.js'), str(K.D),
                        str(K.ROOT / 'book' / 'assets' / 'javascripts' / 'ch06-seeit.js')],
                       capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(n1, 'binary steps;', n2, 'files in part 2;', n3, 'change runs;', n4, 'CSV steps;', checks[0],
          'checks passed')
