"""Gera as páginas HTML e o índice de busca a partir de fontes/*.md.

Uso:  python ferramentas/construir.py
Só usa a biblioteca padrão. O formato das fontes está descrito em ARQUITETURA.md.
"""

import builtins
import contextlib
import html
import inspect
import io
import json
import re
import sys
import tempfile
import types
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAIXAS = {"nota", "atencao", "pratica", "importante", "analogia"}
NIVEIS = {"basico": "Básico", "intermediario": "Intermediário", "desafiador": "Desafiador"}

MODELO = """<!DOCTYPE html>
<html lang="pt-BR" data-pagina="{pagina}"{layout}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} | Python Learning</title>
<meta name="description" content="{descricao}">
<link rel="stylesheet" href="{base}assets/css/estilo.css">
<script src="{base}assets/js/tema.js"></script>
</head>
<body>
<main>
<article>
{corpo}
</article>
</main>
<script src="{base}assets/js/conteudo.js"></script>
<script src="{base}assets/js/destaque.js"></script>
<script src="{base}assets/js/app.js"></script>
</body>
</html>
"""


def slug(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acento.lower()).strip("-")


def em_linha(texto: str) -> str:
    """Converte `código`, **negrito**, *itálico* e [links](url)."""
    codigos: list[str] = []

    def guardar(m: re.Match) -> str:
        codigos.append(f"<code>{html.escape(m[1], quote=False)}</code>")
        return f"\x00{len(codigos) - 1}\x00"

    texto = re.sub(r"`([^`]+)`", guardar, texto)
    texto = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', texto)
    texto = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texto)
    texto = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*", r"<em>\1</em>", texto)
    return re.sub(r"\x00(\d+)\x00", lambda m: codigos[int(m[1])], texto)


def celulas(linha: str) -> list[str]:
    partes = re.split(r"(?<!\\)\|", linha.strip().strip("|"))
    return [em_linha(p.strip().replace("\\|", "|")) for p in partes]


def rastrear(codigo: str, entrada: str = "", arquivos: dict[str, str] | None = None) -> list[dict]:
    """Executa o código linha a linha, em pasta temporária, e registra linha, variáveis e saída após cada passo."""
    passos: list[dict] = []
    tela = io.StringIO()
    espaco: dict = {"__name__": "__main__"}
    respostas = iter(entrada.split("|"))
    ativas: list = []
    objetos: list = []

    def mostrar(v, dentro: bool = False) -> str:
        """Como repr, mas objetos sem __repr__ próprio aparecem numerados: Produto #1 (nome='Café')."""
        if type(v) in (list, tuple):
            itens = ", ".join(mostrar(x, True) for x in v)
            return f"[{itens}]" if type(v) is list else f"({itens}{',' if len(v) == 1 else ''})"
        if type(v) is dict:
            return "{" + ", ".join(f"{mostrar(k, True)}: {mostrar(x, True)}" for k, x in v.items()) + "}"
        if isinstance(v, io.TextIOWrapper):
            return f"{v.name} ({'fechado' if v.closed else 'aberto'})"
        if type(v).__repr__ is not object.__repr__:
            return repr(v)
        if not any(v is o for o in objetos):
            objetos.append(v)
        nome = f"{type(v).__name__} #{next(i for i, o in enumerate(objetos, 1) if o is v)}"
        atributos = ", ".join(f"{k}={mostrar(x, True)}" for k, x in vars(v).items())
        return nome if dentro or not atributos else f"{nome} ({atributos})"

    def ler(texto=""):
        resposta = next(respostas)
        print(f"{texto}{resposta}")
        return resposta

    def retrato() -> dict:
        def visiveis(nomes):
            ocultos = (types.FunctionType, types.ModuleType, type)
            return {k: mostrar(v) for k, v in nomes.items() if not k.startswith("__") and not isinstance(v, ocultos)}

        v = visiveis({k: x for k, x in espaco.items() if k != "input"})
        for i, quadro in enumerate(ativas):
            nome = quadro.f_code.co_name
            # Em uma recursão, cada chamada ativa da mesma função tem as próprias variáveis.
            ordem = sum(q.f_code.co_name == nome for q in ativas[: i + 1])
            v |= {f"{nome}#{ordem}: {k}": x for k, x in visiveis(quadro.f_locals).items()}
        return v

    def fechar_passo():
        if passos:
            passos[-1] |= {"v": retrato(), "s": tela.getvalue().rstrip("\n")}

    def observar(quadro, evento, _):
        # O corpo de uma classe também é executado linha a linha, mas interessa como um passo só.
        corpo_de_classe = quadro.f_code.co_name != "<module>" and not quadro.f_code.co_flags & inspect.CO_OPTIMIZED
        if quadro.f_code.co_filename != "<rastro>" or corpo_de_classe:
            return None
        if evento == "line":
            fechar_passo()
            passos.append({"l": quadro.f_lineno})
        elif evento == "call" and quadro.f_code.co_name != "<module>":
            fechar_passo()
            ativas.append(quadro)
        elif evento == "return" and quadro in ativas:
            fechar_passo()
            ativas.remove(quadro)
        return observar

    espaco["input"] = ler
    programa = compile(codigo, "<rastro>", "exec")
    with tempfile.TemporaryDirectory() as pasta, contextlib.chdir(pasta), contextlib.redirect_stdout(tela):
        for nome, conteudo in (arquivos or {}).items():
            Path(nome).write_text(conteudo, encoding="utf-8")
        sys.settrace(observar)
        try:
            builtins.exec(programa, espaco)
        finally:
            sys.settrace(None)
    fechar_passo()
    recursivas = {n for p in passos for n in re.findall(r"(\w+)#2: ", " ".join(p["v"]))}

    def rotulo(chave: str) -> str:
        m = re.match(r"(\w+)#(\d+)(: .+)", chave)
        if not m:
            return chave
        return f"{m[1]} ({m[2]}ª){m[3]}" if m[1] in recursivas else m[1] + m[3]

    for p in passos:
        p["v"] = {rotulo(k): x for k, x in p["v"].items()}
    return passos


