"""Chapter 14 online: the flowcharts of the 15 programs of Table 14.2 (Part D step 5b, 31 Dec 2026; plan
part-d-online-plan-v1.md, 3.2, OD-5; K14-9 approved for Chapter 14 v3).

Each flowchart is drawn FROM the program the book prints (Chapters 3 to 7), by the site's own builder (tools/flow10.py,
flow12.py, flow13.py and Chapter 3's function builder in tools/ch03_flow.py), taught here two shapes of the file
chapters:
  * `with open(...) as f:`  ->  a box "f = open(...)", the body, a box "f.close()" (what `with` does for you);
  * `try: while True: rec = pickle.load(f) ... except EOFError: pass`  ->  a loop over the records of the file:
    "Take the records of f" / "A record left?" / "rec = the next record", the way the reading loop of section 6.2
    is read.
A loop box names what it takes (lines, rows, records, words, characters). Two programs are not drawn here: the dice
and Program 14 have their flowcharts in Chapter 14 itself (Figures of 14.2 and 14.3), and their pictures are used.
The bill-split app (Program 13) is one `try` statement with two `except` blocks, `else` and `finally`; it is drawn by
hand with algo_lib, its boxes named by the block they stand for.

Every chart is checked: algo_lib's check() (one Start, one End, every box reachable, every decision with Yes and No),
no crossing arrows, and a WALK: the chart is run box by box on the book's own data files and typed inputs, and what it
prints, and the files it leaves, must be what the printed program prints and leaves, run by Python.
Run from the repository root:  py -3.12 -X utf8 tools/ch14_flow.py"""
import ast
import contextlib
import copy
import io
import os
import pickle
import re
import shutil
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import flow10 as F10  # noqa: E402
import flow13 as F13  # noqa: E402
from ch03_flow import FnBuilder, defs_only  # noqa: E402
from algo_lib import Algo, Edge, Node  # noqa: E402

ROOT = HERE.parent
PROJ = ROOT.parents[1]
CH = PROJ / '01-chapters'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch14'
MD = {3: CH / 'ch03-functions' / 'ch03-functions-v11.md',
      5: CH / 'ch05-text-files' / 'ch05-text-files-v4.md',
      6: CH / 'ch06-binary-and-csv-files' / 'ch06-binary-and-csv-files-v6.md',
      7: CH / 'ch07-stack' / 'ch07-stack-v6.md'}
CASES = CH / 'ch14-practical-file' / 'tools' / 'online' / 'case_programs_v1.py'
PRINT_IMG = CH / 'ch14-practical-file' / 'images' / 'clean'
FAILS = []


def ok(cond, msg=''):
    if not cond:
        FAILS.append(msg)
        print('FAIL', msg)


# ---------------------------------------------------------------- the book's programs and data files
def block(ch, label, nth=1):
    """The code of the nth block labelled `label` in a chapter, and the line its fence is on."""
    lines = MD[ch].read_text(encoding='utf-8').split('\n')
    seen = 0
    for i, ln in enumerate(lines):
        if ln.startswith('```python') and re.search(r'label=' + re.escape(label) + r'\}', ln):
            seen += 1
            if seen == nth:
                j = i + 1
                while lines[j] != '```':
                    j += 1
                return '\n'.join(lines[i + 1:j]) + '\n', i + 1
    raise KeyError((ch, label, nth))


def data_file(ch, name, before):
    """The last block ```file {name=NAME ...}``` (not an "after" one) before line `before`: (text, pickled?)."""
    lines = MD[ch].read_text(encoding='utf-8').split('\n')
    got = None
    for i, ln in enumerate(lines[:before]):
        m = re.match(r'```file \{name=' + re.escape(name) + r'( [^}]*)?\}$', ln)
        if m and 'after' not in (m.group(1) or ''):
            j = i + 1
            while lines[j] != '```':
                j += 1
            got = ('\n'.join(lines[i + 1:j]) + '\n', 'pickle' in (m.group(1) or ''))
    assert got, (ch, name)
    return got


def make_files(folder, files):
    for name, (text, pickled) in files.items():
        if pickled:
            with open(folder / name, 'wb') as fh:
                for ln in text.strip().split('\n'):
                    pickle.dump(ast.literal_eval(ln), fh)
        else:
            (folder / name).write_text(text, encoding='utf-8', newline='')   # as run_code_blocks.py writes them


