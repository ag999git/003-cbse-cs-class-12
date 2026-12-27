"""Chapter 3 Functions: the flowcharts of the functions, made from their programs (27 Dec 2026; online plan
ch03-online-plan-v1.md, section 7: every program of 3.11 and the "write a function" answers).

The drawing and the box-by-box logic are the Class XI builder's (tools/flow10.py, flow12.py, flow13.py, copied from the
Class XI website). What is new for functions:
- the flowchart is the flowchart of the FUNCTION: its first box says "Start: name(parameters)", its body is drawn
  as Class XI draws a program, and `return x` is a box "Return x" (an output box: it hands x back);
- `if c: return a` followed by `return b` is drawn as the if-else it means (both branches end the function);
- a for loop that unpacks (`for price, qty in cart`) takes the next item into all its names at once.
Each flowchart is RUN on its example, box by box (the parameters set as the call sets them), and what it prints and
hands back is compared with the real function run by Python.
Run from the repository root:  py -3.12 tools/ch03_flow.py"""
import ast
import copy
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flow10 as F10  # noqa: E402
import flow13 as F13  # noqa: E402
from ch03_common import IMG, block, ok  # noqa: E402


def _returns_as_else(stmts):
    """[if c: ...return a] + rest  ->  [if c: ... else: rest], when the if has no else and its body ends in return."""
    out = []
    for i, st in enumerate(stmts):
        if isinstance(st, ast.If) and not st.orelse and isinstance(st.body[-1], ast.Return) and i + 1 < len(stmts):
            new = copy.copy(st)
            new.body = _returns_as_else(st.body)
            new.orelse = _returns_as_else(stmts[i + 1:])
            out.append(new)
            return out
        out.append(st)
    return out


class FnBuilder(F13.Builder):
    def __init__(self, name, src, fname):
        super().__init__(name, src)
        self.fname = fname
        self.ret_lines, self.ret_nodes = set(), set()

    # 27 Dec (rule 6.33, F-2): a `return` inside a loop ends the function at once. Its box leaves the loop the way a
    # `break` does, but the arrow is not stopped at the loop's way out: it is passed up and drawn on its own lane on
    # the right, straight to End.
    def box(self, kind, text, x, ytop, lines, **kw):
        f = super().box(kind, text, x, ytop, lines, **kw)
        if kind == 'output' and lines and lines[0] in self.ret_lines:
            self.ret_nodes.add(f.entry)
            f.breaks, f.ends = list(f.ends), []
        return f

    def finish_loop(self, f, head_node, x, xmin_core, extra_ends=()):
        rets = [e for e in f.breaks if e.src in self.ret_nodes]
        f.breaks = [e for e in f.breaks if e.src not in self.ret_nodes]
        f = super().finish_loop(f, head_node, x, xmin_core, extra_ends)
        f.breaks = rets
        return f

    def simple(self, st):
        if isinstance(st, ast.Return):
            seg = ast.get_source_segment(self.src, st.value)
            return ('output', F10.wrap('Return ' + F10.pretty(seg), 26), f'str({ast.unparse(st.value)})', '\n',
                    [st.lineno])
        return super().simple(st)

    def loop_for(self, st, x, ytop):
        if not isinstance(st.target, ast.Name):            # for a, b in pairs: a loop over items
            return self.loop_items(st, x, ytop)
        return super().loop_for(st, x, ytop)

    def loop_items(self, st, x, ytop):
        """Class XI's loop over items, with a target of several names allowed (for a, b in pairs)."""
        self._loops += 1
        s_, k_ = f'_s{self._loops}', f'_k{self._loops}'
        seq = getattr(st, '_iter_text', None) or ast.unparse(st.iter)
        v = ast.unparse(st.target)
        if isinstance(st.target, ast.Tuple):
            v = v.strip('()')
        init = self.box('process', f'Take the items\nof {F10.pretty(seq)}', x, ytop, [st.lineno], do=f'{s_} = {seq}\nif not hasattr({s_}, "__getitem__"):\n    {s_} = list({s_})\n{k_} = 0')
        D = self.new('decision', 'An item\nleft?', x, init.bottom - F10.GAP, [st.lineno], test=f'{k_} < len({s_})')
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        nxt = self.box('process', f'{v} = the\nnext item', x, D.at[1] - hD / 2 - F10.GAP, [st.lineno],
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

    def build(self):
        tree = ast.parse(self.src)
        fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == self.fname)
        stmts = [s for s in fn.body if not (isinstance(s, ast.Expr) and isinstance(s.value, ast.Constant))]  # no docstring
        stmts = _returns_as_else(stmts)
        params = ', '.join(a.arg for a in fn.args.args)
        for lp in ast.walk(fn):
            if isinstance(lp, (ast.For, ast.While)):
                self.ret_lines |= {r.lineno for r in ast.walk(lp) if isinstance(r, ast.Return)}
        S = self.new('start', 'Start', 0.0, 0.0)
        body = self.seq(stmts, 0.0, -0.34 - F10.GAP)
        assert all(e.src in self.ret_nodes for e in body.breaks) and not body.conts
        self.connect([F10.End(S.num)], body.entry, [])
        T = self.new('stop', 'End', 0.0, body.bottom - F10.GAP)
        x_r = body.xmax + 0.3
        rets = [F10.End(e.src, e.label, 'right', e.via, ('R', x_r)) for e in body.breaks]
        self.connect(body.ends + rets, T.num, [])
        for n, d in self.extra.items():
            for k, val in d.items():
                setattr(self.node(n), k, val)
        for nd in self.nodes:          # a loop over a dictionary takes its keys, as Python's for does (only the check)
            if nd.kind == 'process' and 'hasattr(' in (nd.do or ''):
                nd.do = re.sub(r'if not hasattr\((\w+), "__getitem__"\):', r'if isinstance(\1, dict) or not hasattr(\1, "__getitem__"):', nd.do)
        for ed in self.edges:
            pts = []
            for p in ed.via:
                if not pts or abs(pts[-1][0] - p[0]) > F10.EPS or abs(pts[-1][1] - p[1]) > F10.EPS:
                    pts.append(p)
            ed.via = pts
        S.text = f'Start:\n{self.fname}({params})'
        S.size = (max(0.95, 0.075 * len(S.text.split(chr(10))[1]) + 0.35), 0.5)
        al = F10.Algo(name=self.name, title=self.name, nodes=self.nodes, edges=self.edges, tests=[])
        al.check()
        cr = al.crossings()
        if cr:
            for a, b, _ in cr:
                for k in (a, b):
                    if self.edges[k].out == 'right':
                        self.edges[k].hop = True
            cr = [c for c in al.crossings() if not (self.edges[c[0]].hop or self.edges[c[1]].hop)]
        assert not cr, (self.name, cr)
        return al


