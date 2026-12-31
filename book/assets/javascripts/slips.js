/* Practice slips (Chapter 14, Online for 14.5): "Print slip N" prints that slip alone, without the answers.
   The button marks the page and the slip; slips.css hides everything else while printing; the marks go after.
   Part D step 5c, 31 Dec 2026. Tested by tools/slips_test.js. */
(function () {
  'use strict';

  function choose(doc, id) {
    var slip = doc.getElementById(id);
    if (!slip) return false;
    doc.body.classList.add('slip-printing');
    slip.classList.add('slip-chosen');
    return true;
  }

  function clear(doc) {
    doc.body.classList.remove('slip-printing');
    var all = doc.querySelectorAll('.slip-chosen');
    for (var i = 0; i < all.length; i++) all[i].classList.remove('slip-chosen');
  }

  function attach(doc, win) {
    doc.addEventListener('click', function (e) {
      var b = e.target && e.target.closest ? e.target.closest('button.slip-print') : null;
      if (!b) return;
      e.preventDefault();
      clear(doc);
      if (choose(doc, b.getAttribute('data-slip'))) {
        win.print();
        clear(doc);
      }
    });
    win.addEventListener('afterprint', function () { clear(doc); });
  }

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { choose: choose, clear: clear, attach: attach };
  } else {
    attach(document, window);
  }
})();
