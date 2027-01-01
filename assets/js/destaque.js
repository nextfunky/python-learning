// Realce de sintaxe mínimo, sem dependências. Expõe window.destacar(texto, linguagem) -> HTML.
(function () {
  var CHAVES = "False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield match case".split(" ");
  var EMBUTIDAS = "abs all any bool bytes callable chr dict dir divmod enumerate eval exec filter float format frozendict frozenset getattr hasattr hash help id input int isinstance issubclass iter len list map max min next object open ord pow print property range repr reversed round set setattr slice sorted staticmethod classmethod str sum super tuple type vars zip self cls".split(" ");
  var PY = /(#[^\n]*)|((?:\b[rbfutRBFUT]{1,2})?(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|(@[\w.]+)|(\b(?:0[xXbBoO][\da-fA-F_]+|\d[\d_]*(?:\.\d+)?(?:[eE][+-]?\d+)?)\b)|([^\W\d]\w*)/gu;
  var SQL = /(--[^\n]*)|('(?:''|[^'])*')|(\b\d+(?:\.\d+)?\b)|(\b(?:select|from|where|insert|into|values|update|set|delete|create|table|primary|foreign|key|references|not|null|unique|join|left|right|inner|outer|on|order|by|group|having|limit|and|or|as|in|like|integer|text|real|begin|commit|rollback|drop|alter|index|default|check|distinct|count|sum|avg|min|max|asc|desc)\b)/gi;

  function esc(t) { return t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  // Embrulha cada linha separadamente: assim um texto de várias linhas pode ser fatiado sem quebrar tags.
  function marca(cls, t) { return t.split("\n").map(function (l) { return l ? '<span class="' + cls + '">' + esc(l) + "</span>" : ""; }).join("\n"); }

  function python(t) {
    var saida = "", pos = 0, m, anterior = "";
    PY.lastIndex = 0;
    while ((m = PY.exec(t))) {
      saida += esc(t.slice(pos, m.index));
      pos = PY.lastIndex;
      var v = m[0], cls = null;
      if (m[1]) cls = "c"; else if (m[2]) cls = "s"; else if (m[3]) cls = "f"; else if (m[4]) cls = "n";
      else if (t[m.index - 1] === ".") cls = t[pos] === "(" ? "f" : null;
      else if (v === "match" || v === "case") cls = /^\s*$/.test(t.slice(t.lastIndexOf("\n", m.index - 1) + 1, m.index)) && /^[ (\[{"'\w].*:\s*(#.*)?$/.test(t.slice(pos).split("\n")[0]) ? "k" : null;
      else if (CHAVES.indexOf(v) >= 0) cls = "k";
      else if (anterior === "def" || anterior === "class") cls = "f";
      else if (EMBUTIDAS.indexOf(v) >= 0) cls = "b";
      else if (t[pos] === "(") cls = "f";
      saida += cls ? marca(cls, v) : esc(v);
      anterior = v;
    }
    return saida + esc(t.slice(pos));
  }
  function repl(t) {
    return t.split("\n").map(function (l) {
      var m = /^(>>> ?|\.\.\. ?)(.*)$/.exec(l);
      return m ? '<span class="p">' + esc(m[1]) + "</span>" + python(m[2]) : esc(l);
    }).join("\n");
  }
  function sql(t) {
    var saida = "", pos = 0, m; SQL.lastIndex = 0;
    while ((m = SQL.exec(t))) { saida += esc(t.slice(pos, m.index)) + marca(m[1] ? "c" : m[2] ? "s" : m[3] ? "n" : "k", m[0]); pos = SQL.lastIndex; }
    return saida + esc(t.slice(pos));
  }
  function terminal(t) { return t.split("\n").map(function (l) { return /^\s*#/.test(l) ? marca("c", l) : esc(l); }).join("\n"); }
  function sessao(t) { return t.split("\n").map(function (l) { return l.startsWith("> ") ? '<span class="p">&gt; </span>' + marca("k", l.slice(2)) : esc(l); }).join("\n"); }
  window.destacar = function (t, lang) {
    return lang === "python" ? python(t) : lang === "repl" ? repl(t) : lang === "sql" ? sql(t) : lang === "terminal" ? terminal(t) : lang === "sessao" ? sessao(t) : esc(t);
  };
})();
