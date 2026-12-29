/* Chapter 1 "Trace it yourself" (28 Dec 2026; online plan 01-chapters/ch01-python-revision-1/ch01-online-plan-v1.md,
   O1-5). The tables were made by Python when the page was built (tools/ch01_trace.py) and are stored in the page as
   JSON; this script only shows a table with empty cells and compares what is typed with what Python gave.
   Tested with every button pressed by tools/ch01_page_test.js. 29 Dec 2026: a loop may name its first column
   (L.head, e.g. 'Turn' in Chapter 5); without it the column is 'Line', as before. */
(function () {
  'use strict';
  const norm = (s) => String(s).replace(/\s+/g, '').replace(/"/g, "'");
  function esc(s) { return String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
  const Trace = {
    // the right text of a cell: a value as Python shows it, or what the line prints ('' if nothing)
    want(row, k, n) { return k < n ? row.vals[k] : row.printed; },
    same(typed, want) { return norm(typed) === norm(want); },
    tableHtml(L) {
      const n = L.names.length;
      let h = '<table class="c1tr-tab"><thead><tr><th>' + esc(L.head || 'Line') + '</th>' + L.names.map((x) => `<th><code>${esc(x)}</code></th>`).join('') +
        '<th>Printed</th></tr></thead><tbody>';
      L.rows.forEach((r, i) => {
        h += `<tr><td>${r.line}</td>`;
        for (let k = 0; k <= n; k++) h += `<td><input data-r="${i}" data-k="${k}" type="text" autocomplete="off" spellcheck="false" aria-label="row ${i + 1}, ${k < n ? L.names[k] : 'printed'}"></td>`;
        h += '</tr>';
      });
      return h + '</tbody></table>';
    },
    // check every cell: [right, wrong, empty]
    check(L, get, mark) {
      let right = 0, wrong = 0, empty = 0;
      const n = L.names.length;
      L.rows.forEach((r, i) => {
        for (let k = 0; k <= n; k++) {
          const t = get(i, k), w = Trace.want(r, k, n);
          if (t.trim() === '' && norm(w) !== '') { empty++; mark(i, k, ''); continue; }
          if (Trace.same(t, w)) { right++; mark(i, k, 'ok'); } else { wrong++; mark(i, k, 'bad'); }
        }
      });
      return [right, wrong, empty];
    },
    firstNotRight(L, get) {
      const n = L.names.length;
      for (let i = 0; i < L.rows.length; i++) for (let k = 0; k <= n; k++) if (!Trace.same(get(i, k), Trace.want(L.rows[i], k, n))) return i;
      return -1;
    },
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = Trace;
  if (typeof document === 'undefined') return;

  function init() {
    const pick = document.getElementById('c1tr-pick');
    if (!pick || pick.dataset.ready) return;
    pick.dataset.ready = '1';
    const data = JSON.parse(document.getElementById('c1tr-data').textContent);
    const box = document.getElementById('c1tr-table'), code = document.getElementById('c1tr-code'), msg = document.getElementById('c1tr-msg');
    let L = data[0];
    const cell = (i, k) => box.querySelector(`input[data-r="${i}"][data-k="${k}"]`);
    const get = (i, k) => cell(i, k).value;
    const mark = (i, k, c) => { const e = cell(i, k); e.classList.remove('ok', 'bad'); if (c) e.classList.add(c); };
    function show() {
      L = data[+pick.value];
      code.textContent = L.src.replace(/\n$/, '').split('\n').map((s, i) => String(i + 1).padStart(2) + '  ' + s).join('\n');
      box.innerHTML = Trace.tableHtml(L);
      msg.textContent = `${L.rows.length} rows. Fill them in, then press Check.`;
    }
    function fill(i) { const n = L.names.length; for (let k = 0; k <= n; k++) { cell(i, k).value = Trace.want(L.rows[i], k, n).replace(/\n/g, ' ').trim(); mark(i, k, 'ok'); } }
    pick.addEventListener('change', show);
    document.getElementById('c1tr-check').addEventListener('click', () => {
      const [r, w, e] = Trace.check(L, get, mark);
      msg.textContent = w === 0 && e === 0 ? 'All right: this is exactly what Python did. The output is: ' + L.output.replace(/\n/g, ' ↵ ').trim()
        : `${r} cells right, ${w} wrong (red), ${e} still empty.`;
    });
    document.getElementById('c1tr-one').addEventListener('click', () => {
      const i = Trace.firstNotRight(L, get);
      if (i < 0) { msg.textContent = 'Every row is already right.'; return; }
      fill(i);
      msg.textContent = `Row ${i + 1} filled in.`;
    });
    document.getElementById('c1tr-all').addEventListener('click', () => { L.rows.forEach((_, i) => fill(i)); msg.textContent = 'The whole table, as Python ran the loop. The output is: ' + L.output.replace(/\n/g, ' ↵ ').trim(); });
    show();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  if (typeof document$ !== 'undefined') document$.subscribe(init);
})();
