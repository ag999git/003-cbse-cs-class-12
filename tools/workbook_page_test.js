// The practical workbook's pages run against a small fake page (31 Dec 2026): every box of all 39 entry pages typed
// into and saved, the Tab key, Clear this entry, then the start page: the details, the list of entries, Print my
// file (with and without the certificate), Export, Import (a good file, a Class XI file, a broken file) and Clear
// everything. Run: node tools/workbook_page_test.js
let bad = 0, n = 0; const ok = (c, m) => { n++; if (!c) { bad++; console.log('FAIL', m); } };

// ---------------------------------------------------------------- the fake page
const byId = {};
class El {
  constructor(tag) { this.tag = tag; this.attrs = {}; this.kids = []; this.on = {}; this.value = ''; this._html = ''; this.textContent = ''; }
  setAttribute(k, v) { this.attrs[k] = String(v); if (k === 'id') byId[v] = this; }
  getAttribute(k) { return this.attrs[k] == null ? null : this.attrs[k]; }
  appendChild(c) { this.kids.push(c); c.parent = this; return c; }
  remove() { if (this.parent) this.parent.kids = this.parent.kids.filter(k => k !== this); }
  addEventListener(t, f) { (this.on[t] = this.on[t] || []).push(f); }
  fire(t, ev) { (this.on[t] || []).forEach(f => f(ev || { key: '', preventDefault() {} })); }
  set innerHTML(h) {
    this._html = h; this.kids = [];
    const m = /<input type="checkbox" id="([^"]+)" checked>/.exec(h);   // the one input written as HTML
    if (m) { const c = new El('input'); c.checked = true; byId[m[1]] = c; }
  }
  get innerHTML() { return this._html; }
  all() { return [this].concat(...this.kids.map(k => k.all())); }
  querySelector(sel) { const c = sel.slice(1); return this.all().find(e => (e.attrs.class || '').split(' ').includes(c)) || null; }
  click() { this.fire('click'); }
}
const store = {}; let confirmAnswer = true, opened = null, downloads = [], timers = [];
global.document = { readyState: 'complete', createElement: t => new El(t), createTextNode: s => { const e = new El('#text'); e.textContent = s; return e; }, getElementById: id => byId[id] || null,
  body: new El('body'), querySelectorAll: () => [] };
global.window = global;
global.localStorage = { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; } };
global.confirm = () => confirmAnswer;
global.open = () => (opened = { html: '', document: { open() {}, write(h) { opened.html += h; }, close() {} }, focus() {}, print() { opened.printed = true; } });
global.setTimeout = f => { timers.push(f); return timers.length; };
global.clearTimeout = () => {};
const flush = () => { while (timers.length) timers.shift()(); };
global.Blob = class { constructor(parts) { this.text = parts.join(''); } };
global.URL = { createObjectURL: b => { downloads.push(b.text); return 'blob:x'; } };
let readerText = '';
global.FileReader = class { readAsText() { this.result = readerText; this.onload(); } };

const W = require('../book/assets/javascripts/workbook.js');

