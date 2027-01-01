// Monta a interface em volta do <article>: topo, menu, sumário, busca, progresso e código.
(function () {
  "use strict";
  var raiz = document.documentElement, pagina = raiz.dataset.pagina;
  var base = "../".repeat(pagina.split("/").length - 1);
  var DOC = window.DOC;
  var main = document.querySelector("main"), artigo = document.querySelector("article");

  function el(html) { var t = document.createElement("template"); t.innerHTML = html.trim(); return t.content.firstElementChild; }
  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function ler(ch, padrao) { try { var v = localStorage.getItem(ch); return v === null ? padrao : JSON.parse(v); } catch (e) { return padrao; } }
  function gravar(ch, v) { try { localStorage.setItem(ch, JSON.stringify(v)); return true; } catch (e) { return false; } }

  // ---- Mapa do site
  var ordem = [];
  DOC.modulos.forEach(function (m) {
    m.capitulos.forEach(function (c) {
      if (!c.arquivo) return;
      c.url = "modulos/" + m.pasta + "/" + c.arquivo; c.modulo = m; ordem.push(c);
    });
  });
  var indice = ordem.findIndex(function (c) { return c.url === pagina; }), atual = ordem[indice];
  var feitos = ler("pld-feitos", []);
  // Capítulos do módulo 1 que mudaram de posição: mantém as marcações feitas com o nome antigo.
  var RENOMEADOS = {"06-instalar-python": "02-instalar-python", "07-vscode": "03-vscode", "09-hello-world": "04-hello-world", "08-interpretador-e-terminal": "05-interpretador-e-terminal", "02-como-o-computador-executa": "06-como-o-computador-executa", "03-algoritmos-e-logica": "07-algoritmos-e-logica", "04-compiladas-e-interpretadas": "08-compiladas-e-interpretadas", "05-o-que-e-python": "09-o-que-e-python"};
  feitos = feitos.map(function (u) {
    return u.replace(/^(modulos\/01-introducao\/)(.+)\.html$/, function (t, pasta, nome) { return RENOMEADOS[nome] ? pasta + RENOMEADOS[nome] + ".html" : t; });
  });
  if (feitos.length) gravar("pld-feitos", feitos);
  // Exercícios resolvidos, identificados por "página#id do título", e último capítulo aberto.
  var resolvidos = ler("pld-exercicios", []);
  if (atual) gravar("pld-ultimo", atual.url);
  // Relê antes de gravar, para não apagar o que foi marcado em outra aba.
  function alternar(chave, memoria, item, marcar) {
    var lista = ler(chave, memoria).filter(function (x) { return x !== item; });
    return marcar ? lista.concat(item) : lista;
  }
  function feito(c) { return feitos.indexOf(c.url) >= 0; }
  function prontos(m) { return m.capitulos.filter(function (c) { return c.arquivo; }); }

  // ---- Topo
  var links = [["trilha.html", "Trilha de estudos"], ["projetos.html", "Projetos"], ["glossario.html", "Glossário"], ["referencias.html", "Referências"]];
  var topo = el('<header class="topo"><button class="botao-topo" type="button" id="abre-menu" aria-label="Mostrar ou ocultar o menu de capítulos" aria-expanded="true">☰</button>' +
    '<a class="marca" href="' + base + 'index.html" aria-label="Python Learning, página inicial"><svg viewBox="0 0 26 26" aria-hidden="true"><path d="M4 4h18M9 10h13M14 16h8" stroke="var(--azul)" stroke-width="3" stroke-linecap="round"/><path d="M9 22h13" stroke="var(--aqui)" stroke-width="3" stroke-linecap="round"/></svg><span>Python Learning</span></a>' +
    '<nav aria-label="Seções do site">' + links.map(function (l) { return '<a href="' + base + l[0] + '"' + (l[0] === pagina ? ' aria-current="page"' : "") + ">" + l[1] + "</a>"; }).join("") + "</nav>" +
    '<div class="busca" role="search"><label class="so-leitor" for="busca">Pesquisar na documentação</label><input id="busca" type="search" placeholder="Pesquisar ( / )" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="resultados"><div class="busca-resultados" id="resultados" role="listbox" aria-label="Resultados da pesquisa" hidden></div></div>' +
    '<button class="botao-topo" type="button" id="tema"></button></header>');

  // ---- Menu lateral
  var lateral = el('<nav class="lateral" id="menu" aria-label="Capítulos"></nav>');
  function desenharMenu() {
    lateral.innerHTML = DOC.modulos.map(function (m) {
      var p = prontos(m), aberto = atual && atual.modulo === m;
      return "<details" + (aberto ? " open" : "") + (p.length ? "" : ' class="vazio"') + '><summary><span class="num">' + m.numero + "</span><span>" + esc(m.titulo) + "</span></summary>" +
        (p.length ? "" : '<p class="aviso-producao">Módulo em produção. Capítulos previstos:</p>') + "<ol>" +
        m.capitulos.map(function (c) {
          if (!c.arquivo) return "<li><span>" + esc(c.titulo) + "</span></li>";
          return '<li><a href="' + base + c.url + '"' + (c === atual ? ' aria-current="page"' : "") + "><span>" + esc(c.titulo) + "</span>" + (feito(c) ? '<span class="feito" title="Concluído">✓<span class="so-leitor"> concluído</span></span>' : "") + "</a></li>";
        }).join("") + "</ol></details>";
    }).join("");
    // No celular o menu do topo some; os links ficam no fim da gaveta.
    lateral.insertAdjacentHTML("beforeend", "<ol class=\"so-estreita\">" + links.map(function (l) { return '<li><a href="' + base + l[0] + '">' + l[1] + "</a></li>"; }).join("") + "</ol>");
  }
  desenharMenu();

  var quadro = el('<div class="quadro"></div>'), corpo = el('<div class="corpo"></div>');
  document.body.prepend(el('<a class="pular" href="#conteudo">Ir para o conteúdo</a>'), topo, quadro);
  main.id = "conteudo";
  quadro.append(lateral, corpo); corpo.append(main);
  document.body.append(el('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><marker id="seta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="var(--texto-2)"/></marker></defs></svg>'));
  if (raiz.dataset.layout === "largo") corpo.classList.add("largo");

  var botaoMenu = document.getElementById("abre-menu"), estreita = matchMedia("(max-width: 860px)");
  function estadoMenu() { botaoMenu.setAttribute("aria-expanded", String(estreita.matches ? lateral.classList.contains("aberta") : !quadro.classList.contains("sem-lateral"))); }
  if (ler("pld-menu-oculto", false)) quadro.classList.add("sem-lateral");
  botaoMenu.onclick = function () {
    if (estreita.matches) lateral.classList.toggle("aberta");
    else gravar("pld-menu-oculto", quadro.classList.toggle("sem-lateral"));
    estadoMenu();
  };
  document.addEventListener("click", function (e) {
    if (lateral.classList.contains("aberta") && !lateral.contains(e.target) && !botaoMenu.contains(e.target)) { lateral.classList.remove("aberta"); estadoMenu(); }
  });
  estreita.addEventListener("change", estadoMenu); estadoMenu();
  var marcado = lateral.querySelector("[aria-current]");
  if (marcado) lateral.scrollTop = marcado.offsetTop - lateral.clientHeight / 2;

  // ---- Tema
  var botaoTema = document.getElementById("tema");
  function rotuloTema() { botaoTema.textContent = raiz.dataset.tema === "escuro" ? "Tema claro" : "Tema escuro"; }
  botaoTema.onclick = function () {
    raiz.dataset.tema = raiz.dataset.tema === "escuro" ? "claro" : "escuro"; rotuloTema();
    try { localStorage.setItem("pld-tema", raiz.dataset.tema); } catch (e) { /* segue sem salvar */ }
  };
  rotuloTema();

  // ---- Cabeçalho do capítulo, progresso, anterior e próximo
  if (atual) {
    var m = atual.modulo, minutos = Math.max(2, Math.round(artigo.textContent.split(/\s+/).length / 180));
    artigo.before(el('<nav class="trilha-nav" aria-label="Localização"><a href="' + base + 'index.html">Início</a> / <a href="' + base + prontos(m)[0].url + '">Módulo ' + m.numero + ": " + esc(m.titulo) + "</a></nav>"));
    var ref = artigo.querySelector(".resumo") || artigo.querySelector("h1");
    ref.after(el('<p class="meta">Capítulo ' + (m.capitulos.indexOf(atual) + 1) + " de " + m.capitulos.length + ", cerca de " + minutos + " minutos de leitura</p>"));
    var fim = el('<div class="fim"><button class="botao" type="button"></button><div class="vizinhos"></div></div>'), bt = fim.querySelector("button");
    var rotulo = function () { bt.textContent = feito(atual) ? "✓ Concluído (desmarcar)" : "Marcar capítulo como concluído"; bt.classList.toggle("principal", !feito(atual)); };
    bt.onclick = function () {
      feitos = alternar("pld-feitos", feitos, atual.url, !feito(atual));
      if (!gravar("pld-feitos", feitos)) bt.after(el("<p>Seu navegador bloqueou o armazenamento local; a marcação vale só até você sair desta página.</p>"));
      rotulo(); desenharMenu();
    };
    rotulo();
    var viz = fim.querySelector(".vizinhos"), ant = ordem[indice - 1], prox = ordem[indice + 1];
    if (ant) viz.append(el('<a href="' + base + ant.url + '"><small>Anterior</small>' + esc(ant.titulo) + "</a>"));
    if (prox) viz.append(el('<a class="prox" href="' + base + prox.url + '"><small>Próximo</small>' + esc(prox.titulo) + "</a>"));
    artigo.after(fim);
  }

  // ---- Exercícios: link próprio e marcação de resolvido
  var exercicios = Array.prototype.slice.call(artigo.querySelectorAll(".exercicio")).filter(function (x) { return x.querySelector("h3[id]"); });
  var titulos = Array.prototype.slice.call(artigo.querySelectorAll("h2[id]"));
  // Em projetos e listas de exercícios, as etapas (h3) também entram no índice recolhível.
  var detalhado = /projeto|exercicios\.html|refatoracao/.test(pagina);
  function nomeDe(h) { var c = h.cloneNode(true), n = c.querySelector(".nivel"); if (n) n.remove(); return c.textContent.trim(); }
  var entradas = Array.prototype.slice.call(artigo.querySelectorAll(detalhado ? "h2[id], h3[id]" : "h2[id]")).map(function (h) { return { h: h, nome: nomeDe(h), sub: h.tagName === "H3" }; });
  if (atual && exercicios.length) {
    var placar = el("<span></span>");
    var contar = function () {
      var n = exercicios.filter(function (x) { return resolvidos.indexOf(pagina + "#" + x.querySelector("h3").id) >= 0; }).length;
      placar.textContent = ". Exercícios resolvidos: " + n + " de " + exercicios.length;
    };
    document.querySelector(".meta").append(placar);
    exercicios.forEach(function (x) {
      var h = x.querySelector("h3"), nome = nomeDe(h), chave = pagina + "#" + h.id;
      h.append(el('<a class="ancora" href="#' + h.id + '" aria-label="Link para o exercício ' + esc(nome) + '">#</a>'));
      var rot = el('<label class="resolvi"><input type="checkbox"> Resolvi<span class="so-leitor"> o exercício ' + esc(nome) + "</span></label>"), cx = rot.querySelector("input");
      cx.checked = resolvidos.indexOf(chave) >= 0;
      cx.onchange = function () {
        resolvidos = alternar("pld-exercicios", resolvidos, chave, cx.checked);
        gravar("pld-exercicios", resolvidos);
        contar();
      };
      x.append(rot);
    });
    contar();
  }

  // ---- Índice "Neste artigo": coluna à direita ou, em telas menores, barra recolhível
  if (titulos.length > 1 && raiz.dataset.layout !== "largo") {
    var sum = el('<aside class="sumario"><strong>Neste artigo</strong><ul>' + titulos.map(function (h) { return '<li><a href="#' + h.id + '">' + esc(nomeDe(h)) + "</a></li>"; }).join("") + "</ul></aside>");
    corpo.append(sum);
    var barra = el('<details class="indice-topo"><summary><span>Neste artigo: </span><b></b></summary><ul>' + entradas.map(function (e) { return "<li" + (e.sub ? ' class="sub"' : "") + '><a href="#' + e.h.id + '">' + esc(e.nome) + "</a></li>"; }).join("") + "</ul></details>");
    (artigo.querySelector(".meta") || artigo.querySelector(".resumo") || artigo.querySelector("h1")).after(barra);
    raiz.classList.add("com-indice");
    barra.addEventListener("click", function (e) { if (e.target.closest("a")) barra.open = false; });
    document.addEventListener("click", function (e) { if (barra.open && !barra.contains(e.target)) barra.open = false; });
    barra.addEventListener("keydown", function (e) { if (e.key === "Escape") { barra.open = false; barra.querySelector("summary").focus(); } });
    var ls = sum.querySelectorAll("a"), lb = barra.querySelectorAll("a"), secao = barra.querySelector("b"), espera = false;
    var ultimoAntes = function (lista) {
      var i = 0; lista.forEach(function (h, k) { if (h.getBoundingClientRect().top < 140) i = k; });
      return innerHeight + scrollY >= document.body.scrollHeight - 4 ? lista.length - 1 : i;
    };
    var marcar = function () {
      espera = false;
      var i = ultimoAntes(titulos), j = ultimoAntes(entradas.map(function (e) { return e.h; }));
      ls.forEach(function (a, k) { a.classList.toggle("ativo", k === i); });
      lb.forEach(function (a, k) { a.classList.toggle("ativo", k === j); });
      secao.textContent = entradas[j].nome;
    };
    addEventListener("scroll", function () { if (!espera) { espera = true; requestAnimationFrame(marcar); } }, { passive: true }); marcar();
  }

  // ---- Blocos de código
  var NOMES = { python: "Python", repl: "Interpretador interativo", saida: "Saída", terminal: "Terminal", sessao: "Terminal", texto: "Texto", sql: "SQL", json: "JSON" };
  function copiar(texto, botao) {
    function ok() { botao.textContent = "Copiado"; setTimeout(function () { botao.textContent = "Copiar"; }, 1600); }
    function plano() {
      var a = document.createElement("textarea"); a.value = texto; a.style.position = "fixed"; a.style.opacity = "0"; document.body.append(a); a.select();
      var deu = false; try { deu = document.execCommand("copy"); } catch (e) { /* sem suporte */ }
      a.remove(); if (deu) ok(); else botao.textContent = "Selecione e use Ctrl+C";
    }
    if (navigator.clipboard) navigator.clipboard.writeText(texto).then(ok, plano); else plano();
  }
  document.querySelectorAll("pre[data-lang]").forEach(function (pre) {
    if (pre.closest(".rastreador")) return;
    var lang = pre.dataset.lang, texto = pre.textContent.replace(/\n$/, "");
    pre.innerHTML = "<code>" + window.destacar(texto, lang) + "</code>"; pre.tabIndex = 0;
    var caixa = el('<div class="bloco ' + (lang === "saida" ? "saida" : "") + '"><div class="bloco-topo"><span>' + esc(pre.dataset.arquivo || pre.dataset.gerado || NOMES[lang] || lang) + "</span></div></div>");
    pre.replaceWith(caixa); caixa.append(pre);
    if (lang === "saida") return;
    var b = el('<button type="button">Copiar</button>');
    b.onclick = function () {
      copiar(lang === "sessao" ? texto.split("\n").filter(function (l) { return l.startsWith("> "); }).map(function (l) { return l.slice(2); }).join("\n") : lang === "repl" ? texto.split("\n").filter(function (l) { return /^(>>>|\.\.\.)/.test(l); }).map(function (l) { return l.replace(/^(>>>|\.\.\.) ?/, ""); }).join("\n") : texto, b);
    };
    caixa.firstChild.append(b);
  });

  // ---- Rastreador: passos = [{l: linha, v: {variáveis}, s: "saída acumulada", t: "explicação"}]
  document.querySelectorAll(".rastreador").forEach(function (r) {
    var pre = r.querySelector("pre"), passos = JSON.parse(r.querySelector("script").textContent), i = 0;
    pre.innerHTML = window.destacar(pre.textContent.replace(/\n$/, ""), "python").split("\n").map(function (l, n) { return '<span class="linha" data-n="' + (n + 1) + '">' + l + "</span>"; }).join("");
    r.append(el('<div class="rastro-paineis"><div><h4>Variáveis na memória</h4><dl></dl></div><div><h4>Saída no terminal</h4><pre></pre></div></div>'),
      el('<div class="rastro-pe"><button class="botao" type="button">Voltar</button><p aria-live="polite"></p><button class="botao principal" type="button">Avançar</button></div>'));
    var dl = r.querySelector("dl"), sai = r.querySelector(".rastro-paineis pre"), txt = r.querySelector(".rastro-pe p"), bs = r.querySelectorAll(".rastro-pe button");
    function desenhar() {
      var p = passos[i], antes = i ? passos[i - 1].v || {} : {};
      r.querySelectorAll(".linha").forEach(function (l, n) { l.classList.toggle("atual", n + 1 === p.l); });
      var v = p.v || {}, nomes = Object.keys(v);
      dl.innerHTML = nomes.length ? nomes.map(function (n) { return "<div" + (antes[n] !== v[n] ? ' class="mudou"' : "") + "><dt>" + esc(n) + "</dt><dd>" + esc(v[n]) + "</dd></div>"; }).join("") : "<div>(nenhuma ainda)</div>";
      sai.textContent = p.s || "";
      txt.textContent = "Passo " + (i + 1) + " de " + passos.length + ". " + p.t;
      bs[0].disabled = i === 0; bs[1].textContent = i === passos.length - 1 ? "Recomeçar" : "Avançar";
    }
    bs[0].onclick = function () { if (i) i--; desenhar(); };
    bs[1].onclick = function () { i = (i + 1) % passos.length; desenhar(); };
    desenhar();
  });

  // ---- Busca (o índice só é carregado quando a pessoa usa o campo)
  var campo = document.getElementById("busca"), caixaRes = document.getElementById("resultados"), sel = -1, pedido = false;
  function normal(t) { return t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
  function carregar() {
    if (pedido) return; pedido = true;
    var s = document.createElement("script"); s.src = base + "assets/js/indice-busca.js";
    s.onload = function () { window.INDICE.forEach(function (d) { d.np = normal(d.p); d.ns = normal(d.s); d.nx = normal(d.x); }); buscar(); };
    s.onerror = function () { caixaRes.innerHTML = "<p>O índice de busca não foi encontrado. Execute ferramentas/construir.py.</p>"; };
    document.head.append(s);
  }
  function trecho(d, termo) {
    // A normalização preserva o comprimento em português, então as posições coincidem.
    var k = d.nx.indexOf(termo); if (k < 0) return esc(d.x.slice(0, 130)) + (d.x.length > 130 ? "…" : "");
    var a = Math.max(0, k - 50);
    return (a ? "…" : "") + esc(d.x.slice(a, k)) + "<mark>" + esc(d.x.slice(k, k + termo.length)) + "</mark>" + esc(d.x.slice(k + termo.length, k + 90)) + "…";
  }
  function fechar() { caixaRes.hidden = true; campo.setAttribute("aria-expanded", "false"); campo.removeAttribute("aria-activedescendant"); sel = -1; }
  function buscar() {
    var q = normal(campo.value.trim()); if (q.length < 2) return fechar();
    caixaRes.hidden = false; campo.setAttribute("aria-expanded", "true"); sel = -1; campo.removeAttribute("aria-activedescendant");
    if (!window.INDICE) { caixaRes.innerHTML = "<p>Carregando o índice…</p>"; return; }
    // Palavras de ligação não ajudam a encontrar nada, a não ser que sejam a pesquisa inteira.
    var termos = q.split(/\s+/), uteis = termos.filter(function (t) { return !/^(a|o|as|os|um|uma|de|da|do|das|dos|em|no|na|e|ou|que|com|para|como|se)$/.test(t); });
    if (uteis.length) termos = uteis;
    var regras = termos.map(function (t) {
      var r = t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), antes = "(^|[^a-z0-9_])";
      return { t: t, inteira: new RegExp(antes + r + "(?![a-z0-9_])", "g"), comeco: new RegExp(antes + r) };
    });
    // Palavra inteira vale mais que começo de palavra, e título vale mais que texto.
    // Pedaços no meio de uma palavra só contam a partir de quatro letras.
    function nota(texto, g, cheia, parcial) {
      if (texto.search(g.inteira) >= 0) return cheia;
      if (g.t.length > 2 && g.comeco.test(texto)) return parcial;
      return g.t.length > 3 && texto.indexOf(g.t) >= 0 ? parcial / 4 : 0;
    }
    var achados = window.INDICE.map(function (d) {
      var pontos = 0, abertura = d.u.indexOf("#") < 0;
      var todos = regras.every(function (g) {
        var s = nota(d.ns, g, 12, 7), p = nota(d.np, g, 8, 5), x = nota(d.nx, g, 2, 1);
        if (x === 2) x += Math.min(4, d.nx.match(g.inteira).length - 1) / 2;
        pontos += s + p + x + (abertura && p >= 5 ? 6 : 0);
        return s || p || x;
      });
      return { d: d, n: todos ? pontos + (termos.length > 1 && d.ns.indexOf(q) >= 0 ? 6 : 0) + (termos.length > 1 && d.nx.indexOf(q) >= 0 ? 3 : 0) : 0 };
    }).filter(function (r) { return r.n; }).sort(function (a, b) { return b.n - a.n; }).slice(0, 12);
    caixaRes.innerHTML = achados.length ? achados.map(function (r, k) {
      return '<a role="option" id="r' + k + '" href="' + base + r.d.u + '"><b>' + esc(r.d.s) + "</b><span>" + esc(r.d.p) + "</span><span>" + trecho(r.d, termos[0]) + "</span></a>";
    }).join("") : "<p>Nada encontrado para “" + esc(campo.value) + "”. Tente uma palavra só ou o nome do comando.</p>";
  }
  campo.onfocus = function () { carregar(); if (campo.value) buscar(); };
  campo.oninput = function () { carregar(); buscar(); };
  campo.onkeydown = function (e) {
    var it = caixaRes.querySelectorAll("a");
    if (e.key === "Escape") { fechar(); campo.blur(); }
    else if (e.key === "Enter" && it.length) { e.preventDefault(); it[Math.max(sel, 0)].click(); }
    else if ((e.key === "ArrowDown" || e.key === "ArrowUp") && it.length) {
      e.preventDefault(); sel = (sel + (e.key === "ArrowDown" ? 1 : -1) + it.length) % it.length;
      it.forEach(function (a, k) { a.setAttribute("aria-selected", String(k === sel)); });
      campo.setAttribute("aria-activedescendant", "r" + sel); it[sel].scrollIntoView({ block: "nearest" });
    }
  };
  caixaRes.addEventListener("click", function (e) { if (e.target.closest("a")) fechar(); });
  document.addEventListener("click", function (e) { if (!e.target.closest(".busca")) fechar(); });
  document.addEventListener("keydown", function (e) {
    if ((e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) || (e.key.toLowerCase() === "k" && (e.ctrlKey || e.metaKey))) { e.preventDefault(); campo.focus(); }
    if (e.key === "Escape" && lateral.classList.contains("aberta")) { lateral.classList.remove("aberta"); estadoMenu(); botaoMenu.focus(); }
  });

  // ---- Lista de módulos (página inicial) e estado das etapas (trilha)
  var lista = document.getElementById("lista-modulos");
  if (lista) {
    lista.innerHTML = DOC.modulos.map(function (m) {
      var p = prontos(m), f = p.filter(feito).length, t = esc(m.titulo);
      return '<li><span class="num">' + m.numero + "</span><div><h3>" + (p.length ? '<a href="' + base + p[0].url + '">' + t + "</a>" : t) + "</h3><p>" + esc(m.descricao) + "</p><details><summary>Ver os " + m.capitulos.length + " capítulos</summary><ul>" +
        m.capitulos.map(function (c) { return "<li>" + (c.arquivo ? '<a href="' + base + c.url + '">' + esc(c.titulo) + "</a>" : esc(c.titulo)) + "</li>"; }).join("") + "</ul></details></div>" +
        '<div class="estado">' + (p.length ? f + " de " + p.length + ' concluídos<div class="progresso"><i style="width:' + 100 * f / p.length + '%"></i></div>' : "Em produção") + "</div></li>";
    }).join("");
  }
  // Continua do último capítulo aberto ou, se ele já foi concluído, do próximo que falta.
  function paraContinuar() {
    var i = ordem.findIndex(function (c) { return c.url === ler("pld-ultimo", ""); });
    if (i < 0) return feitos.length ? ordem.find(function (c) { return !feito(c); }) : null;
    return ordem.slice(i).concat(ordem.slice(0, i)).find(function (c) { return !feito(c); });
  }
  var continuar = document.getElementById("continuar"), destino = continuar && paraContinuar();
  if (destino) { continuar.href = base + destino.url; continuar.textContent = "Continuar: " + destino.titulo; }

  // ---- Cópia do progresso (página inicial)
  var painel = document.getElementById("progresso-geral");
  if (painel) {
    painel.innerHTML = "<p>" + feitos.length + " de " + ordem.length + " capítulos concluídos e " + resolvidos.length + (resolvidos.length === 1 ? " exercício resolvido" : " exercícios resolvidos") + ".</p>" +
      '<div class="acoes"><button class="botao" type="button">Baixar cópia do progresso</button><button class="botao" type="button">Restaurar de uma cópia</button><input type="file" accept=".json,application/json" hidden></div><p role="status"></p>';
    var bp = painel.querySelectorAll("button"), arq = painel.querySelector("input"), aviso = painel.querySelector("[role=status]");
    bp[0].onclick = function () {
      var copia = { formato: "python-learning-progresso", versao: 1, capitulos: feitos, exercicios: resolvidos, ultimo: ler("pld-ultimo", "") };
      var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(copia, null, 2)], { type: "application/json" }));
      a.download = "progresso-python.json"; document.body.append(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
      aviso.textContent = "Cópia gerada: progresso-python.json, na sua pasta de downloads.";
    };
    bp[1].onclick = function () { arq.click(); };
    arq.onchange = function () {
      if (!arq.files[0]) return;
      arq.files[0].text().then(function (t) {
        var d = JSON.parse(t);
        if (!d || d.formato !== "python-learning-progresso" || d.versao !== 1 || !Array.isArray(d.capitulos) || !Array.isArray(d.exercicios)) throw new Error("formato");
        // Só entram endereços válidos, e o que já estava marcado aqui continua marcado.
        function unir(a, b) { return a.concat(b.filter(function (x, i) { return a.indexOf(x) < 0 && b.indexOf(x) === i; })); }
        var urls = ordem.map(function (c) { return c.url; });
        var caps = unir(ler("pld-feitos", []), d.capitulos.filter(function (u) { return urls.indexOf(u) >= 0; }));
        var exs = unir(ler("pld-exercicios", []), d.exercicios.filter(function (k) { return typeof k === "string" && /^[\w\/-]+\.html#[\w-]+$/.test(k) && urls.indexOf(k.split("#")[0]) >= 0; }));
        if (!gravar("pld-feitos", caps) || !gravar("pld-exercicios", exs)) { aviso.textContent = "O navegador bloqueou o armazenamento, e a cópia não foi restaurada."; return; }
        if (urls.indexOf(d.ultimo) >= 0 && !ler("pld-ultimo", "")) gravar("pld-ultimo", d.ultimo);
        location.reload();
      }).catch(function () { aviso.textContent = "Este arquivo não é uma cópia de progresso válida. Nada foi alterado."; });
      arq.value = "";
    };
  }
  if (location.hash) { var alvo = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (alvo) alvo.scrollIntoView(); }
})();
