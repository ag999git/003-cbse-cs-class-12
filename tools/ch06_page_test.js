// Run by tools/ch06_seeit.py:  node tools/ch06_page_test.js <folder of the pages> [<script>]
// The two See it pages of Chapter 6, run against a small fake page; Python's data are the answer to every press.
//   the binary file  part 1: both programs, every Next line to the end: the lit lines, the file (records, size,
//                    pointer), the variables, the screen and the error as Python's trace gave them; Start again;
//                    part 2: from every file Python found, press every button: the file after it, a button whose
//                    file would pass six records is off; part 3: every change, both ways, every step: the lit lines,
//                    the memory, every byte and every changed byte, and the reading loop at the end.
//   the CSV reader   all four choices, every Next line: lit line, lines read, row/count/total, screen, error.
const fs = require('fs');
const path = require('path');
const dir = process.argv[2] || 'book/unit-1/006-ch06-binary-and-csv-files';
const js = process.argv[3] || 'book/assets/javascripts/ch06-seeit.js';
const S = require(path.resolve(js));
let bad = 0, runs = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const text = (h) => unesc(h.replace(/<br>/g, '').replace(/<[^>]+>/g, ''));
function fakeDoc() {
  const els = {};
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', style: {}, disabled: false, onclick: null, onchange: null }); } };
}
function dataOf(md, id) { return JSON.parse(new RegExp(`<script id="${id}" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]); }
const lit = (h) => [...h.matchAll(/<tr class="ch03-now"><td class="ch03-num">(\d+)/g)].map((m) => +m[1]);
const range = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
const attr = (h, name) => { const m = new RegExp(`${name}="([^"]*)"`).exec(h); return m ? m[1] : null; };
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

// ---------------------------------------------------------------- the binary file
{
  const md = fs.readFileSync(path.join(dir, 'see-it-the-binary-file.md'), 'utf8');
  for (const id of ['b06-prog', 'b06-next', 'b06-reset', 'b06-program', 'b06-file', 'b06-vars', 'b06-screen',
    'a06-buttons', 'a06-program', 'a06-file', 'a06-log', 'c06-change', 'c06-method', 'c06-next', 'c06-reset',
    'c06-program', 'c06-text', 'c06-memory', 'c06-bytes', 'c06-loop']) {
    if (!md.includes(`id="${id}"`)) { console.log('binary file: page has no element', id); process.exit(1); }
  }
  if (!md.includes('Ch06.binaryPage(d)')) fail('binary file: page does not start the script');
  const data = dataOf(md, 'b06-data');
  const doc = fakeDoc(); const $ = (id) => doc.getElementById(id);
  S.binaryPage(data, doc);
  // part 1
  data.p1.forEach((p, i) => {
    $('b06-prog').value = String(i); $('b06-prog').onchange();
    if (lit($('b06-program').innerHTML).length) fail('lit before Next', i);
    p.steps.forEach((s, k) => {
      $('b06-next').onclick(); runs++;
      if (!same(lit($('b06-program').innerHTML), range(s.line, s.upto))) fail('lit', i, k);
      const f = $('b06-file').innerHTML;
      if (s.size === null) { if (!text(f).includes('not there yet')) fail('no file', i, k); } else {
        const n = S.fitted(data.recs, data.sizes, s.size);
        let sum = 0; for (let j = 0; j < n; j++) sum += data.sizes[j];
        if (sum !== s.size) fail('the records do not fill the file', i, k, s.size);
        if (attr(f, 'data-recs') !== String(n) || attr(f, 'data-size') !== String(s.size)) fail('file', i, k);
        if (attr(f, 'data-tell') !== (s.tell === null ? '' : String(s.tell))) fail('pointer', i, k, s.tell);
        if (s.tell !== null && !text(f).includes(`tell() gives ${s.tell}`)) fail('tell text', i, k);
        for (let j = 0; j < n; j++) if (!text(f).includes(data.recs[j])) fail('record shown', i, k, j);
      }
      for (const [v, val] of Object.entries(s.vars)) if (!text($('b06-vars').innerHTML).includes(v + val)) fail('var', i, k, v);
      const sc = text($('b06-screen').innerHTML);
      if (!sc.includes(s.screen === '' ? '(nothing yet)' : s.screen)) fail('screen', i, k);
      if (s.err && !sc.includes(s.err)) fail('error', i, k);
      if (!s.err && sc.includes('stops')) fail('error shown wrongly', i, k);
    });
    if (!$('b06-next').disabled) fail('Next not stopped', i);
    $('b06-reset').onclick();
    if (lit($('b06-program').innerHTML).length || $('b06-next').disabled) fail('reset', i);
  });
  // part 2: shortest presses to every file, then every button there
  const p2 = data.p2, names = Object.keys(p2.labels);
  const route = { [p2.start]: [] }, todo = [p2.start];
  while (todo.length) {
    const k = todo.shift();
    for (const a of names) { const n = p2.states[k].next[a]; if (n !== null && !(n in route)) { route[n] = route[k].concat([a]); todo.push(n); } }
  }
  if (Object.keys(route).length !== Object.keys(p2.states).length) fail('files not reachable');
  for (const [k, presses] of Object.entries(route)) {
    for (const a of names) {
      $('a06-again').onclick();
      if (!text($('a06-file').innerHTML).startsWith('Customers.dat: 3 records')) fail('not started again');
      for (const x of presses) $('a06-act-' + x).onclick();
      const st = p2.states[k];
      for (const b of names) if ($('a06-act-' + b).disabled !== (st.next[b] === null)) fail('button state', k, b);
      if (st.next[a] === null) { $('a06-act-' + a).onclick(); if (!text($('a06-file').innerHTML).startsWith(`Customers.dat: ${S.recs(st.recs.length)}`)) fail('a stopped button changed the file'); continue; }
      $('a06-act-' + a).onclick(); runs++;
      const nt = p2.states[st.next[a]], f = $('a06-file').innerHTML;
      if (!text(f).startsWith(`Customers.dat: ${S.recs(nt.recs.length)}, ${nt.size} bytes`)) fail('file after', k, a);
      if (nt.recs.length === 1 && !text(f).includes('1 record,')) fail('one record');
      if (attr(f, 'data-recs') !== String(nt.recs.length)) fail('blocks', k, a);
      nt.reprs.forEach((r) => { if (!text(f).includes(r)) fail('record', k, a, r); });
      if (!same(lit(''), [])) fail();
      const prog = text($('a06-program').innerHTML);
      p2.progs[a].forEach((ln, j) => { if (!prog.includes(`${j + 1}${ln}`)) fail('program', a); });
      const log = text($('a06-log').innerHTML).split('\n');
      if (log.length !== presses.length + 1 || !log[log.length - 1].startsWith(p2.labels[a])) fail('log', k, a);
    }
  }
  // part 3
  const changes = [...new Set(Object.keys(data.p3).map((k) => k.replace(/-(right|place)$/, '')))];
  for (const c of changes) for (const m of ['right', 'place']) {
    $('c06-change').value = c; $('c06-method').value = m; $('c06-change').onchange();
    const r = data.p3[`${c}-${m}`];
    r.steps.forEach((s, k) => {
      if (k > 0) $('c06-next').onclick();
      runs++;
      if (!same(lit($('c06-program').innerHTML), s.lines)) fail('lit', c, m, k);
      if (!text($('c06-text').innerHTML).includes(text(s.text.replace(/`/g, '')))) fail('text', c, m, k);
      const mem = text($('c06-memory').innerHTML);
      if (s.memory === null ? mem !== '' : !s.memory.every((x) => mem.includes(S.py(x)))) fail('memory', c, m, k);
      const b = $('c06-bytes').innerHTML;
      const cells = [...b.matchAll(/<span class="c06-b c06-rec(\d)( c06-changed)?">([0-9A-F]{2})<\/span>/g)];
      if (cells.length !== s.bytes.length) fail('bytes', c, m, k, cells.length);
      cells.forEach((x, i) => {
        if (parseInt(x[3], 16) !== s.bytes[i]) fail('byte', c, m, k, i);
        if (!!x[2] !== s.changed.includes(i)) fail('changed', c, m, k, i);
        let rec = 0; while (rec + 1 < s.bounds.length - 1 && i >= s.bounds[rec + 1]) rec++;
        if (+x[1] !== rec % 3) fail('shade', c, m, k, i);
      });
      const end = k === r.steps.length - 1, loop = text($('c06-loop').innerHTML);
      if (end !== (loop !== '')) fail('loop shown', c, m, k);
      if (end) {
        r.loop.recs.forEach((x) => { if (!loop.includes(S.py(x))) fail('loop record', c, m); });
        if (r.loop.err ? !loop.includes(r.loop.err) : !loop.includes('the file is right')) fail('loop end', c, m);
      }
      if ($('c06-next').disabled !== end) fail('Next', c, m, k);
    });
    $('c06-reset').onclick();
    if (!text($('c06-text').innerHTML).startsWith('0')) fail('reset', c, m);
  }
  console.log(`see-it-the-binary-file: ${runs} presses`);
}

// ---------------------------------------------------------------- the CSV reader
{
  runs = 0;
  const md = fs.readFileSync(path.join(dir, 'see-it-the-csv-reader.md'), 'utf8');
  for (const id of ['file', 'next', 'step', 'reset', 'program', 'file-view', 'vars', 'screen']) {
    if (!md.includes(`id="r06-${id}"`)) { console.log('CSV reader: page has no element', id); process.exit(1); }
  }
  if (!md.includes('Ch06.csvPage(d)')) fail('CSV reader: page does not start the script');
  const data = dataOf(md, 'r06-data');
  const doc = fakeDoc(); const $ = (id) => doc.getElementById('r06-' + id);
  S.csvPage(data, doc);
  for (const f of ['head', 'nohead']) for (const n of ['next', 'nonext']) {
    $('file').value = f; $('next').value = n; $('file').onchange();
    const c = data.combos[`${f}-${n}`];
    c.steps.forEach((s, k) => {
      $('step').onclick(); runs++;
      if (!same(lit($('program').innerHTML), range(s.line, s.upto))) fail('lit', f, n, k);
      const v = $('file-view').innerHTML, read = s.line_num === null ? 0 : s.line_num;
      if (attr(v, 'data-read') !== String(read)) fail('lines read', f, n, k);
      if ((v.match(/c06-read/g) || []).length !== read) fail('read marks', f, n, k);
      c.file.forEach((ln) => { if (!text(v).includes(ln)) fail('file line', f, n, ln); });
      for (const [name, val] of Object.entries(s.vars)) if (!text($('vars').innerHTML).includes(name + val)) fail('var', f, n, k, name);
      const sc = text($('screen').innerHTML);
      if (!sc.includes(s.screen === '' ? '(nothing yet)' : s.screen)) fail('screen', f, n, k);
      if (!!s.err !== sc.includes('stops')) fail('error', f, n, k);
    });
    if (!$('step').disabled) fail('Next not stopped', f, n);
    const endScreen = c.steps[c.steps.length - 1];
    if (f === 'head' && n === 'nonext' && !endScreen.err.startsWith('ValueError')) fail('the header read as an order');
    $('reset').onclick();
  }
  console.log(`see-it-the-csv-reader: ${runs} presses`);
}
if (bad) { console.log(bad, 'problems'); process.exit(1); }