# ---------------------------------------------------------------- the builder, taught `with` and the pickle loop
NOUN = {'line': 'line', 'row': 'row', 'rec': 'record', 'word': 'word', 'ch': 'character', 'item': 'item',
        'c': 'number', 'count': 'count'}
PLURAL = {'line': 'lines', 'row': 'rows', 'record': 'records', 'word': 'words', 'character': 'characters',
          'item': 'items', 'number': 'numbers', 'count': 'counts'}


def _pass(text, lineno):
    p = ast.Pass()
    p.lineno = lineno
    p._ch12 = text
    return p


def _is_load(node):
    return (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == 'load'
            and getattr(node.func.value, 'id', '') == 'pickle')


class Ch14Mixin:
    def _expand(self, stmts):
        out = []
        for st in super()._expand(stmts):
            if isinstance(st, ast.FunctionDef):                     # a whole program: its definitions are not steps
                continue
            if isinstance(st, ast.Import):
                continue
            if isinstance(st, ast.With):
                item = st.items[0]
                name = item.optional_vars.id
                opened = ast.get_source_segment(self.src, item.context_expr)
                out.append(_pass(f'{name} = {opened}', st.lineno))
                out += self._expand(st.body)
                out.append(_pass(f'{name}.close()', st.lineno))
                continue
            if (isinstance(st, ast.Try) and len(st.body) == 1 and isinstance(st.body[0], ast.While)
                    and isinstance(st.body[0].test, ast.Constant) and st.body[0].test.value is True
                    and [ast.unparse(h.type) for h in st.handlers] == ['EOFError']):
                body = list(st.body[0].body)
                first = body[0]
                fobj = next(ast.unparse(n.args[0]) for n in ast.walk(first) if _is_load(n))
                if isinstance(first, ast.Assign) and _is_load(first.value):        # rec = pickle.load(f)
                    target = first.targets[0].id
                    body = body[1:]
                else:                                                              # L.append(pickle.load(f))
                    target = 'rec'
                    seg = ast.get_source_segment(self.src, first)
                    load = next(ast.get_source_segment(self.src, n) for n in ast.walk(first) if _is_load(n))
                    body = [_pass(seg.replace(load, target), first.lineno)] + body[1:]
                loop = ast.For(target=ast.Name(target, ast.Store()), iter=ast.parse(f'pickled({fobj})', mode='eval').body,
                               body=body, orelse=[])
                loop.lineno = st.lineno
                loop._iter_text = f'pickled({fobj})'
                loop._records_of = fobj
                out.append(loop)
                continue
            out.append(st)
        return out

    def simple(self, st):
        # a call of the program's own function, or next(), on a line of its own: one box, as written
        if (isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and isinstance(st.value.func, ast.Name)
                and st.value.func.id not in ('print', 'input')):
            text = ast.get_source_segment(self.src, st)
            return ('process', F10.pretty(text), text, [st.lineno])
        # rec[2] = int(input(...)): an input into a place of a list, one box as written
        if (isinstance(st, ast.Assign) and not isinstance(st.targets[0], ast.Name)
                and any(isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'input' for n in ast.walk(st.value))):
            text = ast.get_source_segment(self.src, st)
            return ('process', F10.pretty(text), text, [st.lineno])
        return super().simple(st)

    def loop_items(self, st, x, ytop):
        self._loops += 1
        s_, k_ = f'_s{self._loops}', f'_k{self._loops}'
        seq = getattr(st, '_iter_text', None) or ast.get_source_segment(self.src, st.iter) or ast.unparse(st.iter)
        v = ast.unparse(st.target)
        noun = 'record' if getattr(st, '_records_of', None) else NOUN.get(v, 'item')
        what = f'of {st._records_of}' if getattr(st, '_records_of', None) else f'of {F10.pretty(seq)}'
        init = self.box('process', f'Take the {PLURAL[noun]}\n{what}', x, ytop, [st.lineno],
                        do=f'{s_} = {seq}\nif isinstance({s_}, dict) or not hasattr({s_}, "__getitem__"):\n'
                           f'    {s_} = list({s_})\n{k_} = 0')
        D = self.new('decision', f"{'An' if noun[0] in 'aeiou' else 'A'} {noun}\nleft?", x, init.bottom - F10.GAP, [st.lineno], test=f'{k_} < len({s_})')
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        nxt = self.box('process', f'{v} = the\nnext {noun}', x, D.at[1] - hD / 2 - F10.GAP, [st.lineno],
                       do=f'{v} = {s_}[{k_}]\n{k_} = {k_} + 1')
        body = self.seq(st.body, x, nxt.bottom - F10.GAP)
        assert not body.conts
        f = F10.Frag(init.entry, [], ytop, body.bottom, min(body.xmin, x - wD / 2, init.xmin, nxt.xmin),
                     max(body.xmax, x + wD / 2, init.xmax, nxt.xmax), init.nums + [D.num] + nxt.nums + body.nums,
                     list(body.edges), list(body.breaks), [])
        self.connect(init.ends, D.num, f.edges)
        self.connect([F10.End(D.num, 'Yes', 'bottom')], nxt.entry, f.edges)
        self.connect(nxt.ends, body.entry, f.edges)
        self.back(body.ends, D.num, x, f, f.xmin - 0.25)
        return self.finish_loop(f, D.num, x, f.xmin, [F10.End(D.num, 'No', 'right')])