def fwalk(al, env0, glb=None, limit=5000):
    """Box by box from Start, with the parameters set as the call sets them: (boxes visited, printed text)."""
    env, text, boxes, n = dict(env0), '', [], 1
    glb = dict(glb or {})
    for _ in range(limit):
        x = al.node(n)
        boxes.append(x.num)
        if x.kind == 'stop':
            return boxes, text
        nxt = x.next
        if x.kind == 'process':
            exec(x.do, glb, env)
        elif x.kind == 'output':
            text += str(eval(x.show, glb, env)) + getattr(x, 'end', '\n')
        elif x.kind == 'decision':
            nxt = x.yes if bool(eval(x.test, glb, env)) else x.no
        n = nxt
    raise RuntimeError('too many steps')


@dataclass
class Item:
    key: str
    title: str
    src: str                    # the whole program (the function and its call)
    fname: str
    args: dict                  # the example call's arguments, by parameter name
    where: str
    algo: object = None
    lines: dict = field(default_factory=dict)


ITEMS = {}


def add(key, title, src, fname, args, where):
    b = FnBuilder('c03-flow-' + key, src, fname)
    al = b.build()
    ITEMS[key] = Item(key, title, src, fname, args, where, al, b.lines)
    return ITEMS[key]


def verify(it):
    """The flowchart, run box by box, prints and returns what the real function does."""
    import contextlib
    import io
    g = {}
    exec(compile(it.src.split('\n#CALL')[0], '<p>', 'exec'), g)   # the definitions (and any setup)
    f = g[it.fname]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = f(**copy.deepcopy(it.args))
    want = buf.getvalue() + ('' if r is None else str(r) + '\n')
    boxes, got = fwalk(it.algo, copy.deepcopy(it.args), {k: v for k, v in g.items() if k != it.fname})
    ok(got == want, (it.key, got, want))
    return boxes


def defs_only(src):
    """The function definitions of a printed program (the lines before the first line of the main program)."""
    tree = ast.parse(src)
    last = max(n.end_lineno for n in tree.body if isinstance(n, ast.FunctionDef))
    return '\n'.join(src.split('\n')[:last]) + '\n'


