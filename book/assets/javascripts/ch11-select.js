/* Chapter 11, "Try a SELECT query" (29 Dec 2026). A SELECT on one table is read here by the rules of Chapter 11, given to
   sql.js (SQLite in the browser, MIT licence, in assets/javascripts/sqljs/), and shown in the form of MySQL's prompt.
   Everything that SQLite would do differently is changed on the way (text without capitals, "/" with four decimals, dates,
   aliases in WHERE ...) or answered with "for this you need MySQL". Compared with MySQL by tools/ch11_select_test.py. */
(function (root) {
  "use strict";
  var TABLES = {
    CUSTOMER: { CustID: "text!", Name: "text!", Phone: "text!", Email: "text", City: "text" },
    PRODUCT: { PCode: "text!", PName: "text!", Category: "text", Size: "text", Price: "int" },
    ORDERS: { OrderNo: "int!", CustID: "text", PCode: "text!", Qty: "int", ODate: "date" }
  };
  var RESERVED = ("SELECT DISTINCT FROM WHERE AND OR NOT IN BETWEEN LIKE IS NULL ORDER BY ASC DESC AS GROUP HAVING LIMIT JOIN ON " +
    "UNION TABLE INSERT INTO UPDATE DELETE SET VALUES CREATE ALTER DROP DIV MOD XOR INNER LEFT RIGHT NATURAL CROSS CASE WHEN THEN ELSE " +
    "ADD ALL ANY EXISTS KEY PRIMARY UNIQUE FOREIGN REFERENCES INT FLOAT CHAR VARCHAR TRUE FALSE USE SHOW DESCRIBE").split(" ");
  var LATER = ["GROUP", "HAVING", "LIMIT", "JOIN", "INNER", "LEFT", "RIGHT", "NATURAL", "CROSS", "UNION"];
  var NEED = ["DIV", "MOD", "XOR", "CASE", "EXISTS", "TRUE", "FALSE", "ALL", "ANY"];

  function Stop(kind, text) { this.kind = kind; this.text = text; }
  function need(what) { return new Stop("need", what); }
  function myError(n, state, text) { return new Stop("error", "ERROR " + n + " (" + state + "): " + text); }

  function tokens(s) {
    var out = [], i = 0, m;
    while (i < s.length) {
      var c = s[i], rest = s.slice(i);
      if (/\s/.test(c)) { i++; continue; }
      if ((m = /^--(\s[^\n]*|$)/.exec(rest)) || (m = /^#[^\n]*/.exec(rest))) { i += m[0].length; continue; }
      if (c === "'" || c === '"' || c === "`") {
        var j = i + 1, v = "", closed = false;
        while (j < s.length) {
          if (s[j] === "\\" && c !== "`" && j + 1 < s.length) { v += /[%_]/.test(s[j + 1]) ? "\\" + s[j + 1] : s[j + 1]; j += 2; continue; }
          if (s[j] === c) { if (s[j + 1] === c) { v += c; j += 2; continue; } closed = true; j++; break; }
          v += s[j++];
        }
        if (!closed) { throw new Stop("wait", c); }
        out.push({ t: c === "`" ? "name" : "str", v: v, s: i, e: j }); i = j; continue;
      }
      if ((m = /^(\d+\.\d*|\.\d+|\d+)(?![A-Za-z_])/.exec(rest))) { out.push({ t: "num", v: m[0], s: i, e: i + m[0].length }); i += m[0].length; continue; }
      if ((m = /^[A-Za-z_0-9$]+/.exec(rest))) { out.push({ t: "word", v: m[0], u: m[0].toUpperCase(), s: i, e: i + m[0].length }); i += m[0].length; continue; }
      m = /^(<=>|=>|=<|==|<>|!=|<=|>=|&&|\|\||[\s\S])/.exec(rest);
      out.push({ t: "op", v: m[0], s: i, e: i + m[0].length }); i += m[0].length;
    }
    return out;
  }

  function parse(src) {
    var tk = tokens(src), p = 0, table = null, cols = {}, where = "field list";
    var end = tk.findIndex(function (x) { return x.t === "op" && x.v === ";"; });
    if (!tk.length) { throw new Stop("info", "Type a query first."); }
    if (end < 0) { throw new Stop("wait", "-"); }
    if (end === 0) { throw myError(1065, "42000", "Query was empty"); }
    if (tk.length > end + 1) { throw need("Write one query at a time: this page stops at the first semicolon."); }
    var stop = tk[end].s;
    tk = tk.slice(0, end);
    function peek(k) { return tk[p + (k || 0)] || { t: "end", v: "", u: "", s: stop, e: stop }; }
    function word(w, k) { var x = peek(k); return x.t === "word" && x.u === w; }
    function op(v, k) { var x = peek(k); return x.t === "op" && x.v === v; }
    function syntax() {
      var x = peek();
      if (x.t === "word" && LATER.indexOf(x.u) >= 0) { throw need(/^(UNION|LIMIT|CROSS|LEFT|RIGHT)$/.test(x.u) ? "The word " + x.u + " is not in your syllabus. This page does not know it; you can try it in MySQL itself." : "The word " + x.u + " comes in Chapter 12. For this query you need MySQL itself."); }
      if ((x.t === "word" && NEED.indexOf(x.u) >= 0) || (x.t === "op" && /^(<=>|&&|\|\||\^|&|\||~|!)$/.test(x.v))) { throw need("This page does not know \u201c" + x.v + "\u201d. It is not needed for Class XII; you can try it in MySQL itself."); }
      var line = src.slice(0, x.s).split("\n").length, near = src.slice(x.s, stop).slice(0, 80);
      throw myError(1064, "42000", "You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '" + near + "' at line " + line);
    }
    function take(v) { if (!op(v)) { syntax(); } p++; }
    function takeWord(w) { if (!word(w)) { syntax(); } p++; }
    function isName(x) { return x.t === "name" || (x.t === "word" && RESERVED.indexOf(x.u) < 0); }

    // first pass: the table, so that the columns after SELECT can be looked up
    var depth = 0;
    for (var i = 0; i < tk.length; i++) {
      if (tk[i].t === "op" && tk[i].v === "(") { depth++; }
      if (tk[i].t === "op" && tk[i].v === ")") { depth--; }
      if (depth === 0 && tk[i].t === "word" && tk[i].u === "FROM") { if (tk[i + 1] && isName(tk[i + 1])) { table = tk[i + 1].v; } break; }
    }
    var known = table && Object.keys(TABLES).filter(function (t) { return t === table.toUpperCase(); })[0];

    function column() {
      var a = tk[p++], b = null;
      if (op("(")) { p--; throw need("The function " + a.v + "( ) is not part of Chapter 11. For this query you need MySQL itself."); }
      if (op(".")) { p++; if (!isName(peek())) { syntax(); } b = tk[p++]; }
      var n = (b || a).v, full = b ? a.v + "." + b.v : a.v;
      if (known && (!b || a.v.toUpperCase() === known)) {
        for (var c in TABLES[known]) {
          if (c.toLowerCase() === n.toLowerCase()) {
            var ty = TABLES[known][c];
            return { k: "col", col: c, head: n, ty: ty.replace("!", ""), scale: 0, nul: !/!/.test(ty), sql: '"' + c + '"', cols: [c] };
          }
        }
      }
      return { k: "bad", name: full, where: where, ty: "int", scale: 0, nul: true, sql: "NULL", cols: [] };
    }
    function join(a, b) { return (a.cols || []).concat(b.cols || []); }
    function firstBad() { for (var i = 0; i < arguments.length; i++) { if (arguments[i].k === "bad") { return arguments[i]; } if (arguments[i].bad) { return arguments[i].bad; } } return null; }
    function primary() {
      var x = peek(), r;
      if (op("(")) {
        p++;
        if (word("SELECT")) { throw need("A query inside a query is not part of Class XII. For this you need MySQL itself."); }
        r = expr(); take(")");
        return Object.assign({}, r, { sql: "(" + r.sql + ")", k: r.k === "bad" ? "bad" : "x" });
      }
      if (op("-") || op("+")) { p++; r = arith(primary()); return Object.assign({}, r, { sql: (x.v === "-" ? "(-" : "(+") + r.sql + ")", k: r.k === "bad" ? "bad" : "x" }); }
      if (x.t === "num") { p++; var d = (x.v.split(".")[1] || "").length; return { k: "num", ty: "int", scale: d, dec: x.v.indexOf(".") >= 0, nul: false, sql: x.v.replace(/^\./, "0."), cols: [] }; }
      if (x.t === "str") { p++; return { k: "str", ty: "text", nul: false, v: x.v, sql: quote(x.v), cols: [] }; }
      if (word("NULL")) { p++; return { k: "null", ty: "null", scale: 0, nul: true, sql: "NULL", cols: [] }; }
      if (isName(x)) { return column(); }
      syntax();
    }
    function quote(v) { return "'" + v.replace(/'/g, "''") + "'"; }
    function arith(a) {
      if (a.ty === "text" || a.ty === "date") { throw need("Calculating with a text or a date gives strange results. Calculate only with numbers: Price, Qty."); }
      return a;
    }
    function times() {
      var a = primary();
      while (op("*") || op("/") || op("%")) {
        var o = tk[p++].v, b = primary(); arith(a); arith(b);
        if (o === "%" && (a.scale || b.scale)) { throw need("This page works out % only for whole numbers."); }
        a = { k: "x", ty: "int", bad: firstBad(a, b), cols: join(a, b), nul: a.nul || b.nul || o !== "*",
              scale: o === "*" ? a.scale + b.scale : o === "/" ? a.scale + 4 : 0,
              sql: o === "/" ? "(" + a.sql + " * 1.0 / " + b.sql + ")" : "(" + a.sql + " " + o + " " + b.sql + ")" };
      }
      return a;
    }
    function plus() {
      var a = times();
      while (op("+") || op("-")) {
        var o = tk[p++].v, b = times(); arith(a); arith(b);
        a = { k: "x", ty: "int", bad: firstBad(a, b), cols: join(a, b), nul: a.nul || b.nul, scale: Math.max(a.scale, b.scale), sql: "(" + a.sql + " " + o + " " + b.sql + ")" };
      }
      return a;
    }
    function date(v) {
      var m = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(v), d = m && new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
      if (!m || d.getUTCMonth() !== +m[2] - 1 || d.getUTCDate() !== +m[3]) {
        throw myError(1525, "HY000", "Incorrect DATE value: '" + v + "'");
      }
      return d.toISOString().slice(0, 10);
    }
    function pair(a, b) {            // the two sides of a comparison, made comparable as MySQL does it
      if (a.ty === "date" && b.k === "str") { return [a.sql, quote(date(b.v))]; }
      if (b.ty === "date" && a.k === "str") { return [quote(date(a.v)), b.sql]; }
      if ((a.ty === "date") !== (b.ty === "date") && a.ty !== "null" && b.ty !== "null") { throw need("Compare a date with a date in quotes: '2026-11-05'."); }
      if (a.ty === "int" && b.ty === "text") { return [a.sql, "CAST(" + b.sql + " AS REAL)"]; }
      if (a.ty === "text" && b.ty === "int") { return ["CAST(" + a.sql + " AS REAL)", b.sql]; }
      if (a.ty === "text" && b.ty === "text") { return [a.sql + " COLLATE NOCASE", b.sql]; }
      return [a.sql, b.sql];
    }
    function test(sql, list) {
      return { k: "x", ty: "int", scale: 0, bad: firstBad.apply(null, list), cols: list.reduce(function (c, x) { return c.concat(x.cols || []); }, []),
               nul: list.some(function (x) { return x.nul; }), sql: "(" + sql + ")" };
    }
    function comparison() {
      var a = plus(), b, c, q, not;
      for (;;) {
        var x = peek();
        if (x.t === "op" && /^(=|<>|!=|<|>|<=|>=)$/.test(x.v)) {
          p++; b = plus(); q = pair(a, b); a = test(q[0] + " " + (x.v === "!=" ? "<>" : x.v) + " " + q[1], [a, b]); continue;
        }
        if (word("IS")) {
          p++; not = word("NOT"); if (not) { p++; }
          if (word("TRUE") || word("FALSE")) { syntax(); }
          takeWord("NULL"); a = test(a.sql + " IS " + (not ? "NOT " : "") + "NULL", [a]); a.nul = false; continue;
        }
        not = word("NOT") && (word("IN", 1) || word("BETWEEN", 1) || word("LIKE", 1));
        if (word("NOT") && !not) { p++; syntax(); }
        if (not) { p++; }
        var N = not ? "NOT " : "";
        if (word("IN")) {
          p++; take("(");
          if (word("SELECT")) { throw need("A query inside a query is not part of Class XII."); }
          var list = [expr()]; while (op(",")) { p++; list.push(expr()); }
          take(")");
          var all = [a].concat(list), or = list.map(function (y) { q = pair(a, y); return "(" + q[0] + " = " + q[1] + ")"; }).join(" OR ");
          a = test((not ? "NOT (" : "(") + or + ")", all); continue;
        }
        if (word("BETWEEN")) {
          p++; b = plus(); takeWord("AND"); c = plus();
          var lo = pair(a, b), hi = pair(a, c);
          a = test((not ? "NOT (" : "(") + lo[0] + " >= " + lo[1] + " AND " + hi[0] + " <= " + hi[1] + ")", [a, b, c]); continue;
        }
        if (word("LIKE")) {
          p++; b = primary();
          a = test(a.sql + " " + N + "LIKE " + b.sql + " ESCAPE '\\'", [a, b]); continue;
        }
        return a;
      }
    }
    function notx() { if (word("NOT")) { p++; var a = notx(); return test("NOT " + truth(a), [a]); } return comparison(); }
    function truth(a) { return a.ty === "text" || a.ty === "date" ? "CAST(" + a.sql + " AS REAL)" : a.sql; }
    function andx() { var a = notx(); while (word("AND")) { p++; var b = notx(); a = test(truth(a) + " AND " + truth(b), [a, b]); } return a; }
    function expr() { var a = andx(); while (word("OR")) { p++; var b = andx(); a = test(truth(a) + " OR " + truth(b), [a, b]); } return a; }
    function check(e) { var b = firstBad(e); if (b) { bads.push(b); } return e; }

    var bads = [], items = [], q = {};
    var first = peek();
    if (!word("SELECT")) {
      if (first.t === "word" && /^(INSERT|UPDATE|DELETE|CREATE|ALTER|DROP)$/.test(first.u)) { throw need("This page only shows data: it knows SELECT. " + first.u + " changes something, and for that you need MySQL itself."); }
      if (first.t === "word" && /^(SHOW|DESCRIBE|DESC|USE|SOURCE|EXIT)$/.test(first.u)) { throw need("This page knows only SELECT. The three tables are above the box, and the database is chosen already."); }
      syntax();
    }
    p++;
    if (word("DISTINCT")) { q.distinct = true; p++; }
    do {
      if (items.length) { p++; }
      if (op("*") && !items.length) { p++; items.push({ star: true }); continue; }
      var s = peek().s, e = check(expr()), it = { e: e, head: e.k === "col" ? e.head : e.k === "str" ? e.v : src.slice(s, tk[p - 1].e) };
      if (word("AS")) { p++; if (!isName(peek()) && peek().t !== "str") { syntax(); } it.alias = tk[p++].v; }
      else if (isName(peek()) || peek().t === "str") { it.alias = tk[p++].v; }
      if (it.alias) { it.head = it.alias; }
      items.push(it);
    } while (op(","));
    if (word("FROM")) {
      p++; if (!isName(peek())) { syntax(); } p++;
      if (op(".")) { throw need("Write only the name of the table here: CUSTOMER, PRODUCT or ORDERS."); }
      if (op(",") || word("AS") || isName(peek())) {
        if (op(",") || word("AS") || (tk[p + 1] || {}).u === "JOIN" || p + 1 >= tk.length || word("WHERE", 1) || word("ORDER", 1)) { throw need("One table at a time, without another name for it. Queries on two tables come in Chapter 12, and for them you need MySQL itself."); }
        syntax();
      }
      q.from = true;
    } else if (items[0].star) { if (p < tk.length) { syntax(); } throw myError(1096, "HY000", "No tables used"); }
    if (word("WHERE")) { if (!q.from) { throw need("Name the table first: FROM, then WHERE."); } p++; where = "where clause"; q.where = check(expr()); }
    var order = [];
    if (word("ORDER")) {
      p++; takeWord("BY"); where = "order clause";
      do {
        if (order.length) { p++; }
        var x = peek(), alias = isName(x) && !op(".", 1) && !op("(", 1) && items.filter(function (y) { return y.alias && y.alias.toLowerCase() === x.v.toLowerCase(); })[0], o;
        var alone = peek(1).t === "end" || op(",", 1) || word("ASC", 1) || word("DESC", 1);
        if (alias && alone) { p++; o = { e: alias.e }; }
        else if (x.t === "num" && alone && !items[0].star) {
          p++; if (!items[+x.v - 1]) { throw myError(1054, "42S22", "Unknown column '" + x.v + "' in 'order clause'"); } o = { e: items[+x.v - 1].e };
        } else { o = { e: check(expr()), free: true }; }
        if (word("ASC") || word("DESC")) { o.dir = tk[p++].u; }
        order.push(o);
      } while (op(","));
    }
    if (p < tk.length) { syntax(); }
    if (q.from && !known) { throw myError(1146, "42S02", "Table 'store." + table.toLowerCase() + "' doesn't exist"); }
    if (bads.length) { throw myError(1054, "42S22", "Unknown column '" + bads[0].name + "' in '" + bads[0].where + "'"); }
    // the columns of the result
    var out = [];
    items.forEach(function (it) {
      if (it.star) { Object.keys(TABLES[known]).forEach(function (c) { var ty = TABLES[known][c]; out.push({ head: c, sql: '"' + c + '"', ty: ty.replace("!", ""), scale: 0, nul: !/!/.test(ty), cols: [c], k: "col" }); }); }
      else { out.push(Object.assign({}, it.e, { head: it.head })); }
    });
    if (q.distinct) {
      order.forEach(function (o, i) {
        if (!o.free) { return; }
        var miss = out.some(function (c) { return c.sql === o.e.sql; }) ? [] : o.e.cols.filter(function (c) { return !out.some(function (y) { return y.k === "col" && y.cols[0] === c; }); });
        if (miss.length) { throw myError(3065, "HY000", "Expression #" + (i + 1) + " of ORDER BY clause is not in SELECT list, references column 'store." + table + "." + miss[0] + "' which is not in SELECT list; this is incompatible with DISTINCT"); }
      });
    }
    var sql = "SELECT " + (q.distinct ? "DISTINCT " : "") + out.map(function (c, i) { return c.sql + " AS c" + i; }).join(", ") + (q.from ? ' FROM "' + known + '"' : "") +
      (q.where ? " WHERE " + truth(q.where) : "") +
      (order.length ? " ORDER BY " + order.map(function (o) { return "(" + o.e.sql + ")" + (o.e.ty === "text" ? " COLLATE NOCASE" : "") + (o.dir ? " " + o.dir : ""); }).join(", ") : "");
    return { sql: sql, cols: out, ordered: order.length > 0 };
  }

  function show(cols, rows) {
    if (!rows.length) { return "Empty set"; }
    var cells = rows.map(function (r) {
      return r.map(function (v, i) { var c = cols[i]; return v === null ? "NULL" : c.ty === "int" && (c.scale || c.dec) ? (+(+v).toPrecision(14)).toFixed(c.scale) : String(v); });
    });
    var w = cols.map(function (c, i) { return Math.max(c.head.length, c.nul ? 4 : 0, Math.max.apply(null, cells.map(function (r) { return r[i].length; }))); });
    var line = "+" + w.map(function (n) { return "-".repeat(n + 2); }).join("+") + "+";
    function row(r, right) { return "|" + r.map(function (v, i) { return " " + (right && (cols[i].ty === "int") ? v.padStart(w[i]) : v.padEnd(w[i])) + " "; }).join("|") + "|"; }
    return [line, row(cols.map(function (c) { return c.head; })), line].concat(cells.map(function (r) { return row(r, true); }), [line, rows.length + (rows.length === 1 ? " row" : " rows") + " in set"]).join("\n");
  }

  /* data: {CUSTOMER: [[...], ...], ...}. Returns {kind: result | error | wait | need | info, text} */
  function open(SQL, data) {
    var db = new SQL.Database();
    Object.keys(TABLES).forEach(function (t) {
      var cs = Object.keys(TABLES[t]);
      db.run('CREATE TABLE "' + t + '" (' + cs.map(function (c) { return '"' + c + '" ' + (/int/.test(TABLES[t][c]) ? "INTEGER" : "TEXT COLLATE NOCASE"); }).join(", ") + ")");
      data[t].forEach(function (r) { db.run('INSERT INTO "' + t + '" VALUES (' + cs.map(function () { return "?"; }).join(",") + ")", r); });
    });
    return function (src) {
      try {
        var q = parse(src), r = db.exec(q.sql);
        return { kind: "result", ordered: q.ordered, text: show(q.cols, r.length ? r[0].values : []) };
      } catch (e) {
        if (e instanceof Stop) { return { kind: e.kind, text: e.text }; }
        return { kind: "need", text: "This page cannot work out that query. Please try it in MySQL itself." };
      }
    };
  }
  root.Ch11Select = { open: open };
  if (typeof module !== "undefined") { module.exports = root.Ch11Select; }
})(typeof window !== "undefined" ? window : globalThis);