class FnB(Ch14Mixin, FnBuilder):
    def __init__(self, name, src, fname):
        super().__init__(name, src, fname)
        self._loops = 0


class ProgB(Ch14Mixin, F13.Builder):
    pass


# ---------------------------------------------------------------- walking a chart
def pickled(f):
    """What the reading loop of section 6.2 gives: every record of the file, by pickle.load(), until EOFError."""
    out = []
    try:
        while True:
            out.append(pickle.load(f))
    except EOFError:
        pass
    return out


def walk(al, kinds, env0, glb, limit=20000):
    """Box by box from Start: what the chart prints. Input boxes take the typed values from glb['input']."""
    env, text, boxes, n = dict(env0), '', [], 1
    for _ in range(limit):
        x = al.node(n)
        boxes.append(x.num)
        if x.kind == 'stop':
            return boxes, text
        nxt = x.next
        if x.kind == 'input':
            for v in x.reads:
                raw = glb['input']()
                env[v] = {'int': int, 'float': float}.get(kinds.get(v), str)(raw)
        elif x.kind == 'process':
            exec(x.do, glb, env)
        elif x.kind == 'output':
            piece = str(eval(x.show, glb, env)) + getattr(x, 'end', '\n')
            sys.stdout.write(piece)
            text += piece
        elif x.kind == 'decision':
            nxt = x.yes if bool(eval(x.test, glb, env)) else x.no
        n = nxt
    raise RuntimeError('too many steps')


def feeder(values):
    q = list(values)

    def inp(prompt=''):
        return q.pop(0)
    return inp


@dataclass
class Item:
    num: str                    # its number in Table 14.2 (9a, 9b for the two functions of 9)
    title: str
    where: str                  # where the book prints it
    link: str                   # the chapter's online page that works it, from the chart's page
    src: str = ''
    fname: str | None = None    # the function drawn; None: the whole program's main part
    files: dict = field(default_factory=dict)
    tests: list = field(default_factory=list)  # [(typed inputs, call arguments, code run first, its inputs)]
    steps: list = field(default_factory=list)  # [(words, [pieces of the lines the step is made of])]
    algo: object = None
    lines: dict = field(default_factory=dict)
    kinds: dict = field(default_factory=dict)
    image: str = ''
    note: str = ''


def build_item(it):
    key = 'c14-flow-' + it.num
    b = FnB(key, it.src, it.fname) if it.fname else ProgB(key, it.src)
    it.algo = b.build()
    it.lines, it.kinds = b.lines, b.kinds
    return it


def defs_part(src):
    """The imports, global names and functions of a program: everything but the lines of its main part that do
    work. A whole program drawn as a chart: only its functions and imports."""
    tree = ast.parse(src)
    keep = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.Import, ast.ImportFrom))]
    return ast.unparse(ast.Module(keep, []))


