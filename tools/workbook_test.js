// Tests of the Class XII practical workbook's store and printed file (book/assets/javascripts/workbook.js), 31 Dec 2026.
// Made from the Class XI tests. Run: node tools/workbook_test.js [sample.html]
const W = require('../book/assets/javascripts/workbook.js');
let bad = 0, n = 0; const ok = (c, m) => { n++; if (!c) { bad++; console.log('FAIL', m); } };
function mem() { const d = {}; return { getItem: k => (k in d ? d[k] : null), setItem: (k, v) => { d[k] = String(v); }, removeItem: k => { delete d[k]; }, d }; }

// 1. empty store, save and load
const s = mem(); let d = W.load(s); ok(Object.keys(d.entries).length === 0, 'empty at the start');
ok(W.KEY === 'cbse12-practical-workbook', 'its own key: the Class XI workbook on the same computer is not touched');
d.student = { name: 'Asha <Rao>', cls: 'XII-B', roll: '12', school: 'A school', session: '2026–27' };
d.entries.t04 = { aim: 'To search a roll number', io: 'Input: a roll number', steps: 'Load each record', program: 'rec = pickle.load(f)\n    # four spaces', output: 'Asha', learnt: 'EOFError ends the loop', date: '2026-07-01' };
d.entries.c2 = { program: 'cur.execute(q, (5, "Riya"))', output: '1 row added', date: '2026-12-01' };
d.entries.s1 = { io: 'CREATE TABLE STUDENT (...);', program: 'SELECT * FROM STUDENT;', output: '6 rows in set', date: '2026-10-01' };
d.entries.t01 = { steps: 'only steps' };
d.entries.k28 = { program: 'print(sum(footfall[:7]))', output: '1059', date: '2026-08-01' };
W.save(s, d); d = W.load(s);
ok(d.entries.t04.program.includes('    # four spaces') && d.entries.t04.aim === 'To search a roll number', 'indentation and the parts kept');
ok(W.done(d.entries.t04) && !W.done(d.entries.t01) && W.started(d.entries.t01), 'done / started');

// 2. clean(): refuses foreign files, drops unknown keys and entries, keeps strings only
let threw = false; try { W.clean({ foo: 1 }); } catch (e) { threw = true; } ok(threw, 'foreign file refused');
threw = false; try { W.clean({ version: 1, book: 'XI', entries: {} }); } catch (e) { threw = true; } ok(threw, 'a file marked for another book refused');
const c = W.clean({ version: 1, student: { name: 'X', evil: '<script>' }, entries: { p01: { program: 'x' }, t02: { program: 5, output: 'hi', extra: 'y' } } });
ok(!('evil' in c.student) && !('p01' in c.entries) && !('program' in c.entries.t02) && !('extra' in c.entries.t02) && c.entries.t02.output === 'hi', 'clean: a Class XI id is dropped');
ok(W.exported(d).book === 'XII' && W.clean(W.exported(d)).entries.t04.aim === 'To search a roll number', 'an exported file is marked and loads back');
s.setItem(W.KEY, '{not json'); ok(Object.keys(W.load(s).entries).length === 0, 'broken store gives an empty workbook');

