/* Chapter 3 Functions: the two "See it" pages (27 Dec 2026; online plan ch03-online-plan-v1.md, O3-3 approved).
   Nothing is run in the browser as Python: every step and every screen was made by Python when the pages were built
   (tools/ch03_seeit.py); this script only shows them. Tested by tools/ch03_page_test.js, which presses every button.
   Used by: see-it-step-through, see-it-function-lab. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }
  function screenBox(text, title) {
    return '<p class="ch03-cap">' + esc(title) + '</p><pre class="ch03-screen"><code>' +
      (text === '' ? '<span class="ch03-empty">(nothing yet)</span>' : esc(text)) + '</code></pre>';
  }

  /* ---------------------------------------------------------------- Step through a program */
  function stepAnswer(p, k) {
    var st = p.steps[k], h = '<p class="ch03-note">' + inline(p.note) + '</p><table class="ch03-prog">', i, j;
    for (i = 0; i < p.lines.length; i++) {
      h += '<tr class="' + (i + 1 === st.line ? 'ch03-now' : '') + '"><td class="ch03-num">' + (i + 1) +
        '</td><td><code>' + esc(p.lines[i]) + '</code></td></tr>';
    }
    h += '</table>';
    h += '<p class="ch03-step"><b>Step ' + (k + 1) + ' of ' + p.steps.length + '.</b> ' + inline(st.text) + '</p>';
    h += '<div class="ch03-scopes">';
    for (i = 0; i < st.scopes.length; i++) {
      var sc = st.scopes[i];
      h += '<div class="ch03-scope' + (i > 0 ? ' ch03-call' : '') + '"><p class="ch03-cap">' + esc(sc[0]) + '</p>';
      if (sc[1].length === 0) {
        h += '<p class="ch03-empty">no names yet</p>';
      } else {
        h += '<table class="ch03-names">';
        for (j = 0; j < sc[1].length; j++) {
          h += '<tr><td><code>' + esc(sc[1][j][0]) + '</code></td><td><code>' + esc(sc[1][j][1]) + '</code></td></tr>';
        }
        h += '</table>';
      }
      h += '</div>';
    }
    h += '</div>' + screenBox(st.screen, 'The screen');
    return h;
  }
  function stepPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('s03-' + id); }
    var k = 0;
    $('prog').innerHTML = data.map(function (p, i) {
      return '<option value="' + i + '">' + esc(p.title) + '</option>';
    }).join('');
    function prog() { return data[parseInt($('prog').value || '0', 10)]; }
    function show() { $('answer').innerHTML = stepAnswer(prog(), k); }
    $('prog').onchange = function () { k = 0; show(); };
    $('start').onclick = function () { k = 0; show(); };
    $('prev').onclick = function () { if (k > 0) { k--; } show(); };
    $('next').onclick = function () { if (k < prog().steps.length - 1) { k++; } show(); };
    show();
  }

  /* ---------------------------------------------------------------- The function lab */
  function labAnswer(f, r) {
    var h = '<p class="ch03-cap">The definition</p><pre class="ch03-def"><code>' + esc(f.def) + '</code></pre>';
    h += '<p class="ch03-cap">Then these lines run</p><pre class="ch03-def"><code>' + esc(r.prog) + '</code></pre>';
    h += screenBox(r.screen, r.error ? 'The screen: the program stops with an error' : 'The screen');
    return h;
  }
  function labPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('l03-' + id); }
    $('func').innerHTML = data.map(function (f, i) {
      return '<option value="' + i + '">' + esc(f.title) + '</option>';
    }).join('');
    function func() { return data[parseInt($('func').value || '0', 10)]; }
    function calls() {
      $('call').innerHTML = func().results.map(function (r, i) {
        return '<option value="' + i + '">' + esc(r.call) + '</option>';
      }).join('');
      $('call').value = '0';
    }
    function show() { $('answer').innerHTML = labAnswer(func(), func().results[parseInt($('call').value || '0', 10)]); }
    $('func').onchange = function () { calls(); show(); };
    $('call').onchange = show;
    calls();
    show();
  }

  var api = { stepPage: stepPage, labPage: labPage, stepAnswer: stepAnswer, labAnswer: labAnswer };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; } else { root.Ch03 = api; }
}(typeof window !== 'undefined' ? window : this));