def check_item(it):
    """Every test: the chart's walk against the printed program, in two fresh folders with the same files."""
    first_boxes = None
    for typed, args, pre, pre_typed in it.tests:
        outs = []
        for mode in ('python', 'chart'):
            d = Path(tempfile.mkdtemp())
            make_files(d, it.files)
            old = os.getcwd()
            os.chdir(d)
            try:
                g = {'pickled': pickled, 'input': feeder(list(pre_typed) + list(typed))}
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    exec(compile(defs_only(it.src) if it.fname else defs_part(it.src), '<p>', 'exec'), g)
                    if pre:
                        exec(pre, g)
                    if mode == 'python':
                        if it.fname:
                            r = g[it.fname](**copy.deepcopy(args))
                            if r is not None:
                                print(r)
                        else:
                            exec(compile(it.src, '<p>', 'exec'), g)
                    else:
                        glb = {k: v for k, v in g.items() if k != it.fname}
                        boxes, _ = walk(it.algo, it.kinds, copy.deepcopy(args) if it.fname else {}, glb)
                        first_boxes = first_boxes or boxes
                left = {p.name: p.read_bytes() for p in sorted(d.iterdir())}
                names = {k: repr(v) for k, v in g.items()                  # the program's own lists and values
                         if it.fname and not k.startswith('_') and isinstance(v, (list, dict, int, float, str))}
                outs.append((buf.getvalue(), left, names))
            finally:
                os.chdir(old)
                shutil.rmtree(d, ignore_errors=True)
        ok(outs[0] == outs[1], (it.num, typed, args, outs[0][0][-300:], outs[1][0][-300:]))
        ok(outs[0][0].strip() or outs[0][1] or any(v not in ('[]', '{}') for v in outs[0][2].values()),
           (it.num, 'leaves nothing to compare'))
    return first_boxes


def box_ranges(it, pieces):
    src_lines = it.src.split('\n') if not it.fname else defs_only(it.src).split('\n')
    want = {i + 1 for i, ln in enumerate(src_lines) if any(p in ln for p in pieces)}
    ok(want, (it.num, pieces))
    nums = sorted(n for n, ls in it.lines.items() if want & set(ls))
    ok(nums, (it.num, pieces, 'no box'))
    out, run = [], []
    for n in nums:
        if run and n != run[-1] + 1:
            out.append(run)
            run = []
        run.append(n)
    if run:
        out.append(run)
    out = [s for r in out for s in ([[x] for x in r] if len(r) == 2 else [r])]   # 2 and 3, never 2 to 3
    parts = [f'{r[0]}' if len(r) == 1 else f'{r[0]} to {r[-1]}' for r in out]
    word = 'box' if len(nums) == 1 else 'boxes'
    return word + ' ' + (', '.join(parts[:-1]) + ' and ' + parts[-1] if len(parts) > 1 else parts[0])


# ---------------------------------------------------------------- Program 13 by hand: the bill-split app
def bill_split():
    L, M, R = 0.55, 2.1, 3.9
    nodes = [
        Node(1, 'start', 'Start', (M, 4.7), next=2),
        Node(2, 'input', 'Input bill,\nfriends', (M, 4.05), reads=['bill', 'friends'], next=3, size=(1.3, 0.46)),
        Node(3, 'decision', 'try: both typed\nas numbers?', (M, 3.25), test='numbers(bill, friends)', yes=4, no=8,
             size=(1.6, 0.66)),
        Node(4, 'decision', 'friends\n== 0?', (M, 2.4), test='int(friends) == 0', yes=5, no=6, size=(1.2, 0.62)),
        Node(5, 'output', 'except ZeroDivisionError:\nprint "At least one\nfriend, please"', (L, 1.55),
             show='"At least one friend, please"', next=9, size=(1.75, 0.66)),
        Node(6, 'process', 'share =\nbill / friends', (M, 1.55), do='share = float(bill) / int(friends)', next=7,
             size=(1.25, 0.46)),
        Node(7, 'output', 'else: print\n"Each pays",\nround(share, 2)', (M, 0.85),
             show='"Each pays " + str(round(share, 2))', next=9, size=(1.35, 0.62)),
        Node(8, 'output', 'except ValueError:\nprint "Type\nnumbers only"', (R, 2.4), show='"Type numbers only"',
             next=9, size=(1.55, 0.62)),
        Node(9, 'output', 'finally: print\n"Split over"', (M, 0.1), show='"Split over"', next=10, size=(1.35, 0.46)),
        Node(10, 'stop', 'End', (M, -0.55)),
    ]
    edges = [
        Edge(1, 2), Edge(2, 3, out='bottom', into='top'),
        Edge(3, 4, 'Yes', out='bottom', into='top'),
        Edge(3, 8, 'No', out='right', into='top', via=[(R, 3.25)]),
        Edge(4, 5, 'Yes', out='left', into='top', via=[(L, 2.4)]),
        Edge(4, 6, 'No', out='bottom', into='top'),
        Edge(6, 7, out='bottom', into='top'),
        Edge(7, 9, out='bottom', into='top'),
        Edge(5, 9, out='bottom', into='left', via=[(L, 0.1)]),
        Edge(8, 9, out='bottom', into='right', via=[(R, 0.1)]),
        Edge(9, 10, out='bottom', into='top'),
    ]
    al = Algo('c14-flow-13', 'The bill-split app', nodes, edges)
    al.check()
    ok(not al.crossings(), ('13', al.crossings()))
    return al