def converter(fonte: str) -> str:
    linhas = fonte.strip("\n").split("\n")
    saida: list[str] = []
    pilha: list[str] = []
    ultimo_codigo = ("", "")
    arquivos: dict[str, str] = {}
    usados: set[str] = set()
    i = 0

    def titulo(nivel: int, texto: str, extra: str = "") -> str:
        m = re.search(r"\s*\{#([\w-]+)\}$", texto)
        ident = m[1] if m else slug(texto)
        texto = texto[: m.start()] if m else texto
        original, n = ident, 2
        while ident in usados:
            ident, n = f"{original}-{n}", n + 1
        usados.add(ident)
        return f'<h{nivel} id="{ident}">{em_linha(texto)}{extra}</h{nivel}>'

    while i < len(linhas):
        linha = linhas[i]
        if not linha.strip():
            i += 1
        elif linha.startswith("```"):
            lingua, _, attrs = linha[3:].strip().partition(" ")
            j = i + 1
            while linhas[j] != "```":
                j += 1
            codigo = "\n".join(linhas[i + 1 : j])
            if lingua == "passos":
                passos = rastrear(*ultimo_codigo, arquivos)
                textos = codigo.split("\n")
                if len(passos) != len(textos):
                    linhas_vistas = [p["l"] for p in passos]
                    raise ValueError(f"{len(textos)} explicações para {len(passos)} passos (linhas {linhas_vistas})")
                dados = json.dumps([{**p, "t": t} for p, t in zip(passos, textos)], ensure_ascii=False)
                saida.append(f'<script type="application/json">{dados.replace("</", "<\\/")}</script>')
            else:
                extra = "".join(f' data-{a}="{html.escape(v)}"' for a, v in re.findall(r'(\w+)="([^"]*)"', attrs))
                m = re.search(r'entrada="([^"]*)"', attrs)
                ultimo_codigo = (codigo, m[1] if m else "")
                if lingua != "python" and (m := re.search(r'\barquivo="([^"]+)"', attrs)):
                    arquivos[m[1]] = codigo + "\n"
                saida.append(f'<pre data-lang="{lingua}"{extra}>{html.escape(codigo, quote=False)}\n</pre>')
            i = j + 1
        elif linha.startswith(":::"):
            tipo, _, resto = linha[3:].strip().partition(" ")
            if not tipo:
                saida.append(pilha.pop())
            elif tipo in CAIXAS:
                saida.append(f'<aside class="caixa {tipo}"><p class="caixa-titulo">{em_linha(resto)}</p>')
                pilha.append("</aside>")
            elif tipo == "exercicio":
                nivel, _, nome = resto.partition(" ")
                rotulo = f' <span class="nivel">{NIVEIS[nivel]}</span>'
                saida.append(f'<section class="exercicio" data-nivel="{nivel}">{titulo(3, nome, rotulo)}')
                pilha.append("</section>")
            elif tipo == "solucao":
                saida.append(f'<details class="solucao"><summary>{resto or "Ver a resolução comentada"}</summary>')
                pilha.append("</details>")
            elif tipo == "rastreador":
                saida.append('<div class="rastreador">')
                pilha.append("</div>")
            else:
                raise ValueError(f"Bloco desconhecido: {linha}")
            i += 1
        elif m := re.match(r"(#{2,4}) (.+)", linha):
            saida.append(titulo(len(m[1]), m[2]))
            i += 1
        elif linha.startswith("|"):
            j = i
            while j < len(linhas) and linhas[j].startswith("|"):
                j += 1
            cabeca = "".join(f"<th>{c}</th>" for c in celulas(linha))
            corpo = "\n".join("<tr>" + "".join(f"<td>{c}</td>" for c in celulas(x)) + "</tr>" for x in linhas[i + 2 : j])
            saida.append(f'<div class="tabela"><table><thead><tr>{cabeca}</tr></thead>\n<tbody>\n{corpo}\n</tbody></table></div>')
            i = j
        elif re.match(r"(- |\d+\. )", linha):
            marcador = "ul" if linha.startswith("- ") else "ol"
            itens: list[str] = []
            while i < len(linhas) and linhas[i].strip() and not linhas[i].startswith((":::", "```")):
                if m := re.match(r"(?:- |\d+\. )(.*)", linhas[i]):
                    itens.append(m[1])
                else:
                    itens[-1] += " " + linhas[i].strip()
                i += 1
            saida.append(f"<{marcador}>\n" + "\n".join(f"<li>{em_linha(x)}</li>" for x in itens) + f"\n</{marcador}>")
        elif linha.startswith("<"):
            j = i
            while j < len(linhas) and linhas[j].strip():
                j += 1
            saida.append("\n".join(linhas[i:j]))
            i = j
        else:
            paragrafo = []
            while i < len(linhas) and linhas[i].strip() and not re.match(r"```|:::|#{2,4} |\||<(?:figure|details|div)", linhas[i]):
                paragrafo.append(linhas[i].strip())
                i += 1
            saida.append(f"<p>{em_linha(' '.join(paragrafo))}</p>")
    if pilha:
        raise ValueError(f"Blocos ::: não fechados: {pilha}")
    return "\n".join(saida)