// ---------------------------------------------------------------- every entry page
for (const p of W.PROGRAMS) {
  const aim = new El('div'); aim.setAttribute('data-wb', p.id); W.aim(aim);
  ok(aim.innerHTML.includes(p.title.replace(/&/g, '&amp;').replace(/'/g, "'").slice(0, 30)) || aim.innerHTML.includes('Aim'), p.id + ': the aim box');
  const div = new El('div'); div.setAttribute('data-wb', p.id); W.entry(div);
  const boxes = div.kids.filter(k => k.tag === 'textarea');
  ok(boxes.length === 6, p.id + ': six boxes, B to G');
  const labels = div.kids.filter(k => k.tag === 'label').map(k => k.innerHTML);
  ok(labels[0].startsWith('A · Date') && labels.slice(1).map(l => l[0]).join('') === 'BCDEFG', p.id + ': labels A to G in order');
  if (p.group === 'sql') ok(labels.some(l => l.startsWith('E · The queries')) && labels.some(l => l.startsWith('F · MySQL’s output')), p.id + ': SQL labels');
  if (p.group === 'conn') ok(labels.some(l => l.includes('your_password')) && labels.some(l => l.includes('table after the run')), p.id + ': Python–MySQL labels');
  boxes.forEach((b, i) => { b.value = p.id + ' part ' + 'BCDEFG'[i]; b.fire('input'); });
  const date = div.kids.find(k => k.tag === 'input'); date.value = '2026-08-0' + (1 + (W.PROGRAMS.indexOf(p) % 9)); date.fire('change');
  flush();
  const saved = JSON.parse(store[W.KEY]).entries[p.id];
  ok(saved && saved.aim === p.id + ' part B' && saved.output === p.id + ' part F' && saved.date === date.value, p.id + ': saved as typed');
  const code = boxes.find(b => (b.attrs.class || '').includes('wb-code'));
  code.value = 'x'; code.selectionStart = code.selectionEnd = 0; code.fire('keydown', { key: 'Tab', shiftKey: false, preventDefault() {} });
  ok(code.value === '    x', p.id + ': Tab types four spaces');
  code.value = p.id + ' part E'; code.fire('input'); flush();
  const st = div.kids.find(k => (k.attrs.class || '') === 'wb-status');
  ok(/Saved in this browser/.test(st.textContent), p.id + ': says it is saved');
}
ok(Object.keys(JSON.parse(store[W.KEY]).entries).length === 39, 'all 39 entries saved');

// Clear this entry: asks first; No keeps it, Yes empties it
{
  const div = new El('div'); div.setAttribute('data-wb', 'm16'); W.entry(div);
  const clear = div.kids.find(k => k.tag === 'p' && k.kids.length).kids[0];
  confirmAnswer = false; clear.click(); ok(JSON.parse(store[W.KEY]).entries.m16.aim === 'm16 part B', 'Clear, answered No, keeps the entry');
  confirmAnswer = true; clear.click(); ok(!W.started(JSON.parse(store[W.KEY]).entries.m16), 'Clear, answered Yes, empties the entry');
}

// ---------------------------------------------------------------- the start page
const start = new El('div'); W.start(start);
const fields = start.all().filter(e => e.tag === 'input' && (e.attrs.class || '') === 'wb-field');
ok(fields.length === 5, 'five boxes for the student');
fields.forEach((f, i) => { f.value = ['Asha', 'XII-B', '12', 'A school', '2026–27'][i]; f.fire('input'); });
ok(JSON.parse(store[W.KEY]).student.cls === 'XII-B', 'the details saved');
const list = start.all().find(e => e.attrs.id === 'wb-list').innerHTML;
ok((list.match(/<tr><td>/g) || []).length === 39 && (list.match(/<h3>/g) || []).length === 5, 'the list: 39 entries in five groups');
ok((list.match(/Program and output written|Queries and output written/g) || []).length === 38 && list.includes('Not started'), 'the list shows what is written (m16 cleared)');
ok(W.PROGRAMS.every(p => list.includes('href="' + p.page + '/"')), 'every entry linked from the list');
byId['wb-print'].click(); flush();
ok(opened && opened.printed && (opened.html.match(/class="sheet entry"/g) || []).length === 38 && opened.html.includes('<h2>Certificate</h2>'), 'Print my file: 38 entries and the certificate');
byId['wb-cert'].checked = false; byId['wb-print'].click(); flush();
ok(!opened.html.includes('<h2>Certificate</h2>'), 'Print my file without the certificate');
byId['wb-export'].click();
const file = JSON.parse(downloads.pop());
ok(file.book === 'XII' && Object.keys(file.entries).length === 39, 'Export: the whole workbook, marked for Class XII');
const msg = () => start.all().filter(e => (e.attrs.class || '') === 'wb-status').map(e => e.textContent).join(' ');
const im = byId['wb-import'];
readerText = JSON.stringify({ version: 1, student: {}, entries: { p01: { program: 'x' } } }); im.files = [{ name: 'xi.json' }]; im.fire('change');
ok(/not a file exported by the Class XII workbook/.test(msg()) && Object.keys(JSON.parse(store[W.KEY]).entries).length === 39, 'Import of a Class XI file is refused, nothing lost');
readerText = '{broken'; im.files = [{ name: 'b.json' }]; im.fire('change');
ok(/Could not import b.json/.test(msg()), 'Import of a broken file is refused');
const small = W.exported({ version: 1, student: { name: 'Ravi' }, entries: { t06: { program: 'import random', output: '4' } } });
readerText = JSON.stringify(small); im.files = [{ name: 'mine.json' }]; confirmAnswer = true; im.fire('change');
const after = JSON.parse(store[W.KEY]);
ok(after.student.name === 'Ravi' && Object.keys(after.entries).join() === 't06', 'Import of a good file replaces the work, after asking');
confirmAnswer = false; byId['wb-clear'].click(); ok(store[W.KEY], 'Clear everything, answered No, keeps the work');
confirmAnswer = true; byId['wb-clear'].click(); ok(!(W.KEY in store), 'Clear everything, answered Yes, empties the store');
console.log(bad ? bad + ' of ' + n + ' failed' : 'all ' + n + ' page tests passed');
process.exit(bad ? 1 : 0);