def numbers(bill, friends):
    try:
        float(bill)
        int(friends)
        return True
    except ValueError:
        return False


def check_bill_split(al, src):
    first = None
    for typed in (['1250', '3'], ['1250', '0'], ['twelve', '3'], ['1250', 'three'], ['99.5', '2']):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(compile(src, '<p>', 'exec'), {'input': feeder(typed)})
        want = buf.getvalue()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            boxes, _ = walk(al, {}, {}, {'input': feeder(typed), 'numbers': numbers})
        first = first or boxes
        ok(buf.getvalue() == want, ('13', typed, want, buf.getvalue()))
    return first


# ---------------------------------------------------------------- the 15 programs
def items():
    out = []

    def add(num, title, where, link, ch, label, nth, fname, files, tests, steps, note=''):
        src, line = block(ch, label, nth)
        fs = {n: data_file(ch, n, line) for n in files}
        it = Item(num, title, where, link, src, fname, fs, tests, steps, note=note)
        out.append(build_item(it))

    U = '../../unit-1/'
    add('01', 'Each word of a text file separated by #', 'Chapter 5, section 5.8, Practical 1',
        U + '005-ch05-text-files/more-5-8-the-text-file-function.md', 5, 'Practical 1', 1, 'show_with_hash',
        ['Motto.txt'], [([], {}, '', [])],
        [('Open the file', ['with open']), ('Take its lines one by one', ['for line']),
         ('Print each word of the line, each followed by #', ['for word', 'print(word']),
         ('End the line on the screen', ['print()'])])
    add('02', 'Vowels, consonants, capital and small letters of a text file', 'Chapter 5, section 5.8, Practical 2',
        U + '005-ch05-text-files/more-5-8-the-text-file-function.md', 5, 'Practical 2', 1, 'count_letters',
        ['Sale.txt'], [([], {}, '', [])],
        [('Set the four counters to 0', ['= 0']), ('Read the whole file into one string', ['with open', 'read()']),
         ('Take its characters one by one', ['for ch']), ('Is it a letter at all?', ['isalpha']),
         ('A vowel or a consonant?', ['aeiouAEIOU', 'vowels = vowels', 'consonants = consonants']),
         ('A capital or a small letter?', ['isupper', 'upper = upper', 'lower = lower']),
         ('Print the four counts', ['print('])])
    add('03', 'Copy the lines without the letter a to another file', 'Chapter 5, section 5.8, Practical 3',
        U + '005-ch05-text-files/more-5-8-the-text-file-function.md', 5, 'Practical 3', 1, 'copy_without_a',
        ['Items.txt'], [([], {}, '', [])],
        [('Read every line of the first file into a list', ['open("Items.txt")', 'readlines']),
         ('Open the second file to write', ['"NoA.txt", "w"']),
         ('Take the lines one by one; write a line only if it has no a', ['for line', 'not in line', 'write(line)']),
         ('Say how many lines were read', ['print('])])
    add('04', 'A binary file of roll numbers and names: search a roll number', 'Chapter 6, section 6.4, the practical',
        U + '006-ch06-binary-and-csv-files/more-6-4-search.md', 6, 'The practical', 1, 'search_roll', [],
        [(['7'], {}, 'create_file()', ['3', 'Aarav', 'y', '7', 'Diya', 'n']),
         (['5'], {}, 'create_file()', ['3', 'Aarav', 'y', '7', 'Diya', 'n'])],
        [('Read the roll number to find; nothing found yet', ['roll = int', 'found = False']),
         ('Open the file and take its records one by one', ['with open', 'try:']),
         ('If the record\'s roll number matches, print its name', ['rec[0] == roll', '"Name:"', 'found = True']),
         ('If none matched, say so', ['if not found', 'not found")'])],
        note='The chart draws search_roll(), the half of the program that searches; create_file() writes the file '
             'first, as the book shows.')
    add('05', 'A binary file of roll numbers, names and marks: update the marks',
        'Chapter 6, section 6.5, the practical', U + '006-ch06-binary-and-csv-files/more-6-5-update.md', 6,
        'The practical', 2, 'update_marks', ['Students.dat'],
        [(['3', '78'], {}, '', []), (['9'], {}, '', [])],
        [('Read every record of the file into a list', ['students = []', 'with open("Students.dat", "rb")',
                                                         'try:', 'append(pickle']),
         ('Read the roll number; nothing found yet', ['roll = int', 'found = False']),
         ('Change the marks of the record that matches, in the list', ['for rec in students', 'rec[0] == roll',
                                                                         'New marks', 'found = True']),
         ('If one was found, write the whole list back with "wb"', ['if found', '"wb"', 'pickle.dump',
                                                                     'Marks updated']),
         ('If not, say so: the file is not changed', ['not found")'])])
    add('08', 'A CSV file of user ids and passwords: search a password', 'Chapter 6, section 6.7, the practical',
        U + '006-ch06-binary-and-csv-files/more-6-7-csv-reader.md', 6, 'The practical', 3, 'find_password', [],
        [(['ravi07'], {}, 'create_users()', ['2', 'asha01', 'Kurta@12', 'ravi07', 'Blue#99']),
         (['zed'], {}, 'create_users()', ['2', 'asha01', 'Kurta@12', 'ravi07', 'Blue#99'])],
        [('Read the user id to find; nothing found yet', ['user = input', 'found = False']),
         ('Open the file and take its rows one by one', ['with open', 'for row']),
         ('If a row\'s first value is the user id, print its password', ['row[0] == user', '"Password:"',
                                                                        'found = True']),
         ('If none matched, say so', ['if not found', 'No such user'])],
        note='The chart draws find_password(), the half that searches; create_users() writes the file first.')
    stock = {'Kurta': 12, 'Jeans': 3, 'Cap': 0, 'Saree': 7, 'Belt': 2}
    add('09a', 'Push the keys whose value passes a test: push_reorder()', 'Chapter 7, section 7.5, and Q16',
        U + '007-ch07-stack/more-7-5-the-papers-programs.md', 7, 'Q16 answer', 1, 'push_reorder', [],
        [([], {'stock': stock}, '', [])],
        [('Take the keys of the dictionary one by one', ['for item in stock']),
         ('Push a key if its value is under 5', ['stock[item] < 5', 'Reorder.append'])])
    add('09b', 'Pop until the stack is empty: pop_reorder()', 'Chapter 7, section 7.5, and Q16',
        U + '007-ch07-stack/more-7-5-the-papers-programs.md', 7, 'Q16 answer', 1, 'pop_reorder', [],
        [([], {}, f'push_reorder({stock!r})', [])],
        [('While the stack has an item, pop it and print it', ['while Reorder', 'Reorder.pop()']),
         ('Then say it is empty, once', ['"Stack empty"'])])
    add('10', 'Count and total the rows of a CSV file', 'Chapter 6, section 6.7, "Count and total"',
        U + '006-ch06-binary-and-csv-files/more-6-7-csv-reader.md', 6, 'Count and total', 1, 'total_sales',
        ['Sales.csv'], [([], {}, '', [])],
        [('Set the count and the total to 0', ['count = 0', 'total = 0']),
         ('Open the file; skip its header row', ['with open', 'csv.reader', 'next(reader)']),
         ('Take the rows one by one: add 1 to the count, the amount to the total', ['for row', 'count + 1',
                                                                                    'int(row[3])']),
         ('Print both', ['print('])])
    add('11', 'Show the records of a binary file that pass a test', 'Chapter 6, section 6.4, "Search with a test"',
        U + '006-ch06-binary-and-csv-files/more-6-4-search.md', 6, 'Search with a test', 1, 'show_above',
        ['Customers.dat'], [([], {'limit': 100}, '', []), ([], {'limit': 500}, '', [])],
        [('Nothing found yet', ['found = False']),
         ('Open the file and take its records one by one', ['with open', 'try:']),
         ('Print a record whose points are above the limit', ['rec[2] > limit', 'print(rec[1]', 'found = True']),
         ('If none passed, say so', ['if not found', '"No customer above"'])])
    add('12', 'A function that takes a list and adds up its positive numbers', 'Chapter 3, section 3.11, Program 1',
        U + '003-ch03-functions/more-3-11-programs.md', 3, 'Program 1', 1, 'total_received', [],
        [([], {'changes': [10, -5, 20, -3, 7]}, '', [])],
        [('Start the total at 0', ['total = 0']), ('Take the numbers one by one', ['for c']),
         ('Add a number only if it is positive', ['c > 0', 'total + c']), ('Print the total', ['print('])])
    # Program 15: task 8 of the order ID, from the case program's model (never published as code)
    tree = ast.parse(CASES.read_text(encoding='utf-8'))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'valid')
    vsrc = ast.get_source_segment(CASES.read_text(encoding='utf-8'), fn) + '\n'
    it = Item('15', 'Program 15, task 8: is an order ID valid?', 'this part online, Program 15 in full',
              'program-15-in-full.md', vsrc, 'valid', {},
              [([], {'s': s}, '', []) for s in ('WEB-2027-BOM-0012-M', 'WEB-2027-BOM-12-M', 'hello')],
              [('Split the ID at each -', ['split("-")']),
               ('Return True only if there are five parts, a year of four digits and an order number of four '
                'digits', ['return'])])
    out.append(build_item(it))
    return out