Q25_FLAG = '''def primes_only(lst):
    primes = []
    for n in lst:
        if n >= 2:
            prime = True
            for d in range(2, n // 2 + 1):
                if n % d == 0:
                    prime = False
            if prime:
                primes.append(n)
    return primes
'''


def items():
    add('p1', 'Program 1: add up the positives', defs_only(block('Program 1')), 'total_received',
        {'changes': [10, -5, 20, -3, 7]}, 'section 3.11')
    add('p2', 'Program 2: capital first letters', defs_only(block('Program 2')), 'capital_words',
        {'words': ['shirt', 'denim jeans', 'cap']}, 'section 3.11')
    add('p3', 'Program 3: the average length of the words', defs_only(block('Program 3')), 'avg_len',
        {'words': ['shirt', 'jeans', 'cap', 'belt']}, 'section 3.11')
    add('p4', 'Program 4: search a dictionary of prices', defs_only(block('Program 4')), 'price_of',
        {'prices': {'Shirt': 799, 'Cap': 299}, 'item': 'Cap'}, 'section 3.11')
    add('q23', 'Q23: hide(word, n)', defs_only(block('Q23')), 'hide', {'word': 'SWEATSHIRT', 'n': 3}, 'Q23')
    add('q24', 'Q24: find_name(names, name)', defs_only(block('Q24')), 'find_name',
        {'names': ['Riya', 'Aman', 'riya'], 'name': 'RIYA'}, 'Q24')
    add('q25', 'Q25: primes_only(lst), drawn with a flag', Q25_FLAG, 'primes_only', {'lst': [2, 9, 11, 15, 17, 1]}, 'Q25')
    add('q26', 'Q26: word_lengths(text)', defs_only(block('Q26')), 'word_lengths', {'text': 'Buy two get one free'}, 'Q26')
    add('q27', 'Q27: remove_size(L, n)', defs_only(block('Q27')), 'remove_size', {'L': [38, 40, 42], 'n': 40}, 'Q27')
    add('q28', 'Q28: add_item(stock, item, qty)', defs_only(block('Q28')), 'add_item',
        {'stock': {'Cap': 5}, 'item': 'Belt', 'qty': 8}, 'Q28')
    add('q29', 'Q29: count_even_pairs(pairs)', defs_only(block('Q29')), 'count_even_pairs',
        {'pairs': ((2, 5), (4, 2), (9, 8), (12, 10))}, 'Q29')
    # book v10 (27 Dec): Q35 is new (correct the code: its corrected function is drawn); Section C is Q37 and Q38
    add('q35', 'Q35: strip_ends(code)', defs_only(block('Q35 corrected').replace('⟦', '').replace('⟧', '')),
        'strip_ends', {'code': '#TS1042#'}, 'Q35')
    add('q37', 'Q37: show_grades(marks)', defs_only(block('Q37')), 'show_grades',
        {'marks': {'Riya': [92, 86, 64], 'Aman': [65, 42, 43], 'Kabir': [92, 90, 88]}}, 'Q37')
    add('q38', 'Q38: checkout(cart, rate)', defs_only(block('Q38')), 'checkout',
        {'cart': [(299, 1), (149, 2)], 'rate': 10}, 'Q38')
    # Q25 drawn with a flag: the same answers as the printed function, for every example
    g1, g2 = {}, {}
    exec(defs_only(block('Q25')), g1)
    exec(Q25_FLAG, g2)
    for lst in ([2, 9, 11, 15, 17, 1], list(range(-3, 40)), [0, 1, 4, 97]):
        ok(g1['primes_only'](lst) == g2['primes_only'](lst), lst)
    return ITEMS


# ------------------------------------------------------------------ rule 6.33, approved 27 Dec (F-1 to F-3)
# The programs of the chapter text with an `if` or a loop, Q34, and the online-only programs with an `if` or a loop:
# "Twenty papers' functions" (more-3-11-programs.md) and the online "Write the function" answers (questions/10).
# key: (printed label, function drawn, title, section page)
TEXT_FLOWS = {
    't31a': ('Without functions', None, 'Section 3.1: two bills without functions', 'more-3-1-why-and-types.md'),
    't31b': ('With functions', 'delivery', 'Section 3.1: delivery(amount)', 'more-3-1-why-and-types.md'),
    't36': ('Two defaults', 'delivery', 'Section 3.6: delivery(amt, limit=999, fee=49)', 'more-3-6-default-parameters.md'),
    't37a': ('return ends the function', 'first_costly', 'Section 3.7: first_costly(prices, limit)',
             'more-3-7-returning-values.md'),
    't37b': ('bill() returns three values', 'bill', 'Section 3.7: bill(cart, rate=10)', 'more-3-7-returning-values.md'),
    't39': ('A dictionary', 'restock', 'Section 3.9: restock(stock, item, qty)', 'more-3-9-lists-and-dictionaries.md'),
    't310': ('store.py', 'delivery', 'Section 3.10: delivery(amount, free_above=999) of store.py',
             'more-3-10-modules.md'),
    'q34': ('Q34', 'highest_above', 'Q34: highest_above(prices, limit)', 'questions'),
}
# programs whose drawn function is not called directly at the top: the call drawn
EXTRA_CALL = {
    't31b': '\nprint(delivery(270))\n',     # Aman's bill: to_pay(299) calls delivery(299 - 29), checked below
    't310': '\nprint(delivery(800))\n',     # store.py has no call of its own: the example call of section 3.10
}


