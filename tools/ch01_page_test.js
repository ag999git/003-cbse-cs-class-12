// Chapter 1 (28 Dec 2026): the two "See it" pages, run in a small fake page, every button pressed.
//   node tools/ch01_page_test.js      (from the repository folder)
//  The operator lab: every example button, and Enter in the box; what is shown must be the lab's own working (one
//    underlined part a line, the value at the end), the same as tools/ch01_lab_test.py tested against Python.
//  Trace it yourself: every loop; the table must have one row a traced line and a cell a name (and Printed); Check on
//    an empty table, Show one row, a wrong value, Show the whole table, and Check again must each say the right thing.
const fs = require('fs');
const path = require('path');
let bad = 0;
function fail(...a) { if (bad < 20) console.log('FAULT', ...a); bad++; }
const D = 'book/unit-1/001-ch01-python-revision-1/';

// ---------------------------------------------------------------- a small fake page
function el(id) {
  return {
    id, value: '', textContent: '', dataset: {}, handlers: {}, cls: new Set(), _html: '', kids: [],
    classList: { add(c) { this.o.cls.add(c); }, remove(...c) { c.forEach((x) => this.o.cls.delete(x)); } },
    addEventListener(ev, f) { this.handlers[ev] = f; },
    fire(ev, arg) { if (!this.handlers[ev]) { fail('no handler', id, ev); return; } this.handlers[ev](arg || {}); },
    set innerHTML(h) {
      this._html = h;
      this.kids = [...h.matchAll(/<input data-r="(\d+)" data-k="(\d+)"/g)].map((m) => { const e = el('in'); e.classList.o = e; e.r = m[1]; e.k = m[2]; return e; });
    },
    get innerHTML() { return this._html; },
    querySelector(sel) { const m = /data-r="(\d+)"\]\[data-k="(\d+)"/.exec(sel); return this.kids.find((k) => k.r === m[1] && k.k === m[2]); },
  };
}
function fakePage(md, ids, buttons) {
  const els = {};
  for (const id of ids) {
    if (!md.includes(`id="${id}"`)) fail('page has no element', id);
    els[id] = el(id); els[id].classList.o = els[id];
  }
  const m = /<script type="application\/json" id="c1tr-data">([\s\S]*?)<\/script>/.exec(md);
  if (m) els['c1tr-data'].textContent = m[1].replace(/<\\\//g, '</');
  return {
    readyState: 'complete', els,
    getElementById(id) { return els[id] || null; },
    querySelectorAll(sel) { return sel === '.c1lab-ex' ? buttons : []; },
  };
}
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');

// ---------------------------------------------------------------- the operator lab
let shown = 0;
{
  const md = fs.readFileSync(D + 'see-it-operator-lab.md', 'utf8');
  const buttons = [...md.matchAll(/<button class="c1lab-ex" type="button" data-expr="([^"]*)">/g)].map((m) => {
    const b = el('ex'); b.dataset.expr = unesc(m[1]); return b;
  });
  if (buttons.length !== 12) fail('example buttons', buttons.length);
  global.document = fakePage(md, ['c1lab-input', 'c1lab-go', 'c1lab-out'], buttons);
  const Lab = require(path.resolve('book/assets/javascripts/ch01-operator-lab.js'));
  const $ = (id) => document.els[id];
  if (!$('c1lab-go').dataset.ready) fail('the lab did not start');
  const check = (expr) => {
    const r = Lab.stepAll(expr), h = $('c1lab-out').innerHTML;
    if (h !== Lab.render(expr)) fail('shown is not the working', expr);
    const u = (h.match(/<u class="c1u">/g) || []).length;
    if (u !== r.steps.length) fail('underlines', expr, u, r.steps.length);
    if (!r.error && !h.includes(`<b>${r.value.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')}</b>`)) fail('value', expr);
    if (/[\u27E6\u27E7]/.test(h)) fail('a mark left', expr);
    shown++;
  };
  for (const b of buttons) { b.fire('click'); if ($('c1lab-input').value !== b.dataset.expr) fail('box', b.dataset.expr); check(b.dataset.expr); }
  $('c1lab-input').value = '0 and 10 / 0'; $('c1lab-input').fire('keydown', { key: 'Enter' }); check('0 and 10 / 0');
  $('c1lab-input').value = '"5" + 3'; $('c1lab-go').fire('click');
  if (!$('c1lab-out').innerHTML.includes('TypeError')) fail('error not shown');
  shown++;
}

// ---------------------------------------------------------------- trace it yourself
let loops = 0, cells = 0;
{
  const md = fs.readFileSync(D + 'see-it-trace-it-yourself.md', 'utf8');
  const ids = ['c1tr-pick', 'c1tr-code', 'c1tr-table', 'c1tr-check', 'c1tr-one', 'c1tr-all', 'c1tr-msg', 'c1tr-data'];
  global.document = fakePage(md, ids, []);
  const T = require(path.resolve('book/assets/javascripts/ch01-trace.js'));
  const $ = (id) => document.els[id];
  const data = JSON.parse($('c1tr-data').textContent);
  if ((md.match(/<option value=/g) || []).length !== data.length || data.length !== 18) fail('loops', data.length);
  data.forEach((L, i) => {
    $('c1tr-pick').value = String(i); $('c1tr-pick').fire('change');
    loops++;
    const n = L.names.length, box = $('c1tr-table');
    if (box.kids.length !== L.rows.length * (n + 1)) fail('cells', L.title);
    if (!$('c1tr-code').textContent.includes(L.src.split('\n')[1].trim())) fail('code', L.title);
    $('c1tr-check').fire('click');
    const needed = L.rows.reduce((s, r) => s + r.vals.filter((v) => v !== '').length + (r.printed.trim() ? 1 : 0), 0);
    if (!$('c1tr-msg').textContent.includes(`${needed} still empty`)) fail('empty check', L.title, $('c1tr-msg').textContent);
    $('c1tr-one').fire('click');
    if ($('c1tr-msg').textContent !== 'Row 1 filled in.') fail('one row', L.title);
    $('c1tr-all').fire('click');
    $('c1tr-check').fire('click');
    if (!$('c1tr-msg').textContent.startsWith('All right')) fail('all right', L.title, $('c1tr-msg').textContent);
    const k = L.rows.findIndex((r) => r.vals[0] !== '');
    box.querySelector(`input[data-r="${k}"][data-k="0"]`).value = 'wrong';
    $('c1tr-check').fire('click');
    if (!$('c1tr-msg').textContent.includes('1 wrong')) fail('wrong cell', L.title, $('c1tr-msg').textContent);
    if (!box.querySelector(`input[data-r="${k}"][data-k="0"]`).cls.has('bad')) fail('red cell', L.title);
    $('c1tr-one').fire('click');
    if ($('c1tr-msg').textContent !== `Row ${k + 1} filled in.`) fail('one row after a fault', L.title);
    $('c1tr-check').fire('click');
    if (!$('c1tr-msg').textContent.startsWith('All right')) fail('all right again', L.title);
    $('c1tr-one').fire('click');
    if ($('c1tr-msg').textContent !== 'Every row is already right.') fail('nothing left', L.title);
    cells += box.kids.length;
    // what is typed is compared without spaces, with either quote
    if (!T.same(" 'M' ", '"M"') || T.same('5', '6')) fail('compare');
  });
}
console.log(`operator lab: ${shown} workings shown; trace it yourself: ${loops} loops, ${cells} cells; ${bad} faults`);
process.exit(bad ? 1 : 0);
