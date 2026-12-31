// Test of book/assets/javascripts/slips.js on a fake page (Part D step 5c, 31 Dec 2026): every "Print slip N"
// button of the four slip pages is pressed; the page must be marked for printing with that slip alone, print() called
// once, and every mark gone afterwards. Run: node tools/slips_test.js
'use strict';
const fs = require('fs');
const path = require('path');
const lib = require('../book/assets/javascripts/slips.js');

let passed = 0;
function ok(cond, what) {
  if (!cond) { console.error('FAILED:', what); process.exit(1); }
  passed++;
}

function classes() {
  const s = new Set();
  return { add: c => s.add(c), remove: c => s.delete(c), contains: c => s.has(c), size: () => s.size };
}

function fakePage(ids) {
  const els = {};
  for (const id of ids) els[id] = { id, classList: classes() };
  const handlers = {};
  const doc = {
    body: { classList: classes() },
    getElementById: id => els[id] || null,
    querySelectorAll: sel => Object.values(els).filter(e => sel === '.slip-chosen' && e.classList.contains('slip-chosen')),
    addEventListener: (k, f) => { handlers[k] = f; },
  };
  const win = { printed: [], winHandlers: {}, addEventListener(k, f) { this.winHandlers[k] = f; } };
  return { doc, win, els, handlers };
}

const dir = path.join(__dirname, '..', 'book', 'practical', '014-practical-file', 'practice-slips');
const pages = fs.readdirSync(dir).filter(n => /^slips-\d\d-\d\d\.md$/.test(n));
ok(pages.length === 4, 'four pages of slips');
let buttons = 0;
for (const name of pages) {
  const md = fs.readFileSync(path.join(dir, name), 'utf8');
  const ids = [...md.matchAll(/<div class="slip" id="(slip-\d\d)"/g)].map(m => m[1]);
  const targets = [...md.matchAll(/data-slip="(slip-\d\d)"/g)].map(m => m[1]);
  ok(ids.length === 5 && JSON.stringify(ids) === JSON.stringify(targets), name + ': five slips, one button each');
  const { doc, win, els, handlers } = fakePage(ids);
  lib.attach(doc, win);
  for (const id of targets) {
    let seen = null;
    win.print = () => {
      seen = { body: doc.body.classList.contains('slip-printing'),
               chosen: ids.filter(i => els[i].classList.contains('slip-chosen')) };
      win.printed.push(id);
    };
    const button = { getAttribute: () => id };
    handlers.click({ target: { closest: sel => (sel === 'button.slip-print' ? button : null) }, preventDefault() {} });
    ok(seen && seen.body, id + ': the page is marked while printing');
    ok(seen && seen.chosen.length === 1 && seen.chosen[0] === id, id + ': only this slip is chosen');
    ok(!doc.body.classList.contains('slip-printing') && ids.every(i => !els[i].classList.contains('slip-chosen')),
       id + ': every mark gone after printing');
    buttons++;
  }
  ok(win.printed.length === 5, name + ': print() once for each button');
  // a click elsewhere does nothing
  win.print = () => ok(false, 'print on another click');
  handlers.click({ target: { closest: () => null }, preventDefault() {} });
  ok(!doc.body.classList.contains('slip-printing'), name + ': another click marks nothing');
  // afterprint clears the marks too
  lib.choose(doc, ids[0]);
  win.winHandlers.afterprint();
  ok(!doc.body.classList.contains('slip-printing'), name + ': afterprint clears');
}
ok(buttons === 20, 'twenty buttons');
console.log('all', passed, 'slip tests passed');