class Secoes(HTMLParser):
    """Separa o texto de uma página por seção (h2), para o índice de busca."""

    def __init__(self) -> None:
        super().__init__()
        self.secoes: list[dict] = [{"id": "", "titulo": "", "texto": []}]
        self.dentro: str | None = None
        self.ignorar = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "svg"):
            self.ignorar += 1
        if tag in ("h1", "h2"):
            self.dentro = tag
            if tag == "h2":
                self.secoes.append({"id": dict(attrs).get("id", ""), "titulo": "", "texto": []})
        elif tag in ("p", "li", "td", "th", "pre", "h3", "summary", "dt", "dd"):
            self.secoes[-1]["texto"].append(" ")

    def handle_endtag(self, tag):
        if tag in ("script", "svg"):
            self.ignorar -= 1
        if tag == self.dentro:
            self.dentro = None

    def handle_data(self, dado):
        if self.ignorar:
            return
        if self.dentro:
            self.secoes[-1]["titulo"] += dado
        else:
            self.secoes[-1]["texto"].append(dado)


def construir() -> int:
    indice: list[dict] = []
    total = 0
    for arquivo in sorted((RAIZ / "fontes").glob("*.md")):
        texto = arquivo.read_text(encoding="utf-8")
        for parte in re.split(r"(?m)^=== (?=\S+\.html \| )", texto)[1:]:
            cabecalho, _, fonte = parte.partition("\n")
            caminho, nome, descricao, *layout = [c.strip() for c in cabecalho.split(" | ")]
            base = "../" * caminho.count("/")
            corpo = converter(fonte)
            if "<h1" not in corpo:
                corpo = f'<h1>{html.escape(nome, quote=False)}</h1>\n<p class="resumo">{em_linha(descricao)}</p>\n{corpo}'
            corpo = re.sub(r'(href|src)="/', rf'\1="{base}', corpo)
            destino = RAIZ / caminho
            destino.parent.mkdir(parents=True, exist_ok=True)
            pagina = MODELO.format(
                pagina=caminho, base=base, titulo=html.escape(nome), descricao=html.escape(descricao.replace("`", "")),
                corpo=corpo, layout=f' data-layout="{layout[0]}"' if layout else "",
            )
            destino.write_text(pagina, encoding="utf-8", newline="\n")
            total += 1
            leitor = Secoes()
            leitor.feed(corpo)
            for s in leitor.secoes:
                conteudo = " ".join("".join(s["texto"]).split())
                if (conteudo or s["titulo"]) and s["id"] != "relacionados":
                    url = caminho + (f"#{s['id']}" if s["id"] else "")
                    indice.append({"u": url, "p": nome, "s": s["titulo"].strip() or nome, "x": conteudo})
    dados = json.dumps(indice, ensure_ascii=False, separators=(",", ":"))
    (RAIZ / "assets/js/indice-busca.js").write_text(
        f"// Arquivo gerado por ferramentas/construir.py. Não edite.\nwindow.INDICE={dados};\n", encoding="utf-8", newline="\n"
    )
    return total


if __name__ == "__main__":
    print(f"{construir()} páginas geradas.")
