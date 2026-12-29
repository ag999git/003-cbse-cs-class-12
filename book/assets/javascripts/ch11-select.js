/* Chapter 11, "Try a SELECT query" (29 Dec 2026). A SELECT on one table is read here by the rules of Chapter 11, given to
   sql.js (SQLite in the browser, MIT licence, in assets/javascripts/sqljs/), and shown in the form of MySQL's prompt.
   Everything that SQLite would do differently is changed on the way (text without capitals, "/" with four decimals, dates,
   aliases in WHERE ...) or answered with "for this you need MySQL". Compared with MySQL by tools/ch11_select_test.py.
   Level 12 (Chapter 12, "Try a query with groups and joins"): also the five aggregate functions, GROUP BY, HAVING and two tables
   (comma, JOIN ... ON, NATURAL JOIN), with MySQL's rules for the columns beside a group. Compared by tools/ch12_select_test.py. */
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
  var KEYS = { CUSTOMER: ["CustID", "Phone"], PRODUCT: ["PCode"], ORDERS: ["OrderNo"] };      // one column that fixes the whole row
  var AGG = ["COUNT", "SUM", "AVG", "MAX", "MIN"];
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

  function parse(src, level) {
    var tk = tokens(src), p = 0, where = "field list", two = level === 12, scope = [], natural = [], inAgg = false, sawAgg = false;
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
      if (x.t === "word" && LATER.indexOf(x.u) >= 0 && (!two || /^(UNION|LIMIT|LEFT|RIGHT)$/.test(x.u))) { throw need(two || /^(UNION|LIMIT|CROSS|LEFT|RIGHT)$/.test(x.u) ? "The word " + x.u + " is not in your syllabus. This page does not know it; you can try it in MySQL itself." : "The word " + x.u + " comes in Chapter 12. For this query you need MySQL itself."); }
      if ((x.t === "word" && NEED.indexOf(x.u) >= 0) || (x.t === "op" && /^(<=>|&&|\|\||\^|&|\||~|!)$/.test(x.v))) { throw need("This page does not know \u201c" + x.v + "\u201d. It is not needed for Class XII; you can try it in MySQL itself."); }
      var line = src.slice(0, x.s).split("\n").length, near = src.slice(x.s, stop).slice(0, 80);
      throw myError(1064, "42000", "You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '" + near + "' at line " + line);
    }
    function take(v) { if (!op(v)) { syntax(); } p++; }
    function takeWord(w) { if (!word(w)) { syntax(); } p++; }
    function fn(x) { return x.t === "word" && AGG.indexOf(x.u) >= 0 && x.u !== "AVG" && src[x.e] === "("; }      // MySQL reads COUNT( as one sign, but AVG as a name
    function isName(x) { return !(two && fn(x)) && (x.t === "name" || (x.t === "word" && RESERVED.indexOf(x.u) < 0)); }

    // the tables after FROM. Read twice: first only to know the columns, then in its place with all the messages
    function source() {
      if (!isName(peek())) { syntax(); }
      var x = tk[p++], s = { typed: x.v, name: x.v, table: Object.keys(TABLES).filter(function (n) { return n === x.v.toUpperCase(); })[0] };
      if (op(".")) { throw need("Write only the name of the table here: CUSTOMER, PRODUCT or ORDERS."); }
      if (two) {
        if (word("AS")) { p++; if (!isName(peek())) { syntax(); } s.name = tk[p++].v; } else if (isName(peek()) && !/^USING$/.test(peek().u || "")) { s.name = tk[p++].v; }
      }
      scope.push(s);
    }
    function from() {
      scope = []; natural = []; var on = null;
      source();
      if (!two) {
        if (op(",") || word("AS") || isName(peek())) {
          if (op(",") || word("AS") || (tk[p + 1] || {}).u === "JOIN" || p + 1 >= tk.length || word("WHERE", 1) || word("ORDER", 1)) { throw need("One table at a time, without another name for it. Queries on two tables come in Chapter 12, and for them you need MySQL itself."); }
          syntax();
        }
        return null;
      }
      if (op(",")) { p++; source(); }
      else if (word("NATURAL")) {
        p++; if (word("INNER")) { p++; } takeWord("JOIN"); source();
        if (scope[0].table && scope[1].table) { natural = Object.keys(TABLES[scope[0].table]).filter(function (c) { return c in TABLES[scope[1].table]; }); }
      } else if (word("JOIN") || word("INNER") || word("CROSS")) {
        if (!word("JOIN")) { p++; } takeWord("JOIN"); source();
        if (word("ON")) { p++; var w = where; where = "on clause"; on = check(expr()); where = w; }
      }
      if (word("USING")) { throw need("USING is not in your syllabus. Write ON and the join condition, or NATURAL JOIN."); }
      if (op(",") || word("JOIN") || word("NATURAL") || word("INNER") || word("CROSS")) { throw need("Two tables at most: more are not asked in Class XII. For this query you need MySQL itself."); }
      return on;
    }
    function find(name, tab) {        // every place where a column of that name stands
      var hits = [];
      scope.forEach(function (s, i) {
        if (!s.table || (tab && tab.toUpperCase() !== s.name.toUpperCase())) { return; }
        Object.keys(TABLES[s.table]).forEach(function (c) { if (c.toUpperCase() === name.toUpperCase()) { hits.push(field(i, c, name)); } });
      });
      if (!tab && hits.length === 2 && natural.indexOf(hits[0].col) >= 0) { hits.pop(); }
      return hits;
    }
    function field(i, c, head) {
      var ty = TABLES[scope[i].table][c];
      return { k: "col", col: c, head: head, ty: ty.replace("!", ""), scale: 0, nul: !/!/.test(ty), sql: "t" + i + '."' + c + '"', cols: [i + "." + c] };
    }
    function long(key) { return "store." + scope[+key[0]].name + "." + key.slice(2); }
    function wrong(err) { return { k: "bad", err: err, ty: "int", scale: 0, nul: true, sql: "NULL", cols: [] }; }
    function same(a, b) { return a.sql === b.sql; }

    function column() {
      var a = tk[p++], b = null;
      if (op("(")) {
        var f = (a.u || a.v.toUpperCase()), close = a.e === peek().s;
        if (!two) { p--; throw need("The function " + a.v + "( ) is not part of Chapter 11. For this query you need MySQL itself."); }
        if (AGG.indexOf(f) < 0 || a.t !== "word") { throw need("The function " + a.v + "( ) is not in your syllabus. This page knows COUNT, SUM, AVG, MAX and MIN."); }
        if (!close && f !== "AVG") {
          p++; if (op("*") || word("DISTINCT")) { syntax(); }
          expr(); take(")");
          return wrong(new Stop("error", "ERROR 1630 (42000): FUNCTION store." + a.v + " does not exist. Check the 'Function Name Parsing and Resolution' section in the Reference Manual"));
        }
        return aggregate(f);
      }
      if (op(".")) { p++; if (!isName(peek())) { syntax(); } b = tk[p++]; }
      var n = (b || a).v, full = b ? a.v + "." + b.v : a.v, hits = find(n, b && a.v), it;
      if (where === "having clause" && !inAgg) {      // HAVING sees what stands after SELECT and after GROUP BY
        it = !b && items.filter(function (y) { return y.alias && y.alias.toUpperCase() === n.toUpperCase(); })[0];
        if (it) { return Object.assign({}, it.e, { k: "x" }); }
        var seen = hits.filter(function (h) { return items.some(function (y) { return y.star || y.e.k === "col" && same(y.e, h); }) || groups.some(function (g) { return same(g, h); }); });
        if (seen.length < hits.length || hits.length > 1) { hits = seen; }
      }
      if (hits.length === 1) { return hits[0]; }
      if (where === "order clause") {
        it = !b && items.filter(function (y) { return y.e && (y.alias || y.e.col || "").toUpperCase() === n.toUpperCase(); })[0];
        if (it && (!it.e.agg || !inAgg)) { return it.e; }
      }
      if (hits.length > 1) { return wrong(myError(1052, "23000", "Column '" + full + "' in " + where + " is ambiguous")); }
      return wrong(myError(1054, "42S22", "Unknown column '" + full + "' in '" + where + "'"));
    }
    function aggregate(f) {
      p++;
      var e, distinct = false, nested = inAgg, place = where;
      if (f === "COUNT" && op("*")) { p++; e = null; }
      else {
        if (word("DISTINCT")) { distinct = true; p++; }
        inAgg = true; e = expr(); inAgg = nested;
        if (op(",") && distinct && f === "COUNT") { throw need("COUNT(DISTINCT \u2026) with two columns: for this you need MySQL itself."); }
      }
      take(")"); sawAgg = true;
      if (e && firstBad(e)) { return firstBad(e); }
      if (nested || place === "where clause" || place === "on clause") { return wrong(myError(1111, "HY000", "Invalid use of group function")); }
      if (e && /SUM|AVG/.test(f) && (e.ty === "text" || e.ty === "date")) { throw need(f + " needs numbers, such as Price or Qty. MySQL would give a strange result here, not an error."); }
      var r = { k: "x", agg: true, cols: [], sql: f + "(" + (distinct ? "DISTINCT " : "") + (e ? e.sql : "*") + ")", nul: f !== "COUNT", ty: "int", scale: 0 };
      if (f === "MAX" || f === "MIN") { r.ty = e.ty; r.scale = e.scale; }
      if (f === "SUM") { r.scale = e.scale; }
      if (f === "AVG") { r.scale = e.scale + 4; }
      return r;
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
      if (isName(x) || (two && fn(x))) { return column(); }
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
        a = { k: "x", ty: "int", bad: firstBad(a, b), agg: a.agg || b.agg, cols: join(a, b), nul: a.nul || b.nul || o !== "*",
              scale: o === "*" ? a.scale + b.scale : o === "/" ? a.scale + 4 : 0,
              sql: o === "/" ? "(" + a.sql + " * 1.0 / " + b.sql + ")" : "(" + a.sql + " " + o + " " + b.sql + ")" };
      }
      return a;
    }
    function plus() {
      var a = times();
      while (op("+") || op("-")) {
        var o = tk[p++].v, b = times(); arith(a); arith(b);
        a = { k: "x", ty: "int", bad: firstBad(a, b), agg: a.agg || b.agg, cols: join(a, b), nul: a.nul || b.nul, scale: Math.max(a.scale, b.scale), sql: "(" + a.sql + " " + o + " " + b.sql + ")" };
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
      return { k: "x", ty: "int", scale: 0, bad: firstBad.apply(null, list), agg: list.some(function (x) { return x.agg; }), cols: list.reduce(function (c, x) { return c.concat(x.cols || []); }, []),
               nul: list.some(function (x) { return x.nul; }), sql: "(" + sql + ")" };
    }
    function comparison() {
      var a = plus(), b, c, q, not;
      for (;;) {
        var x = peek();
        if (x.t === "op" && /^(=|<>|!=|<|>|<=|>=)$/.test(x.v)) {
          p++; b = plus(); q = pair(a, b); c = [a, b]; a = test(q[0] + " " + (x.v === "!=" ? "<>" : x.v) + " " + q[1], c);
          if (x.v === "=") {
            if (c[0].k === "col" && c[1].k === "col") { a.equal = [[c[0].cols[0], c[1].cols[0]]]; }
            else if (c[0].k === "col" && /^(num|str)$/.test(c[1].k)) { a.equal = [[c[0].cols[0]]]; } else if (c[1].k === "col" && /^(num|str)$/.test(c[0].k)) { a.equal = [[c[1].cols[0]]]; }
          }
          continue;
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
    function andx() { var a = notx(); while (word("AND")) { p++; var b = notx(), eq = (a.equal || []).concat(b.equal || []); a = test(truth(a) + " AND " + truth(b), [a, b]); a.equal = eq; } return a; }
    function expr() { var a = andx(); while (word("OR")) { p++; var b = andx(); a = test(truth(a) + " OR " + truth(b), [a, b]); } return a; }
    function check(e) { var b = firstBad(e); if (b) { bads.push(b); } return e; }

    var bads = [], items = [], groups = [], q = {};
    var at = 0, deep = 0;
    for (; at < tk.length; at++) {
      if (op("(", at)) { deep++; } if (op(")", at)) { deep--; }
      if (!deep && word("FROM", at)) { p = at + 1; try { from(); } catch (e) { if (!(e instanceof Stop)) { throw e; } } break; }
    }
    p = 0; bads = []; sawAgg = false; where = "field list"; inAgg = false;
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
      if (two && isName(peek()) && op(".", 1) && op("*", 2)) { items.push({ star: true, of: tk[p].v }); p += 3; continue; }
      var s = peek().s, e = check(expr()), it = { e: e, head: e.k === "col" ? e.head : e.k === "str" ? e.v : src.slice(s, tk[p - 1].e) };
      if (word("AS")) { p++; if (!isName(peek()) && peek().t !== "str") { syntax(); } it.alias = tk[p++].v; }
      else if (isName(peek()) || peek().t === "str") { it.alias = tk[p++].v; }
      if (it.alias) { it.head = it.alias; }
      items.push(it);
    } while (op(","));
    if (word("FROM")) {
      var kept = bads; bads = []; p++; q.on = from(); var late = bads; bads = kept;
      q.from = true;
    } else if (items[0].star) { if (p < tk.length) { syntax(); } throw myError(1096, "HY000", "No tables used"); }
    if (word("WHERE")) { if (!q.from) { throw need("Name the table first: FROM, then WHERE."); } p++; where = "where clause"; q.where = check(expr()); }
    bads = bads.concat(late || []);
    if (two && word("GROUP")) {
      p++; takeWord("BY"); where = "group statement"; q.group = true;
      do {
        if (groups.length) { p++; }
        var y = peek(), single = peek(1).t === "end" || op(",", 1) || word("HAVING", 1) || word("ORDER", 1), g, named;
        if (y.t === "num" && single) {
          p++; g = items[+y.v - 1]; if (items[0].star) { throw need("Write the name of the column after GROUP BY."); }
          if (!g) { g = wrong(myError(1054, "42S22", "Unknown column '" + y.v + "' in 'group statement'")); } else { named = g.head; g = g.e; }
        } else {
          var it = single && isName(y) && find(y.v).length !== 1 && items.filter(function (z) { return z.e && (z.alias || z.e.col || "").toUpperCase() === y.v.toUpperCase(); })[0], s0 = y.s;
          if (it) { p++; g = it.e; named = it.alias || y.v; } else { g = expr(); named = src.slice(s0, tk[p - 1].e); }
        }
        if (g.agg && !firstBad(g)) { g = wrong(myError(1056, "42000", "Can't group on '" + named + "'")); }
        groups.push(check(g));
        if (word("ASC") || word("DESC")) { syntax(); }
      } while (op(","));
    }
    if (two && word("HAVING")) { p++; where = "having clause"; q.having = check(expr()); }
    var order = [], whole = sawAgg;          // whole: a function after SELECT or HAVING; without GROUP BY the result is then one row
    if (word("ORDER")) {
      p++; takeWord("BY"); where = "order clause";
      do {
        if (order.length) { p++; }
        var x = peek(), alias = isName(x) && !op(".", 1) && !op("(", 1) && items.filter(function (y) { return y.alias && y.alias.toLowerCase() === x.v.toLowerCase(); })[0], o;
        var alone = peek(1).t === "end" || op(",", 1) || word("ASC", 1) || word("DESC", 1);
        if (alias && alone && !(two && firstBad(alias.e))) { p++; o = { e: alias.e }; }
        else if (x.t === "num" && alone && !items[0].star) {
          p++; if (!items[+x.v - 1]) { throw myError(1054, "42S22", "Unknown column '" + x.v + "' in 'order clause'"); } o = { e: items[+x.v - 1].e };
        } else { o = { e: check(expr()), free: true }; }
        if (word("ASC") || word("DESC")) { o.dir = tk[p++].u; }
        order.push(o);
      } while (op(","));
    }
    if (p < tk.length) { syntax(); }
    scope.forEach(function (s) { if (!s.table) { throw myError(1146, "42S02", "Table 'store." + s.typed.toLowerCase() + "' doesn't exist"); } });
    if (scope.length === 2 && scope[0].name.toUpperCase() === scope[1].name.toUpperCase()) { throw myError(1066, "42000", "Not unique table/alias: '" + scope[1].name + "'"); }
    items.forEach(function (it) { if (it.of && !scope.some(function (s) { return s.name.toUpperCase() === it.of.toUpperCase(); })) { throw myError(1051, "42S02", "Unknown table '" + it.of + "'"); } });
    if (bads.length) { throw bads[0].err; }
    // the columns of the result
    var out = [];
    items.forEach(function (it) {
      if (!it.star) { out.push(Object.assign({}, it.e, { head: it.head })); return; }
      if (!it.of) { natural.forEach(function (c) { out.push(field(0, c, c)); }); }
      scope.forEach(function (s, i) {
        if (it.of && s.name.toUpperCase() !== it.of.toUpperCase()) { return; }
        Object.keys(TABLES[s.table]).forEach(function (c) { if (it.of || natural.indexOf(c) < 0) { out.push(field(i, c, c)); } });
      });
    });
    if (two && !q.group && !whole) { order.forEach(function (o, i) { if (o.e.agg) { throw myError(3029, "HY000", "Expression #" + (i + 1) + " of ORDER BY contains aggregate function and applies to the result of a non-aggregated query"); } }); }
    if (two && whole && !q.group) { order = []; }
    if (two && (q.group || whole)) { beside(out, order); }
    if (q.distinct) {
      order.forEach(function (o, i) {
        if (!o.free) { return; }
        if (o.e.agg && !out.some(function (c) { return same(c, o.e); })) { throw need("DISTINCT, groups and this ORDER BY together: for this you need MySQL itself."); }
        var miss = out.some(function (c) { return c.sql === o.e.sql; }) ? [] : o.e.cols.filter(function (c) { return !out.some(function (y) { return y.k === "col" && y.cols[0] === c; }); });
        if (miss.length) { throw myError(3065, "HY000", "Expression #" + (i + 1) + " of ORDER BY clause is not in SELECT list, references column '" + long(miss[0]) + "' which is not in SELECT list; this is incompatible with DISTINCT"); }
      });
    }
    var conds = natural.map(function (c) { return 't0."' + c + '" = t1."' + c + '"'; });
    [q.on, q.where, q.having && !q.group && !sawAgg ? q.having : null].forEach(function (c) { if (c) { conds.push("(" + truth(c) + ")"); } });
    var sql = "SELECT " + (q.distinct ? "DISTINCT " : "") + out.map(function (c, i) { return c.sql + " AS c" + i; }).join(", ") +
      (q.from ? " FROM " + scope.map(function (s, i) { return '"' + s.table + '" AS t' + i; }).join(", ") : "") +
      (conds.length ? " WHERE " + conds.join(" AND ") : "") +
      (groups.length ? " GROUP BY " + groups.map(function (g) { return "(" + g.sql + ")" + (g.ty === "text" ? " COLLATE NOCASE" : ""); }).join(", ") : "") +
      (q.having && (q.group || sawAgg) ? " HAVING " + truth(q.having) : "") +
      (order.length ? " ORDER BY " + order.map(function (o) { return "(" + o.e.sql + ")" + (o.e.ty === "text" ? " COLLATE NOCASE" : "") + (o.dir ? " " + o.dir : ""); }).join(", ") : "");
    return { sql: sql, cols: out, ordered: order.length > 0 };

    // MySQL's rule for a query with groups: every column outside a function must have one value in the whole group
    function beside(out, order) {
      var fixed = {}, pairs = natural.map(function (c) { return ["0." + c, "1." + c]; }), n;
      groups.forEach(function (g) { if (g.k === "col") { fixed[g.cols[0]] = 1; } });
      [q.on, q.where].forEach(function (c) { ((c && c.equal) || []).forEach(function (e) { if (e[1]) { pairs.push(e); } else { fixed[e[0]] = 1; } }); });
      do {
        n = Object.keys(fixed).length;
        pairs.forEach(function (e) { if (fixed[e[0]] || fixed[e[1]]) { fixed[e[0]] = fixed[e[1]] = 1; } });
        scope.forEach(function (s, i) { if (KEYS[s.table].some(function (c) { return fixed[i + "." + c]; })) { Object.keys(TABLES[s.table]).forEach(function (c) { fixed[i + "." + c] = 1; }); } });
      } while (Object.keys(fixed).length > n);
      function look(list, place) {
        list.forEach(function (e, i) {
          if (groups.some(function (g) { return same(g, e); })) { return; }
          var c = e.cols.filter(function (k) { return !fixed[k]; })[0];
          if (!c) { return; }
          if (q.group) { throw myError(1055, "42000", "Expression #" + (i + 1) + " of " + place + " is not in GROUP BY clause and contains nonaggregated column '" + long(c) + "' which is not functionally dependent on columns in GROUP BY clause; this is incompatible with sql_mode=only_full_group_by"); }
          throw myError(1140, "42000", "In aggregated query without GROUP BY, expression #" + (i + 1) + " of " + place + " contains nonaggregated column '" + long(c) + "'; this is incompatible with sql_mode=only_full_group_by");
        });
      }
      look(out, "SELECT list"); look(order.map(function (o) { return o.e; }), "ORDER BY clause");
    }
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

  /* data: {CUSTOMER: [[...], ...], ...}. level: 12 for the queries of Chapter 12. Returns {kind: result | error | wait | need | info, text} */
  function open(SQL, data, level) {
    var db = new SQL.Database();
    Object.keys(TABLES).forEach(function (t) {
      var cs = Object.keys(TABLES[t]);
      db.run('CREATE TABLE "' + t + '" (' + cs.map(function (c) { return '"' + c + '" ' + (/int/.test(TABLES[t][c]) ? "INTEGER" : "TEXT COLLATE NOCASE"); }).join(", ") + ")");
      data[t].forEach(function (r) { db.run('INSERT INTO "' + t + '" VALUES (' + cs.map(function () { return "?"; }).join(",") + ")", r); });
    });
    return function (src) {
      try {
        var q = parse(src, level), r = db.exec(q.sql);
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
