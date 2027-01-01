// Carregado no <head>: aplica o tema antes de a página aparecer, evitando um clarão.
(function () {
  var salvo = null;
  try { salvo = localStorage.getItem("pld-tema"); } catch (e) { /* armazenamento bloqueado */ }
  var escuro = window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches;
  document.documentElement.dataset.tema = salvo || (escuro ? "escuro" : "claro");
})();