# ---------------------------------------------------------------- draw, check and write the page
MD[4] = CH / 'ch04-exception-handling' / 'ch04-exception-handling-v4.md'
ORDER = ['01', '02', '03', '04', '05', '06', '07', '08', '09a', '09b', '10', '11', '12', '13', '14', '15']
PAGE = ROOT / 'book' / 'practical' / '014-practical-file' / 'flowcharts.md'
REL = '../../assets/images/ch14/'
U = '../../unit-1/'

INTRO = """# The flowcharts of the 15 programs

*Chapter 14 · Section 14.2 · The flowchart of every program of Table 14.2 of the book, for part D of each entry (the steps). Each was drawn by a program from the code the book prints, and checked: walking the chart box by box, on the book's own data files and inputs, prints what the program prints and leaves the same files. The path of the book's own run is drawn in orange.*

**How to use them.** Write the steps of your entry first, in your own words, then compare them with the chart: each step below names the boxes it is made of. A chart is not the program: the examiner wants your own steps and your own code.

**Two shapes of the file programs.** A `with` block is drawn as what it does: a box that opens the file, the lines inside the block, and a box that closes it. The reading loop of a binary file, `pickle.load()` inside `while True` until `EOFError` (section 6.2 of the book), is drawn as a loop over the records: *Take the records of f*, *A record left?*, *rec = the next record*.
"""


