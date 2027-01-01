"""Confere o site: links, âncoras, mapa de capítulos e exemplos de código.

Uso:  python ferramentas/verificar.py            (tudo que funciona sem internet)
      python ferramentas/verificar.py --externos (inclui os links para outros sites)
      python ferramentas/verificar.py --so=08    (executa só os exemplos das páginas com "08" no endereço)

Os blocos Python são executados e a saída é comparada com o bloco "Saída" logo abaixo.
Um bloco de dados com arquivo="notas.txt" é criado na pasta dos exemplos seguintes da página.
Um bloco com gerado="saida.csv" é comparado com o arquivo que o exemplo anterior criou.
Nos projetos com "conferencia.py", as etapas são montadas e conferidas na ordem, como o aluno faria.
Com base="pasta/pagina.html", as etapas alteram o programa completo de outra página, em vez de começar do zero.
Um bloco Python com modulo="1" não é executado: vira um arquivo da pasta dos exemplos seguintes, que o importam.
Com modulo="proximo", ele vale só para o exemplo seguinte. Com modulo="altera", muda o arquivo já mostrado,
como faria o aluno, e o próximo modulo="1" desse arquivo precisa ser igual ao resultado.
Um bloco com quando="pronto" usa os arquivos do fim da página, sem as alterações dos desafios.
Um bloco com requer="emoji" só é executado se esse pacote de terceiros estiver instalado.
Um bloco "sessao" mostra comandos ("> python ...") e respostas. Cada comando é executado, e a tela toda é comparada.
"""

import ast
import doctest
import importlib.util
import io
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA_EXIBIDA = r"C:\estudos"
# Faz input() repetir a resposta na saída, como acontece num terminal de verdade.
ECO = """import builtins, sys
def _input(texto=""):
    print(texto, end="", flush=True)
    linha = sys.stdin.readline()
    if not linha:
        raise EOFError("EOF when reading a line")
    print(linha.rstrip("\\n"))
    return linha.rstrip("\\n")
builtins.input = _input
"""


class Pagina(HTMLParser):
    def __init__(self, texto: str) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.links: list[str] = []
        self.blocos: list[dict] = []
        self.pilha: list[str] = []
        self.problemas: list[str] = []
        self._pre: dict | None = None
        self.feed(texto)
        if self.pilha:
            self.problemas.append(f"tags não fechadas: {self.pilha}")

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        for nome in ("href", "src"):
            if a.get(nome):
                self.links.append(a[nome])
        if tag not in ("meta", "link", "br", "img", "input", "hr"):
            self.pilha.append(tag)
        if tag == "pre":
            self._pre = {**a, "codigo": ""}

    def handle_startendtag(self, tag, attrs):
        if "id" in dict(attrs):
            self.ids.append(dict(attrs)["id"])

    def handle_endtag(self, tag):
        if self.pilha and self.pilha[-1] == tag:
            self.pilha.pop()
        else:
            self.problemas.append(f"</{tag}> fora de lugar, linha {self.getpos()[0]}")
        if tag == "pre" and self._pre:
            self.blocos.append(self._pre)
            self._pre = None

    def handle_data(self, dado):
        if self._pre is not None:
            self._pre["codigo"] += dado


def exibir(texto: str, pasta: str) -> str:
    """Troca a pasta temporária pela que aparece nas páginas, também nas mensagens com barras duplicadas."""
    dobrada = (pasta.replace("\\", "\\\\"), PASTA_EXIBIDA.replace("\\", "\\\\"))
    return texto.replace(pasta, PASTA_EXIBIDA).replace(*dobrada).strip("\n")


def preparar(pasta: str, arquivos: dict[str, str]) -> None:
    for relativo, conteudo in arquivos.items():
        Path(pasta, relativo).parent.mkdir(parents=True, exist_ok=True)
        Path(pasta, relativo).write_text(conteudo, encoding="utf-8")


