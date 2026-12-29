"""Chapter 5 Files and text files: the two See it pages (29 Dec 2026; online plan ch05-online-plan-v1.md, section 6;
O5-3: every result is made by Python when the page is built, nothing runs in the browser as Python).

  see-it-which-mode.md        answer the questions of Figure 5.3 one at a time: the mode they lead to, Figure 5.3 with
                              that path in orange, the steps by number, and a short program in that mode run on
                              Note.txt (which holds Hello), with its screen and the file after it.
  see-it-the-file-pointer.md  part 1: press read(), read(2), read(5), readline(), readlines() or seek(0) on Stock.txt,
                              one after another: what each gives, with its \\n, and where the pointer is after it, in
                              characters and in bytes (every place the pointer can reach, by Python);
                              part 2: step through the program of section 5.7 and two more, a line at a time, with the
                              pointer on a strip of Stock.txt and what tell() gives.

The script that shows them is book/assets/javascripts/ch05-seeit.js; tools/ch05_page_test.js presses every choice.
Run:  py -3.12 -X utf8 tools/ch05_seeit.py   (from the repository folder)."""
import json
import subprocess
import sys

import ch05_common as K
import ch05_figures as F
from ch05_common import STOCK, block, checks, head, ok, run, site_fig, write

NOTE = K.chapter_file('Note.txt')[0] + '\n'
MODE_PROGS = {
    'r': ('# r: read only\nwith open("Note.txt", "r") as f:\n    print(repr(f.read()))\n',
          'It reads the file; a `write()` here would throw `io.UnsupportedOperation`.'),
    'r+': ('# r+: read and write, the file kept\nwith open("Note.txt", "r+") as f:\n    f.write("XY")\n    f.seek(0)\n'
           '    print(repr(f.read()))\n', 'The write goes over the start of the file; `seek(0)` goes back to read it.'),
    'w': ('# w: write only, the file emptied\nwith open("Note.txt", "w") as f:\n    f.write("XY")\nprint("Written")\n',
          '`Hello` is gone as soon as the file is opened; a `read()` here would throw `io.UnsupportedOperation`.'),
    'w+': ('# w+: write and read, the file emptied\nwith open("Note.txt", "w+") as f:\n    f.write("XY")\n'
           '    f.seek(0)\n    print(repr(f.read()))\n', 'The file is emptied, then written; `seek(0)` goes back to '
           'read what was written.'),
    'a': ('# a: write at the end only\nwith open("Note.txt", "a") as f:\n    f.write("XY")\nprint("Written")\n',
          '`XY` goes after `Hello` and its line end; a `read()` here would throw `io.UnsupportedOperation`.'),
    'a+': ('# a+: write at the end, and read\nwith open("Note.txt", "a+") as f:\n    f.write("XY")\n    f.seek(0)\n'
           '    print(repr(f.read()))\n', 'The write goes to the end; `seek(0)` lets `read()` start at the '
           'beginning.'),
}
AFTER = {'r': 'Hello\n', 'r+': 'XYllo\n', 'w': 'XY', 'w+': 'XY', 'a': 'Hello\nXY', 'a+': 'Hello\nXY'}