def section(it):
    out = [f"## {it.num.lstrip('0').rstrip('ab') if it.num not in ('09a', '09b') else '9'}. {it.title}", '']
    if it.num == '15':
        out.append('Table 14.2 of the book gives the task; the whole program, with its runs, is on the page '
                   f'[Program 15 in full]({it.link}). The chart draws `valid()`, the function of task 8.')
    else:
        out.append(f"The book prints it in {it.where}" + (f"; [its online page]({it.link})" if it.link else '')
                   + '.' + (f' {it.note}' if it.note else ''))
    out += ['', '**Steps.**', '']
    out += [f'{i}. {words} ({where}).' for i, (words, where) in enumerate(it.steps, 1)]
    out += ['', f'![Flowchart: {it.title}]({REL}{it.image}){{ width="420" }}', '']
    return out


def write(built, al13, steps13):
    lines = [INTRO]
    for key in ORDER:
        if key == '06':
            lines += ['## 6. A dice: random numbers from 1 to 6', '',
                      'The book prints the program and this chart in Chapter 14, section 14.3, the dice: throw, count, '
                      'print, ask; the loop runs while `again` is `"y"`, and the totals come after it.', '',
                      f'![Flowchart: the dice]({REL}c14-dice.png){{ width="460" }}', '']
        elif key == '07':
            lines += ['## 7. A stack using a list, with a menu', '',
                      f'The book prints the program and this chart in Chapter 7, section 7.4, the practical; [its online '
                      f'page]({U}007-ch07-stack/more-7-4-the-stack-as-functions.md). The chart draws the menu loop; each '
                      'choice calls one of the functions of the stack, which Chapter 7 draws on its own.', '',
                      f'![Flowchart: the stack menu]({REL}c14-menu.png){{ width="560" }}', '']
        elif key == '14':
            lines += ['## 14. The case program on the store\'s product dictionary', '',
                      'The book prints the program and this chart in Chapter 14, section 14.2, as the model entry. The '
                      'numbers in brackets are the steps of its part D; the four functions of step (2) do the work of '
                      'steps (3) to (5).', '',
                      f'![Flowchart: Program 14]({REL}c14-products.png){{ width="460" }}', '']
        elif key == '13':
            lines += ['## 13. The bill-split app: try, except, else and finally', '',
                      f'The book prints it in Chapter 4, section 4.6; [its online page]({U}004-ch04-exception-handling/'
                      'more-4-6-putting-it-together.md). The program is one `try` statement, so this chart is drawn by '
                      'hand: each box is named by the block it stands for. An error in either `input()` line, or in '
                      'the division, sends the run to its `except` block; `else` runs only when there was none, and '
                      '`finally` runs on every path.', '', '**Steps.**', '']
            lines += [f'{i}. {w} ({b}).' for i, (w, b) in enumerate(steps13, 1)]
            lines += ['', f'![Flowchart: the bill-split app]({REL}c14-flow-13.png){{ width="420" }}', '']
        else:
            lines += section(built[key])
    PAGE.write_text('\n'.join(lines), encoding='utf-8')
    t = PAGE.read_text(encoding='utf-8')
    ok(t.count('![Flowchart') == 16, t.count('![Flowchart'))
    for m in re.findall(r'\]\(\.\./\.\./assets/images/ch14/([^)]+)\)', t):
        ok((IMG / m).exists(), m)