def has_control(src, fname):
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == fname)
    return any(isinstance(x, (ast.If, ast.For, ast.While)) for x in ast.walk(fn))


def first_call(src, fname):
    """The arguments of the program's first call of fname, by parameter name (defaults filled in), worked out by
    running the program up to that line."""
    import inspect
    tree = ast.parse(src)
    g = {}
    for st in tree.body:
        calls = [n for n in ast.walk(st) if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == fname]
        if calls and not isinstance(st, ast.FunctionDef):
            cl = calls[0]
            args = [eval(compile(ast.Expression(a), '<a>', 'eval'), g) for a in cl.args]
            kw = {k.arg: eval(compile(ast.Expression(k.value), '<a>', 'eval'), g) for k in cl.keywords}
            b = inspect.signature(g[fname]).bind(*args, **kw)
            b.apply_defaults()
            return dict(b.arguments)
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):      # the lines before the call run silently
            exec(compile(ast.Module([st], []), '<p>', 'exec'), g)
    raise KeyError(fname)


def add_auto(key, title, src, fname, where):
    """A function's flowchart, drawn for the program's own first call."""
    ok(has_control(src, fname), key)
    return add(key, title, defs_only(src), fname, first_call(src, fname), where)


PROGRAMS = {}                  # whole programs (no function): key -> (title, src, algo)


def add_program(key, title, src):
    al = F13.Builder('c03-flow-' + key, src).build()
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(src, '<p>', 'exec'), {})
    boxes, got = fwalk(al, {})
    ok(got == buf.getvalue(), (key, got))
    PROGRAMS[key] = (title, src, al, boxes)


def more_items():
    """F-2 and F-3: the text programs, Q34, the Twenty and the online Write-the-function answers."""
    import ch03_pages_c as PC
    import ch03_questions as Q
    for key, (label, fname, title, where) in TEXT_FLOWS.items():
        src = block(label)
        if fname is None:
            add_program(key, title, src)
        else:
            add_auto(key, title, src + EXTRA_CALL.get(key, ''), fname, where)
    ok(299 - 299 * 10 // 100 == 270)                 # the amount to_pay(299) hands to delivery()
    twenty, write = [], []
    for k, (title, based, problem, src, expect) in enumerate(PC.TWENTY, 1):
        fname = next(n.name for n in ast.parse(src).body if isinstance(n, ast.FunctionDef))
        if has_control(src, fname):
            add_auto(f'w{k:02d}', f'Twenty papers\' functions, {k}: {title}', src, fname, 'more-3-11-programs.md')
            twenty.append(k)
    for k, (q, src, expect, diff) in enumerate(Q.WRITE, 1):
        fname = next(n.name for n in ast.parse(src).body if isinstance(n, ast.FunctionDef))
        if has_control(src, fname):
            add_auto(f'o{k:02d}', f'Write the function, Q{k}: {fname}()', src, fname, 'questions/10-write-the-function.md')
            write.append(k)
    ok(len(twenty) == 19 and len(write) == 7, (twenty, write))
    return twenty, write


def draw_program(key):
    title, src, al, boxes = PROGRAMS[key]
    p, wd, ht = al.draw(IMG, path=boxes)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    return p


def draw(it):
    a = copy.copy(it.algo)
    a.name = it.algo.name
    boxes = verify(it)
    p, wd, ht = a.draw(IMG, path=boxes)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    return p


if __name__ == '__main__':
    items()
    more_items()
    for it in ITEMS.values():
        print('drew', draw(it).name)
    for key in PROGRAMS:
        print('drew', draw_program(key).name)
    print(len(ITEMS) + len(PROGRAMS), 'flowcharts')