# ================================================================== See it: which mode?
def mode_page():
    flow = F.which_flow()
    qs = {}
    for nd in flow.nodes:
        if nd.kind == 'decision':
            qs[str(nd.num)] = {'text': nd.text.replace('\n', ' '), 'yes': nd.yes, 'no': nd.no}
    leaves = {str(n): m for m, n in F.LEAF.items()}
    modes = {}
    for m, (src, note) in MODE_PROGS.items():
        r = run(src, {'Note.txt': NOTE}, show=['Note.txt'])
        ok(r.files['Note.txt'] == AFTER[m], (m, r.files))
        steps = F.path_to(m)
        ok(steps[-2][0] == F.LEAF[m] and steps[-2][1].startswith(m + ':'), (m, steps))
        # the answers along the path lead to this mode by the questions themselves
        n = 2
        for num, _, ans in steps[1:-2]:
            ok(num == n, (m, num, n))
            n = qs[str(n)]['yes' if ans == 'Yes' else 'no']
        ok(leaves[str(n)] == m, (m, n))
        modes[m] = {'steps': [[a, b, c] for a, b, c in steps], 'lines': src.rstrip('\n').split('\n'),
                    'out': r.out, 'after': r.files['Note.txt'], 'note': note, 'pic': F.FILE_NAME[m]}
    data = {'questions': qs, 'leaves': leaves, 'modes': modes, 'before': NOTE}
    js = json.dumps(data, ensure_ascii=False)
    ok('</' not in js)
    pics = ''
    for m in F.LEAF:
        pics += (f'<div class="c05-pic" id="m05-pic-{F.FILE_NAME[m]}" markdown="1">\n\n'
                 + site_fig(f'c05-which-mode-v2-path-{F.FILE_NAME[m]}.png', f'Figure 5.3: the path to {m}',
                            f'Figure 5.3, the path to `{m}`.', width=560)
                 + '</div>\n\n')
    md = head('See it: which mode?', 'See it, section 5.4', 'Answer the questions of Figure 5.3 one at a time; see '
              'the mode they lead to, its path through the figure, and a program in that mode run on a real file, '
              'made by running Python when this page was made')
    md += ('**How to use it.** Think of a job for a file: a new bill, a stock list to read, a log that grows. Answer '
           'each question with **Yes** or **No**. At the end the page shows:\n\n'
           '- the mode, and the path through Figure 5.3 in orange, with its steps by number as the book numbers '
           'them;\n'
           '- a short program in that mode, run on `Note.txt`, which holds one line, `Hello`: its screen and the '
           'file after it.\n\n'
           'Then press **Start again** and try another job. All six modes can be reached; each by one path only.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<div id="m05-asked"></div>\n'
           '<p id="m05-question"></p>\n'
           '<p><button type="button" id="m05-yes">Yes</button> <button type="button" id="m05-no">No</button> '
           '<button type="button" id="m05-again">Start again</button></p>\n'
           '<div id="m05-answer"></div>\n<div id="m05-pics"></div>\n</div>\n\n'
           + pics
           + f'<script id="m05-data" type="application/json">{js}</script>\n'
           '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
           'document.getElementById("m05-data").textContent); Ch05.modePage(d); });</script>\n\n'
           '*Only `w` and `w+` empty the file; only `r` and `r+` need it to be there already. The `+` always means '
           '"read and write".*\n\n'
           '*Back to [Online for 5.4](more-5-4-the-six-modes.md).*\n')
    write('see-it-which-mode.md', md)
    return len(modes)


# ================================================================== See it: the file pointer
CALLS = ['read()', 'read(2)', 'read(5)', 'readline()', 'readlines()', 'seek(0)']
EXPLORE = '''import json
CALLS = %r
text = open("Stock.txt").read()
def place(cookie):
    with open("Stock.txt") as f:
        f.seek(cookie)
        return len(text) - len(f.read())
states, todo = {}, [0]
while todo:
    c = todo.pop()
    if c in states:
        continue
    states[c] = {"chars": place(c), "calls": {}}
    for call in CALLS:
        with open("Stock.txt") as f:
            f.seek(c)
            val = eval("f." + call)
            new = f.tell()
        states[c]["calls"][call] = [repr(val), new]
        todo.append(new)
print(json.dumps({"text": text, "states": states, "size": len(open("Stock.txt", "rb").read())}))
''' % (CALLS,)

POINTER_PROGS = [
    (block('Moving the pointer'), 'The program of section 5.7.', 'Section 5.7: move through the file and back'),
    ('# read a line, then the rest\nwith open("Stock.txt") as stock_file:\n    first = stock_file.readline()\n'
     '    print(stock_file.tell())\n    rest = stock_file.read()\n    print(len(rest))\n    print(stock_file.tell())\n'
     '    print(repr(stock_file.read()))\n', 'One line, then the rest of the file, then nothing.',
     'A line, then the rest'),
    ('# go straight to the second line\nwith open("Stock.txt") as stock_file:\n    stock_file.seek(12)\n'
     '    print(stock_file.readline(), end="")\n    print(stock_file.tell())\n    stock_file.seek(0)\n'
     '    print(stock_file.read(5))\n', '`seek(12)` is the place where line 2 starts on Windows: 11 characters and '
     'a two-byte line end.', 'Straight to the second line'),
]
MARK = '\x01TELL'


def steps_of(src):
    """Each line of the with block run in turn: (the line, the screen so far, tell() after it), by running the
    program cut after that line, with one line added that prints tell()."""
    lines = src.rstrip('\n').split('\n')
    ok(lines[1].startswith('with open("Stock.txt") as stock_file:'), lines[1])
    ok(all(ln.startswith('    ') for ln in lines[2:]), src)          # a straight run of lines inside with
    full = run(src, {'Stock.txt': STOCK}).out
    steps = []
    for k in range(2, len(lines) + 1):
        cut = '\n'.join(lines[:k]) + f'\n    print("{MARK}", stock_file.tell())\n'
        if k == 2:
            cut = '\n'.join(lines[:2]) + f'\n    print("{MARK}", stock_file.tell())\n'
        out = run(cut, {'Stock.txt': STOCK}).out
        before, _, tell = out.rpartition(MARK)
        steps.append({'line': k, 'screen': before.rstrip(' \n') if before.strip() else '',
                      'tell': int(tell.strip())})
    ok(steps[-1]['screen'] == full, (steps[-1], full))
    return steps