// 3. the printed file
W.save(s, d);
const h = W.printHTML(W.load(s), {});
ok(h.includes('Asha &lt;Rao&gt;') && !h.includes('<Rao>'), 'escaped');
ok(h.includes('Class XII') && !h.includes('Class XI<'), 'the cover says Class XII');
ok(h.includes('<h2>Certificate</h2>'), 'certificate page');
ok(!W.printHTML(W.load(s), { certificate: false }).includes('Certificate'), 'certificate left out');
const entries = [...h.matchAll(/class="sheet entry" data-id="([a-z]\d+)"/g)].map(m => m[1]);
ok(JSON.stringify(entries) === '["t01","t04","k28","s1","c2"]', 'entries by part (Python, SQL, Python–MySQL), then in the workbook order: ' + entries);
ok((h.match(/<h2>[^<]+ \d+<\/h2>/g) || []).join() === '<h2>Program 1</h2>,<h2>Program 2</h2>,<h2>Program 3</h2>,<h2>SQL set 4</h2>,<h2>Python–MySQL program 5</h2>', 'numbered through the file, each named by its part');
const idx = h.split('<h2>Index</h2>')[1].split('</table>')[0];
const order = [...idx.matchAll(/class="pt">([^<]+)<|<td class="c">(\d+)<\/td>/g)].map(m => m[1] ? m[1].split(' ·')[0] : m[2]).join(',');
ok(order === 'Part 1,1,2,3,Part 2,4,Part 3,5', 'the index in three parts, its numbers those of the entries: ' + order);
ok(h.includes('<p class="none">(not written)</p>'), 'an empty box says so');
ok((h.match(/class="sheet/g) || []).length === 8, 'cover, certificate, index and five entries');
ok(h.includes('    # four spaces'), 'program printed with its spaces');
ok(h.includes('<b>Date:</b> 01-07-2026') && !h.includes('2026-07-01'), 'dates as day-month-year');
ok(h.includes('<th>S. No.</th><th>Program</th><th>Page</th><th>Date</th><th>Remark</th><th>Teacher’s sign</th>'), 'the index has the columns of Table 14.4');
const part = id => h.split('data-id="' + id + '"')[1].split('</div></div>')[0];
const parts = id => [...part(id).matchAll(/<b>([A-H]) · |<h3>([A-H]) · /g)].map(m => m[1] || m[2]).join('');
ok(['t04', 's1', 'c2'].every(id => parts(id) === 'ABCDEFGH'), 'every kind of entry has the parts A to H in order');
ok(part('s1').includes('<h3>E · The queries</h3>') && part('s1').includes('<h3>F · MySQL’s output</h3>') && part('s1').includes('<h3>C · The table</h3>'), 'an SQL set: the table in C, the queries in E, MySQL’s output in F');
ok(part('c2').includes('<h3>C · The table before the run</h3>') && part('c2').includes('<h3>F · Output, and the table after the run</h3>'), 'a Python–MySQL program: the table before and after');
ok(part('t04').includes('<h3>E · Program</h3>') && part('t04').includes('<h3>F · Output</h3>'), 'a Python program: E Program, F Output');
ok(h.includes('@bottom-center{content:counter(page)'), 'pages numbered at the foot');
const extra = W.PROGRAMS.flatMap(p => [...p.tries.normal, ...p.tries.boundary, ...p.tries.wrong, p.book]).filter(t => t.length > 8);
ok(!extra.some(t => h.includes(t)), 'no try-it inputs or book places in the file');
const h0 = W.printHTML(W.empty(), {}); ok(h0.includes('No entry has been written yet') && (h0.match(/class="sheet/g) || []).length === 3, 'empty file');

// 4. the entries: 15 of Table 14.2, 9 more, 6 cases, S1-S5, C1-C4; unique ids and pages
const P = W.PROGRAMS;
ok(P.length === 39 && new Set(P.map(p => p.id)).size === 39 && new Set(P.map(p => p.page)).size === 39, '39 entries, unique ids and pages');
const want = { table: 15, more: 9, case: 6, sql: 5, conn: 4 };
ok(Object.keys(want).every(g => P.filter(p => p.group === g).length === want[g]), 'the five groups');
ok(P.filter(p => typeof p.num === 'number').every((p, i) => p.num === i + 1), 'the Python programs numbered 1 to 30 in order');
ok(P.filter(p => p.group === 'sql').map(p => p.num).join() === 'S1,S2,S3,S4,S5' && P.filter(p => p.group === 'conn').map(p => p.num).join() === 'C1,C2,C3,C4', 'S1-S5 and C1-C4');
ok(P.every(p => p.page.startsWith(p.id + '-')), 'each page name starts with its id');
ok(P.filter(p => p.syl).map(p => p.id).join() === 't01,t02,t03,t04,t05,t06,t07,t08,s1,c1', 'the syllabus’s own words for its eight programs, the student table and SQL with Python');
ok(P.every(p => ['normal', 'boundary', 'wrong'].every(k => Array.isArray(p.tries[k]) && p.tries[k].length)), 'a normal, a boundary and a wrong input for every entry');
ok(P.every(p => /(Chapter \d+|online)/.test(p.book) && !/page \d/.test(p.book)), 'every book place by chapter or section, never by page');
ok(P.every(p => /<b>Test (it|your queries) with<\/b> a normal input: .+ A boundary input: .+ A wrong or unusual input: /.test(W.aimHTML(p))), 'the aim box names the three kinds of input');
ok(P.filter(p => p.url).every(p => W.aimHTML(p).includes('<a href="' + p.url + '">')), 'an online place is a link');
ok(W.GROUPS.every(g => P.some(p => p.group === g.k)) && W.PARTS.length === 3, 'every group has entries; three parts');
console.log(bad ? bad + ' of ' + n + ' failed' : 'all ' + n + ' workbook tests passed');
require('fs').writeFileSync(process.argv[2] || 'workbook-sample-print.html', h);
process.exit(bad ? 1 : 0);