def rodar_sessao(bloco: dict, eco: str) -> str:
    """Executa os comandos de uma sessão, na mesma pasta, e devolve o que a tela mostraria."""
    tela, codigo = [], 0
    ambiente = {**os.environ, "PYTHONPATH": eco, "PYTHONUTF8": "1", "NO_COLOR": "1", "COLUMNS": "80", "PYTHONUNBUFFERED": "1"}
    with tempfile.TemporaryDirectory() as pasta:
        pasta = str(Path(pasta).resolve())
        preparar(pasta, bloco["dados"])
        for comando in re.findall(r"^> (.*)$", bloco["codigo"], re.M):
            tela.append(f"> {comando}")
            if m := re.fullmatch(r'\$env:(\w+) = "(.*)"', comando):
                ambiente[m[1]] = m[2]
            elif m := re.fullmatch(r"Remove-Item Env:(\w+)", comando):
                del ambiente[m[1]]
            elif comando == "echo $LASTEXITCODE":
                tela.append(str(codigo))
            elif comando.startswith("python "):
                r = subprocess.run([sys.executable, *shlex.split(comando)[1:]], cwd=pasta, env=ambiente, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8", timeout=30)
                codigo = r.returncode
                tela.append(exibir(r.stdout, pasta))
            else:
                tela.append("(comando que o verificador não conhece)")
    return "\n".join(parte for parte in tela if parte)


def executar(bloco: dict, eco: str) -> tuple[str, str, dict[str, str]]:
    """Roda um exemplo em pasta temporária e devolve (saída, erros, arquivos criados ou lidos)."""
    if bloco.get("data-lang") == "sessao":
        return rodar_sessao(bloco, eco), "", {}
    with tempfile.TemporaryDirectory() as pasta:
        pasta = str(Path(pasta).resolve())
        nome = bloco.get("data-arquivo", "programa.py")
        preparar(pasta, {**bloco["dados"], nome: bloco.get("acumulado", bloco["codigo"]).strip("\n") + "\n"})
        ambiente = {**os.environ, "PYTHONPATH": eco, "PYTHONUTF8": "1", "NO_COLOR": "1", "COLUMNS": "80"}
        entrada = bloco.get("data-entrada", "").replace("|", "\n")
        r = subprocess.run([sys.executable, nome], cwd=pasta, env=ambiente, input=entrada + "\n" if entrada else "",
                           capture_output=True, text=True, encoding="utf-8", timeout=30)
        arquivos = {p.relative_to(pasta).as_posix(): p.read_bytes() for p in Path(pasta).rglob("*") if p.is_file()}
        saida, erro = (exibir(t, pasta) for t in (r.stdout, r.stderr))
        return saida, erro, {k: v.decode("utf-8-sig", "replace").replace("\r\n", "\n") for k, v in arquivos.items()}


def limpar(texto: str) -> str:
    """Ignora os espaços no fim das linhas e os endereços de memória, que mudam a cada execução."""
    texto = re.sub(r"0x[0-9A-F]{16}", "0x(endereço)", texto)
    return "\n".join(linha.rstrip() for linha in texto.strip("\n").split("\n"))


def distribuir_dados(pagina: Pagina) -> None:
    """Entrega a cada exemplo os arquivos de dados e os módulos mostrados antes dele na página.

    Em um projeto de vários arquivos, cada conferência repete as anteriores, com os módulos já escritos até ali.
    """
    dados: dict[str, str] = {}
    prontos: dict[str, str] = {}
    alterados: set[str] = set()
    so_para_o_proximo: dict[str, str] = {}
    conferencia, varios = "", any("data-modulo" in b for b in pagina.blocos)
    for bloco in pagina.blocos:
        if bloco.get("data-modulo") == "proximo":
            so_para_o_proximo[bloco["data-arquivo"]] = bloco["codigo"]
        elif bloco.get("data-modulo") == "altera":
            dados = {**dados, bloco["data-arquivo"]: aplicar(dados[bloco["data-arquivo"]], bloco["codigo"])}
            alterados.add(bloco["data-arquivo"])
        elif "data-arquivo" in bloco and (bloco.get("data-lang") != "python" or "data-modulo" in bloco):
            if bloco["data-arquivo"] in alterados:
                bloco["diferenca"] = diferenca(dados[bloco["data-arquivo"]], bloco["codigo"])
                alterados.remove(bloco["data-arquivo"])
            dados = {**dados, bloco["data-arquivo"]: bloco["codigo"]}
            prontos = dados
        elif varios and bloco.get("data-arquivo") == "conferencia.py":
            conferencia += bloco["codigo"].strip("\n") + "\n"
            bloco["acumulado"] = conferencia
        bloco["dados"] = {**dados, **so_para_o_proximo}
        if deve_executar(bloco):
            so_para_o_proximo = {}
    for bloco in pagina.blocos:
        if bloco.get("data-quando") == "pronto":
            bloco["dados"] = prontos


def diferenca(montado: str, completo: str) -> str:
    """Devolve os nomes das definições que não são iguais nos dois programas."""
    a, b = ({getattr(no, "name", "") or ast.unparse(no): ast.unparse(no) for no in ast.parse(codigo).body} for codigo in (montado, completo))
    return ", ".join(sorted(nome for nome in a.keys() | b.keys() if a.get(nome) != b.get(nome)))


def deve_executar(bloco: dict) -> bool:
    if "data-requer" in bloco and importlib.util.find_spec(bloco["data-requer"]) is None:
        return False
    return bloco.get("data-lang") in ("python", "sessao") and not {"data-pular", "data-modulo"} & bloco.keys()


def conferir_codigo(pagina: Pagina, resultados: dict) -> tuple[int, list[str]]:
    """Compara as saídas já obtidas (resultados, por id do bloco) com as impressas na página."""
    erros, feitos = [], 0
    for n, bloco in enumerate(pagina.blocos):
        lingua = bloco.get("data-lang")
        resumo = bloco["codigo"].strip().split("\n")[0][:60]
        if lingua == "repl" and "data-pular" not in bloco:
            feitos += 1
            texto = io.StringIO()
            codigo = bloco["codigo"].replace("Traceback (most recent call last):\n  ...\n", "Traceback (most recent call last):\n")
            teste = doctest.DocTestParser().get_doctest(codigo, {}, resumo, None, 0)
            doctest.DocTestRunner(verbose=False).run(teste, out=texto.write)
            if texto.getvalue():
                erros.append(f"interpretador: {texto.getvalue()}")
        if bloco.get("diferenca"):
            erros.append(f"{bloco['data-arquivo']}: as etapas e a versão completa diferem em: {bloco['diferenca']}")
        if "data-modulo" in bloco:
            try:
                compile(bloco["codigo"], bloco["data-arquivo"], "exec")
            except SyntaxError as e:
                erros.append(f"{bloco['data-arquivo']}: {e}")
        if not deve_executar(bloco):
            continue
        feitos += 1
        try:
            saida, erro, arquivos = resultados[id(bloco)].result()
        except subprocess.TimeoutExpired:
            erros.append(f"[{resumo}] não terminou em 30 segundos")
            continue
        if lingua == "sessao":
            escrito = re.sub(r"\n+(?=> )", "\n", limpar(bloco["codigo"]))
            if limpar(saida) != escrito:
                erros.append(f"[{resumo}] sessão diferente.\n--- na página\n{escrito}\n--- obtida\n{limpar(saida)}")
            continue
        esperado = bloco.get("data-erro")
        if esperado and esperado not in erro:
            erros.append(f"[{resumo}] deveria produzir {esperado}, produziu: {erro or 'nenhum erro'}")
        if not esperado and erro:
            erros.append(f"[{resumo}] falhou:\n{erro}")
        seguinte = pagina.blocos[n + 1] if n + 1 < len(pagina.blocos) else {}
        if seguinte.get("data-lang") == "saida" and "data-pular" not in seguinte:
            obtido = "\n".join(t for t in (saida, erro) if t)
            if limpar(obtido) != limpar(seguinte["codigo"]):
                erros.append(f"[{resumo}] saída diferente.\n--- na página\n{limpar(seguinte['codigo'])}\n--- obtida\n{limpar(obtido)}")
        for gerado in pagina.blocos[n + 1 :]:
            if gerado.get("data-lang") == "python":
                break
            if "data-gerado" in gerado:
                obtido = arquivos.get(gerado["data-gerado"], "(o arquivo não foi criado)")
                if limpar(obtido) != limpar(gerado["codigo"]):
                    erros.append(f"[{resumo}] arquivo {gerado['data-gerado']} diferente.\n--- obtido\n{limpar(obtido)}")
    return feitos, erros


def aplicar(modulo: str, trecho: str) -> str:
    """Altera um programa como o aluno faria: troca o que tem o mesmo nome e acrescenta o que é novo.

    Em uma classe que já existe, mudam o cabeçalho e os métodos mostrados. Um método novo entra depois do anterior do trecho.
    Classes e funções novas entram antes da primeira definição, ou depois da classe de que descendem, e os imports, no começo.
    """
    def chave(no: ast.stmt) -> str:
        if isinstance(no, ast.ImportFrom):
            return f"from {'.' * no.level}{no.module}"
        return getattr(no, "name", "") or ast.unparse(no.test if isinstance(no, ast.If) else no)

    programa, novas = ast.parse(modulo), 0
    for no in ast.parse(trecho).body:
        antigo = next((n for n in programa.body if chave(n) == chave(no)), None)
        if antigo is None and isinstance(no, (ast.Import, ast.ImportFrom)):
            programa.body.insert(0, no)
        elif antigo is None:
            primeira = next(n for n, x in enumerate(programa.body) if isinstance(x, (ast.ClassDef, ast.FunctionDef)))
            bases = {ast.unparse(base) for base in getattr(no, "bases", [])}
            depois_da_base = max((n + 1 for n, x in enumerate(programa.body) if chave(x) in bases), default=0)
            programa.body.insert(max(primeira + novas, depois_da_base), no)
            novas += 1
        elif isinstance(no, ast.ClassDef):
            antigo.bases, posicao = no.bases, len(antigo.body)
            for metodo in no.body:
                igual = next((n for n, x in enumerate(antigo.body) if chave(x) == chave(metodo)), None)
                if igual is None:
                    antigo.body.insert(posicao, metodo)
                    posicao += 1
                else:
                    antigo.body[igual] = metodo
                    posicao = igual + 1
        else:
            programa.body[programa.body.index(antigo)] = no
    return ast.unparse(programa)


def conferir_projeto(pagina: Pagina, eco: str, paginas: dict[str, Pagina]) -> list[str]:
    """Segue o roteiro de um projeto: junta as etapas, na ordem, e executa cada conferência e cada teste."""
    def do_programa(blocos: list[dict]) -> dict:
        return next(b for b in blocos if b["data-arquivo"] == programa and "data-pular" not in b)

    def python(de: Pagina) -> list[dict]:
        return [b for b in de.blocos if b.get("data-lang") == "python" and b.get("data-arquivo", "").endswith(".py")]

    blocos = python(pagina)
    if not any(b["data-arquivo"] == "conferencia.py" for b in blocos) or any("data-modulo" in b for b in blocos):
        return []
    base = next((b["data-base"] for b in pagina.blocos if "data-base" in b), None)
    programa = next(b["data-arquivo"] for b in blocos if b["data-arquivo"] != "conferencia.py" and "data-base" not in b)
    completo = do_programa(blocos)
    modulo = do_programa(python(paginas[f"modulos/{base}"]))["codigo"] if base else ""
    erros, conferencia, etapas = [], "", 0

    def rodar(bloco: dict, codigo: str) -> None:
        nome = bloco["data-arquivo"]
        pedido = {**bloco, "codigo": codigo, "dados": {programa: modulo}}
        saida, erro, _ = executar(pedido, eco)
        if erro:
            erros.append(f"{nome} falhou depois de {etapas} etapa(s):\n{erro}")
        seguinte = pagina.blocos[pagina.blocos.index(bloco) + 1]
        if nome != "conferencia.py" and seguinte.get("data-lang") == "saida" and limpar(saida) != limpar(seguinte["codigo"]):
            erros.append(f"{nome}: saída diferente.\n--- obtida\n{limpar(saida)}")

    for bloco in pagina.blocos[: pagina.blocos.index(completo)]:
        if "data-troca" in bloco:
            antigo, novo = (linha.partition(":")[2].strip() for linha in bloco["codigo"].strip().split("\n"))
            if antigo not in modulo:
                erros.append(f"nada a substituir: {antigo}")
            modulo = modulo.replace(antigo, novo)
        elif bloco not in blocos:
            continue
        elif bloco["data-arquivo"] == programa:
            etapas += 1
            modulo = aplicar(modulo, bloco["codigo"]) if base else f"{modulo}\n\n{bloco['codigo']}"
        elif bloco["data-arquivo"] == "conferencia.py":
            conferencia += bloco["codigo"].strip("\n") + "\n"
            if modulo:
                rodar(bloco, conferencia)
        elif base:
            rodar(bloco, bloco["codigo"])
    if diferentes := diferenca(modulo, completo["codigo"]):
        erros.append(f"as etapas e a solução completa diferem em: {diferentes}")
    modulo = completo["codigo"]
    for bloco in blocos[blocos.index(completo) + 1 :]:
        if "data-pular" in bloco and bloco["data-arquivo"] != programa:
            rodar(bloco, bloco["codigo"])
    return erros


def externo(item: tuple[str, set[str]]) -> str | None:
    """Confere se a página existe e se contém as âncoras usadas pelo site."""
    url, ancoras = item
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (verificador de links)"})
    try:
        with urllib.request.urlopen(pedido, timeout=25) as resposta:
            if not ancoras:
                return None
            ids = set(re.findall(r'(?:id|name)="([^"]+)"', resposta.read().decode("utf-8", "replace")))
        faltam = sorted(ancoras - ids)
        return f"{url}: âncora inexistente {', '.join(faltam)}" if faltam else None
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return f"{url}: {e}"


def principal() -> int:
    mapa = json.loads(re.search(r"window\.DOC\s*=\s*(\{.*\});", (RAIZ / "assets/js/conteudo.js").read_text("utf-8"), re.S)[1])
    paginas = {p.relative_to(RAIZ).as_posix(): Pagina(p.read_text("utf-8")) for p in RAIZ.rglob("*.html")}
    problemas: list[str] = []
    fora: dict[str, set[str]] = {}

    previstas = {f"modulos/{m['pasta']}/{c['arquivo']}" for m in mapa["modulos"] for c in m["capitulos"] if c.get("arquivo")}
    existentes = {p for p in paginas if p.startswith("modulos/")}
    problemas += [f"no mapa, mas sem arquivo: {p}" for p in sorted(previstas - existentes)]
    problemas += [f"arquivo fora do mapa: {p}" for p in sorted(existentes - previstas)]

    for nome, pagina in paginas.items():
        problemas += [f"{nome}: {p}" for p in pagina.problemas]
        problemas += [f"{nome}: id repetido #{i}" for i in {i for i in pagina.ids if pagina.ids.count(i) > 1}]
        for link in pagina.links:
            if link.startswith(("http://", "https://")):
                url, _, ancora = link.partition("#")
                fora.setdefault(url, set()).update([ancora] if ancora else [])
                continue
            caminho, _, ancora = link.partition("#")
            alvo = (RAIZ / nome).parent / caminho if caminho else RAIZ / nome
            if not alvo.exists():
                problemas.append(f"{nome}: link quebrado {link}")
            elif ancora:
                rel = alvo.resolve().relative_to(RAIZ).as_posix()
                if ancora not in paginas[rel].ids:
                    problemas.append(f"{nome}: âncora inexistente {link}")

    # Cada exemplo roda em processo e pasta próprios, então podem rodar juntos sem se afetar.
    # O limite deixa núcleos livres para o resto do computador. Os links só esperam a rede, em outro grupo.
    so = next((a.removeprefix("--so=") for a in sys.argv if a.startswith("--so=")), "")
    escolhidas = {nome: pagina for nome, pagina in paginas.items() if so in nome}
    for pagina in paginas.values():
        distribuir_dados(pagina)
    with tempfile.TemporaryDirectory() as eco, ThreadPoolExecutor(8) as rede, ThreadPoolExecutor(max(2, min(8, (os.cpu_count() or 4) * 5 // 8))) as grupo:
        Path(eco, "sitecustomize.py").write_text(ECO, encoding="utf-8")
        respostas = [rede.submit(externo, item) for item in sorted(fora.items())] if "--externos" in sys.argv else []
        projetos = {nome: grupo.submit(conferir_projeto, p, eco, paginas) for nome, p in escolhidas.items()}
        resultados = {id(b): grupo.submit(executar, b, eco) for p in escolhidas.values() for b in p.blocos if deve_executar(b)}
    problemas += [r.result() for r in respostas if r.result()]
    exemplos = 0
    for nome, pagina in escolhidas.items():
        feitos, erros = conferir_codigo(pagina, resultados)
        exemplos += feitos
        problemas += [f"{nome}: {e}" for e in erros + projetos[nome].result()]

    print(f"{len(escolhidas)} páginas, {exemplos} exemplos executados, {len(fora)} links externos"
          f"{'' if '--externos' in sys.argv else ' (não testados; use --externos)'}.")
    for p in problemas:
        print(" -", p)
    print("Nenhum problema encontrado." if not problemas else f"{len(problemas)} problema(s).")
    return bool(problemas)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(principal())