def pointer_page():
    r = run(EXPLORE, {'Stock.txt': STOCK})
    data = json.loads(r.out)
    text, states, size = data['text'], data['states'], data['size']
    ok(text == STOCK and size == 34 and len(text) == 31, (len(text), size))
    # the bytes of each character on Windows: one each, two for a line end
    starts, b = [], 0
    for ch in text:
        starts.append(b)
        b += 2 if ch == '\n' else 1
    ok(b == size)
    for c, st in states.items():
        ok(int(c) == (starts[st['chars']] if st['chars'] < len(text) else size), (c, st['chars']))
        for call, (val, new) in st['calls'].items():
            ok(str(new) in states, (c, call, new))
    ok(states['0']['calls']['readline()'] == ["'Kurta M 12\\n'", 12], states['0']['calls']['readline()'])
    ok(states['0']['calls']['readlines()'][1] == 34 and states['34']['calls']['read()'] == ["''", 34])
    progs = []
    for src, note, title in POINTER_PROGS:
        st = steps_of(src)
        progs.append({'lines': src.rstrip('\n').split('\n'), 'steps': st, 'note': note, 'title': title})
    ok([s['tell'] for s in progs[0]['steps']] == [0, 0, 5, 5, 12, 12, 0, 5, 34], progs[0]['steps'])
    ok(progs[2]['steps'][1]['screen'] == '' and progs[2]['steps'][2]['screen'] == 'Jeans L 5', progs[2]['steps'])
    for p in progs:
        for s in p['steps']:
            ok(str(s['tell']) in states, (p['title'], s))      # every place a program reaches is on the strip
    data = {'text': text, 'starts': starts, 'size': size, 'states': states, 'calls': CALLS, 'progs': progs}
    js = json.dumps(data, ensure_ascii=False)
    ok('</' not in js)
    md = head('See it: the file pointer', 'See it, sections 5.6 and 5.7', 'Press the reading calls on `Stock.txt` '
              'one after another, or step through a program a line at a time, and watch the pointer move; every '
              'result was made by running Python on Windows when this page was made')
    md += ('`Stock.txt` is the stock list of the book. The strip shows it as Python reads it, one box for each '
           'character (`␣` for a space, `\\n` for a line end), with the byte where each box starts on the disk '
           'below it. On Windows a line end is two bytes, so the numbers jump by two after each `\\n`. The orange bar '
           'is the **pointer**: the next read starts there.\n\n'
           '## Part 1: choose a read call\n\n'
           'Press the calls in any order. Before each press, say what it will give and where the pointer will be; '
           'then press it. **Start again** opens the file again, with the pointer at 0.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p id="p05-calls"></p>\n'
           '<div id="p05-strip"></div>\n'
           '<p id="p05-where"></p>\n'
           '<div id="p05-log"></div>\n</div>\n\n'
           '## Part 2: step through a program\n\n'
           'Choose a program and press **Next line** to run it a line at a time. The line just run is lit; the strip '
           'shows where the pointer is after it, and the screen shows what has been printed so far.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p><label>Program: <select id="p05-prog"></select></label> '
           '<button type="button" id="p05-next">Next line ▶</button> '
           '<button type="button" id="p05-reset">Start again</button></p>\n'
           '<div id="p05-program"></div>\n<div id="p05-strip2"></div>\n<p id="p05-where2"></p>\n'
           '<div id="p05-screen"></div>\n</div>\n\n'
           f'<script id="p05-data" type="application/json">{js}</script>\n'
           '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
           'document.getElementById("p05-data").textContent); Ch05.pointerPage(d); });</script>\n\n'
           f'*The file is {size} bytes on Windows and {len(text)} characters when read; on Linux and Colab both '
           f'numbers are {len(text)} (the 5.7 page). The pointer can stand in {len(states)} places here, every one '
           'found by Python from the calls above.*\n\n'
           '*Back to [Online for 5.6](more-5-6-reading.md) or [Online for 5.7](more-5-7-seek-and-tell.md).*\n')
    write('see-it-the-file-pointer.md', md)
    return len(states), sum(len(p['steps']) for p in progs)


if __name__ == '__main__':
    F.draw_paths()
    n_modes = mode_page()
    n_states, n_steps = pointer_page()
    r = subprocess.run(['node', str(K.ROOT / 'tools' / 'ch05_page_test.js'), str(K.D),
                        str(K.ROOT / 'book' / 'assets' / 'javascripts' / 'ch05-seeit.js')],
                       capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(n_modes, 'modes;', n_states, 'pointer places;', n_steps, 'program steps;', checks[0], 'checks passed')
