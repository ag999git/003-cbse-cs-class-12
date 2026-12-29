/* Chapter 11 "See it" (29 Dec 2026): a word in CHAR(10) and VARCHAR(10) (page 11.2); the pattern tester for LIKE (page 11.8). */
(function (root) {
  "use strict";
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }

  function charPage(box) {
    var n = +box.dataset.n;
    box.textContent = "";
    var label = el("label", "", "Your word: "), inp = el("input");
    inp.value = "Pune"; inp.maxLength = 30; inp.setAttribute("autocomplete", "off");
    label.appendChild(inp); box.appendChild(label);
    var out = el("div"); out.setAttribute("aria-live", "polite"); box.appendChild(out);
    function draw() {
      var raw = Array.from(inp.value).slice(0, n), w = Array.from(inp.value.replace(/ +$/, ""));   /* VARCHAR keeps the spaces at the end, CHAR does not count them */
      out.textContent = "";
      if (w.length > n) {
        out.appendChild(el("p", "c11say", "Your word has " + w.length + " characters. Both types refuse it. MySQL says:"));
        out.appendChild(el("pre", "c11out error", "ERROR 1406 (22001): Data too long for column 'City' at row 1"));
        return;
      }
      [["CHAR(" + n + ")", n], ["VARCHAR(" + n + ")", raw.length]].forEach(function (t) {
        out.appendChild(el("p", "c11say", t[0] + ": " + t[1] + (t[1] === 1 ? " place" : " places") + (t[0].charAt(0) === "C" && t[1] > w.length ? ", " + w.length + " for your word and " + (n - w.length) + " filled with spaces" : "")));
        var row = el("div", "c11cells");
        for (var i = 0; i < t[1]; i++) { row.appendChild(el("span", "c11cell" + (i < w.length ? "" : " pad"), i < w.length ? (w[i] === " " ? "\u2423" : w[i]) : "\u2423")); }
        out.appendChild(row);
      });
      out.appendChild(el("p", "c11say", "\u2423 stands for a space."));
    }
    inp.addEventListener("input", draw); draw();
  }

  /* the pieces of the text that each sign of the pattern stands for, or null when the text does not fit */
  function fit(pattern, text) {
    var p = Array.from(pattern), t = Array.from(text), parts = [];
    for (var i = 0; i < p.length; i++) {
      if (p[i] === "\\" && i + 1 < p.length) { parts.push({ c: p[++i] }); }
      else if (p[i] === "%") { parts.push({ w: "%" }); } else if (p[i] === "_") { parts.push({ w: "_" }); } else { parts.push({ c: p[i] }); }
    }
    var seen = {};
    function go(a, b) {
      if (a === parts.length) { return b === t.length ? [] : null; }
      var key = a + "," + b; if (seen[key]) { return null; }
      var x = parts[a], r;
      if (x.w === "%") { for (var e = b; e <= t.length; e++) { r = go(a + 1, e); if (r) { return [{ s: "%", v: t.slice(b, e).join("") }].concat(r); } } }
      else if (b < t.length && (x.w === "_" || x.c.toLowerCase() === t[b].toLowerCase())) { r = go(a + 1, b + 1); if (r) { return [{ s: x.w || "", v: t[b] }].concat(r); } }
      seen[key] = true; return null;
    }
    return go(0, 0);
  }

  function likePage(box) {
    var data = JSON.parse(document.getElementById("c11-names").textContent), sel = el("select"), inp = el("input"), out = el("div");
    box.textContent = "";
    Object.keys(data).forEach(function (k) { var o = el("option", "", k); o.value = k; sel.appendChild(o); });
    sel.setAttribute("aria-label", "Column"); inp.setAttribute("aria-label", "Pattern"); inp.setAttribute("autocomplete", "off");
    inp.value = "P%"; inp.maxLength = 30; out.setAttribute("aria-live", "polite");
    var line = el("div"); line.appendChild(sel); line.appendChild(document.createTextNode(" LIKE '")); line.appendChild(inp); line.appendChild(document.createTextNode("'"));
    box.appendChild(line);
    var ex = el("div");
    ["P%", "%Jeans", "%t%", "_o%", "%L", "____"].forEach(function (e) { var b = el("button", "light", e); b.type = "button"; b.addEventListener("click", function () { inp.value = e; draw(); }); ex.appendChild(b); });
    box.appendChild(ex); box.appendChild(out);
    function draw() {
      out.textContent = ""; var n = 0, all = el("div");
      data[sel.value].forEach(function (v) {
        var r = v === null ? null : fit(inp.value, v), d = el("span", "c11name" + (r ? " on" : ""));
        if (r) {
          n++;
          var lit = "";
          var put = function (s, x) { var q = el("span", "c11piece", x === "" ? "\u00a0" : x.replace(/ /g, "\u00a0")); q.appendChild(el("small", "", s || "\u00a0")); d.appendChild(q); };
          r.forEach(function (x) { if (x.s) { if (lit) { put("", lit); lit = ""; } put(x.s, x.v); } else { lit += x.v; } });
          if (lit) { put("", lit); }
          if (!r.length) { d.textContent = "(empty)"; }
        } else { d.textContent = v === null ? "NULL" : v; }
        all.appendChild(d);
      });
      out.appendChild(el("p", "c11say", n === 0 ? "No name fits: MySQL would say Empty set." : n + (n === 1 ? " fits." : " fit.") + " Under the line you see the sign that stands for this part of the name."));
      out.appendChild(all);
    }
    sel.addEventListener("change", draw); inp.addEventListener("input", draw); draw();
  }
  if (typeof module !== "undefined") { module.exports = { fit: fit }; return; }
  document.addEventListener("DOMContentLoaded", function () {
    var a = document.getElementById("c11-char"), b = document.getElementById("c11-like");
    if (a) { charPage(a); } if (b) { likePage(b); }
  });
})(this);
