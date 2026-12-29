/* Chapter 11 "Try a SELECT query" (29 Dec 2026): the box, the examples and the answer. The work is done by ch11-select.js.
   Also used by Chapter 12: data-level="12" and data-start (the first query in the box). */
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  var box = document.getElementById("c11-try"); if (!box) { return; }
  var data = JSON.parse(document.getElementById("c11-store").textContent), base = box.dataset.base;
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }
  box.textContent = "";
  var ta = el("textarea"), run = el("button", "", "Run (Ctrl+Enter)"), clear = el("button", "light", "Clear"), say = el("p", "c11say", "Loading \u2026"), out = el("pre", "c11out");
  ta.value = box.dataset.start || "SELECT PName, Price FROM PRODUCT\nWHERE Price < 700;"; ta.spellcheck = false; ta.setAttribute("aria-label", "Your query"); ta.setAttribute("autocapitalize", "off"); ta.setAttribute("autocomplete", "off");
  run.type = clear.type = "button"; run.disabled = true; out.hidden = true; say.setAttribute("aria-live", "polite"); out.tabIndex = 0;
  [ta, run, clear, say, out].forEach(function (x) { box.appendChild(x); });
  var ask = null;
  function go() {
    if (!ask) { return; }
    var r = ask(ta.value), t = r.text;
    out.hidden = false; out.className = "c11out" + (r.kind === "error" ? " error" : "");
    if (r.kind === "result") { say.textContent = t === "Empty set" ? "No row fits. This is not an error." : "The result, as MySQL shows it:"; out.textContent = t; }
    else if (r.kind === "error") { say.textContent = "MySQL would answer with this error:"; out.textContent = t; }
    else if (r.kind === "wait") {
      out.textContent = t === "-" ? "    ->" : "    " + t + ">";
      say.textContent = t === "-" ? "The semicolon at the end is missing. MySQL would show this sign and wait for the rest:" : "A quote is open. MySQL would show this sign and wait for the closing " + t + " :";
    } else { out.hidden = true; say.textContent = t; }
  }
  run.addEventListener("click", go);
  clear.addEventListener("click", function () { ta.value = ""; out.hidden = true; say.textContent = "Type a query. End it with a semicolon."; ta.focus(); });
  ta.addEventListener("keydown", function (e) { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); go(); } });
  Array.prototype.forEach.call(document.querySelectorAll("button.c11use"), function (b) {
    b.addEventListener("click", function () { ta.value = b.dataset.q; go(); box.scrollIntoView({ block: "center" }); });
  });
  initSqlJs({ locateFile: function (f) { return base + "sqljs/" + f; } }).then(function (SQL) {
    ask = window.Ch11Select.open(SQL, data, +box.dataset.level || 11); run.disabled = false; say.textContent = "Ready. Press Run."; if (/[?&]run/.test(location.search)) { go(); }
  }).catch(function () { say.textContent = "The page could not load its database program. Check the internet connection and load the page again."; });
});
