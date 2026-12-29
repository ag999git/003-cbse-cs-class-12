/* Chapter 5 Files and text files: the two See it pages, "which mode?" and "the file pointer" (29 Dec 2026; online
   plan ch05-online-plan-v1.md, section 6, O5-3 approved). Nothing is run in the browser as Python: every result was
   made by Python when the page was built (tools/ch05_seeit.py); this script only shows it. Tested by
   tools/ch05_page_test.js, which presses every choice. Used by: see-it-which-mode, see-it-the-file-pointer. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
  }
  function programTable(lines, lit) {
    var h = '<table class="ch03-prog">', i;
    for (i = 0; i < lines.length; i++) {
      h += '<tr class="' + (lit === i + 1 ? 'ch03-now' : '') + '"><td class="ch03-num">' + (i + 1) +
        '</td><td><code>' + esc(lines[i]) + '</code></td></tr>';
    }
    return h + '</table>';
  }
  function box(title, text) {
    return '<p class="ch03-cap">' + inline(title) + '</p><pre class="ch03-screen"><code>' +
      esc(text === '' ? '(empty)' : text) + '</code></pre>';
  }

  /* ---------------------------------------------------------------- which mode? */
  var PICS = ['w', 'wplus', 'r', 'rplus', 'a', 'aplus'];

  function modeResult(data, m) {
    var r = data.modes[m];
    var h = '<p class="ch03-cap">The mode: <code>' + esc(m) + '</code></p>';
    h += '<p class="ch03-step">' + r.steps.map(function (s) {
      return '<span class="c04-stepno">' + s[0] + '</span> ' + esc(s[1]) + (s[2] ? ' <b>' + s[2] + '</b>' : '');
    }).join(' → ') + '</p>';
    h += box('`Note.txt`, the file', data.before.replace(/\n$/, ''));
    h += '<p class="ch03-cap">A program in this mode</p>' + programTable(r.lines, 0);
    h += box('The screen', r.out);
    h += box('`Note.txt`, after the run', r.after);
    h += '<p class="ch03-step">' + inline(r.note) + '</p>';
    return h;
  }

  function modePage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('m05-' + id); }
    var at, asked;
    var slot = $('pics');
    PICS.forEach(function (k) { slot.appendChild($('pic-' + k)); });
    function pictures(k) {
      PICS.forEach(function (p) { $('pic-' + p).style.display = (p === k) ? 'block' : 'none'; });
    }
    function show() {
      $('asked').innerHTML = asked.map(function (a) {
        return '<p class="ch03-step"><span class="c04-stepno">' + a[0] + '</span> ' + esc(a[1]) + ' <b>' + a[2] +
          '</b></p>';
      }).join('');
      var m = data.leaves[String(at)];
      if (m) {
        $('question').innerHTML = '';
        $('yes').disabled = true; $('no').disabled = true;
        $('answer').innerHTML = modeResult(data, m);
        pictures(data.modes[m].pic);
      } else {
        $('question').innerHTML = '<span class="c04-stepno">' + at + '</span> <b>' + esc(data.questions[at].text) +
          '</b>';
        $('yes').disabled = false; $('no').disabled = false;
        $('answer').innerHTML = '';
        pictures('');
      }
    }
    function answer(yes) {
      var q = data.questions[String(at)];
      if (!q) { return; }
      asked.push([at, q.text, yes ? 'Yes' : 'No']);
      at = yes ? q.yes : q.no;
      show();
    }
    function again() { at = 2; asked = []; show(); }
    $('yes').onclick = function () { answer(true); };
    $('no').onclick = function () { answer(false); };
    $('again').onclick = again;
    again();
  }

  /* ---------------------------------------------------------------- the file pointer */
  function strip(data, cookie) {
    var st = data.states[String(cookie)], at = st.chars, h = '<div class="c05-strip">', i, ch;
    for (i = 0; i < data.text.length; i++) {
      ch = data.text[i];
      h += '<span class="c05-cell' + (i === at ? ' c05-here' : '') + '"><span class="c05-ch">' +
        esc(ch === ' ' ? '␣' : ch === '\n' ? '\\n' : ch) + '</span><span class="c05-byte">' + data.starts[i] +
        '</span></span>';
      if (ch === '\n') { h += '<br>'; }
    }
    h += '<span class="c05-cell c05-end' + (at === data.text.length ? ' c05-here' : '') +
      '"><span class="c05-ch">end</span><span class="c05-byte">' + data.size + '</span></span>';
    return h + '</div>';
  }
  function where(data, cookie) {
    var st = data.states[String(cookie)];
    return 'The pointer: <code>tell()</code> gives <b>' + cookie + '</b> (bytes from the start); ' + st.chars +
      ' of the ' + data.text.length + ' characters have been passed.';
  }

  function pointerPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('p05-' + id); }
    /* part 1 */
    var cookie = 0, log = [];
    $('calls').innerHTML = data.calls.map(function (c, i) {
      return '<button type="button" id="p05-call-' + i + '">f.' + esc(c) + '</button>';
    }).join(' ') + ' <button type="button" id="p05-open">Start again</button>';
    function show1() {
      $('strip').innerHTML = strip(data, cookie);
      $('where').innerHTML = where(data, cookie);
      $('log').innerHTML = log.length ? '<pre class="ch03-screen"><code>' + log.map(esc).join('\n') + '</code></pre>' :
        '<p class="ch03-step">The file has just been opened: <code>f = open("Stock.txt")</code>. Press a call.</p>';
    }
    function press(i) {
      var call = data.calls[i], res = data.states[String(cookie)].calls[call];
      log.push('f.' + call + ' gives ' + res[0] + '   (then tell() is ' + res[1] + ')');
      cookie = res[1];
      show1();
    }
    data.calls.forEach(function (c, i) { doc.getElementById('p05-call-' + i).onclick = function () { press(i); }; });
    $('open').onclick = function () { cookie = 0; log = []; show1(); };
    show1();
    /* part 2 */
    var step = -1;
    $('prog').innerHTML = data.progs.map(function (p, i) {
      return '<option value="' + i + '">' + esc(p.title) + '</option>';
    }).join('');
    function prog() { return data.progs[parseInt($('prog').value || '0', 10)]; }
    function show2() {
      var p = prog(), s = step >= 0 ? p.steps[step] : null;
      $('program').innerHTML = '<p class="ch03-note">' + inline(p.note) + '</p>' + programTable(p.lines,
        s ? s.line : 0);
      $('strip2').innerHTML = s ? strip(data, s.tell) : '';
      $('where2').innerHTML = s ? 'After line ' + s.line + ': ' + where(data, s.tell) :
        'Press <b>Next line ▶</b> to run line 2, which opens the file.';
      $('screen').innerHTML = s ? box('The screen so far', s.screen) : '';
      $('next').disabled = !!(s && step === p.steps.length - 1);
    }
    $('next').onclick = function () { if (step < prog().steps.length - 1) { step++; show2(); } };
    $('reset').onclick = function () { step = -1; show2(); };
    $('prog').onchange = function () { step = -1; show2(); };
    show2();
  }

  var api = { modePage: modePage, pointerPage: pointerPage, strip: strip };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; } else { root.Ch05 = api; }
}(typeof window !== 'undefined' ? window : this));