STEPS13 = [('Read the bill and the number of friends', 'box 2'),
           ('Both typed as numbers? If not, the ValueError block says so', 'boxes 3 and 8'),
           ('No friends? Then the ZeroDivisionError block says so', 'boxes 4 and 5'),
           ('Otherwise work out the share, and the else block prints it', 'boxes 6 and 7'),
           ('On every path the finally block prints its line', 'box 9')]


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    built = {it.num: it for it in items()}
    for it in built.values():
        boxes = check_item(it)
        p, w, h = it.algo.draw(IMG, path=boxes)
        Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
        it.image = p.name
        it.steps = [(words, box_ranges(it, pieces)) for words, pieces in it.steps]
    al13 = bill_split()
    src13, _ = block(4, 'The bill-split app')
    boxes13 = check_bill_split(al13, src13)
    p, w, h = al13.draw(IMG, path=boxes13)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    for name in ('c14-dice-v3.png', 'c14-products-v3.png'):               # the print's own charts of 6 and 14
        shutil.copyfile(PRINT_IMG / name, IMG / name.replace('-v3', ''))
    shutil.copyfile(CH / 'ch07-stack' / 'images' / 'clean' / 'c07-menu-v4.png', IMG / 'c14-menu.png')   # 7
    (IMG / 'c14-flow-07.png').unlink(missing_ok=True)
    ok(set(ORDER) == set(built) | {'06', '07', '13', '14'}, 'every program of Table 14.2')
    write(built, al13, STEPS13)
    print(len(built) + 1, 'charts drawn and walked, 3 from the print;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
