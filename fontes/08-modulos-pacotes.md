=== modulos/08-modulos-pacotes/01-o-que-sao-modulos.html | O que são módulos | Um arquivo .py que outros programas podem usar, o que acontece no instante do import e por que dividir o código.
## Antes de começar {#antes-de-comecar}

Três problemas do módulo 7, para resolver sem consultar. Se dois deles travarem, revise os capítulos indicados antes de seguir.

:::exercicio basico Aquecimento: nota de um filme
Escreva `ler_nota(texto)`, que converte o texto em um inteiro de 0 a 5. Se não for um número, lance `ValueError` com a mensagem `nota inválida: 'ótimo'`, mantendo a exceção original como causa. Fora da faixa, lance `ValueError` com a mensagem `a nota vai de 0 a 5, e não 9`.

:::solucao
```python
def ler_nota(texto: str) -> int:
    try:
        nota = int(texto)
    except ValueError as erro:
        raise ValueError(f"nota inválida: {texto!r}") from erro
    if not 0 <= nota <= 5:
        raise ValueError(f"a nota vai de 0 a 5, e não {nota}")
    return nota


for texto in ("4", "ótimo", "9"):
    try:
        print(ler_nota(texto))
    except ValueError as erro:
        print(erro, "| causa:", type(erro.__cause__).__name__)
```

```saida
4
nota inválida: 'ótimo' | causa: ValueError
a nota vai de 0 a 5, e não 9 | causa: NoneType
```

Para revisar: [raise e encadeamento](/modulos/07-excecoes/05-raise-e-encadeamento.html#from).
:::
:::

:::exercicio basico Aquecimento: carona cheia
Crie a exceção `CaronaCheia`, com o atributo `lugares`, e a função `embarcar(passageiros, nome, lugares)`, que acrescenta o nome à lista ou lança a exceção. Ao capturar, mostre `Não cabe: o carro leva 2`, usando o atributo.

:::solucao
```python
class CaronaCheia(Exception):
    """Não há lugar para mais uma pessoa."""

    def __init__(self, lugares: int) -> None:
        super().__init__(f"todos os {lugares} lugares estão ocupados")
        self.lugares = lugares


def embarcar(passageiros: list[str], nome: str, lugares: int) -> None:
    if len(passageiros) >= lugares:
        raise CaronaCheia(lugares)
    passageiros.append(nome)


carro: list[str] = []
try:
    for nome in ("Lia", "Rui", "Ana"):
        embarcar(carro, nome, 2)
except CaronaCheia as erro:
    print("Não cabe: o carro leva", erro.lugares)
print(carro)
```

```saida
Não cabe: o carro leva 2
['Lia', 'Rui']
```

Para revisar: [exceções personalizadas](/modulos/07-excecoes/06-excecoes-personalizadas.html#dados).
:::
:::

:::exercicio basico Aquecimento: um lote com falhas
Escreva `duracoes(textos)`, que converte textos como `"3:25"` em segundos e devolve duas coisas: a lista dos valores convertidos e a lista dos textos recusados. Teste com `["3:25", "x", "0:40", "2:"]`.

:::solucao
```python
def duracoes(textos: list[str]) -> tuple[list[int], list[str]]:
    segundos, recusados = [], []
    for texto in textos:
        try:
            minutos, resto = texto.split(":")
            segundos.append(int(minutos) * 60 + int(resto))
        except ValueError:
            recusados.append(texto)
    return segundos, recusados


print(duracoes(["3:25", "x", "0:40", "2:"]))
```

```saida
([205, 40], ['x', '2:'])
```

Para revisar: [quando capturar e quando propagar](/modulos/07-excecoes/07-capturar-ou-propagar.html#fronteiras).
:::
:::

## O que é {#o-que-e}

Um **módulo** é um arquivo `.py` cujo conteúdo outros arquivos podem usar. Não existe uma marca especial: **todo** arquivo Python que você escreveu até hoje já é um módulo.

Você usa módulos desde o começo, com `import random` e `import json`. E, no [módulo 4](/modulos/04-funcoes/13-organizacao.html#reutilizar), criou o primeiro seu. Agora é hora de entender o que acontece por trás do `import` e de dividir um programa de verdade.

:::nota Duas palavras iguais
Este curso também é dividido em "módulos". Daqui em diante, sempre que o texto falar de código, módulo é um arquivo `.py`.
:::

## Por que existe {#por-que-existe}

O Gerenciamento financeiro terminou com quase quinhentas linhas em um arquivo só. Ele funciona, mas já incomoda:

| Problema de um arquivo único | O que os módulos oferecem |
|---|---|
| Encontrar uma função exige rolar a tela ou usar a busca | Cada assunto fica em um arquivo com nome próprio |
| Duas funções não podem ter o mesmo nome | Cada módulo tem os próprios nomes |
| Para reutilizar uma função, é preciso copiá-la | Basta importá-la |
| Duas pessoas editam o mesmo arquivo e se atrapalham | Cada uma trabalha em um arquivo |
| Um teste precisa carregar o programa inteiro | O teste importa só o que vai conferir |

## De onde vêm os módulos {#origens}

| Origem | Exemplos | Como obter |
|---|---|---|
| **Biblioteca padrão** | `math`, `json`, `pathlib` | Já vem com o Python |
| **Terceiros** | `emoji`, `requests` | Instalação com o `pip`, no [capítulo 9](09-pip-pypi.html) |
| **Seus** | `formatos.py` | Você escreve |

O `import` é igual para os três. Um módulo importado é um **objeto**, como tudo em Python, e mostra de onde veio:

```python
import json
import math

print(type(json))
print(json.__name__, json.__file__.endswith("__init__.py"))
print(math.sqrt(81), math.__name__)
```

```saida
<class 'module'>
json True
9.0 math
```

O atributo `__file__` guarda o caminho do arquivo. Alguns módulos, como `math`, são escritos em C e podem não ter um arquivo `.py` para mostrar.

## Cada módulo tem os próprios nomes {#nomes}

Um módulo funciona como uma caixa com etiqueta. Para pegar algo dentro dela, escreve-se o nome da caixa, um ponto e o nome do conteúdo:

```python arquivo="cozinha.py" modulo="1"
"""Medidas de cozinha."""
XICARA = 240


def converter(xicaras: float) -> float:
    """Converte xícaras em mililitros."""
    return xicaras * XICARA
```

```python arquivo="estrada.py" modulo="1"
"""Medidas de estrada."""
MILHA = 1.609


def converter(milhas: float) -> float:
    """Converte milhas em quilômetros."""
    return milhas * MILHA
```

```python arquivo="viagem.py"
import cozinha
import estrada

print(cozinha.converter(2), "ml")
print(estrada.converter(100), "km")
```

```saida
480 ml
160.9 km
```

As duas funções se chamam `converter` e convivem sem conflito. A técnica tem um nome: cada módulo é um **espaço de nomes** (*namespace*). Repare que `converter`, dentro de `cozinha.py`, enxerga `XICARA` sem prefixo, porque os dois estão na mesma caixa.

:::pratica Como ler os blocos deste módulo
Quando um bloco de código tem um nome de arquivo no topo, grave-o com esse nome. Todos os arquivos de um exemplo ficam na **mesma pasta**, e você executa o último. Crie uma pasta nova para cada capítulo.
:::

## O que o import faz {#o-que-o-import-faz}

<figure class="diagrama"><svg viewBox="0 0 700 210" role="img" aria-label="Etapas do import cozinha. Primeiro, o Python verifica se o módulo já foi carregado. Se sim, usa o mesmo objeto. Se não, procura o arquivo, executa do começo ao fim e guarda o resultado. Nos dois casos, cria o nome no arquivo que importou">
<text class="mono forte" x="10" y="22">import cozinha</text>
<rect class="d-aqui" x="10" y="40" width="150" height="56" rx="6"/><text class="meio forte" x="85" y="64">Já carregado?</text><text class="meio mono peq" x="85" y="83">sys.modules</text>
<path class="d-seta" d="M160 68H197"/><text class="meio peq" x="178" y="60">não</text>
<rect class="d-azul" x="200" y="40" width="140" height="56" rx="6"/><text class="meio forte" x="270" y="64">1. Procura</text><text class="meio peq" x="270" y="83">o arquivo</text>
<path class="d-seta" d="M340 68H367"/>
<rect class="d-azul" x="370" y="40" width="150" height="56" rx="6"/><text class="meio forte" x="445" y="64">2. Executa</text><text class="meio peq" x="445" y="83">do começo ao fim</text>
<path class="d-seta" d="M520 68H547"/>
<rect class="d-azul" x="550" y="40" width="140" height="56" rx="6"/><text class="meio forte" x="620" y="64">3. Guarda</text><text class="meio peq" x="620" y="83">o objeto pronto</text>
<path class="d-linha" d="M85 96V165"/><path class="d-seta" d="M85 165H247"/><text class="peq" x="96" y="125">sim</text>
<path class="d-linha" d="M620 96V165"/><path class="d-seta" d="M620 165H453"/>
<rect class="d-verde" x="250" y="140" width="200" height="50" rx="6"/><text class="meio forte" x="350" y="161">Cria o nome</text><text class="meio peq" x="350" y="180">no arquivo que importou</text>
</svg><figcaption>O conteúdo de um módulo só é executado na primeira vez. Depois, todos recebem o mesmo objeto.</figcaption></figure>

Dois detalhes desse desenho explicam quase todas as surpresas com módulos. Veja-os acontecer:

```python arquivo="farol.py" modulo="1"
print("farol.py está sendo executado")
luz = "apagada"
```

```python arquivo="porto.py"
print("antes do import")
import farol
import farol

print("a luz está", farol.luz)
farol.luz = "acesa"

import farol

print("a luz está", farol.luz)
```

```saida
antes do import
farol.py está sendo executado
a luz está apagada
a luz está acesa
```

1. **Importar é executar.** O `print` dentro de `farol.py` apareceu. Um `def` ou um `class` também é executado: é isso que cria a função ou a classe. O corpo da função, não, até que alguém a chame.
2. **Só uma vez por programa.** Os outros dois `import` encontraram o módulo pronto. Por isso `luz` continuou `"acesa"`.

A segunda regra traz uma consequência agradável: dez arquivos podem importar `json` sem custo nem repetição.

### A pasta __pycache__ {#pycache}

Depois do primeiro `import` de um módulo seu, aparece uma pasta `__pycache__`. Nela o Python guarda uma versão já traduzida do módulo, com extensão `.pyc`, para começar mais rápido na próxima vez. Se o arquivo `.py` mudar, a versão é refeita. Você pode apagar a pasta sem medo e deve deixá-la fora do Git.

## Explorar um módulo {#explorar}

`dir` lista os nomes de um módulo, e `help` mostra a documentação. Os dois funcionam com qualquer módulo, inclusive os seus:

```python arquivo="explorar.py"
import cozinha

print([nome for nome in dir(cozinha) if not nome.startswith("_")])
print(cozinha.__doc__)
print(cozinha.converter.__doc__)
```

```saida
['XICARA', 'converter']
Medidas de cozinha.
Converte xícaras em mililitros.
```

No terminal, `python -m pydoc cozinha` mostra a mesma documentação, já organizada. É uma boa razão para escrever docstrings.

## Exemplo prático: um módulo, dois programas {#exemplo-pratico}

Uma professora de música tem dois programas: um mostra a agenda da semana, e o outro calcula quanto tempo cada aluno estudou. Os dois precisam converter horários. Em vez de copiar as funções, ela criou um módulo:

```python arquivo="horas.py" modulo="1"
"""Conversão entre textos como '1h30' e minutos."""


def para_minutos(texto: str) -> int:
    """Converte '1h30' em 90. Gera ValueError se o formato estiver errado."""
    horas, minutos = texto.split("h")
    return int(horas) * 60 + int(minutos or 0)


def para_texto(minutos: int) -> str:
    """Converte 90 em '1h30'."""
    return f"{minutos // 60}h{minutos % 60:02}"
```

```python arquivo="agenda.py"
import horas

inicio = horas.para_minutos("14h")
for aluno, duracao in {"Lia": "0h45", "Rui": "1h"}.items():
    fim = inicio + horas.para_minutos(duracao)
    print(f"{aluno}: das {horas.para_texto(inicio)} às {horas.para_texto(fim)}")
    inicio = fim
```

```saida
Lia: das 14h00 às 14h45
Rui: das 14h45 às 15h45
```

```python arquivo="estudo.py"
import horas

sessoes = ["0h40", "1h15", "0h50"]
total = sum(horas.para_minutos(sessao) for sessao in sessoes)
print("Total da semana:", horas.para_texto(total))
```

```saida
Total da semana: 2h45
```

**Análise.**

- Se um dia for preciso aceitar `14:30`, a mudança acontece em um arquivo, e os dois programas ganham o recurso.
- `horas.py` não usa `print` nem `input`. Isso permite que uma agenda no terminal e um relatório usem a mesma função.
- O nome do módulo completa o da função: `horas.para_minutos` se lê quase como uma frase. Uma função chamada `horas.converter_horas_para_minutos` repetiria a informação.

## Erros comuns {#erros-comuns}

**Escrever a extensão.** `import horas.py` gera `ModuleNotFoundError: No module named 'horas.py'; 'horas' is not a package`. O nome é `horas`.

**Usar hífen, espaço ou número no começo do nome.** `minhas-horas.py` não pode ser importado, porque o Python leria uma subtração. Use `minhas_horas.py`.

**Editar o módulo com o interpretador aberto.** O interativo continua com a versão antiga, por causa da regra "só uma vez". Feche-o e abra de novo.

**Dar a um arquivo o nome de um módulo do Python.** Um `random.py` seu esconde o original. O [próximo capítulo](02-import-from-alias.html#sombra) mostra como reconhecer o problema.

## Boas práticas {#boas-praticas}

- Nomes de módulo curtos, em minúsculas, com `_` se necessário.
- Um assunto por módulo. Se o nome precisar de "e", talvez sejam dois.
- Comece o arquivo com uma docstring que diga o que há nele.
- Não divida cedo demais. Um programa de cem linhas vive bem em um arquivo.

## Exercícios {#exercicios}

:::exercicio basico Preveja a saída
Há dois arquivos na mesma pasta. O que aparece ao executar `festa.py`?

```python arquivo="bolo.py" modulo="1"
print("assando")


def cortar():
    print("cortando")


fatias = 8
```

```python arquivo="festa.py" pular="1"
import bolo

print(bolo.fatias)
bolo.cortar()
import bolo
```

:::solucao
```python arquivo="festa.py"
import bolo

print(bolo.fatias)
bolo.cortar()
import bolo
```

```saida
assando
8
cortando
```

O `print` solto executa no `import`. O que está dentro da função, só na chamada. O segundo `import` não executa nada.
:::
:::

:::exercicio basico Um módulo de textos
Crie `textos.py`, com a função `encurtar(texto, limite)`, que corta o texto e acrescenta `...` quando ele passa do limite, e `iniciais(nome)`, que devolve `"L. R."` para `"Lia Reis"`. Em outro arquivo, importe o módulo e use as duas.

:::solucao
```python arquivo="textos.py" modulo="1"
"""Funções para exibir textos em pouco espaço."""


def encurtar(texto: str, limite: int) -> str:
    """Corta o texto e marca o corte com reticências."""
    if len(texto) <= limite:
        return texto
    return texto[: limite - 3].rstrip() + "..."


def iniciais(nome: str) -> str:
    """Converte 'Lia Reis' em 'L. R.'."""
    return " ".join(f"{parte[0].upper()}." for parte in nome.split())
```

```python arquivo="cartaz.py"
import textos

print(textos.encurtar("O Auto da Compadecida", 12))
print(textos.encurtar("Central", 12))
print(textos.iniciais("Lia Reis"))
```

```saida
O Auto da...
Central
L. R.
```
:::
:::

:::exercicio basico De onde veio?
Sem executar, diga a origem de cada módulo: biblioteca padrão, terceiros ou seu. Depois, descreva como confirmar. `statistics`, `cozinha`, `requests`, `csv`.

:::solucao
`statistics` e `csv` são da biblioteca padrão, `requests` é de terceiros, e `cozinha` é seu.

Para confirmar, há a [lista oficial](https://docs.python.org/pt-br/3/library/index.html), e também um conjunto com todos os nomes da biblioteca padrão:

```python
import sys

for nome in ("statistics", "cozinha", "requests", "csv"):
    print(nome, nome in sys.stdlib_module_names)
```

```saida
statistics True
cozinha False
requests False
csv True
```

Se o módulo estiver instalado, `nome.__file__` mostra a pasta: os de terceiros ficam em `site-packages`.
:::
:::

:::exercicio intermediario Ficha de um módulo
Escreva `ficha(modulo)`, que recebe um módulo já importado e mostra a primeira linha da docstring dele e, para cada **função** pública, o nome e a primeira linha da documentação. Teste com `horas` e com `textwrap`, da biblioteca padrão.

:::solucao Travou? Uma dica
`vars(modulo)` devolve um dicionário com os nomes e os valores do módulo. `inspect.isfunction(valor)`, da biblioteca padrão, diz se um valor é uma função escrita em Python.
:::

:::solucao
```python arquivo="ficha.py"
import inspect
import textwrap

import horas


def primeira_linha(documentacao: str | None) -> str:
    return documentacao.strip().splitlines()[0] if documentacao else "(sem documentação)"


def ficha(modulo) -> None:
    """Mostra um resumo do módulo e das funções públicas."""
    print(f"{modulo.__name__}: {primeira_linha(modulo.__doc__)}")
    for nome, valor in sorted(vars(modulo).items()):
        if inspect.isfunction(valor) and not nome.startswith("_"):
            print(f"  {nome}: {primeira_linha(valor.__doc__)}")


ficha(horas)
ficha(textwrap)
```

```saida
horas: Conversão entre textos como '1h30' e minutos.
  para_minutos: Converte '1h30' em 90. Gera ValueError se o formato estiver errado.
  para_texto: Converte 90 em '1h30'.
textwrap: Text wrapping and filling.
  dedent: Remove any common leading whitespace from every line in `text`.
  fill: Fill a single paragraph of text, returning a new string.
  indent: Adds 'prefix' to the beginning of selected lines in 'text'.
  shorten: Collapse and truncate the given text to fit in the given width.
  wrap: Wrap a single paragraph of text, returning a list of wrapped lines.
```

Uma função recebeu um **módulo** como argumento. Ele é um objeto como outro qualquer, e é isso que ferramentas como o `pydoc` e o seu editor aproveitam.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Organização do código em funções](/modulos/04-funcoes/13-organizacao.html#reutilizar)
- Próximo passo: [import, from e alias](02-import-from-alias.html)
- Documentação oficial: [módulos](https://docs.python.org/pt-br/3/tutorial/modules.html), do tutorial


=== modulos/08-modulos-pacotes/02-import-from-alias.html | import, from e alias | As formas de importar, o que cada uma cria, onde o Python procura os módulos e o que fazer quando ele não encontra.
## O que é {#o-que-e}

Há mais de uma maneira de importar. Todas executam o módulo do mesmo jeito. A diferença está em **que nome** passa a existir no seu arquivo:

| Instrução | Nome criado | Uso |
|---|---|---|
| `import math` | `math` | `math.sqrt(9)` |
| `from math import sqrt` | `sqrt` | `sqrt(9)` |
| `from math import sqrt as raiz` | `raiz` | `raiz(9)` |
| `import statistics as est` | `est` | `est.mean([1, 2])` |
| `from math import *` | Todos os nomes públicos | Evite |

```python
import statistics as est
from datetime import date, timedelta
from math import pi

print(est.median([4, 9, 5]))
print(date(2026, 12, 30) + timedelta(days=5))
print(round(pi, 4))
```

```saida
5
2027-01-04
3.1416
```

## Qual usar {#qual-usar}

As duas primeiras formas são boas. A escolha é de clareza:

| Prefira | Quando | Exemplo |
|---|---|---|
| `import modulo` | O nome solto seria vago | `json.load`, `random.choice`, `shutil.move` |
| `from modulo import nome` | O nome já diz tudo, ou é uma classe | `Path`, `date`, `Counter`, `dataclass` |
| `as` | Há um conflito, ou o apelido é uma convenção | `import numpy as np` |

Lendo `load(arquivo)` no meio de um programa, ninguém sabe se é JSON, TOML ou outra coisa. Com `json.load(arquivo)`, a dúvida não existe.

O `as` resolve conflitos, como dois módulos com uma função de mesmo nome. Fora isso, use só os apelidos que a comunidade inteira conhece. `import random as r` economiza cinco letras e custa a compreensão de quem lê.

## Por que evitar o asterisco {#asterisco}

`from modulo import *` traz todos os nomes públicos, sem dizer quais. Ele pode substituir uma função que você já usava:

```python
print(pow(2, 10), pow(2, 10, 7))

from math import *

print(pow(2, 10))
try:
    print(pow(2, 10, 7))
except TypeError as erro:
    print(erro)
```

```saida
1024 2
1024.0
pow expected 2 arguments, got 3
```

O `pow` embutido foi trocado pelo de `math`, sem aviso. Além disso, o editor deixa de saber de onde vem cada nome, e uma versão nova da biblioteca pode trazer nomes a mais. O asterisco é aceitável em um teste rápido no modo interativo e, às vezes, no arquivo de testes de um projeto pequeno.

## from copia o nome, e não a ligação {#copia}

`from` cria no seu arquivo um nome que aponta para o mesmo valor. Se depois o módulo trocar o valor **dele**, o seu nome continua apontando para o antigo:

```python arquivo="radio.py" modulo="1"
volume = 5


def aumentar() -> None:
    global volume
    volume += 1
```

```python arquivo="sala.py"
import radio
from radio import volume

radio.aumentar()
print(volume, radio.volume)
```

```saida
5 6
```

Com funções, classes e constantes isso não importa, porque ninguém as troca. Com um valor que muda, acesse-o pelo módulo, como em `radio.volume`. Melhor ainda é não guardar em um módulo um estado que muda: coloque-o em um objeto.

## Onde o Python procura {#onde}

Ao encontrar `import horas`, o Python procura, nesta ordem:

1. entre os módulos **embutidos** no interpretador, como `sys` e `time`;
2. na pasta do **programa que você executou**;
3. nas pastas da variável de ambiente `PYTHONPATH`, se ela existir;
4. na **biblioteca padrão**;
5. na pasta `site-packages`, onde o `pip` instala.

Os itens de 2 a 5 estão na lista `sys.path`, e a busca para no primeiro que servir.

```python pular="1"
import sys

for pasta in sys.path:
    print(pasta)
```

```saida pular="1"
C:\estudos
C:\Users\lia\AppData\Local\Programs\Python\Python315\python315.zip
C:\Users\lia\AppData\Local\Programs\Python\Python315\DLLs
C:\Users\lia\AppData\Local\Programs\Python\Python315\Lib
C:\Users\lia\AppData\Local\Programs\Python\Python315
C:\Users\lia\AppData\Local\Programs\Python\Python315\Lib\site-packages
```

A lista muda de um computador para outro. O primeiro item é a pasta **do arquivo executado**, e não a pasta em que o terminal está. É o contrário do que acontece com `open("dados.txt")`, que parte da [pasta de trabalho](/modulos/06-strings-datas-arquivos/06-leitura-de-arquivos.html#onde).

:::atencao Não mexa em sys.path
Na internet, você encontrará a sugestão de acrescentar pastas a `sys.path` para um `import` funcionar. Isso só esconde o problema e quebra em outro computador. A solução é organizar o projeto em um [pacote](04-pacotes.html) e executá-lo do jeito certo.
:::

## Quando não encontra {#erros-de-import}

Três mensagens, três causas diferentes:

```python
import importlib

for modulo, nome in (("matematica", "raiz"), ("math", "raiz"), ("math.sqrt", "")):
    try:
        conteudo = importlib.import_module(modulo)
        getattr(conteudo, nome)
    except (ImportError, AttributeError) as erro:
        print(f"{type(erro).__name__}: {erro}")
```

```saida
ModuleNotFoundError: No module named 'matematica'
AttributeError: module 'math' has no attribute 'raiz'
ModuleNotFoundError: No module named 'math.sqrt'; 'math' is not a package
```

(`importlib.import_module` faz o mesmo que `import`, com o nome em um texto.)

| Mensagem | Significado | O que conferir |
|---|---|---|
| `No module named 'x'` | O arquivo não foi encontrado | Nome, pasta e, se for de terceiros, a instalação |
| `cannot import name 'y' from 'x'` | O módulo existe, mas não tem esse nome | A grafia e a versão da biblioteca |
| `module 'x' has no attribute 'y'` | O mesmo, com `x.y` | Idem. Veja também se `x` é o módulo que você pensa |
| `'x' is not a package` | Você escreveu `x.y` e `x` não é uma pasta | Use `from x import y` |

`ModuleNotFoundError` é um tipo de `ImportError`. Para reagir aos dois, capture `ImportError`.

## Quando um arquivo seu esconde outro {#sombra}

Como a pasta do programa vem antes da biblioteca padrão, um arquivo seu chamado `random.py` **vence** o original. O efeito aparece até em outro programa da mesma pasta:

```python arquivo="random.py" modulo="proximo"
numero_da_sorte = 7
```

```python arquivo="sorteio.py" erro="has the same name as the standard library module"
import random

print(random.randint(1, 6))
```

```saida
Traceback (most recent call last):
  File "C:\estudos\sorteio.py", line 3, in <module>
    print(random.randint(1, 6))
          ^^^^^^^^^^^^^^
AttributeError: module 'random' has no attribute 'randint' (consider renaming 'C:\estudos\random.py' since it has the same name as the standard library module named 'random' and prevents importing that standard library module)
```

As versões recentes do Python sugerem a causa entre parênteses. As antigas param em `has no attribute 'randint'`. Nos dois casos, renomeie o **seu** arquivo. Nomes que costumam causar isso: `random`, `calendar`, `statistics`, `email`, `test`, `types`, `token` e `code`.

Para saber que arquivo foi importado de fato, mostre `random.__file__`.

## Ordem e lugar dos imports {#ordem}

Por convenção, os `import` ficam no topo do arquivo, depois da docstring, em três grupos separados por uma linha em branco e em ordem alfabética:

```python pular="1"
"""Envia o boletim semanal."""

import json
from pathlib import Path

import requests

import formatos
from cadastro import Leitor
```

Biblioteca padrão, terceiros, seus. Quem abre o arquivo descobre em três segundos do que ele depende. Ferramentas como o Ruff, do módulo 12, arrumam a ordem sozinhas.

Um `import` **dentro de uma função** é permitido e tem dois usos legítimos: uma biblioteca pesada que só uma opção rara do programa utiliza, e uma biblioteca opcional que pode não estar instalada. Fora desses casos, mantenha-os no topo.

```python
def exibir(texto: str) -> None:
    """Mostra o texto colorido, se a biblioteca opcional existir."""
    try:
        import biblioteca_de_cores
    except ImportError:
        print(texto)
    else:
        biblioteca_de_cores.mostrar(texto, "verde")


exibir("Backup concluído.")
```

```saida
Backup concluído.
```

## Erros comuns {#erros-comuns}

**Misturar `import datetime` e `from datetime import datetime`.** O módulo e a classe têm o mesmo nome, e a segunda linha substitui a primeira. Escolha uma forma para o arquivo inteiro. Este curso usa `from datetime import date, datetime`.

**Criar uma variável com o nome do módulo.** Depois de `json = json.dumps(dados)`, o módulo ficou inacessível no resto do arquivo.

**Deixar imports sem uso.** Eles confundem quem lê e atrasam a abertura do programa. O VS Code os mostra apagados.

**Executar o arquivo errado.** Se `import horas` falha e o arquivo existe, confira a pasta em que está o programa **executado**. É a partir dela que a busca começa.

## Exercícios {#exercicios}

:::exercicio basico Que nomes existem?
Depois de cada trecho, diga quais nomes novos podem ser usados e se `sqrt(4)` funciona.

1. `import math`
2. `from math import sqrt, pi`
3. `import math as m`
4. `from math import sqrt as raiz`

:::solucao
1. Só `math`. `sqrt(4)` gera `NameError`. O certo é `math.sqrt(4)`.
2. `sqrt` e `pi`. Funciona. Já `math.pi` geraria `NameError`, porque o nome `math` não foi criado.
3. Só `m`. Não funciona. O certo é `m.sqrt(4)`.
4. Só `raiz`. Não funciona. O certo é `raiz(4)`.
:::
:::

:::exercicio basico Sem asterisco
Reescreva os `import` para que fique claro de onde vem cada nome, sem mudar o restante.

```python
from math import *
from random import *

seed(3)
lado = randint(2, 9)
print(floor(lado * sqrt(2)) > 0)
```

:::solucao
```python
from math import floor, sqrt
from random import randint, seed

seed(3)
lado = randint(2, 9)
print(floor(lado * sqrt(2)) > 0)
```

```saida
True
```

A outra solução é `import math` e `import random`, com `math.floor`, `random.seed` e assim por diante. Para `random`, ela é até melhor: `random.seed(3)` é mais claro do que `seed(3)`.
:::
:::

:::exercicio basico Arrume o cabeçalho
Coloque estes `import` na ordem e nos grupos recomendados. `placar` e `jogador` são arquivos do projeto, e `rich` é de terceiros.

```texto
import placar
from rich.table import Table
import sys
from jogador import Jogador
import json
from collections import Counter
```

:::solucao
```texto
import json
import sys
from collections import Counter

from rich.table import Table

import placar
from jogador import Jogador
```

Dentro de cada grupo, as linhas com `import` costumam vir antes das com `from`. Há quem misture as duas em uma só ordem alfabética. O importante é o projeto inteiro seguir a mesma regra.
:::
:::

:::exercicio basico Qual é a causa?
Diga a causa provável e a correção de cada mensagem.

1. `ModuleNotFoundError: No module named 'pathlb'`
2. `ImportError: cannot import name 'Date' from 'datetime'`
3. `AttributeError: module 'csv' has no attribute 'reader'`, em uma pasta que tem um arquivo `csv.py`
4. `ModuleNotFoundError: No module named 'requests'`

:::solucao
1. Erro de digitação. É `pathlib`.
2. O módulo existe, mas o nome é `date`, em minúsculas.
3. O arquivo `csv.py` da pasta escondeu o da biblioteca padrão. Renomeie-o.
4. `requests` é de terceiros e não está instalado no Python que executou o programa. O [capítulo 9](09-pip-pypi.html) trata disso.
:::
:::

:::exercicio intermediario O placar que não muda
O programa abaixo mostra `0 a 0` para sempre. Explique o motivo e corrija de duas formas: mudando só o `import` e mudando o projeto do módulo.

```python arquivo="placar.py" modulo="1"
casa = 0
visitante = 0


def gol_da_casa():
    global casa
    casa += 1
```

```python arquivo="jogo.py"
from placar import casa, gol_da_casa, visitante

gol_da_casa()
print(casa, "a", visitante)
```

```saida
0 a 0
```

:::solucao
`from placar import casa` criou em `jogo.py` um nome próprio, que aponta para o 0 inicial. `gol_da_casa` troca o valor do nome `casa` **de placar.py**.

Mudando só o `import`:

```python arquivo="jogo.py"
import placar

placar.gol_da_casa()
print(placar.casa, "a", placar.visitante)
```

```saida
1 a 0
```

Mudando o projeto, o estado passa para um objeto:

```python arquivo="placar.py" modulo="1"
from dataclasses import dataclass


@dataclass
class Placar:
    casa: int = 0
    visitante: int = 0

    def __str__(self) -> str:
        return f"{self.casa} a {self.visitante}"
```

```python arquivo="jogo.py"
from placar import Placar

final = Placar()
final.casa += 1
print(final)
```

```saida
1 a 0
```

A segunda é superior: o `global` desaparece, e é possível ter vários placares ao mesmo tempo.
:::
:::

:::exercicio desafiador Detector de sombras
Escreva `sombras(pasta)`, que recebe um `Path` e devolve, em ordem alfabética, os nomes dos arquivos `.py` e das **pastas** que escondem um módulo da biblioteca padrão. Uma pasta só conta se tiver ao menos um arquivo `.py`. Teste em uma pasta criada pelo próprio programa.

:::solucao Travou? Uma dica
`sys.stdlib_module_names` contém todos os nomes. Para um arquivo, compare `caminho.stem`. Para uma pasta, `caminho.name`.
:::

:::solucao
```python
import sys
from pathlib import Path


def sombras(pasta: Path) -> list[str]:
    """Lista o que, na pasta, esconde um módulo da biblioteca padrão."""
    suspeitos = []
    for caminho in sorted(pasta.iterdir()):
        modulo = caminho.suffix == ".py" or (caminho.is_dir() and any(caminho.glob("*.py")))
        if modulo and caminho.stem in sys.stdlib_module_names:
            suspeitos.append(caminho.name)
    return suspeitos


projeto = Path("projeto")
for nome in ("calendar.py", "agenda.py", "email/envio.py", "json/dados.txt", "notas.txt"):
    arquivo = projeto / nome
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    arquivo.touch()
print(sombras(projeto))
```

```saida
['calendar.py', 'email']
```

Em uma pasta sem ponto no nome, `stem` e `name` são iguais, e por isso a comparação serve para os dois casos. Execute a função em uma pasta de estudos sua. É comum encontrar um `test.py` ou um `code.py` esquecido.
:::
:::

## Conteúdos relacionados {#relacionados}

- [O que são módulos](01-o-que-sao-modulos.html)
- Próximo passo: [criar módulos próprios](03-modulos-proprios.html)
- Documentação oficial: [a instrução `import`](https://docs.python.org/pt-br/3/reference/simple_stmts.html#the-import-statement) e [`sys.path`](https://docs.python.org/pt-br/3/library/sys.html#sys.path)


=== modulos/08-modulos-pacotes/03-modulos-proprios.html | Criação de módulos próprios, __name__ e __main__ | Como dividir um programa em arquivos, o que deixar público e como evitar que um import faça mais do que deveria.
## O que é {#o-que-e}

Criar um módulo é fácil: basta gravar um arquivo. O difícil é decidir **o que vai em cada um**. Este capítulo trata dessa decisão e dos três cuidados que fazem um módulo ser agradável de usar: não executar nada por surpresa, deixar claro o que é público e não depender de quem o importa.

## Anatomia de um bom módulo {#anatomia}

```python arquivo="ritmo.py"
"""Cálculos de ritmo de corrida.

O ritmo é dado em segundos por quilômetro.
"""

MARATONA_KM = 42.195


def calcular(km: float, segundos: int) -> float:
    """Devolve o ritmo. Gera ValueError se a distância não for positiva."""
    if km <= 0:
        raise ValueError(f"a distância deve ser positiva, e não {km}")
    return segundos / km


def em_texto(ritmo: float) -> str:
    """Converte 330.0 em '5:30'."""
    minutos, segundos = divmod(round(ritmo), 60)
    return f"{minutos}:{segundos:02}"


def _demonstrar() -> None:
    ritmo = calcular(10, 55 * 60)
    print(f"10 km em 55 min: ritmo de {em_texto(ritmo)}")
    print(f"Maratona nesse ritmo: {ritmo * MARATONA_KM / 3600:.1f} h")


if __name__ == "__main__":
    _demonstrar()
```

```saida
10 km em 55 min: ritmo de 5:30
Maratona nesse ritmo: 3.9 h
```

De cima para baixo: a docstring, as constantes, as funções e as classes e, no final, a parte que só interessa a quem executa o arquivo diretamente.

## __name__ e __main__ {#name}

Você usa `if __name__ == "__main__":` desde o [módulo 4](/modulos/04-funcoes/13-organizacao.html#main). Agora que já sabe que importar é executar, a razão fica clara. `__name__` diz **como** o arquivo entrou em ação:

```python arquivo="espelho.py" modulo="1"
print("meu __name__ é", __name__)
```

```sessao
> python espelho.py
meu __name__ é __main__

> python -c "import espelho"
meu __name__ é espelho
```

O arquivo que dá início ao programa recebe sempre o nome `__main__`. Os importados recebem o próprio. Com a condição, um módulo ganha duas vidas: fornece funções a outros e, sozinho, faz uma demonstração, um teste ou o trabalho completo.

(`python -c` executa o código escrito entre aspas. É útil para experiências de uma linha.)

### python -m {#m}

`python -m nome` procura o módulo como o `import` faria e o executa como programa. Por isso ele não leva `.py`. Você já usou essa forma em `python -m pip`, e muitos módulos da biblioteca padrão têm uma vida própria no terminal:

```sessao
> python -m calendar 2027 1
    January 2027
Mo Tu We Th Fr Sa Su
             1  2  3
 4  5  6  7  8  9 10
11 12 13 14 15 16 17
18 19 20 21 22 23 24
25 26 27 28 29 30 31
```

## Um import não pode surpreender {#efeitos}

Quem escreve `import relatorio` espera ganhar funções, e não ver uma pergunta na tela nem um arquivo apagado. Compare:

```python arquivo="relatorio_ruim.py" pular="1"
nome = input("Nome do arquivo: ")
dados = open(nome, encoding="utf-8").read()


def contar_linhas():
    return len(dados.splitlines())
```

Ninguém consegue usar `contar_linhas` sem responder à pergunta, e um teste ficaria parado esperando. A correção é a mesma do módulo 4: o que **age** vai para uma função, e o que a função precisa chega por parâmetro.

| Pode ficar solto no módulo | Deve ficar em uma função |
|---|---|
| `import`, `def`, `class` | `input`, `print` |
| Constantes | Abrir arquivos ou conexões |
| Expressões regulares compiladas | Cálculos demorados |
| Tabelas fixas, como um dicionário de estados | Ler a data de hoje |

A última linha da direita engana muita gente. `HOJE = date.today()` no topo de um módulo é calculado uma vez, no `import`. Em um programa que fica aberto durante a noite, a data estará errada no dia seguinte.

## O que é público {#publico}

Um nome que começa com `_` avisa: "é interno, pode mudar sem aviso". É a mesma [convenção das classes](/modulos/05-poo/07-encapsulamento.html). O Python não impede o acesso, mas o `*`, o `help` e o editor respeitam o aviso.

Há também a lista `__all__`, que declara a parte pública de modo explícito:

```python arquivo="clima.py" modulo="1"
"""Conversões de temperatura."""

__all__ = ["para_fahrenheit"]

FATOR = 9 / 5


def para_fahrenheit(celsius: float) -> float:
    return celsius * FATOR + 32


def arredondar(valor: float) -> float:
    return round(valor, 1)
```

```python
from clima import *

print(para_fahrenheit(25))
print("FATOR" in globals(), "arredondar" in globals())
```

```saida
77.0
False False
```

`__all__` controla só o asterisco e as ferramentas de documentação: `clima.arredondar` continua acessível. Em programas pequenos, o `_` é suficiente.

## Como dividir {#dividir}

Agrupe o que **muda pelo mesmo motivo**. Se o formato do arquivo mudar, quais funções você vai editar? Elas pertencem ao mesmo módulo.

| Divisão | Resultado |
|---|---|
| Por assunto: `ritmo.py`, `diario.py`, `graficos.py` | Cada mudança fica em um arquivo |
| Por tipo de coisa: `funcoes.py`, `classes.py`, `constantes.py` | Toda mudança mexe em três arquivos |
| `utils.py`, com tudo que sobrou | Um novo arquivo gigante, com outro nome |

Um bom teste é descrever o módulo em uma frase, sem usar "e". Essa qualidade se chama **coesão**.

### A direção das importações {#direcao}

Os módulos formam camadas. O programa principal importa as regras, e as regras **não** importam o programa principal:

<figure class="diagrama"><svg viewBox="0 0 700 150" role="img" aria-label="principal.py importa diario.py e ritmo.py. diario.py também importa ritmo.py. Nenhuma seta volta">
<rect class="d-caixa" x="10" y="50" width="170" height="52" rx="6"/><text class="meio mono forte" x="95" y="72">principal.py</text><text class="meio peq" x="95" y="91">conversa com a pessoa</text>
<rect class="d-azul" x="270" y="50" width="170" height="52" rx="6"/><text class="meio mono forte" x="355" y="72">diario.py</text><text class="meio peq" x="355" y="91">lê e grava o arquivo</text>
<rect class="d-verde" x="530" y="50" width="160" height="52" rx="6"/><text class="meio mono forte" x="610" y="72">ritmo.py</text><text class="meio peq" x="610" y="91">só cálculos</text>
<path class="d-seta" d="M180 76H267"/><text class="meio peq" x="224" y="68">importa</text>
<path class="d-seta" d="M440 76H527"/><text class="meio peq" x="484" y="68">importa</text>
<path class="d-linha" d="M95 50V22H610"/><path class="d-seta" d="M610 22V47"/>
</svg><figcaption>As setas apontam sempre para o módulo que sabe menos sobre o programa. Ele é o mais fácil de testar e de reaproveitar.</figcaption></figure>

## Quando dois módulos se importam {#circular}

Se `turma.py` importa `aluno.py` e `aluno.py` importa `turma.py`, o Python entra em um impasse: para terminar de executar o primeiro, precisa do segundo, que precisa do primeiro.

```python arquivo="turma.py" modulo="proximo"
from aluno import Aluno


class Turma:
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self.alunos = [Aluno("Lia", self)]
```

```python arquivo="aluno.py" modulo="proximo"
from turma import Turma


class Aluno:
    def __init__(self, nome: str, turma: Turma) -> None:
        self.nome = nome
        self.turma = turma
```

```python arquivo="escola.py" erro="cannot import name 'Turma'"
from turma import Turma

print(Turma("8A").alunos[0].nome)
```

```saida
Traceback (most recent call last):
  File "C:\estudos\escola.py", line 1, in <module>
    from turma import Turma
  File "C:\estudos\turma.py", line 1, in <module>
    from aluno import Aluno
  File "C:\estudos\aluno.py", line 1, in <module>
    from turma import Turma
ImportError: cannot import name 'Turma' from 'turma' (consider renaming 'C:\\estudos\\turma.py' if it has the same name as a library you intended to import)
```

Leia o caminho: `escola` pediu `turma`, que pediu `aluno`, que pediu `turma` de novo, quando a classe `Turma` ainda não existia. O nome do problema é **importação circular**. A sugestão entre parênteses não se aplica aqui: o sinal é o mesmo arquivo aparecer duas vezes no traceback. Em algumas versões, a mensagem diz `most likely due to a circular import`.

| Saída | Quando |
|---|---|
| Reunir as duas classes em um módulo | Elas só fazem sentido juntas, como aqui |
| Levar o que é comum para um terceiro módulo | Os dois precisam da mesma constante ou função |
| Inverter a dependência: receber por parâmetro | Um dos dois só usa o outro em um ponto |

Um círculo quase sempre indica que a divisão não seguiu o assunto. Mover o `import` para dentro de uma função faz o erro desaparecer, mas mantém o nó.

## Exemplo prático: diário de corridas {#exemplo-pratico}

Um programa anota corridas em um arquivo e mostra a evolução. Ele usa `ritmo.py`, do início do capítulo, e ganha mais dois módulos:

```python arquivo="ritmo.py" modulo="1"
"""Cálculos de ritmo de corrida, em segundos por quilômetro."""


def calcular(km: float, segundos: int) -> float:
    """Devolve o ritmo. Gera ValueError se a distância não for positiva."""
    if km <= 0:
        raise ValueError(f"a distância deve ser positiva, e não {km}")
    return segundos / km


def em_texto(ritmo: float) -> str:
    """Converte 330.0 em '5:30'."""
    minutos, segundos = divmod(round(ritmo), 60)
    return f"{minutos}:{segundos:02}"
```

```python arquivo="diario.py" modulo="1"
"""Guarda as corridas em um arquivo CSV."""
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import ritmo


@dataclass(frozen=True)
class Corrida:
    dia: date
    km: float
    segundos: int

    @property
    def ritmo(self) -> float:
        return ritmo.calcular(self.km, self.segundos)


def ler(caminho: Path) -> list[Corrida]:
    """Lê as corridas. Sem o arquivo, devolve uma lista vazia."""
    try:
        with open(caminho, encoding="utf-8", newline="") as arquivo:
            linhas = list(csv.reader(arquivo))
    except FileNotFoundError:
        return []
    return [Corrida(date.fromisoformat(dia), float(km), int(segundos)) for dia, km, segundos in linhas]


def acrescentar(caminho: Path, corrida: Corrida) -> None:
    """Grava uma corrida no final do arquivo."""
    with open(caminho, "a", encoding="utf-8", newline="") as arquivo:
        csv.writer(arquivo).writerow([corrida.dia, corrida.km, corrida.segundos])
```

```python arquivo="principal.py"
"""Mostra a evolução das corridas."""
from datetime import date
from pathlib import Path

import diario
import ritmo

ARQUIVO = Path("corridas.csv")


def main() -> None:
    for dia, km, minutos in ((3, 5, 31), (7, 5, 29), (12, 8, 46)):
        diario.acrescentar(ARQUIVO, diario.Corrida(date(2026, 5, dia), km, minutos * 60))
    for corrida in diario.ler(ARQUIVO):
        print(f"{corrida.dia:%d/%m}  {corrida.km:>4.1f} km  ritmo {ritmo.em_texto(corrida.ritmo)}")


if __name__ == "__main__":
    main()
```

```saida
03/05   5.0 km  ritmo 6:12
07/05   5.0 km  ritmo 5:48
12/05   8.0 km  ritmo 5:45
```

**Análise.**

- `ritmo.py` não sabe que existe um arquivo, e `diario.py` não sabe que existe uma tela. Trocar o CSV por JSON mexe em um módulo só.
- Dentro da classe, `ritmo.calcular` se refere ao módulo, embora a property também se chame `ritmo`. Funciona, porque a property só é acessível por `self`. Se a semelhança confundir você, importe com `from ritmo import calcular`.
- Os caminhos chegam por parâmetro. Um teste pode usar uma pasta temporária, sem tocar no diário verdadeiro.

## Erros comuns {#erros-comuns}

**Esquecer a condição no final.** Sem `if __name__ == "__main__":`, importar `principal` executaria o programa inteiro.

**Criar o módulo `utils`.** Ele começa com duas funções e vira o lugar onde tudo se perde. Dê o nome do assunto: `textos`, `datas`, `medidas`.

**Um módulo por função.** O extremo oposto também atrapalha. Cinquenta linhas sobre o mesmo assunto podem ficar juntas.

**Usar o módulo como variável global.** Guardar o usuário atual em `config.usuario`, e alterá-lo de vários lugares, traz de volta todos os problemas do `global`.

## Boas práticas {#boas-praticas}

- O programa principal é curto: lê, chama e mostra.
- Os módulos de regras não usam `input`, `print` nem caminhos fixos.
- Nenhuma importação em círculo.
- `_` nos nomes internos desde o primeiro dia. Tornar público depois é fácil. O contrário quebra o código dos outros.

## Exercícios {#exercicios}

:::exercicio basico Solto ou em função?
Para cada linha, diga se ela pode ficar solta no módulo: (1) `VOGAIS = "aeiou"`; (2) `inicio = datetime.now()`; (3) `CEP = re.compile(r"\d{5}-?\d{3}")`; (4) `usuarios = json.loads(Path("usuarios.json").read_text())`; (5) `class Pedido: ...`.

:::solucao
1. Pode. É uma constante.
2. Não. O valor seria o momento do `import`.
3. Pode. A expressão é compilada uma vez e não depende de nada externo.
4. Não. O `import` falharia se o arquivo não existisse, e os testes dependeriam dele. Crie `carregar_usuarios(caminho)`.
5. Pode. Definir uma classe não executa os métodos.
:::
:::

:::exercicio basico Dado de mentira
Crie `dados.py`, com a função `rolar(quantidade, faces=6)`, que devolve uma lista de números sorteados. Executado diretamente, o arquivo mostra uma rolagem de dois dados. Importado, não mostra nada.

:::solucao
```python arquivo="dados.py" modulo="1"
"""Rolagem de dados."""
import random


def rolar(quantidade: int, faces: int = 6) -> list[int]:
    """Sorteia um número de 1 a faces para cada dado."""
    return [random.randint(1, faces) for _ in range(quantidade)]


if __name__ == "__main__":
    print("Saiu:", *rolar(2))
```

```python arquivo="mesa.py"
import dados

resultado = dados.rolar(100, faces=20)
print(len(resultado), 1 <= min(resultado) <= max(resultado) <= 20)
```

```saida
100 True
```

Nada apareceu no `import`. Para ver a demonstração, execute `python dados.py`.
:::
:::

:::exercicio basico Conserte o módulo
Este módulo não pode ser testado nem reutilizado. Reescreva-o.

```texto
# desconto.py
preco = float(input("Preço: "))
idade = int(input("Idade: "))
if idade >= 60 or idade < 12:
    preco = preco / 2
print("Total:", preco)
```

:::solucao
```python arquivo="desconto.py" entrada="30|65"
"""Preço do ingresso conforme a idade."""


def preco_final(preco: float, idade: int) -> float:
    """Meia-entrada para menores de 12 anos e a partir dos 60."""
    return preco / 2 if idade >= 60 or idade < 12 else preco


def main() -> None:
    preco = float(input("Preço: "))
    idade = int(input("Idade: "))
    print("Total:", preco_final(preco, idade))


if __name__ == "__main__":
    main()
```

```saida
Preço: 30
Idade: 65
Total: 15.0
```

Agora `from desconto import preco_final` funciona em um site, em um teste ou em outro programa.
:::
:::

:::exercicio basico Em que arquivo?
Um aplicativo de receitas tem estas funções: `ler_receitas(caminho)`, `ajustar_porcoes(receita, pessoas)`, `mostrar_receita(receita)`, `gravar_receitas(caminho, receitas)`, `perguntar_opcao()` e `calcular_calorias(receita)`. Distribua-as em três módulos, dê nome a eles e diga quem importa quem.

:::solucao
| Módulo | Funções | Importa |
|---|---|---|
| `receitas.py` | `ajustar_porcoes`, `calcular_calorias` | Nenhum dos outros |
| `arquivo.py` | `ler_receitas`, `gravar_receitas` | `receitas`, se houver uma classe `Receita` |
| `principal.py` | `mostrar_receita`, `perguntar_opcao` e `main` | Os dois |

As setas vão do programa para as regras. Se `receitas.py` precisasse de algo de `principal.py`, a função estaria no lugar errado.
:::
:::

:::exercicio intermediario Desfaça o círculo
`pedido.py` precisa de `calcular_taxa`, de `entrega.py`. E `entrega.py` precisa de `PESO_MAXIMO`, de `pedido.py`. O programa não abre. Corrija sem colocar `import` dentro de funções.

```python arquivo="pedido.py" modulo="proximo"
from entrega import calcular_taxa

PESO_MAXIMO = 30


def total(valor, peso):
    return valor + calcular_taxa(peso)
```

```python arquivo="entrega.py" modulo="proximo"
from pedido import PESO_MAXIMO


def calcular_taxa(peso):
    if peso > PESO_MAXIMO:
        raise ValueError(f"o limite é de {PESO_MAXIMO} kg")
    return 5 + peso * 2
```

```python arquivo="caixa.py" erro="ImportError"
import pedido

print(pedido.total(50, 3))
```

:::solucao
O peso máximo é uma regra **da entrega**. Basta mudá-lo de lugar, e o segundo `import` desaparece:

```python arquivo="entrega.py" modulo="1"
"""Regras da entrega."""
PESO_MAXIMO = 30


def calcular_taxa(peso: float) -> float:
    """Calcula a taxa. Gera ValueError acima do peso máximo."""
    if peso > PESO_MAXIMO:
        raise ValueError(f"o limite é de {PESO_MAXIMO} kg")
    return 5 + peso * 2
```

```python arquivo="pedido.py" modulo="1"
"""Cálculo do pedido."""
from entrega import calcular_taxa


def total(valor: float, peso: float) -> float:
    return valor + calcular_taxa(peso)
```

```python arquivo="caixa.py"
import pedido

print(pedido.total(50, 3))
```

```saida
61
```

Antes de criar um terceiro módulo, pergunte a quem cada nome pertence. Muitas vezes, um deles só estava no arquivo errado.
:::
:::

:::exercicio desafiador Caça-palavras em três módulos
Escreva um programa que esconde palavras em uma grade de letras, na horizontal ou na vertical, e o divida em `grade.py` (regras), `palavras.py` (leitura das palavras de um arquivo) e `principal.py`. A grade recebe um objeto `random.Random`, para que um teste possa repetir o mesmo sorteio. Se uma palavra não couber em cem tentativas, lance uma exceção própria. Duas palavras podem se cruzar se a letra for a mesma.

```texto arquivo="palavras.txt"
python
modulo
pacote

classe
```

:::solucao Travou? Um caminho
1. Represente a grade por um dicionário de `(linha, coluna)` para letra. As casas vazias não estão nele.
2. Para esconder uma palavra, sorteie a direção e o começo, calcule a lista de posições e verifique se cada casa está vazia ou já tem a mesma letra.
3. Só no final preencha as casas vazias com letras sorteadas.
4. `random.Random(7)` cria um gerador independente, com os mesmos métodos do módulo `random`.
:::

:::solucao
```python arquivo="grade.py" modulo="1"
"""Monta a grade de um caça-palavras. Não lê arquivos nem usa a tela."""
import string
from random import Random


class NaoCoube(Exception):
    """A palavra não encontrou lugar na grade."""


class Grade:
    TENTATIVAS = 100

    def __init__(self, tamanho: int, sorteio: Random) -> None:
        self._tamanho = tamanho
        self._sorteio = sorteio
        self._letras: dict[tuple[int, int], str] = {}

    def esconder(self, palavra: str) -> None:
        """Coloca a palavra em um lugar sorteado. Gera NaoCoube."""
        folga = self._tamanho - len(palavra)
        if folga >= 0:
            for _ in range(self.TENTATIVAS):
                fixa = self._sorteio.randrange(self._tamanho)
                inicio = self._sorteio.randint(0, folga)
                deitada = self._sorteio.choice((True, False))
                casas = [(fixa, inicio + n) if deitada else (inicio + n, fixa) for n in range(len(palavra))]
                if all(self._letras.get(casa, letra) == letra for casa, letra in zip(casas, palavra, strict=True)):
                    self._letras.update(zip(casas, palavra, strict=True))
                    return
        raise NaoCoube(f"{palavra!r} não coube em uma grade de {self._tamanho}")

    def linhas(self, mostrar_respostas: bool = False) -> list[str]:
        """Devolve as linhas, com as casas vazias preenchidas."""
        def letra(casa: tuple[int, int]) -> str:
            vazia = "." if mostrar_respostas else self._sorteio.choice(string.ascii_lowercase)
            return self._letras.get(casa, vazia)

        tamanho = range(self._tamanho)
        return [" ".join(letra((linha, coluna)) for coluna in tamanho) for linha in tamanho]
```

```python arquivo="palavras.py" modulo="1"
"""Lê a lista de palavras."""
from pathlib import Path


def ler(caminho: Path) -> list[str]:
    """Lê uma palavra por linha e ignora as linhas vazias."""
    return [linha.strip() for linha in caminho.read_text(encoding="utf-8").splitlines() if linha.strip()]
```

```python arquivo="principal.py"
"""Cria um caça-palavras a partir de palavras.txt."""
from pathlib import Path
from random import Random

import palavras
from grade import Grade, NaoCoube


def main() -> None:
    lista = palavras.ler(Path("palavras.txt"))
    grade = Grade(10, Random(7))
    for palavra in lista:
        grade.esconder(palavra)
    letras = [linha.split() for linha in grade.linhas()]
    texto = [" ".join(linha) for linha in letras] + [" ".join(coluna) for coluna in zip(*letras, strict=True)]
    print("Todas escondidas:", all(any(" ".join(palavra) in linha for linha in texto) for palavra in lista))
    print("Tamanho:", len(letras), "x", len(letras[0]))
    try:
        Grade(5, Random()).esconder("python")
    except NaoCoube as erro:
        print(erro)


if __name__ == "__main__":
    main()
```

```saida
Todas escondidas: True
Tamanho: 10 x 10
'python' não coube em uma grade de 5
```

- Aqui, `main` confere o resultado em vez de exibir a grade. Para jogar, mostre `grade.linhas()`. Para ver as respostas, `grade.linhas(mostrar_respostas=True)`.
- Receber o `Random` pronto é a **injeção de dependência** do módulo 5. O jogo usa `Random()`, e o teste, `Random(7)`.
- `grade.py` não conhece o arquivo de palavras. Ele serve a um site que receba as palavras de um formulário.
:::
:::

## Conteúdos relacionados {#relacionados}

- [import, from e alias](02-import-from-alias.html)
- [Princípio da responsabilidade única](/modulos/05-poo/20-solid.html)
- Próximo passo: [pacotes e `__init__.py`](04-pacotes.html)
- Documentação oficial: [`__main__`](https://docs.python.org/pt-br/3/library/__main__.html)


=== modulos/08-modulos-pacotes/04-pacotes.html | Pacotes e __init__.py | Uma pasta de módulos que se comporta como um só, com uma entrada pública e um jeito certo de ser executada.
## O que é {#o-que-e}

Um **pacote** é uma pasta com módulos e um arquivo `__init__.py`. Se um módulo é uma gaveta, o pacote é o armário.

```texto
estudos/
    passeio.py
    trilhas/
        __init__.py
        distancia.py
        dificuldade.py
```

O `__init__.py` pode ficar vazio. A presença dele diz: "esta pasta é um pacote".

Você já usa pacotes: `json`, `collections` e `concurrent.futures` são pastas da biblioteca padrão.

## Por que existe {#por-que-existe}

Com três ou quatro módulos, uma pasta comum resolve. A partir daí, surgem necessidades novas:

- **agrupar** os arquivos que formam um programa e separá-los do resto, como testes e documentação;
- **evitar conflitos**: `trilhas.distancia` e `mapas.distancia` podem existir ao mesmo tempo;
- **oferecer uma entrada simples**, para que quem usa não precise saber em que arquivo está cada função;
- **instalar** o programa em outros computadores. O `pip` instala pacotes, e não arquivos soltos.

## Criar e importar {#criar}

```python arquivo="trilhas/__init__.py" modulo="1"
"""Ferramentas para planejar trilhas."""
```

```python arquivo="trilhas/distancia.py" modulo="1"
"""Cálculos de distância e tempo."""

KM_POR_HORA = 4


def tempo(km: float) -> float:
    """Estima as horas de caminhada em terreno plano."""
    return km / KM_POR_HORA
```

```python arquivo="passeio.py"
import trilhas.distancia
from trilhas import distancia
from trilhas.distancia import tempo

print(trilhas.distancia.tempo(10), distancia.tempo(10), tempo(10))
```

```saida
2.5 2.5 2.5
```

As três formas funcionam. As duas últimas são as mais usadas. O ponto separa pacote e módulo, como a barra separa pastas.

O que **não** funciona é importar o pacote e esperar que os módulos venham juntos:

```python erro="has no attribute 'distancia'"
import trilhas

print(trilhas.distancia.tempo(10))
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 3, in <module>
    print(trilhas.distancia.tempo(10))
          ^^^^^^^^^^^^^^^^^
AttributeError: module 'trilhas' has no attribute 'distancia'
```

`import trilhas` executa só o `__init__.py`, que está quase vazio. Isso nos leva à função principal dele.

## O papel do __init__.py {#init}

O `__init__.py` é executado na primeira vez em que **qualquer parte** do pacote é importada. Serve para três coisas: a docstring do pacote, a versão e a **vitrine**, que traz para a entrada os nomes que o público usa.

```python arquivo="trilhas/dificuldade.py" modulo="1"
"""Classificação de dificuldade."""
from .distancia import tempo


def classificar(km: float, subida: int) -> str:
    """Classifica pelo tempo, com uma hora a mais a cada 600 m de subida."""
    horas = tempo(km) + subida / 600
    if horas < 2:
        return "leve"
    return "moderada" if horas < 5 else "pesada"
```

```python arquivo="trilhas/__init__.py" modulo="1"
"""Ferramentas para planejar trilhas."""
from .dificuldade import classificar
from .distancia import tempo

__all__ = ["classificar", "tempo"]
__version__ = "1.0.0"
```

```python arquivo="passeio.py"
import trilhas

print(trilhas.tempo(10), trilhas.classificar(10, subida=900))
print("versão", trilhas.__version__)
```

```saida
2.5 moderada
versão 1.0.0
```

Quem usa o pacote escreve `trilhas.tempo`, sem conhecer a organização interna. Você pode dividir `distancia.py` em dois amanhã, e nenhum programa de fora precisará mudar. É o [encapsulamento](/modulos/05-poo/07-encapsulamento.html), agora entre arquivos.

Mantenha o `__init__.py` curto. Ele não é lugar para regras, e tudo que importar será carregado sempre.

## Import absoluto e relativo {#relativo}

Dentro de um pacote, um módulo pode se referir a outro de duas maneiras:

| Forma | Em `trilhas/dificuldade.py` | Significado |
|---|---|---|
| Absoluta | `from trilhas.distancia import tempo` | A partir da raiz do projeto |
| Relativa | `from .distancia import tempo` | A partir **desta** pasta |
| Relativa, um nível acima | `from ..config import IDIOMA` | A partir da pasta de cima |

As duas são corretas. A relativa é curta e continua valendo se o pacote mudar de nome. A absoluta é mais explícita. Escolha uma por projeto. Este curso usa a relativa dentro dos pacotes.

O que não funciona em nenhum dos casos é `from distancia import tempo`, sem o ponto. A busca começa na pasta do programa executado, que é a de fora, e lá não há `distancia.py`.

## Executar um pacote {#executar}

Um arquivo `__main__.py` transforma o pacote em programa:

```python arquivo="trilhas/__main__.py" modulo="1"
"""Executa o pacote: python -m trilhas"""
from . import classificar, tempo

PASSEIOS = {"Lago": (6, 100), "Mirante": (9, 700), "Pico": (18, 1400)}


def main() -> None:
    for nome, (km, subida) in PASSEIOS.items():
        print(f"{nome:<10}{km:>3} km  {tempo(km):>4.1f} h  {classificar(km, subida)}")


if __name__ == "__main__":
    main()
```

```sessao
> python -m trilhas
Lago        6 km   1.5 h  leve
Mirante     9 km   2.2 h  moderada
Pico       18 km   4.5 h  pesada
```

O comando é dado na pasta **que contém** `trilhas`, e não dentro dela.

### O erro que todo mundo encontra {#sem-pacote}

Executar um arquivo de dentro do pacote pelo caminho quebra os imports relativos:

```sessao
> python trilhas/__main__.py
Traceback (most recent call last):
  File "C:\estudos\trilhas\__main__.py", line 2, in <module>
    from . import classificar, tempo
ImportError: attempted relative import with no known parent package
```

O Python recebeu **um arquivo**. Ele não sabe que esse arquivo pertence a um pacote, e o ponto do import não tem a que se referir. Com `python -m trilhas`, ele recebe o **nome**, sabe qual é o pacote, e tudo funciona.

:::importante A regra
Programas soltos: `python arquivo.py`. Qualquer coisa dentro de um pacote: `python -m pacote` ou `python -m pacote.modulo`, a partir da pasta do projeto.

O botão de executar do VS Code usa a primeira forma. Em projetos com pacotes, use o terminal.

Executar com `-m` um módulo que o próprio `__init__.py` já importa gera um `RuntimeWarning`, porque ele é carregado duas vezes. O `__main__.py` evita isso.
:::

## Pacotes dentro de pacotes {#subpacotes}

Um pacote pode conter outros, cada um com o próprio `__init__.py`:

```texto
trilhas/
    __init__.py
    distancia.py
    mapas/
        __init__.py
        desenho.py
```

`from trilhas.mapas.desenho import tracar` chega ao mais interno, e dentro de `desenho.py`, `from ..distancia import tempo` sobe um nível. Dois níveis bastam para quase todos os projetos. Se você precisar de quatro pontos para chegar a uma função, a divisão passou da conta.

:::nota Opcional na primeira leitura
Uma pasta **sem** `__init__.py` também pode ser importada. Ela se torna um *namespace package*, recurso criado para dividir um mesmo pacote em várias instalações. Por isso, esquecer o arquivo não gera erro na hora, mas causa problemas mais tarde, com ferramentas de teste e de instalação. Crie sempre o `__init__.py`.
:::

## Arquivos de dados do pacote {#dados}

Um pacote pode trazer uma tabela ou um modelo de texto. O caminho relativo comum falharia, porque depende da pasta em que o terminal está. Parta da posição do próprio módulo:

```texto arquivo="trilhas/frases.txt"
Leve água.
Avise alguém do seu roteiro.
```

```python arquivo="trilhas/dicas.py" modulo="1"
"""Dicas de segurança."""
from pathlib import Path

_FRASES = Path(__file__).parent / "frases.txt"


def dicas() -> list[str]:
    return _FRASES.read_text(encoding="utf-8").splitlines()
```

```python
from trilhas.dicas import dicas

print(dicas())
```

```saida
['Leve água.', 'Avise alguém do seu roteiro.']
```

Use isso só para arquivos que **acompanham** o programa e nunca mudam. Os dados da pessoa não devem ser gravados dentro do pacote: uma atualização os apagaria.

## Exemplo prático: de um arquivo a um pacote {#exemplo-pratico}

Um conversor de legendas de filmes cresceu até incomodar. Ele lê um arquivo no formato SRT, atrasa ou adianta os tempos e grava o resultado. A divisão segue o que muda junto:

| Módulo | Responsabilidade | Muda quando |
|---|---|---|
| `tempos.py` | Converter `00:01:02,500` em milissegundos e de volta | A notação do tempo mudar |
| `arquivo.py` | Ler e escrever o formato SRT | Surgir outro formato |
| `__init__.py` | Mostrar ao público uma função, `sincronizar` | Quase nunca |

```python arquivo="legendas/tempos.py" modulo="1"
"""Tempos no formato 00:01:02,500."""
import re

_TEMPO = re.compile(r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})")


def para_ms(texto: str) -> int:
    """Converte o tempo em milissegundos. Gera ValueError."""
    partes = _TEMPO.fullmatch(texto.strip())
    if partes is None:
        raise ValueError(f"tempo inválido: {texto!r}")
    horas, minutos, segundos, ms = map(int, partes.groups())
    return ((horas * 60 + minutos) * 60 + segundos) * 1000 + ms


def para_texto(ms: int) -> str:
    """Converte milissegundos em '00:01:02,500'. Valores negativos viram zero."""
    segundos, ms = divmod(max(ms, 0), 1000)
    minutos, segundos = divmod(segundos, 60)
    horas, minutos = divmod(minutos, 60)
    return f"{horas:02}:{minutos:02}:{segundos:02},{ms:03}"
```

```python arquivo="legendas/arquivo.py" modulo="1"
"""Transforma o texto de um arquivo SRT."""
from .tempos import para_ms, para_texto

_SETA = " --> "


def deslocar(srt: str, ms: int) -> str:
    """Soma ms a todos os tempos. As outras linhas não mudam."""
    linhas = []
    for linha in srt.splitlines():
        if _SETA in linha:
            linha = _SETA.join(para_texto(para_ms(tempo) + ms) for tempo in linha.split(_SETA))
        linhas.append(linha)
    return "\n".join(linhas) + "\n"
```

```python arquivo="legendas/__init__.py" modulo="1"
"""Sincroniza legendas de filmes."""
from pathlib import Path

from .arquivo import deslocar

__all__ = ["deslocar", "sincronizar"]


def sincronizar(origem: Path, destino: Path, segundos: float) -> None:
    """Grava em destino uma cópia da legenda, adiantada ou atrasada."""
    destino.write_text(deslocar(origem.read_text(encoding="utf-8"), round(segundos * 1000)), encoding="utf-8")
```

```texto arquivo="filme.srt"
1
00:00:58,900 --> 00:01:01,250
Você trouxe o mapa?

2
00:01:02,000 --> 00:01:03,500
Achei que estava com você.
```

```python arquivo="ajustar.py"
from pathlib import Path

import legendas

legendas.sincronizar(Path("filme.srt"), Path("filme-certo.srt"), 1.5)
print(Path("filme-certo.srt").read_text(encoding="utf-8"))
```

```saida
1
00:01:00,400 --> 00:01:02,750
Você trouxe o mapa?

2
00:01:03,500 --> 00:01:05,000
Achei que estava com você.
```

**Análise.**

- `deslocar` recebe e devolve **texto**. Só `sincronizar` toca no disco, e por isso a regra pode ser testada sem arquivos.
- `_TEMPO` e `_SETA` têm `_` porque só interessam ao próprio módulo.
- O programa de fora tem duas linhas úteis. Ele não sabe o que é um milissegundo.

## Erros comuns {#erros-comuns}

**Escrever `_init_.py`.** São dois sublinhados de cada lado. Com um só, o arquivo é ignorado, sem aviso.

**Executar dentro da pasta do pacote.** Depois de `cd trilhas`, `python -m trilhas` gera `No module named trilhas`. Volte uma pasta.

**Dar ao pacote o nome de um arquivo vizinho.** Com `trilhas.py` e `trilhas/` na mesma pasta, o pacote vence, e o arquivo deixa de ser encontrado.

**Encher o `__init__.py`.** Se ele importa tudo, abrir o pacote fica lento, e as importações circulares aparecem. Exponha só o que o público usa.

## Boas práticas {#boas-praticas}

- Nomes de pacote curtos, em minúsculas e sem sublinhado, quando possível.
- Um `__main__.py` pequeno, que só chama `main()`.
- Quem está de fora importa do pacote, e não dos módulos internos.
- Dados da pessoa fora do pacote.

## Exercícios {#exercicios}

:::exercicio basico Que import usar?
Considere esta pasta e escreva o `import` pedido em cada item.

```texto
projeto/
    principal.py
    jogo/
        __init__.py
        tabuleiro.py      (classe Tabuleiro)
        pecas.py          (função mover)
        telas/
            __init__.py
            menu.py       (função abrir)
```

1. Em `principal.py`, a função `mover`.
2. Em `pecas.py`, a classe `Tabuleiro`, de forma relativa.
3. Em `menu.py`, a função `mover`, de forma relativa.
4. Em `menu.py`, a função `mover`, de forma absoluta.
5. Que comando executa `menu.py`, e em que pasta?

:::solucao
1. `from jogo.pecas import mover`
2. `from .tabuleiro import Tabuleiro`
3. `from ..pecas import mover`
4. `from jogo.pecas import mover`, igual ao primeiro
5. `python -m jogo.telas.menu`, na pasta `projeto`
:::
:::

:::exercicio basico Pacote de saudações
Crie o pacote `saudacoes`, com os módulos `formal.py` (função `cumprimentar(nome)`, que devolve `"Prezada Lia,"`) e `informal.py` (função `cumprimentar(nome)`, que devolve `"Oi, Lia!"`). Em um programa de fora, use as duas.

:::solucao
```python arquivo="saudacoes/__init__.py" modulo="1"
"""Formas de começar uma mensagem."""
```

```python arquivo="saudacoes/formal.py" modulo="1"
def cumprimentar(nome: str) -> str:
    return f"Prezada {nome},"
```

```python arquivo="saudacoes/informal.py" modulo="1"
def cumprimentar(nome: str) -> str:
    return f"Oi, {nome}!"
```

```python arquivo="carta.py"
from saudacoes import formal, informal

print(formal.cumprimentar("Lia"))
print(informal.cumprimentar("Lia"))
```

```saida
Prezada Lia,
Oi, Lia!
```

Como as funções têm o mesmo nome, importar os **módulos** é a melhor escolha: o nome do módulo diz qual é qual.
:::
:::

:::exercicio basico Vitrine
No pacote `saudacoes`, faça `import saudacoes` ser suficiente para usar `saudacoes.formal(nome)` e `saudacoes.informal(nome)` como **funções**. Mude só o `__init__.py`.

:::solucao
```python arquivo="saudacoes/__init__.py" modulo="1"
"""Formas de começar uma mensagem."""
from .formal import cumprimentar as formal
from .informal import cumprimentar as informal

__all__ = ["formal", "informal"]
```

```python arquivo="carta.py"
import saudacoes

print(saudacoes.formal("Lia"), saudacoes.informal("Rui"))
```

```saida
Prezada Lia, Oi, Rui!
```

O `as` resolveu o conflito de nomes. Há um custo: `saudacoes.formal` agora é a função, e o módulo de mesmo nome ficou escondido atrás dela. Em um projeto real, os módulos se chamariam `_formal.py` e `_informal.py`.
:::
:::

:::exercicio basico Programa de pacote
Crie o pacote `moedas`, em que `python -m moedas` mostra a soma de um cofrinho com 3 moedas de 50 centavos e 4 de 25. A função `total(moedas)` recebe um dicionário de valor em centavos para quantidade e fica em `cofre.py`.

:::solucao
```python arquivo="moedas/__init__.py" modulo="1"
"""Contagem de moedas."""
```

```python arquivo="moedas/cofre.py" modulo="1"
def total(moedas: dict[int, int]) -> int:
    """Soma o cofrinho, em centavos."""
    return sum(valor * quantidade for valor, quantidade in moedas.items())
```

```python arquivo="moedas/__main__.py" modulo="1"
from .cofre import total


def main() -> None:
    print(f"R$ {total({50: 3, 25: 4}) / 100:.2f}")


if __name__ == "__main__":
    main()
```

```sessao
> python -m moedas
R$ 2.50
```
:::
:::

:::exercicio intermediario Pacote quebrado
Este pacote tem quatro defeitos. Encontre-os lendo a árvore, os arquivos e o comando, e diga como corrigir cada um.

```texto
cinema/
    _init_.py
    sessoes.py
    random.py
    __main__.py
```

```texto
# sessoes.py
from cadeiras import livres
import random

def sortear():
    return random.choice(livres())
```

```texto
# __main__.py
from .sessoes import sortear
print(sortear())
```

```terminal
python cinema/__main__.py
```

:::solucao
1. `_init_.py` tem um sublinhado de cada lado. O certo é `__init__.py`.
2. `from cadeiras import livres` não tem o ponto e, além disso, `cadeiras.py` **não existe** na árvore. É preciso criar o módulo e escrever `from .cadeiras import livres`.
3. `random.py` não causa problema **hoje**: dentro do pacote, o nome completo dele é `cinema.random`, e `import random` encontra o original. O perigo aparece com `python cinema/algum.py`, porque nesse caso a busca começa dentro de `cinema`. Renomeie-o.
4. O comando deve ser `python -m cinema`, na pasta de cima. Do jeito que está, o import relativo de `__main__.py` falha.

Um acréscimo: `print(sortear())` deveria ficar em uma função `main`, protegida pela condição de `__name__`.
:::
:::

:::exercicio desafiador Peças de encaixe
Escreva o pacote `efeitos`, em que cada módulo transforma um texto e tem uma constante `NOME` e uma função `aplicar(texto)`. A função `disponiveis()`, no `__init__.py`, descobre sozinha os módulos da pasta e devolve um dicionário de nome para função. Acrescentar um efeito deve exigir **só** criar um arquivo. Crie dois, `maiusculas.py` e `espelho.py`.

:::solucao Travou? Uma dica
`Path(__file__).parent.glob("*.py")` lista os arquivos do pacote. Ignore os que começam com `_`. `importlib.import_module(f"{__name__}.{caminho.stem}")` importa cada um: dentro do `__init__.py`, `__name__` é o nome do pacote.
:::

:::solucao
```python arquivo="efeitos/__init__.py" modulo="1"
"""Efeitos de texto. Cada módulo desta pasta é um efeito, com NOME e aplicar."""
import importlib
from collections.abc import Callable
from pathlib import Path


def disponiveis() -> dict[str, Callable[[str], str]]:
    """Descobre os efeitos da pasta, em ordem alfabética de arquivo."""
    encontrados = {}
    for caminho in sorted(Path(__file__).parent.glob("*.py")):
        if not caminho.name.startswith("_"):
            modulo = importlib.import_module(f"{__name__}.{caminho.stem}")
            encontrados[modulo.NOME] = modulo.aplicar
    return encontrados
```

```python arquivo="efeitos/maiusculas.py" modulo="1"
NOME = "gritar"


def aplicar(texto: str) -> str:
    return texto.upper() + "!"
```

```python arquivo="efeitos/espelho.py" modulo="1"
NOME = "espelhar"


def aplicar(texto: str) -> str:
    return texto[::-1]
```

```python arquivo="oficina.py"
import efeitos

for nome, aplicar in efeitos.disponiveis().items():
    print(f"{nome}: {aplicar('bom dia')}")
```

```saida
espelhar: aid mob
gritar: BOM DIA!
```

O pacote oferece **pontos de encaixe**, como os [protocolos](/modulos/05-poo/19-duck-typing.html#protocolos) do módulo 5: qualquer módulo com `NOME` e `aplicar` serve. Editores de texto, jogos e sites aceitam extensões desse jeito. Um cuidado: importar é executar. Só carregue automaticamente pastas em que ninguém de fora possa gravar arquivos.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Criação de módulos próprios](03-modulos-proprios.html)
- Próximo passo: [a biblioteca padrão](05-biblioteca-padrao.html)
- Documentação oficial: [pacotes](https://docs.python.org/pt-br/3/tutorial/modules.html#packages), do tutorial


=== modulos/08-modulos-pacotes/05-biblioteca-padrao.html | Biblioteca padrão do Python | O que já vem instalado, como encontrar o módulo certo e como ler a documentação de um que você nunca usou.
## O que é {#o-que-e}

A **biblioteca padrão** é o conjunto de módulos que acompanha o Python. São quase duzentos, usados por milhões de programas, e estão em qualquer computador que tenha a linguagem.

Ninguém os conhece de cor. A habilidade que importa é outra: **desconfiar que a solução já existe**, encontrá-la e entender a documentação.

## Por que consultar antes de escrever {#por-que-existe}

Escrever a própria versão ensina muito, e você fez isso várias vezes neste curso. Em um programa de verdade, a versão pronta costuma ganhar. Ela já trata os casos que você ainda não imaginou.

| Você escreveu, para aprender | A biblioteca padrão oferece |
|---|---|
| Contar ocorrências com um dicionário | `collections.Counter` |
| Quebrar um texto em linhas de até N letras | `textwrap.wrap` |
| Somar durações | `datetime.timedelta` |
| Separar os campos de um CSV | `csv` |
| Calcular média e mediana | `statistics` |

## Um mapa por necessidade {#mapa}

| Preciso de | Módulo | Onde ver |
|---|---|---|
| Arquivos e pastas | `pathlib`, `shutil`, `tempfile` | [Módulo 6](/modulos/06-strings-datas-arquivos/13-pathlib.html) |
| Formatos de dados | `json`, `csv`, `tomllib` | [Módulo 6](/modulos/06-strings-datas-arquivos/11-json.html) e [capítulo 11](11-dependencias.html) |
| Datas e horários | `datetime`, `zoneinfo`, `calendar` | [Módulo 6](/modulos/06-strings-datas-arquivos/04-date-time-datetime.html) |
| Padrões em textos | `re`, `string`, `textwrap`, `difflib` | [Módulo 6](/modulos/06-strings-datas-arquivos/03-expressoes-regulares.html) e este capítulo |
| Números | `math`, `decimal`, `fractions`, `statistics` | Módulo 2 e este capítulo |
| Sorteios | `random` para jogos, `secrets` para senhas | Este capítulo |
| Coleções especiais | `collections`, `heapq` | [Capítulo 6](06-collections-heapq.html) |
| Percorrer e combinar | `itertools`, `functools` | [Capítulo 7](07-itertools-functools.html) |
| Programas de terminal | `argparse`, `sys` | [Capítulo 8](08-linha-de-comando.html) |
| Compactar | `zipfile`, `tarfile` | Este capítulo |
| Endereços da internet | `urllib.parse` | Este capítulo |
| Conferir se dois conteúdos são iguais | `hashlib` | Este capítulo |
| Banco de dados | `sqlite3` | Módulo 10 |
| Registrar o que o programa faz | `logging` | Módulo 11 |
| Testes | `unittest`, `doctest` | Módulo 12 |

## Como ler a documentação {#documentacao}

A [referência da biblioteca](https://docs.python.org/pt-br/3/library/index.html) é dividida por assunto. Ao abrir a página de um módulo, não leia do começo ao fim. Siga esta ordem:

1. **O primeiro parágrafo**, que diz para que ele serve.
2. **Os exemplos.** Muitas páginas têm uma seção de receitas no final.
3. **A assinatura** da função que interessa.

Uma assinatura diz muito em uma linha. Veja a de `textwrap.shorten`:

```texto
textwrap.shorten(text, width, **kwargs)
```

E a de `statistics.quantiles`:

```texto
statistics.quantiles(data, *, n=4, method='exclusive')
```

`data` é obrigatório. Depois do `*`, tudo precisa ser [passado pelo nome](/modulos/04-funcoes/06-args-e-kwargs.html), e os valores mostrados são os padrões. Preste atenção em três avisos que aparecem no texto:

| Aviso | Significado |
|---|---|
| *Adicionado na versão 3.12* | Não existe em Pythons mais antigos |
| *Descontinuado desde a versão...* | Ainda funciona, mas será removido. Não use em código novo |
| *Levanta ValueError se...* | A exceção que você deve esperar |

No canto da página, confira se a versão exibida é a sua.

:::nota Módulos que sumiram
De tempos em tempos, módulos abandonados são removidos. Na versão 3.13 saíram dezenove de uma vez, como `cgi`, `crypt` e `telnetlib`. Se um tutorial antigo usa um módulo que não existe mais, a página [O que há de novo](https://docs.python.org/pt-br/3/whatsnew/index.html) indica o substituto.
:::

## Seis módulos que valem a visita {#passeio}

### statistics {#statistics}

```python
import statistics

tempos = [12, 14, 11, 13, 58]
print(statistics.mean(tempos), statistics.median(tempos))
print(round(statistics.stdev(tempos), 1))
print(statistics.multimode(["azul", "verde", "azul", "verde", "cinza"]))
```

```saida
21.6 13
20.4
['azul', 'verde']
```

A média e a mediana contam histórias diferentes. O 58 puxou a média para longe de todos os outros valores. Quando há poucos números fora do comum, a **mediana** descreve melhor o conjunto.

### secrets {#secrets}

`random` é previsível: quem observa resultados suficientes pode calcular os próximos. Para jogos e simulações, isso não importa. Para senhas, códigos de acesso e links de recuperação, use `secrets`:

```python
import secrets
import string

letras = string.ascii_letters + string.digits
senha = "".join(secrets.choice(letras) for _ in range(16))
codigo = f"{secrets.randbelow(1_000_000):06}"
print(len(senha), len(codigo), len(secrets.token_urlsafe(24)))
```

```saida
16 6 32
```

### textwrap {#textwrap}

```python
import textwrap

aviso = "A trilha do mirante estará fechada no sábado para a manutenção das placas."
print(textwrap.fill(aviso, width=32, initial_indent="* ", subsequent_indent="  "))
print(textwrap.shorten(aviso, width=40, placeholder="..."))
```

```saida
* A trilha do mirante estará
  fechada no sábado para a
  manutenção das placas.
A trilha do mirante estará fechada no...
```

### urllib.parse {#urllib}

Endereços não aceitam espaços nem acentos em estado bruto. Montá-los juntando textos dá errado na primeira cidade com acento:

```python
from urllib.parse import parse_qs, urlencode, urlsplit

consulta = urlencode({"cidade": "São Luís", "dias": 3})
endereco = f"https://exemplo.com/tempo?{consulta}"
print(endereco)

partes = urlsplit(endereco)
print(partes.hostname, partes.path, parse_qs(partes.query))
```

```saida
https://exemplo.com/tempo?cidade=S%C3%A3o+Lu%C3%ADs&dias=3
exemplo.com /tempo {'cidade': ['São Luís'], 'dias': ['3']}
```

### difflib {#difflib}

O "você quis dizer?" em uma linha:

```python
import difflib

comandos = ["listar", "incluir", "excluir", "buscar"]
print(difflib.get_close_matches("lista", comandos))
print(difflib.get_close_matches("excluri", comandos, n=1))
print(difflib.get_close_matches("xyz", comandos))
```

```saida
['listar']
['excluir']
[]
```

### zipfile {#zipfile}

```python
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

Path("notas.txt").write_text("leite " * 500, encoding="utf-8")
with ZipFile("copia.zip", "w", compression=ZIP_DEFLATED) as pacote:
    pacote.write("notas.txt")

with ZipFile("copia.zip") as pacote:
    item = pacote.getinfo("notas.txt")
    print(item.file_size, item.compress_size < 100, pacote.read("notas.txt")[:5])
```

```saida
3000 True b'leite'
```

:::atencao Arquivos ZIP de estranhos
Um ZIP pequeno pode conter gigabytes de dados repetidos, feitos para lotar o disco. Antes de extrair um arquivo de origem desconhecida, some os `file_size` e compare com um limite.
:::

## Módulos que são programas {#programas}

Com [`python -m`](03-modulos-proprios.html#m), vários módulos funcionam direto no terminal:

| Comando | O que faz |
|---|---|
| `python -m http.server --bind 127.0.0.1` | Mostra a pasta atual em `http://127.0.0.1:8000`, só para testes. Sem o `--bind`, a rede local também a vê |
| `python -m json arquivo.json` | Mostra o JSON formatado. Antes da versão 3.14, `json.tool` |
| `python -m zipfile -l copia.zip` | Lista o conteúdo de um ZIP |
| `python -m timeit "sum(range(100))"` | Mede o tempo de um trecho de código |
| `python -m pydoc statistics` | Mostra a documentação |
| `python -m calendar 2027` | Mostra o calendário do ano |

```texto arquivo="bruto.json"
{"cidade":"Belém","bairros":["Marco","Umarizal"]}
```

```sessao
> python -m json --no-ensure-ascii bruto.json
{
    "cidade": "Belém",
    "bairros": [
        "Marco",
        "Umarizal"
    ]
}
```

## Padrão ou de terceiros? {#padrao-ou-terceiros}

| A biblioteca padrão | Um pacote de terceiros |
|---|---|
| Não exige instalação | Precisa ser instalado e atualizado |
| Muda devagar e com aviso | Evolui depressa |
| Cobre o essencial | Costuma ser mais confortável ou mais completo |

Comece pela padrão. Se o código ficar longo ou surgir uma necessidade que ela não cobre, procure um pacote. Para acessar a internet, por exemplo, quase todos preferem o `requests` ao `urllib.request`. Para ler JSON, ninguém instala nada.

## Exemplo prático: fotos repetidas {#exemplo-pratico}

Depois de anos copiando o celular, a pasta de fotos tem arquivos repetidos com nomes diferentes. Comparar cada um com todos os outros seria lento. A saída é calcular um **resumo** do conteúdo, um texto curto que, na prática, só se repete se o conteúdo for o mesmo:

```python
import hashlib
import shutil
from pathlib import Path


def resumo(caminho: Path) -> str:
    """Calcula o SHA-256 do conteúdo, sem carregar o arquivo inteiro."""
    with open(caminho, "rb") as arquivo:
        return hashlib.file_digest(arquivo, "sha256").hexdigest()


def repetidos(pasta: Path) -> list[list[Path]]:
    """Agrupa os arquivos de conteúdo idêntico, inclusive em subpastas."""
    por_tamanho: dict[int, list[Path]] = {}
    for caminho in sorted(pasta.rglob("*")):
        if caminho.is_file():
            por_tamanho.setdefault(caminho.stat().st_size, []).append(caminho)

    por_resumo: dict[str, list[Path]] = {}
    for suspeitos in por_tamanho.values():
        if len(suspeitos) > 1:
            for caminho in suspeitos:
                por_resumo.setdefault(resumo(caminho), []).append(caminho)
    return [grupo for grupo in por_resumo.values() if len(grupo) > 1]


fotos = Path("fotos")
(fotos / "2025").mkdir(parents=True)
(fotos / "praia.jpg").write_bytes(b"mar" * 1000)
(fotos / "serra.jpg").write_bytes(b"sol" * 1000)
shutil.copy(fotos / "praia.jpg", fotos / "2025" / "IMG_0042.jpg")

for grupo in repetidos(fotos):
    print([caminho.relative_to(fotos).as_posix() for caminho in grupo])
```

```saida
['2025/IMG_0042.jpg', 'praia.jpg']
```

**Análise.**

- Dois arquivos de tamanhos diferentes não podem ser iguais. O primeiro dicionário elimina quase todos sem abrir nenhum.
- `hashlib.file_digest` lê em partes, e por isso um vídeo enorme não ocupa a memória. Ela está na documentação de `hashlib`, na seção sobre arquivos.
- O programa **mostra** os repetidos, e não os apaga. Uma decisão que não pode ser desfeita fica com a pessoa.

## Erros comuns {#erros-comuns}

**Copiar um exemplo de outra versão.** Uma função *adicionada na versão 3.11* gera `AttributeError` no 3.10. Confira os avisos.

**Usar `random` para senhas.** O código funciona, e a falha só aparece quando alguém a explora.

**Reescrever o que existe.** Se a sua função tem um nome genérico, como `quebrar_texto` ou `ordenar_por`, procure antes.

**Instalar o que já vem pronto.** Existem no PyPI pacotes antigos com nomes iguais ou parecidos com os da biblioteca padrão. `json`, `datetime` e `pathlib` nunca precisam de `pip install`.

## Boas práticas {#boas-praticas}

- Procure na documentação oficial antes de procurar em fóruns.
- Experimente a função no modo interativo com dados pequenos.
- Anote os módulos que você descobrir. Conhecer a existência deles vale mais do que decorar os detalhes.

## Exercícios {#exercicios}

:::exercicio basico Qual módulo?
Diga que módulo da biblioteca padrão você consultaria para: (1) descobrir em que dia da semana cai uma data; (2) gerar o código de confirmação de uma compra; (3) sugerir a palavra certa quando alguém digita errado; (4) compactar uma pasta; (5) saber qual de dois trechos de código é mais rápido.

:::solucao
1. `datetime`, com `weekday()`, ou `calendar`.
2. `secrets`. Um código previsível permitiria adivinhar o de outra pessoa.
3. `difflib`.
4. `shutil`, com `make_archive`, que faz tudo em uma linha, ou `zipfile`, para mais controle.
5. `timeit`.
:::
:::

:::exercicio basico Senha de palavras
Senhas formadas por palavras são fáceis de lembrar e difíceis de adivinhar. Escreva `gerar(palavras, quantidade=4)`, que sorteia com `secrets` e une com hífen. Mostre só a quantidade de partes do resultado.

:::solucao
```python
import secrets

PALAVRAS = ["lago", "tinta", "vento", "pedra", "milho", "corda", "sino", "folha"]


def gerar(palavras: list[str], quantidade: int = 4) -> str:
    return "-".join(secrets.choice(palavras) for _ in range(quantidade))


senha = gerar(PALAVRAS)
print(len(senha.split("-")), "palavras")
```

```saida
4 palavras
```

Com oito palavras na lista, há só 4.096 senhas possíveis, e qualquer programa as testaria em um instante. Listas reais têm mais de sete mil palavras.
:::
:::

:::exercicio basico O tempo típico
Um ônibus levou, em minutos, `[22, 25, 21, 24, 23, 70, 22]`. Mostre a média com uma casa, a mediana e quantas viagens ficaram acima da média. Qual número você informaria a um passageiro?

:::solucao
```python
import statistics

viagens = [22, 25, 21, 24, 23, 70, 22]
media = statistics.mean(viagens)
print(f"{media:.1f}", statistics.median(viagens))
print(sum(viagem > media for viagem in viagens), "acima da média")
```

```saida
29.6 23
1 acima da média
```

A mediana. Seis das sete viagens duraram menos que a média, que foi inflada por um único dia ruim.
:::
:::

:::exercicio basico Endereço de mapa
Monte o endereço `https://exemplo.com/mapa`, com os parâmetros `busca` igual a `pão de queijo & café` e `zoom` igual a 15. Depois, extraia a busca do endereço pronto.

:::solucao
```python
from urllib.parse import parse_qs, urlencode, urlsplit

endereco = "https://exemplo.com/mapa?" + urlencode({"busca": "pão de queijo & café", "zoom": 15})
print(endereco)
print(parse_qs(urlsplit(endereco).query)["busca"][0])
```

```saida
https://exemplo.com/mapa?busca=p%C3%A3o+de+queijo+%26+caf%C3%A9&zoom=15
pão de queijo & café
```

O `&` da busca virou `%26`. Sem a conversão, ele separaria dois parâmetros, e a busca terminaria em "queijo".
:::
:::

:::exercicio intermediario Ler e aplicar
Abra a [documentação de `difflib`](https://docs.python.org/pt-br/3/library/difflib.html) e procure a classe `SequenceMatcher`. Com ela, escreva `parecidos(nomes, minimo=0.8)`, que devolve os pares de nomes com semelhança igual ou maior que o mínimo, sem diferenciar maiúsculas. Teste com `["Ana Souza", "ana sousa", "Rui Lima", "Ana Lima"]`.

:::solucao Travou? O que procurar
O construtor é `SequenceMatcher(None, a, b)`, e o método `ratio()` devolve um número de 0 a 1. Para formar os pares sem repetir, use dois laços, em que o segundo começa depois do primeiro.
:::

:::solucao
```python
from difflib import SequenceMatcher


def parecidos(nomes: list[str], minimo: float = 0.8) -> list[tuple[str, str]]:
    """Encontra pares de nomes que talvez sejam da mesma pessoa."""
    pares = []
    for posicao, a in enumerate(nomes):
        for b in nomes[posicao + 1 :]:
            if SequenceMatcher(None, a.lower(), b.lower()).ratio() >= minimo:
                pares.append((a, b))
    return pares


print(parecidos(["Ana Souza", "ana sousa", "Rui Lima", "Ana Lima"]))
```

```saida
[('Ana Souza', 'ana sousa')]
```

O primeiro argumento, `None`, aparece na documentação como `isjunk`: uma função que diz quais caracteres ignorar. Saber pular o que não interessa também faz parte de ler documentação.
:::
:::

:::exercicio desafiador Backup conferido
Escreva `criar_backup(pasta, destino)`, que grava em um ZIP todos os arquivos da pasta, inclusive os das subpastas, com caminhos relativos. Em seguida, abre o ZIP e confere se cada arquivo tem o mesmo conteúdo do original. Devolva a quantidade de arquivos. Em caso de divergência, apague o ZIP e lance `BackupFalhou`. O próprio ZIP não pode entrar no backup, mesmo que esteja na pasta.

:::solucao Travou? Uma dica
`pacote.write(caminho, arcname=...)` define o nome dentro do ZIP. Liste os arquivos **antes** de criar o ZIP. Para conferir, compare `pacote.read(nome)` com `caminho.read_bytes()`.
:::

:::solucao
```python
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


class BackupFalhou(Exception):
    """O ZIP não corresponde aos arquivos originais."""


def criar_backup(pasta: Path, destino: Path) -> int:
    """Compacta a pasta e confere o resultado. Gera BackupFalhou se houver divergência."""
    arquivos = {
        caminho.relative_to(pasta).as_posix(): caminho
        for caminho in sorted(pasta.rglob("*"))
        if caminho.is_file() and caminho.resolve() != destino.resolve()
    }
    with ZipFile(destino, "w", compression=ZIP_DEFLATED) as pacote:
        for nome, caminho in arquivos.items():
            pacote.write(caminho, arcname=nome)

    with ZipFile(destino) as pacote:
        diferentes = [nome for nome, caminho in arquivos.items() if pacote.read(nome) != caminho.read_bytes()]
    if diferentes:
        destino.unlink()
        raise BackupFalhou(f"divergência em: {', '.join(diferentes)}")
    return len(arquivos)


diario = Path("diario")
(diario / "2026").mkdir(parents=True)
(diario / "capa.txt").write_text("Meu diário", encoding="utf-8")
(diario / "2026" / "maio.txt").write_text("Choveu.", encoding="utf-8")

destino = diario / "backup.zip"
print(criar_backup(diario, destino), "arquivos")
print(criar_backup(diario, destino), "arquivos, na segunda vez")
with ZipFile(destino) as pacote:
    print(pacote.namelist())
```

```saida
2 arquivos
2 arquivos, na segunda vez
['2026/maio.txt', 'capa.txt']
```

- A segunda execução prova que o ZIP antigo não entrou no novo.
- Um backup que nunca foi conferido é só uma esperança. Por isso, a leitura de volta faz parte da função.
- Para arquivos muito grandes, `read_bytes` ocuparia a memória. Nesse caso, compare resumos com `hashlib.file_digest`, que também aceita o arquivo devolvido por `pacote.open(nome)`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [import, from e alias](02-import-from-alias.html)
- Próximo passo: [collections e heapq](06-collections-heapq.html)
- Documentação oficial: [a biblioteca padrão](https://docs.python.org/pt-br/3/library/index.html) e o [passeio pela biblioteca](https://docs.python.org/pt-br/3/tutorial/stdlib.html), do tutorial


=== modulos/08-modulos-pacotes/06-collections-heapq.html | Coleções especializadas: collections e heapq | Contar, agrupar, enfileirar e encontrar sempre o próximo item, com estruturas que já vêm prontas.
## O que é {#o-que-e}

Listas, dicionários, conjuntos e tuplas resolvem quase tudo. Alguns padrões, porém, se repetem tanto que ganharam estruturas próprias:

| Estrutura | Resolve | Base |
|---|---|---|
| `Counter` | Contar | `dict` |
| `defaultdict` | Agrupar e acumular | `dict` |
| `deque` | Filas e históricos | Lembra a `list` |
| `namedtuple` | Registros pequenos, com nomes | `tuple` |
| `heapq` | Saber sempre qual é o menor | Uma `list` comum |

Você fez os três primeiros à mão no [módulo 3](/modulos/03-estruturas-de-dados/08-metodos-de-dicionarios.html). Agora, as versões prontas.

## Counter: contar {#counter}

```python
from collections import Counter

votos = ["pizza", "sopa", "pizza", "salada", "sopa", "pizza"]
contagem = Counter(votos)
print(contagem)
print(contagem["pizza"], contagem["lasanha"])
print(contagem.most_common(2))
print(contagem.total())
```

```saida
Counter({'pizza': 3, 'sopa': 2, 'salada': 1})
3 0
[('pizza', 3), ('sopa', 2)]
6
```

Um `Counter` é um dicionário com três diferenças: recebe um iterável e conta, responde 0 para o que nunca viu, em vez de gerar `KeyError`, e sabe ordenar por quantidade. Consultar não cria a chave.

Ele também soma e subtrai:

```python
from collections import Counter

despensa = Counter(ovo=6, farinha=2, leite=1)
receita = Counter(ovo=3, leite=2)

print("falta:", receita - despensa)
print("sobra:", despensa - receita)
despensa.update(ovo=6)
print("ovos depois da compra:", despensa["ovo"])
```

```saida
falta: Counter({'leite': 1})
sobra: Counter({'ovo': 3, 'farinha': 2})
ovos depois da compra: 12
```

A subtração com `-` descarta o que ficaria zerado ou negativo. Por isso ela responde de modo direto à pergunta "o que falta?". E `update` **soma**, ao contrário do `update` dos dicionários, que substitui.

## defaultdict: agrupar {#defaultdict}

Agrupar com um dicionário comum exige `setdefault` ou um `if`. O `defaultdict` cria o valor inicial sozinho, na primeira vez em que uma chave é usada:

```python
from collections import defaultdict

plantas = [("sala", "jiboia"), ("varanda", "manjericão"), ("sala", "samambaia")]

por_lugar = defaultdict(list)
for lugar, planta in plantas:
    por_lugar[lugar].append(planta)

print(dict(por_lugar))
```

```saida
{'sala': ['jiboia', 'samambaia'], 'varanda': ['manjericão']}
```

Entre parênteses vai uma **função** que cria o valor inicial, sem chamá-la: `list` cria `[]`, `int` cria `0`, `set` cria um conjunto vazio. Com `defaultdict(int)`, `gastos[mes] += valor` funciona desde a primeira vez.

:::atencao Ler também cria
`por_lugar["cozinha"]`, mesmo só para consultar, acrescenta a chave com uma lista vazia. Para perguntar sem criar, use `in` ou `.get`. E, ao terminar de agrupar, converta com `dict(...)`, para que um erro de digitação volte a gerar `KeyError`.
:::

## deque: filas e históricos {#deque}

Retirar do **começo** de uma lista obriga o Python a deslocar todos os outros itens. O `deque` (pronuncia-se "dék") trabalha com a mesma rapidez nas duas pontas:

```python
from collections import deque

fila = deque(["Lia", "Rui"])
fila.append("Ana")
print("atendendo", fila.popleft())
fila.appendleft("Caio, com prioridade")
print(list(fila))
```

```saida
atendendo Lia
['Caio, com prioridade', 'Rui', 'Ana']
```

Com `maxlen`, ele guarda só os últimos itens e descarta o mais antigo sozinho:

```python
from collections import deque

leituras = deque(maxlen=3)
for temperatura in (20, 22, 27, 29, 31):
    leituras.append(temperatura)
    if len(leituras) == 3:
        print(f"{sum(leituras) / 3:.1f}", end=" ")
```

```saida
23.0 26.0 29.0
```

Essa é uma **média móvel**, útil para suavizar medições. O mesmo recurso resolve "as últimas dez buscas" e "as últimas cinco linhas do arquivo": `deque(arquivo, maxlen=5)`.

No meio, o `deque` é mais lento que a lista. Use-o quando o trabalho estiver nas pontas.

## namedtuple: registros leves {#namedtuple}

```python
from collections import namedtuple

Cidade = namedtuple("Cidade", ["nome", "uf", "populacao"])

natal = Cidade("Natal", "RN", 751_300)
print(natal.nome, natal[1], natal.populacao)
nome, uf, _ = natal
print(natal._replace(populacao=760_000))
print(natal._asdict())
```

```saida
Natal RN 751300
Cidade(nome='Natal', uf='RN', populacao=760000)
{'nome': 'Natal', 'uf': 'RN', 'populacao': 751300}
```

O resultado **é** uma tupla: imutável, comparável, desempacotável, e com nomes. Há uma forma com tipos, escrita como classe:

```python
from typing import NamedTuple


class Cidade(NamedTuple):
    nome: str
    uf: str
    populacao: int = 0


print(Cidade("Natal", "RN"))
```

```saida
Cidade(nome='Natal', uf='RN', populacao=0)
```

| Use | Quando |
|---|---|
| `NamedTuple` | Resultado de função, linha de arquivo, chave de dicionário |
| [`dataclass`](/modulos/05-poo/18-dataclasses.html) | Há métodos, validação, valores que mudam ou muitos campos |

## heapq: o próximo é sempre o menor {#heapq}

Um pronto atendimento chama o caso mais grave, e não quem chegou primeiro. Ordenar a lista a cada chegada funciona, mas desperdiça trabalho. Uma **fila de prioridade** mantém só o necessário: o menor item fica sempre na posição 0.

```python
import heapq

espera = []
heapq.heappush(espera, (3, "dor de garganta"))
heapq.heappush(espera, (1, "falta de ar"))
heapq.heappush(espera, (2, "corte profundo"))

print("próximo:", espera[0])
while espera:
    gravidade, motivo = heapq.heappop(espera)
    print(gravidade, motivo)
```

```saida
próximo: (1, 'falta de ar')
1 falta de ar
2 corte profundo
3 dor de garganta
```

`espera` é uma lista comum, que as funções do módulo organizam como um *heap*. Nunca a altere com `append` ou `remove`, ou a organização se perde. Exibi-la não mostra os itens em ordem: só a posição 0 é garantida.

As tuplas são comparadas pelo primeiro campo e, se houver empate, pelo segundo. Isso cria uma armadilha:

```python
import heapq

tarefas = []
heapq.heappush(tarefas, (1, {"nome": "backup"}))
try:
    heapq.heappush(tarefas, (1, {"nome": "limpeza"}))
except TypeError as erro:
    print(erro)
```

```saida
'<' not supported between instances of 'dict' and 'dict'
```

Com prioridades iguais, o Python tentou comparar os dicionários. A solução é colocar no meio um número de chegada, que nunca se repete: `(prioridade, chegada, tarefa)`. Ele também garante que, no empate, seja atendido quem chegou antes.

Para pegar só os extremos de uma coleção, há atalhos:

```python
import heapq

pontos = {"Lia": 320, "Rui": 180, "Ana": 410, "Caio": 275}
print(heapq.nlargest(2, pontos, key=pontos.get))
print(heapq.nsmallest(1, pontos.items(), key=lambda par: par[1]))
```

```saida
['Ana', 'Lia']
[('Rui', 180)]
```

`nlargest` guarda na memória só os itens do resultado. Para achar os 10 maiores entre milhões de linhas de um arquivo, isso faz diferença. Para uma lista pequena, `sorted(...)[:2]` é igualmente bom.

Para um heap em que sai primeiro o **maior**, o Python 3.14 acrescentou `heappush_max` e `heappop_max`. Em versões anteriores, guarda-se o número com o sinal trocado.

## Exemplo prático: painel de atendimento {#exemplo-pratico}

Um painel de assistência técnica recebe chamados com prioridade, atende na ordem certa e mostra um resumo do dia. Cada estrutura faz a sua parte:

```python arquivo="painel.py"
import heapq
from collections import Counter, deque
from typing import NamedTuple


class Chamado(NamedTuple):
    prioridade: int
    chegada: int
    setor: str
    problema: str


class Painel:
    """Entrega primeiro os chamados de menor prioridade numérica e, no empate, os mais antigos."""

    def __init__(self) -> None:
        self._espera: list[Chamado] = []
        self._chegadas = 0
        self.por_setor: Counter[str] = Counter()
        self.ultimos: deque[str] = deque(maxlen=2)

    def abrir(self, setor: str, problema: str, prioridade: int = 5) -> None:
        self._chegadas += 1
        heapq.heappush(self._espera, Chamado(prioridade, self._chegadas, setor, problema))
        self.por_setor[setor] += 1

    def atender(self) -> Chamado | None:
        """Devolve o próximo chamado, ou None se não houver."""
        if not self._espera:
            return None
        chamado = heapq.heappop(self._espera)
        self.ultimos.append(chamado.problema)
        return chamado


painel = Painel()
painel.abrir("vendas", "impressora sem papel")
painel.abrir("caixa", "sistema fora do ar", prioridade=1)
painel.abrir("vendas", "monitor piscando")
painel.abrir("estoque", "sem internet", prioridade=2)

while chamado := painel.atender():
    print(chamado.prioridade, chamado.setor, "-", chamado.problema)
print("últimos:", list(painel.ultimos))
print("quem mais chamou:", painel.por_setor.most_common(1))
```

```saida
1 caixa - sistema fora do ar
2 estoque - sem internet
5 vendas - impressora sem papel
5 vendas - monitor piscando
últimos: ['impressora sem papel', 'monitor piscando']
quem mais chamou: [('vendas', 2)]
```

**Análise.**

- `chegada` vem logo depois de `prioridade`. A ordem dos campos da `NamedTuple` é a ordem da comparação.
- Nenhum `if` testa se o setor já foi contado. O `Counter` cuida disso.
- `ultimos` nunca passa de dois itens, e não há código para apagar os antigos.

## Erros comuns {#erros-comuns}

**Chamar a função no `defaultdict`.** `defaultdict(list())` passa uma lista, e não a função que cria listas, e gera `TypeError`.

**Esperar ordem em um `Counter`.** A exibição vem ordenada por quantidade, mas um `for` percorre pela ordem de chegada. Use `most_common()`.

**Percorrer um heap com `for`.** A ordem não é a das prioridades. Retire com `heappop`.

**Usar `namedtuple` para dados que mudam.** `cidade.populacao = 1` gera `AttributeError`. Use uma dataclass.

## Boas práticas {#boas-praticas}

- Vai contar? `Counter`. Vai agrupar? `defaultdict`. Vai tirar do começo? `deque`.
- Não exponha um `defaultdict` fora da função que o criou. Devolva um `dict`.
- Em um heap, sempre inclua um desempate que não se repita.

## Exercícios {#exercicios}

:::exercicio basico Letras de um título
Mostre as três letras mais frequentes de `"A hora da estrela"`, sem contar espaços nem diferenciar maiúsculas.

:::solucao
```python
from collections import Counter

titulo = "A hora da estrela"
contagem = Counter(titulo.lower().replace(" ", ""))
print(contagem.most_common(3))
```

```saida
[('a', 4), ('r', 2), ('e', 2)]
```

No empate entre `r` e `e`, a ordem é a de chegada.
:::
:::

:::exercicio basico Filmes por década
Agrupe os títulos por década com `defaultdict`: `[("Central do Brasil", 1998), ("Bacurau", 2019), ("Cidade de Deus", 2002), ("Carandiru", 2003)]`. Mostre um dicionário comum.

:::solucao
```python
from collections import defaultdict

filmes = [("Central do Brasil", 1998), ("Bacurau", 2019), ("Cidade de Deus", 2002), ("Carandiru", 2003)]
por_decada = defaultdict(list)
for titulo, ano in filmes:
    por_decada[ano // 10 * 10].append(titulo)
print(dict(por_decada))
```

```saida
{1990: ['Central do Brasil'], 2010: ['Bacurau'], 2000: ['Cidade de Deus', 'Carandiru']}
```
:::
:::

:::exercicio basico Últimas buscas
Crie a classe `Historico`, que guarda as três últimas buscas, da mais recente para a mais antiga. Repetir uma busca a leva para o começo, sem duplicar. Teste com `"sol"`, `"mar"`, `"sol"`, `"rio"` e `"lua"`.

:::solucao
```python
from collections import deque


class Historico:
    def __init__(self, tamanho: int = 3) -> None:
        self._buscas: deque[str] = deque(maxlen=tamanho)

    def registrar(self, busca: str) -> None:
        if busca in self._buscas:
            self._buscas.remove(busca)
        self._buscas.appendleft(busca)

    def listar(self) -> list[str]:
        return list(self._buscas)


historico = Historico()
for busca in ("sol", "mar", "sol", "rio", "lua"):
    historico.registrar(busca)
print(historico.listar())
```

```saida
['lua', 'rio', 'sol']
```

Com `appendleft`, quem sai quando o limite é atingido é o item da outra ponta, o mais antigo.
:::
:::

:::exercicio basico Resultado com nomes
Escreva `resumir(numeros)`, que devolve o menor, o maior e a média em uma `NamedTuple` chamada `Resumo`. Mostre só a amplitude (maior menos menor) e a média de `[4, 9, 5]`.

:::solucao
```python
from typing import NamedTuple


class Resumo(NamedTuple):
    menor: float
    maior: float
    media: float


def resumir(numeros: list[float]) -> Resumo:
    return Resumo(min(numeros), max(numeros), sum(numeros) / len(numeros))


resumo = resumir([4, 9, 5])
print(resumo.maior - resumo.menor, resumo.media)
```

```saida
5 6.0
```

Quem chama ainda pode escrever `menor, maior, media = resumir(...)`. É a vantagem sobre uma dataclass.
:::
:::

:::exercicio intermediario Anagramas
Duas palavras são anagramas se têm as mesmas letras, na mesma quantidade. Escreva `anagramas(palavras)`, que devolve os grupos com mais de uma palavra. Teste com `["amor", "roma", "casa", "ramo", "saca", "sol"]`. Escreva também `da_para_formar(palavra, letras)`, que diz se as letras bastam para a palavra.

:::solucao
```python
from collections import Counter, defaultdict


def anagramas(palavras: list[str]) -> list[list[str]]:
    grupos = defaultdict(list)
    for palavra in palavras:
        grupos["".join(sorted(palavra))].append(palavra)
    return [grupo for grupo in grupos.values() if len(grupo) > 1]


def da_para_formar(palavra: str, letras: str) -> bool:
    return not Counter(palavra) - Counter(letras)


print(anagramas(["amor", "roma", "casa", "ramo", "saca", "sol"]))
print(da_para_formar("arara", "rrxaaa"), da_para_formar("arara", "rraa"))
```

```saida
[['amor', 'roma', 'ramo'], ['casa', 'saca']]
True False
```

A chave do agrupamento é a palavra com as letras em ordem: todos os anagramas produzem a mesma. Em `da_para_formar`, a subtração deixa só o que falta, e um `Counter` vazio é falso.
:::
:::

:::exercicio desafiador O caminho mais rápido
Um aplicativo de transporte conhece o tempo, em minutos, entre pontos vizinhos. Escreva `mais_rapido(mapa, origem, destino)`, que devolve o tempo total e a lista dos pontos, ou lança `SemCaminho`.

```texto
mapa = {
    "casa": {"praça": 5, "ponte": 12},
    "praça": {"ponte": 4, "escola": 15},
    "ponte": {"escola": 6},
    "escola": {},
    "ilha": {"casa": 30},
}
```

:::solucao Travou? O raciocínio
Guarde em um heap tuplas de `(tempo até aqui, caminho percorrido)`. Repita: retire a **menor**. Se ela termina no destino, acabou, porque qualquer outra já é mais longa. Se o último ponto já foi visitado, ignore-a. Caso contrário, marque-o e coloque no heap uma tupla para cada vizinho.
:::

:::solucao
```python
import heapq


class SemCaminho(Exception):
    """Não há como ir de um ponto ao outro."""


def mais_rapido(mapa: dict[str, dict[str, int]], origem: str, destino: str) -> tuple[int, list[str]]:
    """Encontra o caminho de menor tempo. Gera SemCaminho."""
    abertos = [(0, [origem])]
    visitados = set()
    while abertos:
        tempo, caminho = heapq.heappop(abertos)
        ponto = caminho[-1]
        if ponto == destino:
            return tempo, caminho
        if ponto in visitados:
            continue
        visitados.add(ponto)
        for vizinho, minutos in mapa[ponto].items():
            heapq.heappush(abertos, (tempo + minutos, [*caminho, vizinho]))
    raise SemCaminho(f"de {origem} não se chega a {destino}")


mapa = {
    "casa": {"praça": 5, "ponte": 12},
    "praça": {"ponte": 4, "escola": 15},
    "ponte": {"escola": 6},
    "escola": {},
    "ilha": {"casa": 30},
}
print(mais_rapido(mapa, "casa", "escola"))
try:
    mais_rapido(mapa, "casa", "ilha")
except SemCaminho as erro:
    print(erro)
```

```saida
(15, ['casa', 'praça', 'ponte', 'escola'])
de casa não se chega a ilha
```

Este é o **algoritmo de Dijkstra**, usado por aplicativos de mapas. O caminho com mais paradas ganhou, porque a prioridade é o tempo. Repare que ele só funciona com tempos que não sejam negativos: é isso que garante que o primeiro caminho a chegar ao destino é o melhor.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Qual estrutura usar](/modulos/03-estruturas-de-dados/17-qual-estrutura.html)
- Próximo passo: [itertools e functools](07-itertools-functools.html)
- Documentação oficial: [`collections`](https://docs.python.org/pt-br/3/library/collections.html) e [`heapq`](https://docs.python.org/pt-br/3/library/heapq.html)


=== modulos/08-modulos-pacotes/07-itertools-functools.html | itertools e functools | Peças prontas para percorrer, combinar e agrupar sequências, e três ferramentas que trabalham com funções.
## O que é {#o-que-e}

`itertools` reúne funções que recebem sequências e devolvem outras: em pares, em grupos, em todas as combinações. `functools` reúne funções que trabalham com **funções**: lembrar resultados, fixar argumentos, acumular.

Com elas, muitos laços com contadores e listas auxiliares viram uma linha que diz o que faz.

## Valores sob demanda {#sob-demanda}

As funções de `itertools` não devolvem listas. Elas entregam um valor de cada vez, só quando alguém pede, como fazem `zip` e `enumerate`. Três consequências:

```python
from itertools import pairwise

pares = pairwise([10, 12, 9])
print(pares)
print(list(pares))
print(list(pares))
```

```saida
<itertools.pairwise object at 0x000001F2C4B3A6E0>
[(10, 12), (12, 9)]
[]
```

1. Para **ver** o conteúdo, é preciso um `for` ou `list(...)`.
2. O resultado se **consome**: na segunda vez, não há mais nada. Se precisar usar duas vezes, guarde em uma lista.
3. Quase não ocupam memória, e algumas podem ser **infinitas**.

O módulo 9 mostra como criar objetos assim. Por ora, basta saber usá-los.

## Percorrer de outro jeito {#percorrer}

```python
from itertools import batched, chain, pairwise, zip_longest

alturas = [310, 345, 330, 402]
print([depois - antes for antes, depois in pairwise(alturas)])

print(list(batched("ABCDEFG", 3)))

print(list(chain(["leite"], ["ovo", "pão"], ["café"])))

print(list(zip_longest(["Ana", "Bia", "Caio"], ["Rui", "Lia"], fillvalue="(livre)")))
```

```saida
[35, -15, 72]
[('A', 'B', 'C'), ('D', 'E', 'F'), ('G',)]
['leite', 'ovo', 'pão', 'café']
[('Ana', 'Rui'), ('Bia', 'Lia'), ('Caio', '(livre)')]
```

| Função | O que entrega |
|---|---|
| `pairwise(s)` | Cada item com o seguinte |
| `batched(s, n)` | Blocos de até `n` itens. Desde o Python 3.12 |
| `chain(a, b, ...)` | Uma sequência depois da outra, sem criar uma lista |
| `chain.from_iterable(listas)` | O mesmo, a partir de uma lista de listas |
| `zip_longest(a, b)` | Como `zip`, mas vai até o fim da **maior** |

`pairwise` aposenta o `for i in range(len(lista) - 1)`, com seus erros de índice.

## Sem fim {#infinitos}

`count` conta para sempre, e `cycle` repete uma sequência para sempre. Alguém precisa dizer quando parar: um `zip` com algo finito, um `break` ou `islice`, que recorta uma quantidade:

```python
from itertools import count, cycle, islice

tarefas = ["louça", "lixo", "varrer", "roupa", "compras"]
for tarefa, pessoa in zip(tarefas, cycle(["Lia", "Rui"])):
    print(f"{tarefa}: {pessoa}", end="; ")
print()

print(list(islice(count(100, step=25), 4)))
```

```saida
louça: Lia; lixo: Rui; varrer: Lia; roupa: Rui; compras: Lia; 
[100, 125, 150, 175]
```

`list(count())` trava o programa até acabar a memória. Com os infinitos, tenha sempre o freio à vista.

`islice` também serve para arquivos: `islice(arquivo, 1, 6)` pula o cabeçalho e lê cinco linhas.

## Agrupar vizinhos {#groupby}

`groupby` junta itens **seguidos** que têm a mesma característica:

```python
from itertools import groupby

semana = ["sol", "sol", "chuva", "chuva", "chuva", "sol"]
for tempo, dias in groupby(semana):
    print(tempo, len(list(dias)), end=" | ")
```

```saida
sol 2 | chuva 3 | sol 1 | 
```

O sol apareceu duas vezes, porque houve chuva no meio. Para sequências, é exatamente o que se quer. Para agrupar **tudo** por uma característica, ordene antes pela mesma chave, ou use [`defaultdict`](06-collections-heapq.html#defaultdict), que dispensa a ordenação e costuma ser mais claro.

:::atencao O grupo também se consome
Cada `dias` só vale até o `for` avançar. Se precisar dele depois, converta na hora com `list(dias)`.
:::

## Acumular {#accumulate}

`sum` dá o total. `accumulate` mostra como se chegou a ele:

```python
from itertools import accumulate

guardado = [50, 30, 0, 120]
print(list(accumulate(guardado)))
print(list(accumulate([3, 1, 7, 4, 9], max)))
```

```saida
[50, 80, 80, 200]
[3, 3, 7, 7, 9]
```

O segundo argumento é a função que junta o acumulado com o item novo. Com `max`, aparece o recorde até cada momento.

## Todas as possibilidades {#combinatoria}

| Função | Pergunta que responde | Com `"ABC"` e 2 |
|---|---|---|
| `product(a, b)` | Um de cada grupo? | Todos os pares de `a` com `b` |
| `combinations(s, n)` | Que grupos de `n`, **sem** importar a ordem? | AB, AC, BC |
| `permutations(s, n)` | Que filas de `n`, **com** a ordem importando? | AB, AC, BA, BC, CA, CB |

```python
from itertools import combinations, permutations, product

times = ["Azul", "Verde", "Roxo"]
print("jogos só de ida:", list(combinations(times, 2)))
print("ida e volta:", len(list(permutations(times, 2))))
print("lanches:", [f"{pao} com {recheio}" for pao, recheio in product(["baguete", "pão"], ["queijo", "ovo"])])
```

```saida
jogos só de ida: [('Azul', 'Verde'), ('Azul', 'Roxo'), ('Verde', 'Roxo')]
ida e volta: 6
lanches: ['baguete com queijo', 'baguete com ovo', 'pão com queijo', 'pão com ovo']
```

`product` substitui laços aninhados, um para cada argumento.

Cuidado com o crescimento. As filas possíveis com 10 pessoas são 3.628.800. Com 15, passam de um trilhão. Antes de percorrer, calcule a quantidade com `math.comb` ou `math.perm`.

## functools: lembrar, fixar, reduzir {#functools}

### cache {#cache}

Você conheceu o `@cache` nas [funções recursivas](/modulos/04-funcoes/10-recursao.html#custo). Ele guarda o resultado de cada combinação de argumentos. `lru_cache` faz o mesmo com um limite, e descarta os menos usados:

```python
from functools import lru_cache


@lru_cache(maxsize=100)
def buscar_cidade(cep: str) -> str:
    print("consultando", cep)
    return {"59000": "Natal", "66000": "Belém"}[cep]


for cep in ("59000", "66000", "59000", "59000"):
    buscar_cidade(cep)
print(buscar_cidade.cache_info())
```

```saida
consultando 59000
consultando 66000
CacheInfo(hits=2, misses=2, maxsize=100, currsize=2)
```

Foram quatro chamadas e duas consultas. Os argumentos precisam ser [hashable](/modulos/03-estruturas-de-dados/06-conjuntos.html#hashable), e o resultado não pode depender de nada além deles: se a resposta mudar com o tempo, o cache devolve a antiga.

### partial {#partial}

`partial` cria uma função nova com alguns argumentos já preenchidos:

```python
from functools import partial

binario = partial(int, base=2)
mostrar_linha = partial(print, sep=" | ", end=" |\n")

print(binario("1010"), binario("11"))
mostrar_linha("Lia", 7, "aprovada")
```

```saida
10 3
Lia | 7 | aprovada |
```

Uma `lambda` faria o mesmo. O `partial` deixa claro que só se fixaram argumentos, e evita a [armadilha da variável do laço](/modulos/04-funcoes/09-lambda.html).

### reduce {#reduce}

`reduce` combina todos os itens em um só valor, dois a dois. É o `accumulate` que só mostra o final:

```python
from functools import reduce

permissoes = [{"ler", "gravar", "apagar"}, {"ler", "gravar"}, {"ler", "imprimir"}]
print(reduce(set.intersection, permissoes))
```

```saida
{'ler'}
```

Antes de usá-lo, veja se não existe algo mais direto: `sum`, `max`, `any`, `all`, `math.prod` ou `"".join`. Um laço de três linhas também costuma ser mais claro do que um `reduce` com `lambda`.

## Exemplo prático: sequências de estudo {#exemplo-pratico}

Aplicativos de idiomas mostram há quantos dias seguidos você estuda. A partir dos dias registrados, o programa encontra cada sequência e a maior delas:

```python
from datetime import date, timedelta
from itertools import groupby, pairwise


def sequencias(dias: set[date]) -> list[tuple[date, int]]:
    """Devolve (primeiro dia, quantidade) de cada série de dias seguidos."""
    em_ordem = sorted(dias)
    # Em dias seguidos, a data e a posição avançam juntas. A diferença entre elas não muda.
    series = []
    for _, grupo in groupby(enumerate(em_ordem), key=lambda par: par[1] - timedelta(days=par[0])):
        datas = [dia for _, dia in grupo]
        series.append((datas[0], len(datas)))
    return series


estudos = {date(2026, 3, dia) for dia in (2, 3, 4, 8, 9, 15, 16, 17, 18, 25)}
for inicio, tamanho in sequencias(estudos):
    print(f"{inicio:%d/%m}: {'#' * tamanho}")

maior = max(sequencias(estudos), key=lambda serie: serie[1])
print(f"Recorde: {maior[1]} dias, a partir de {maior[0]:%d/%m}")
pausas = [(depois - antes).days - 1 for antes, depois in pairwise(sorted(estudos))]
print("Maior pausa:", max(pausas), "dias")
```

```saida
02/03: ###
08/03: ##
15/03: ####
25/03: #
Recorde: 4 dias, a partir de 15/03
Maior pausa: 6 dias
```

**Análise.**

- O truque está na chave. Para 2, 3 e 4 de março, com posições 0, 1 e 2, a diferença é sempre 2 de março. Quando um dia é pulado, a diferença muda, e começa outro grupo.
- Um raciocínio que não é óbvio merece um comentário. Sem ele, a linha do `groupby` seria um enigma.
- `pairwise` resolve as pausas sem nenhum índice.

Uma versão com um laço e um contador também seria boa, e mais fácil para quem não conhece `groupby`. Use `itertools` quando ele **esclarece**, e não para economizar linhas.

## Erros comuns {#erros-comuns}

**Usar o resultado duas vezes.** A segunda vez vem vazia, sem erro. Guarde em uma lista.

**Usar `groupby` sem ordenar.** O mesmo grupo aparece em pedaços.

**Colocar cache em uma função com efeitos.** `@cache` em uma função que envia um e-mail faria o segundo envio não acontecer.

**Colocar cache em um método.** Ele guarda também o objeto, que não sai da memória enquanto estiver no cache. Para um cálculo caro de um objeto, use `functools.cached_property`.

## Boas práticas {#boas-praticas}

- Importe as funções pelo nome: `from itertools import pairwise`.
- Dê nome às etapas. Três funções de `itertools` aninhadas em uma linha são difíceis de ler.
- Calcule a quantidade de combinações antes de percorrê-las.

## Exercícios {#exercicios}

:::exercicio basico Variação do nível do rio
As medições, em centímetros, foram `[120, 118, 125, 140, 139]`. Mostre a variação entre medições seguidas e a maior subida.

:::solucao
```python
from itertools import pairwise

niveis = [120, 118, 125, 140, 139]
variacoes = [depois - antes for antes, depois in pairwise(niveis)]
print(variacoes, max(variacoes))
```

```saida
[-2, 7, 15, -1] 15
```
:::
:::

:::exercicio basico Equipes de quatro
Divida os números de inscrição de 1 a 10 em equipes de quatro. Mostre cada equipe em uma linha. O que acontece com a última?

:::solucao
```python
from itertools import batched

for numero, equipe in enumerate(batched(range(1, 11), 4), start=1):
    print(f"Equipe {numero}:", *equipe)
```

```saida
Equipe 1: 1 2 3 4
Equipe 2: 5 6 7 8
Equipe 3: 9 10
```

A última fica com o que sobrou. Com `batched(..., 4, strict=True)`, do Python 3.13 em diante, uma equipe incompleta geraria `ValueError`.
:::
:::

:::exercicio basico Cardápio completo
Com `massas = ["talharim", "nhoque"]`, `molhos = ["tomate", "pesto"]` e `tamanhos = ["P", "G"]`, mostre quantos pratos diferentes existem e os três primeiros.

:::solucao
```python
from itertools import product

massas, molhos, tamanhos = ["talharim", "nhoque"], ["tomate", "pesto"], ["P", "G"]
pratos = list(product(massas, molhos, tamanhos))
print(len(pratos))
for prato in pratos[:3]:
    print(" / ".join(prato))
```

```saida
8
talharim / tomate / P
talharim / tomate / G
talharim / pesto / P
```

O último grupo é o que varia mais rápido, como o laço mais interno.
:::
:::

:::exercicio basico Qual função?
Escolha entre `combinations`, `permutations`, `product`, `accumulate` e `chain`: (1) pódios possíveis, com ouro, prata e bronze; (2) duplas para um trabalho; (3) saldo depois de cada movimento; (4) todas as senhas de quatro dígitos; (5) percorrer três listas como se fossem uma.

:::solucao
1. `permutations(atletas, 3)`: trocar o ouro com a prata muda o resultado.
2. `combinations(alunos, 2)`: Lia e Rui é a mesma dupla que Rui e Lia.
3. `accumulate`.
4. `product("0123456789", repeat=4)`: os dígitos podem se repetir. O `repeat` evita escrever o argumento quatro vezes.
5. `chain`.
:::
:::

:::exercicio intermediario Compactar repetições
Escreva `compactar("aaabccdddd")`, que devolve `"a3b1c2d4"`, e `expandir`, que faz o caminho de volta, também com quantidades de dois dígitos ou mais.

:::solucao
```python
import re
from itertools import groupby


def compactar(texto: str) -> str:
    return "".join(f"{letra}{len(list(grupo))}" for letra, grupo in groupby(texto))


def expandir(texto: str) -> str:
    return "".join(letra * int(quantidade) for letra, quantidade in re.findall(r"(\D)(\d+)", texto))


print(compactar("aaabccdddd"))
print(expandir("a3b1c2d4"))
original = "x" * 12 + "y"
print(compactar(original), expandir(compactar(original)) == original)
```

```saida
a3b1c2d4
aaabccdddd
x12y1 True
```

O formato não serve para textos que contenham algarismos. Uma limitação assim deve aparecer na documentação da função.
:::
:::

:::exercicio desafiador A melhor bagagem
Uma mochila suporta 7 kg. Cada objeto tem um peso e uma nota de utilidade. Escreva `melhor_bagagem(objetos, limite)`, que testa **todos** os subconjuntos e devolve o de maior utilidade total que cabe na mochila. No empate, o mais leve. Depois, calcule quantos subconjuntos seriam testados com 30 objetos.

```texto
objetos = {
    "barraca": (4, 9), "fogareiro": (2, 5), "livro": (1, 2),
    "casaco": (2, 6), "câmera": (3, 4),
}
```

:::solucao Travou? Uma dica
Para cada tamanho de 0 até a quantidade de objetos, percorra `combinations(objetos, tamanho)`. `chain.from_iterable` junta todos os tamanhos em uma só sequência. Para o desempate, compare tuplas: `(utilidade, -peso)`.
:::

:::solucao
```python
from itertools import chain, combinations


def melhor_bagagem(objetos: dict[str, tuple[int, int]], limite: int) -> tuple[str, ...]:
    """Testa todos os subconjuntos. O trabalho dobra a cada objeto acrescentado."""
    def peso(grupo: tuple[str, ...]) -> int:
        return sum(objetos[nome][0] for nome in grupo)

    def qualidade(grupo: tuple[str, ...]) -> tuple[int, int]:
        return sum(objetos[nome][1] for nome in grupo), -peso(grupo)

    grupos = chain.from_iterable(combinations(objetos, n) for n in range(len(objetos) + 1))
    return max((grupo for grupo in grupos if peso(grupo) <= limite), key=qualidade)


objetos = {
    "barraca": (4, 9), "fogareiro": (2, 5), "livro": (1, 2),
    "casaco": (2, 6), "câmera": (3, 4),
}
print(melhor_bagagem(objetos, 7))
print(f"{2**30:,}")
```

```saida
('barraca', 'livro', 'casaco')
1,073,741,824
```

- Cada objeto entra ou não entra: são 2 opções para cada um, e 2 elevado a 30 passa de um bilhão. Testar tudo é simples e correto, mas só serve para poucos itens.
- O grupo vazio sempre cabe. Por isso `max` nunca recebe uma sequência vazia, mesmo com um limite de 0 kg.
- Este é o **problema da mochila**. Há técnicas que o resolvem para muitos objetos sem testar todos os grupos.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Funções como objetos de primeira classe](/modulos/04-funcoes/08-primeira-classe.html)
- Próximo passo: [argumentos de linha de comando](08-linha-de-comando.html)
- Documentação oficial: [`itertools`](https://docs.python.org/pt-br/3/library/itertools.html), com uma seção de receitas, e [`functools`](https://docs.python.org/pt-br/3/library/functools.html)


=== modulos/08-modulos-pacotes/08-linha-de-comando.html | Argumentos de linha de comando | Programas que recebem as informações junto com o comando, com ajuda e validação automáticas.
## O que é {#o-que-e}

Até aqui, seus programas perguntaram o que precisavam com `input`. As ferramentas de trabalho funcionam de outro modo. Elas recebem tudo **no próprio comando**:

```texto
python -m pip install emoji
git commit -m "Corrige o total"
```

O que vem depois do nome do programa são os **argumentos**.

## Por que existe {#por-que-existe}

Um programa que pergunta exige uma pessoa na frente dele. Um programa que recebe argumentos pode:

- ser repetido com a seta para cima do teclado;
- ser chamado por outro programa ou por um agendador, de madrugada;
- processar cem arquivos em um comando só;
- ser documentado em uma linha, que qualquer um copia e executa.

Menus continuam bons para quem usa o programa de vez em quando e não quer decorar comandos.

## O básico: sys.argv {#argv}

`sys.argv` é a lista do que foi digitado, a começar pelo nome do programa:

```python arquivo="eco.py" modulo="1"
import sys

print(sys.argv)
```

```sessao
> python eco.py bolo 3 "pão de queijo"
['eco.py', 'bolo', '3', 'pão de queijo']
```

Duas observações: **tudo é texto**, inclusive o 3, e as aspas servem para manter juntas as palavras de um mesmo argumento.

Para um programa de uso próprio, com um argumento só, `sys.argv[1]` basta. Logo surgem outras necessidades: valores opcionais, conversões, mensagens de erro, uma tela de ajuda. Tudo isso já está pronto em `argparse`.

## argparse {#argparse}

```python arquivo="distancia.py" modulo="1"
"""Converte distâncias entre quilômetros e milhas."""
import argparse

KM_POR_MILHA = 1.609344


def main() -> None:
    leitor = argparse.ArgumentParser(description="Converte distâncias.")
    leitor.add_argument("valor", type=float, help="número a converter")
    leitor.add_argument("--para", choices=["km", "mi"], default="km", help="unidade de destino (padrão: %(default)s)")
    leitor.add_argument("-d", "--detalhes", action="store_true", help="mostra também o valor original")
    argumentos = leitor.parse_args()

    if argumentos.para == "km":
        origem, resultado = "mi", argumentos.valor * KM_POR_MILHA
    else:
        origem, resultado = "km", argumentos.valor / KM_POR_MILHA
    inicio = f"{argumentos.valor:g} {origem} = " if argumentos.detalhes else ""
    print(f"{inicio}{resultado:.2f} {argumentos.para}")


if __name__ == "__main__":
    main()
```

```sessao
> python distancia.py 26.2
42.16 km

> python distancia.py 10 --para mi --detalhes
10 km = 6.21 mi

> python distancia.py -d 5
5 mi = 8.05 km
```

Há três tipos de argumento no exemplo:

| Tipo | Exemplo | Como se reconhece |
|---|---|---|
| **Posicional** | `valor` | Sem traços. Obrigatório, e a posição importa |
| **Opção** com valor | `--para mi` | Dois traços, e um valor em seguida |
| **Sinalizador** | `--detalhes` ou `-d` | Presente ou ausente, sem valor. Resulta em `True` ou `False` |

`parse_args` devolve um objeto com um atributo para cada argumento. Em nomes com hífen, ele vira sublinhado: `--sem-cor` fica em `argumentos.sem_cor`.

### A ajuda vem de graça {#ajuda}

```sessao
> python distancia.py --help
usage: distancia.py [-h] [--para {km,mi}] [-d] valor

Converte distâncias.

positional arguments:
  valor           número a converter

options:
  -h, --help      show this help message and exit
  --para {km,mi}  unidade de destino (padrão: km)
  -d, --detalhes  mostra também o valor original
```

Na linha `usage`, os colchetes indicam o que é opcional, e as chaves, as escolhas possíveis. Os títulos fixos aparecem em inglês.

### Os erros também {#erros}

```sessao
> python distancia.py dez
usage: distancia.py [-h] [--para {km,mi}] [-d] valor
distancia.py: error: argument valor: invalid float value: 'dez'

> echo $LASTEXITCODE
2

> python distancia.py
usage: distancia.py [-h] [--para {km,mi}] [-d] valor
distancia.py: error: the following arguments are required: valor
```

O programa nem começou. A mensagem foi para a [saída de erros](/modulos/07-excecoes/07-capturar-ou-propagar.html#codigo-de-saida), com o código 2, que por convenção significa "comando mal escrito". (No macOS e no Linux, use `echo $?`.)

## Opções de add_argument {#opcoes}

| Parâmetro | Efeito | Exemplo |
|---|---|---|
| `type` | Função que converte o texto | `type=int`, `type=Path` |
| `default` | Valor quando a opção não é usada | `default=10` |
| `choices` | Lista do que é aceito | `choices=["p", "m", "g"]` |
| `action="store_true"` | Transforma em sinalizador | `--simular` |
| `nargs="+"` | Um ou mais valores, em uma lista | `arquivos` |
| `nargs="*"` | Zero ou mais | `etiquetas` |
| `nargs="?"` | Zero ou um. Torna um posicional opcional | `pasta`, com `default="."` |
| `required=True` | Obriga a usar uma opção | Evite: se é obrigatório, prefira um posicional |
| `metavar` | Nome mostrado na ajuda | `metavar="ARQUIVO"` |

### Conversões próprias {#type}

`type` aceita qualquer função que receba um texto. Se ela lançar `ValueError`, o `argparse` mostra uma mensagem genérica. Com `ArgumentTypeError`, mostra a **sua**:

```python arquivo="lembrete.py" modulo="1"
import argparse
from datetime import date


def data_br(texto: str) -> date:
    """Converte '5/3/2026' em date."""
    try:
        dia, mes, ano = map(int, texto.split("/"))
        return date(ano, mes, dia)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{texto!r} não é uma data como 5/3/2026") from None


leitor = argparse.ArgumentParser()
leitor.add_argument("quando", type=data_br)
leitor.add_argument("texto", nargs="+")
argumentos = leitor.parse_args()
print(f"{argumentos.quando:%d/%m/%Y}: {' '.join(argumentos.texto)}")
```

```sessao
> python lembrete.py 5/3/2026 regar as plantas
05/03/2026: regar as plantas

> python lembrete.py 31/2/2026 descansar
usage: lembrete.py [-h] quando texto [texto ...]
lembrete.py: error: argument quando: '31/2/2026' não é uma data como 5/3/2026
```

Assim, `main` recebe um `date` pronto, e a validação fica na fronteira, como o módulo 7 recomenda.

## Um programa, vários comandos {#subcomandos}

`git` tem `commit`, `push` e `log`. Cada **subcomando** tem os próprios argumentos:

```python arquivo="cofrinho.py" modulo="1"
"""Cofrinho no terminal."""
import argparse
import json
from pathlib import Path

ARQUIVO = Path("cofrinho.json")


def guardar(argumentos: argparse.Namespace, movimentos: list[int]) -> None:
    movimentos.append(argumentos.valor)
    print("Guardado.")


def saldo(argumentos: argparse.Namespace, movimentos: list[int]) -> None:
    print("Saldo:", sum(movimentos))
    if argumentos.historico:
        print("Movimentos:", *movimentos)


def criar_leitor() -> argparse.ArgumentParser:
    leitor = argparse.ArgumentParser(prog="cofrinho", description=__doc__)
    comandos = leitor.add_subparsers(title="comandos", metavar="comando", required=True)

    comando = comandos.add_parser("guardar", help="coloca um valor no cofrinho")
    comando.add_argument("valor", type=int)
    comando.set_defaults(acao=guardar)

    comando = comandos.add_parser("saldo", help="mostra quanto há")
    comando.add_argument("--historico", action="store_true", help="mostra cada movimento")
    comando.set_defaults(acao=saldo)
    return leitor


def main() -> None:
    argumentos = criar_leitor().parse_args()
    movimentos = json.loads(ARQUIVO.read_text(encoding="utf-8")) if ARQUIVO.exists() else []
    argumentos.acao(argumentos, movimentos)
    ARQUIVO.write_text(json.dumps(movimentos), encoding="utf-8")


if __name__ == "__main__":
    main()
```

```sessao
> python cofrinho.py guardar 20
Guardado.

> python cofrinho.py guardar 15
Guardado.

> python cofrinho.py saldo --historico
Saldo: 35
Movimentos: 20 15

> python cofrinho.py --help
usage: cofrinho [-h] comando ...

Cofrinho no terminal.

options:
  -h, --help  show this help message and exit

comandos:
  comando
    guardar   coloca um valor no cofrinho
    saldo     mostra quanto há
```

`set_defaults(acao=guardar)` prende a função ao subcomando. Depois, `argumentos.acao(...)` chama a certa, sem nenhum `if`. É o dicionário de funções do [módulo 4](/modulos/04-funcoes/08-primeira-classe.html), montado pelo `argparse`.

Cada execução é um programa novo. Entre uma e outra, só sobra o que foi gravado em arquivo.

## Testar sem terminal {#testar}

`parse_args` aceita uma lista no lugar do que foi digitado. Repasse essa possibilidade em `main`, e o programa inteiro poderá ser testado:

```python arquivo="soma.py" modulo="1"
import argparse


def main(argumentos: list[str] | None = None) -> int:
    leitor = argparse.ArgumentParser()
    leitor.add_argument("numeros", type=int, nargs="+")
    opcoes = leitor.parse_args(argumentos)
    print(sum(opcoes.numeros))
    return 0


assert main(["2", "3"]) == 0
try:
    main(["dois"])
except SystemExit as saida:
    print("código:", saida.code)
```

```sessao
> python soma.py
5
usage: soma.py [-h] numeros [numeros ...]
soma.py: error: argument numeros: invalid int value: 'dois'
código: 2
```

Com `None`, `parse_args` lê `sys.argv`. Repare que o erro encerra com `SystemExit`, que só um teste tem motivo para capturar.

## Exemplo prático: contador de palavras {#exemplo-pratico}

Um programa que recebe um ou mais textos e mostra as palavras mais frequentes. Ele reúne este capítulo, as [coleções](06-collections-heapq.html#counter) e o tratamento de erros do módulo 7:

```texto arquivo="poema.txt"
O rio passa, a ponte fica.
Passa o barco, passa a gente,
e a ponte fica.
```

```texto arquivo="bilhete.txt"
A chave fica na ponte.
```

```python arquivo="contar.py" modulo="1"
"""Mostra as palavras mais frequentes de um ou mais textos."""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path


def positivo(texto: str) -> int:
    """Converte um inteiro maior que zero, para o argparse."""
    if not texto.isdecimal() or int(texto) == 0:
        raise argparse.ArgumentTypeError(f"{texto!r} não é um inteiro maior que zero")
    return int(texto)


def contar(texto: str, menor: int) -> Counter[str]:
    """Conta as palavras com ao menos 'menor' letras, sem diferenciar maiúsculas."""
    return Counter(palavra for palavra in re.findall(r"[^\W\d_]+", texto.casefold()) if len(palavra) >= menor)


def criar_leitor() -> argparse.ArgumentParser:
    leitor = argparse.ArgumentParser(description=__doc__)
    leitor.add_argument("arquivos", nargs="+", type=Path, metavar="ARQUIVO")
    leitor.add_argument("-n", "--quantas", type=positivo, default=3, help="quantas mostrar (padrão: %(default)s)")
    leitor.add_argument("--menor", type=positivo, default=1, metavar="LETRAS", help="ignora palavras mais curtas")
    return leitor


def main(argumentos: list[str] | None = None) -> int:
    opcoes = criar_leitor().parse_args(argumentos)
    total, falhas = Counter(), 0
    for caminho in opcoes.arquivos:
        try:
            total += contar(caminho.read_text(encoding="utf-8"), opcoes.menor)
        except (OSError, UnicodeDecodeError) as erro:
            falhas += 1
            print(f"{caminho}: não foi possível ler ({type(erro).__name__})", file=sys.stderr)
    for palavra, vezes in total.most_common(opcoes.quantas):
        print(f"{vezes:>4}  {palavra}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
```

```sessao
> python contar.py poema.txt bilhete.txt
   4  a
   3  passa
   3  ponte

> python contar.py poema.txt bilhete.txt --menor 4 -n 2
   3  passa
   3  ponte

> python contar.py poema.txt ausente.txt -n 1
ausente.txt: não foi possível ler (FileNotFoundError)
   3  passa

> echo $LASTEXITCODE
1

> python contar.py poema.txt -n 0
usage: contar.py [-h] [-n QUANTAS] [--menor LETRAS] ARQUIVO [ARQUIVO ...]
contar.py: error: argument -n/--quantas: '0' não é um inteiro maior que zero
```

**Análise.**

- `contar` recebe texto e devolve um `Counter`. Ela não sabe o que é um arquivo nem um argumento.
- Um arquivo ausente não impede os outros, e o código de saída informa que houve um problema.
- `total += ...` funciona porque `Counter` [soma](06-collections-heapq.html#counter).
- `description=__doc__` aproveita a docstring do módulo como descrição.

## Erros comuns {#erros-comuns}

**Esquecer o `type`.** Sem ele, `argumentos.quantidade` é um texto, e `"10" * 2` resulta em `"1010"`.

**Usar `type=bool`.** `bool("False")` é `True`, porque o texto não está vazio. Para sim ou não, use `action="store_true"`.

**Chamar o arquivo de `argparse.py`.** Ele [esconderia](02-import-from-alias.html#sombra) o módulo.

**Receber senhas por argumento.** O comando fica no histórico do terminal. Use `getpass` ou uma [variável de ambiente](13-variaveis-de-ambiente.html).

**Misturar `input` com argumentos.** O programa pararia à espera de alguém, no meio da noite, dentro de um agendador.

## Boas práticas {#boas-praticas}

- O essencial é posicional. O resto é opção, com um padrão sensato.
- Opções com nomes completos, e a forma de uma letra só para as mais usadas.
- Um `--simular` em qualquer programa que apague ou renomeie.
- `main(argumentos=None) -> int`, com `sys.exit(main())` no final.
- Resultados na saída normal, avisos em `sys.stderr`.

## Exercícios {#exercicios}

:::exercicio basico Saudação
Escreva `ola.py`, que recebe um nome e a opção `--vezes`, com padrão 1, e mostra a saudação essa quantidade de vezes.

:::solucao
```python arquivo="ola.py" modulo="1"
import argparse

leitor = argparse.ArgumentParser(description="Cumprimenta alguém.")
leitor.add_argument("nome")
leitor.add_argument("--vezes", type=int, default=1, help="quantas repetições (padrão: %(default)s)")
argumentos = leitor.parse_args()

for _ in range(argumentos.vezes):
    print(f"Olá, {argumentos.nome}!")
```

```sessao
> python ola.py Lia
Olá, Lia!

> python ola.py "Ana Lima" --vezes 2
Olá, Ana Lima!
Olá, Ana Lima!
```
:::
:::

:::exercicio basico Leia a ajuda
A partir desta linha, responda: (1) o que é obrigatório? (2) escreva o menor comando válido; (3) escreva um comando que use tudo.

```texto
usage: fotos.py [-h] [--largura PIXELS] [--formato {jpg,png}] [-q] pasta [destino]
```

:::solucao
1. Só `pasta`. `destino` está entre colchetes, e as opções também.
2. `python fotos.py viagem`
3. `python fotos.py viagem reduzidas --largura 800 --formato png -q`

As opções podem vir antes ou depois dos posicionais. A ordem só importa entre `pasta` e `destino`.
:::
:::

:::exercicio basico Dados no terminal
Escreva `rolar.py`, que recebe a quantidade de dados, `--faces` (padrão 6) e `--semente`, um inteiro opcional para repetir o sorteio. Mostre os valores e a soma.

:::solucao
```python arquivo="rolar.py" modulo="1"
"""Rola dados."""
import argparse
import random

leitor = argparse.ArgumentParser(description=__doc__)
leitor.add_argument("quantidade", type=int)
leitor.add_argument("--faces", type=int, default=6)
leitor.add_argument("--semente", type=int, help="repete sempre o mesmo sorteio")
argumentos = leitor.parse_args()

sorteio = random.Random(argumentos.semente)
valores = [sorteio.randint(1, argumentos.faces) for _ in range(argumentos.quantidade)]
print(*valores, "soma", sum(valores))
```

```sessao
> python rolar.py 3 --semente 7
3 2 4 soma 9

> python rolar.py 3 --semente 7
3 2 4 soma 9
```

Sem `--semente`, o valor é `None`, e `Random(None)` usa uma semente imprevisível. O padrão resolveu o caso sem um `if`.
:::
:::

:::exercicio basico Conserte o leitor
O programa deveria aceitar `python conta.py 3 4 --dobrar`. Há três defeitos. Encontre-os.

```texto
leitor = argparse.ArgumentParser()
leitor.add_argument("numeros")
leitor.add_argument("--dobrar", type=bool)
argumentos = leitor.parse_args()
total = sum(argumentos.numeros)
print(total * 2 if argumentos.dobrar else total)
```

:::solucao
1. `numeros` aceita um valor só. Falta `nargs="+"`.
2. Falta `type=int`. Os valores chegariam como textos, e `sum` falharia.
3. `type=bool` exige um valor depois de `--dobrar` e trata `False` como verdadeiro. O certo é `action="store_true"`.

```python arquivo="conta.py" modulo="1"
import argparse

leitor = argparse.ArgumentParser()
leitor.add_argument("numeros", nargs="+", type=int)
leitor.add_argument("--dobrar", action="store_true")
argumentos = leitor.parse_args()
total = sum(argumentos.numeros)
print(total * 2 if argumentos.dobrar else total)
```

```sessao
> python conta.py 3 4 --dobrar
14
```
:::
:::

:::exercicio intermediario Renomear com segurança
Escreva `numerar.py`, que recebe uma pasta e um prefixo e renomeia os arquivos `.jpg`, em ordem alfabética, para `praia-001.jpg`, `praia-002.jpg` e assim por diante. Com `--simular`, só mostra o que faria. Se algum destino já existir, nada é renomeado, e o programa termina com código 1.

```texto arquivo="fotos/b.jpg"
b
```

```texto arquivo="fotos/a.jpg"
a
```

:::solucao
```python arquivo="numerar.py" modulo="1"
"""Renomeia as fotos de uma pasta em sequência."""
import argparse
import sys
from pathlib import Path


def planejar(pasta: Path, prefixo: str) -> list[tuple[Path, Path]]:
    """Calcula os nomes novos, sem alterar nada. Gera FileExistsError."""
    fotos = sorted(pasta.glob("*.jpg"))
    trocas = [(foto, pasta / f"{prefixo}-{n:03}.jpg") for n, foto in enumerate(fotos, start=1)]
    for _, destino in trocas:
        if destino.exists():
            raise FileExistsError(f"{destino.name} já existe")
    return trocas


def main(argumentos: list[str] | None = None) -> int:
    leitor = argparse.ArgumentParser(description=__doc__)
    leitor.add_argument("pasta", type=Path)
    leitor.add_argument("prefixo")
    leitor.add_argument("--simular", action="store_true", help="mostra as trocas, sem renomear")
    opcoes = leitor.parse_args(argumentos)

    try:
        for origem, destino in planejar(opcoes.pasta, opcoes.prefixo):
            if not opcoes.simular:
                origem.rename(destino)
            print(f"{origem.name} -> {destino.name}")
    except OSError as erro:
        print(f"Não foi possível renomear: {erro}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```sessao
> python numerar.py fotos praia --simular
a.jpg -> praia-001.jpg
b.jpg -> praia-002.jpg

> python numerar.py fotos praia
a.jpg -> praia-001.jpg
b.jpg -> praia-002.jpg

> python numerar.py fotos praia
Não foi possível renomear: praia-001.jpg já existe

> echo $LASTEXITCODE
1
```

Separar **planejar** de **executar** é o que torna o `--simular` confiável: ele mostra exatamente o plano que seria seguido. Uma falha no meio das trocas ainda deixaria a pasta pela metade. A função `renomear_todos`, do [módulo 7](/modulos/07-excecoes/07-capturar-ou-propagar.html#exercicios), resolve isso.
:::
:::

:::exercicio desafiador Notas no terminal
Escreva `notas.py`, com três subcomandos: `nova TEXTO... [--marca MARCA]`, que pode receber várias marcas repetindo a opção; `listar [--marca MARCA]`; e `apagar NUMERO`. As notas ficam em `notas.json`, e o número de uma nota nunca é reaproveitado. Apagar uma nota inexistente mostra uma mensagem na saída de erros e termina com código 1.

:::solucao Travou? Uma dica
`action="append"` reúne em uma lista os valores de uma opção repetida. Se ela não for usada, o resultado é `None`, a menos que você informe `default=[]`. Para o número não se repetir, grave também o próximo número, e não só as notas.
:::

:::solucao
```python arquivo="notas.py" modulo="1"
"""Guarda notas curtas em um arquivo."""
import argparse
import json
import sys
from pathlib import Path

ARQUIVO = Path("notas.json")


class NotaInexistente(Exception):
    """Não há nota com o número pedido."""


def nova(dados: dict, opcoes: argparse.Namespace) -> None:
    numero = dados["proximo"]
    dados["notas"][str(numero)] = {"texto": " ".join(opcoes.texto), "marcas": opcoes.marca}
    dados["proximo"] += 1
    print(f"Nota {numero} criada.")


def listar(dados: dict, opcoes: argparse.Namespace) -> None:
    for numero, nota in dados["notas"].items():
        if opcoes.marca is None or opcoes.marca in nota["marcas"]:
            print(f"{numero}. {nota['texto']}", *(f"#{marca}" for marca in nota["marcas"]))


def apagar(dados: dict, opcoes: argparse.Namespace) -> None:
    if dados["notas"].pop(str(opcoes.numero), None) is None:
        raise NotaInexistente(f"não há nota com o número {opcoes.numero}")
    print(f"Nota {opcoes.numero} apagada.")


def criar_leitor() -> argparse.ArgumentParser:
    leitor = argparse.ArgumentParser(prog="notas", description=__doc__)
    comandos = leitor.add_subparsers(title="comandos", metavar="comando", required=True)

    comando = comandos.add_parser("nova", help="cria uma nota")
    comando.add_argument("texto", nargs="+")
    comando.add_argument("--marca", action="append", default=[], help="pode ser repetida")
    comando.set_defaults(acao=nova)

    comando = comandos.add_parser("listar", help="mostra as notas")
    comando.add_argument("--marca", help="só as notas com esta marca")
    comando.set_defaults(acao=listar)

    comando = comandos.add_parser("apagar", help="apaga uma nota")
    comando.add_argument("numero", type=int)
    comando.set_defaults(acao=apagar)
    return leitor


def main(argumentos: list[str] | None = None) -> int:
    opcoes = criar_leitor().parse_args(argumentos)
    try:
        dados = json.loads(ARQUIVO.read_text(encoding="utf-8"))
    except FileNotFoundError:
        dados = {"proximo": 1, "notas": {}}
    try:
        opcoes.acao(dados, opcoes)
    except NotaInexistente as erro:
        print(f"Erro: {erro}.", file=sys.stderr)
        return 1
    ARQUIVO.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```sessao
> python notas.py nova Ligar para a oficina --marca carro --marca urgente
Nota 1 criada.

> python notas.py nova Comprar sementes
Nota 2 criada.

> python notas.py listar --marca carro
1. Ligar para a oficina #carro #urgente

> python notas.py apagar 2
Nota 2 apagada.

> python notas.py nova Podar a roseira
Nota 3 criada.

> python notas.py apagar 2
Erro: não há nota com o número 2.
```

- O número 2 não voltou a ser usado. Se alguém anotou "ver a nota 2", nunca encontrará outra no lugar dela.
- As chaves de um objeto JSON são sempre textos, e por isso o `str(numero)`.
- O projeto deste módulo usa a mesma organização, em um pacote.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Códigos de saída](/modulos/07-excecoes/07-capturar-ou-propagar.html#codigo-de-saida)
- Próximo passo: [pip e PyPI](09-pip-pypi.html)
- Documentação oficial: [`argparse`](https://docs.python.org/pt-br/3/library/argparse.html) e o [tutorial de argparse](https://docs.python.org/pt-br/3/howto/argparse.html)


=== modulos/08-modulos-pacotes/09-pip-pypi.html | pip e PyPI | Como instalar o que outras pessoas escreveram, escolher bem e não trazer problemas junto.
## O que é {#o-que-e}

O [PyPI](https://pypi.org/) (*Python Package Index*) é o repositório público de pacotes de Python, com centenas de milhares de projetos. O **pip** é o programa que baixa e instala esses pacotes. Ele já vem com o Python.

| Termo | Significado |
|---|---|
| Biblioteca padrão | Vem com o Python. Nunca se instala |
| Pacote de terceiros | Feito por outra pessoa ou empresa e instalado com o pip |
| Dependência | Pacote de que o seu programa, ou outro pacote, precisa para funcionar |

## Por que existe {#por-que-existe}

Ler uma planilha do Excel, reconhecer o texto de uma foto ou montar um site exige milhares de linhas de código. Alguém já as escreveu, testou e publicou. O seu trabalho passa a ser escolher bem, ler a documentação e usar.

## Como funciona {#como-funciona}

<figure class="diagrama"><svg viewBox="0 0 700 176" role="img" aria-label="O comando pip install consulta o PyPI, baixa o pacote e as dependências dele e os copia para a pasta site-packages, onde o import os encontra">
<rect class="d-caixa" x="10" y="20" width="160" height="50" rx="6"/><text class="meio mono peq" x="90" y="42">pip install rich</text><text class="meio peq" x="90" y="60">no seu terminal</text>
<rect class="d-azul" x="270" y="20" width="160" height="50" rx="6"/><text class="meio forte" x="350" y="42">PyPI</text><text class="meio peq" x="350" y="60">escolhe a versão certa</text>
<rect class="d-verde" x="530" y="20" width="160" height="50" rx="6"/><text class="meio forte" x="610" y="42">3 pacotes e mais</text><text class="meio peq" x="610" y="60">rich e dependências</text>
<path class="d-seta" d="M170 45H267"/><text class="meio peq" x="219" y="37">pergunta</text>
<path class="d-seta" d="M430 45H527"/><text class="meio peq" x="479" y="37">envia</text>
<path class="d-seta" d="M610 70V117"/><text class="peq" x="620" y="98">copia</text>
<rect class="d-caixa" x="470" y="120" width="220" height="46" rx="6"/><text class="meio mono forte peq" x="580" y="140">site-packages</text><text class="meio peq" x="580" y="157">pasta do Python em uso</text>
<rect class="d-caixa" x="10" y="120" width="160" height="46" rx="6"/><text class="meio mono peq" x="90" y="140">import rich</text><text class="meio peq" x="90" y="157">no seu programa</text>
<path class="d-seta" d="M170 143H467"/><text class="meio peq" x="319" y="135">procura em sys.path</text>
</svg><figcaption>Instalar é copiar pastas para um lugar em que o import procura. Cada Python instalado tem a própria pasta site-packages.</figcaption></figure>

O arquivo baixado costuma ser um **wheel** (`.whl`), um ZIP pronto para copiar. Se não houver um para o seu sistema, o pip baixa o código-fonte (**sdist**) e o constrói no seu computador, o que pode exigir outras ferramentas.

## Antes de instalar: um ambiente {#ambiente}

Não instale pacotes no Python principal do computador. Crie um **ambiente virtual**, uma cópia leve do Python só para o projeto. Na pasta dele:

```terminal
python -m venv .venv
.venv\Scripts\Activate.ps1
```

No macOS e no Linux, o segundo comando é `source .venv/bin/activate`. O nome `(.venv)` aparece no começo da linha do terminal, e tudo que for instalado fica dentro dessa pasta. O [próximo capítulo](10-ambientes-virtuais.html) explica cada passo.

## Instalar e usar {#instalar}

O `emoji`, pequeno e sem dependências, serve de exemplo:

```sessao pular="1"
> python -m pip install emoji
Collecting emoji
...
Successfully installed emoji-2.16.0
```

```python requer="emoji"
import emoji

print(emoji.emojize("Aula de Python :cobra:", language="pt"))
print(emoji.emoji_count("Bom dia ☀️🎉🎉"))
```

```saida
Aula de Python 🐍
3
```

A forma `python -m pip` garante que o pacote vá para **o mesmo** Python que executará o programa. `pip install` sozinho pode pertencer a outra instalação.

### O nome nem sempre é o mesmo {#nomes}

O nome usado no pip e o nome usado no `import` são escolhidos separadamente pelo autor:

| No pip | No import |
|---|---|
| `requests` | `requests` |
| `pillow` | `PIL` |
| `beautifulsoup4` | `bs4` |
| `python-dotenv` | `dotenv` |
| `PyYAML` | `yaml` |
| `scikit-learn` | `sklearn` |

A página do projeto no PyPI mostra os dois. Nunca tente adivinhar o nome a instalar. O motivo está [mais abaixo](#seguranca).

## Comandos do dia a dia {#comandos}

| Comando, depois de `python -m pip` | O que faz |
|---|---|
| `install nome` | Instala a versão mais nova que servir |
| `install "nome>=2,<3"` | Instala respeitando a condição |
| `install --upgrade nome` | Atualiza |
| `uninstall nome` | Remove o pacote, mas **não** as dependências dele |
| `list` | Mostra o que está instalado |
| `list --outdated` | Mostra o que tem versão mais nova |
| `show nome` | Mostra versão, resumo e dependências |
| `check` | Procura dependências incompatíveis |

As aspas em `"nome>=2,<3"` são obrigatórias. Sem elas, o terminal entende `>` como "gravar a saída em um arquivo".

## Versões {#versoes}

A maioria dos projetos segue o **versionamento semântico**, em que cada número tem um significado:

```texto
2 . 16 . 0
│   │    └─ correção: só conserta defeitos
│   └────── menor: novidades, sem quebrar o que existia
└────────── maior: pode quebrar o código que usa o pacote
```

É um compromisso do autor, e não uma garantia. Antes da versão 1.0, muitos projetos mudam tudo a qualquer momento.

Para dizer que versões o seu programa aceita:

| Condição | Aceita |
|---|---|
| `==2.1.3` | Só essa |
| `==2.1.*` | Qualquer 2.1 |
| `>=2.1,<3` | Da 2.1 até antes da 3. É a mais usada |
| `~=2.1.3` | O mesmo que `>=2.1.3,<2.2` |
| `!=2.4` | Todas, menos a 2.4 |

## Um pacote que não se importa: tzdata {#tzdata}

O módulo 6 deixou uma pendência: no Windows, `ZoneInfo("America/Sao_Paulo")` falha com `ZoneInfoNotFoundError`. A biblioteca padrão sabe usar os fusos horários, mas os **dados** vêm do sistema, e o Windows não os tem no formato esperado. Depois de `python -m pip install tzdata`, funciona:

```python arquivo="reuniao.py" pular="1"
from datetime import datetime
from zoneinfo import ZoneInfo

reuniao = datetime(2026, 7, 10, 14, 0, tzinfo=ZoneInfo("America/Sao_Paulo"))
for cidade in ("America/Manaus", "Europe/Lisbon", "Asia/Tokyo"):
    print(f"{cidade:<16}{reuniao.astimezone(ZoneInfo(cidade)):%d/%m %H:%M}")
```

```saida pular="1"
America/Manaus  10/07 13:00
Europe/Lisbon   10/07 18:00
Asia/Tokyo      11/07 02:00
```

Não há `import tzdata`. O `zoneinfo` o encontra sozinho. Em Tóquio, a reunião já é no dia seguinte.

## Como escolher um pacote {#escolher}

Cada pacote que você instala passa a fazer parte do seu programa, com os defeitos dele. Cinco minutos na página do PyPI evitam dores futuras:

| Pergunta | Onde olhar |
|---|---|
| Eu preciso mesmo dele? | Na [biblioteca padrão](05-biblioteca-padrao.html#mapa) e no seu próprio código |
| Está vivo? | Data da última versão e histórico de versões |
| Serve para o meu Python? | Campo *Requires: Python* |
| É documentado? | Link da documentação. Leia o primeiro exemplo |
| Quantas dependências traz? | `pip install --dry-run nome` mostra o que seria instalado |
| A licença permite o meu uso? | Campo *License*, importante em empresas |

Popularidade ajuda, porque muita gente encontra os defeitos antes de você. Mas um pacote pequeno, sem versões novas há dois anos, pode apenas estar pronto.

### Segurança {#seguranca}

**Qualquer pessoa pode publicar no PyPI**, e um pacote instalado pode fazer tudo o que você pode fazer no computador. Os golpes mais comuns dependem de pressa:

- **Nomes parecidos.** Alguém publica `reqeusts` e espera que você erre a digitação. Copie o nome da documentação oficial do projeto.
- **Nomes inventados.** Assistentes de IA às vezes sugerem pacotes que não existem, e golpistas registram esses nomes. Confira a página antes de instalar.
- **Comandos prontos de fóruns.** Não execute uma linha que você não entende, menos ainda com `sudo` ou como administrador.

O pip avisa se um pacote existe, e não se ele é confiável. Essa verificação é sua.

## Erros comuns {#erros-comuns}

**`ModuleNotFoundError` logo depois de instalar.** O pacote foi para outro Python. Compare `python -m pip --version`, que mostra a pasta, com o interpretador que executa o programa. No VS Code, ele aparece na barra inferior.

**`error: externally-managed-environment`.** Aparece no Linux e em alguns Pythons de macOS. O Python do sistema é usado pelo próprio sistema operacional e recusa instalações. Crie um ambiente virtual. Não use a opção `--break-system-packages`, que faz o que o nome diz.

**`No matching distribution found`.** O nome está errado, não há versão que atenda à condição, ou o pacote não serve para o seu Python. Leia as linhas anteriores, que dizem qual é o caso.

**`conflicting dependencies`.** Dois pacotes pedem versões incompatíveis de um terceiro:

```texto
ERROR: Cannot install grafico==1.0 and painel==3.1 because these package versions have conflicting dependencies.
The conflict is caused by:
    grafico 1.0 depends on cores<2
    painel 3.1 depends on cores>=2
```

Procure uma versão mais nova de `grafico`, uma mais antiga de `painel`, ou abra mão de um dos dois.

**Digitar `pip install` dentro do Python.** Depois de `>>>`, o comando gera `SyntaxError`. Ele pertence ao terminal.

## Boas práticas {#boas-praticas}

- `python -m pip`, sempre, com o ambiente do projeto ativado.
- Nome copiado da documentação oficial.
- Poucas dependências, e cada uma com um motivo.
- Todo pacote instalado é [registrado](11-dependencias.html) no mesmo momento.

## Exercícios {#exercicios}

:::exercicio basico Que pacote falta?
Um programa começa com estas linhas. Escreva o comando que instala **só** o que é necessário.

```texto
import json
import yaml
from bs4 import BeautifulSoup
from datetime import date
from PIL import Image
```

:::solucao
```terminal
python -m pip install PyYAML beautifulsoup4 pillow
```

`json` e `datetime` são da biblioteca padrão. Vários pacotes cabem no mesmo comando.
:::
:::

:::exercicio basico Que versões servem?
Existem as versões 2.0, 2.1.0, 2.1.3, 2.1.9, 2.4 e 3.0 de um pacote. Diga qual será instalada com cada condição: (1) nenhuma; (2) `>=2.1,<3`; (3) `==2.1.*`; (4) `~=2.1.3`; (5) `<2.1`.

:::solucao
O pip escolhe a **mais nova** entre as que atendem:

1. 3.0
2. 2.4
3. 2.1.9
4. 2.1.9
5. 2.0
:::
:::

:::exercicio basico Atualizo agora?
Seu programa usa a versão 4.2.1 de um pacote e vai ao ar amanhã. Saíram a 4.2.2, a 4.3.0 e a 5.0.0. Supondo que o projeto siga o versionamento semântico, o que esperar de cada uma? Qual você instalaria hoje?

:::solucao
- **4.2.2**: só correções. É a candidata para hoje, principalmente se corrigir uma falha de segurança.
- **4.3.0**: novidades, sem quebrar o que existe. Pode esperar, porque você não precisa delas amanhã.
- **5.0.0**: pode exigir mudanças no seu código. Leia as notas de versão e reserve tempo para testar.

Mesmo na 4.2.2, execute os testes do programa antes de publicar. O versionamento é uma promessa feita por pessoas.
:::
:::

:::exercicio basico Instalei, mas não funciona
Uma pessoa mostra estas três respostas do terminal. Explique o problema e a solução.

```texto
> pip install emoji
Requirement already satisfied: emoji in c:\python312\lib\site-packages (2.16.0)
> python --version
Python 3.15.2
> python aviso.py
ModuleNotFoundError: No module named 'emoji'
```

:::solucao
Há dois Pythons. O `pip` pertence ao 3.12, e `python` é o 3.15, que tem a própria pasta `site-packages`, sem o pacote. A solução imediata é `python -m pip install emoji`. A definitiva é criar um ambiente virtual para o projeto, em que os dois comandos são sempre do mesmo Python.
:::
:::

:::exercicio intermediario Está instalado?
Com `importlib.metadata`, escreva `versao_de(pacote)`, que devolve a versão instalada, ou `None`. Use o nome do **pip**. Teste com `pip` e com um nome inventado.

:::solucao Travou? Uma dica
`metadata.version("pip")` devolve a versão. Se o pacote não existe, lança `metadata.PackageNotFoundError`.
:::

:::solucao
```python
from importlib import metadata


def versao_de(pacote: str) -> str | None:
    """Devolve a versão instalada de um pacote, ou None."""
    try:
        return metadata.version(pacote)
    except metadata.PackageNotFoundError:
        return None


print(versao_de("pip") is not None, versao_de("nome-que-nao-existe"))
```

```saida
True None
```

`metadata.version("json")` também falha: a biblioteca padrão não é formada por pacotes do pip.
:::
:::

:::exercicio desafiador Comparar versões
Comparar versões como textos dá errado: `"2.10" < "2.9"` é `True`. Escreva `atende(versao, regra)`, que aceita condições com `>=`, `<=`, `==`, `!=`, `>` e `<`, separadas por vírgula. Considere só versões formadas por números e pontos. `1.0` e `1.0.0` são iguais. Uma condição desconhecida gera `ValueError`.

:::solucao Travou? Duas dicas
1. Tuplas de inteiros são comparadas posição por posição: `(2, 10) > (2, 9)`. Retire os zeros finais antes de comparar.
2. Coloque os sinais em um dicionário, apontando para as funções do módulo `operator`, como `operator.ge`. Os sinais de dois caracteres precisam ser testados antes dos de um.
:::

:::solucao
```python
import operator

COMPARACOES = {
    ">=": operator.ge, "<=": operator.le, "==": operator.eq,
    "!=": operator.ne, ">": operator.gt, "<": operator.lt,
}


def partes(versao: str) -> tuple[int, ...]:
    """Converte '2.10.0' em (2, 10). Os zeros finais não contam."""
    numeros = [int(parte) for parte in versao.strip().split(".")]
    while numeros and numeros[-1] == 0:
        numeros.pop()
    return tuple(numeros)


def atende(versao: str, regra: str) -> bool:
    """Diz se a versão obedece a todas as condições, separadas por vírgula."""
    for condicao in regra.split(","):
        condicao = condicao.strip()
        sinal = next((s for s in COMPARACOES if condicao.startswith(s)), None)
        if sinal is None:
            raise ValueError(f"condição desconhecida: {condicao!r}")
        if not COMPARACOES[sinal](partes(versao), partes(condicao.removeprefix(sinal))):
            return False
    return True


for versao in ("2.9", "2.10", "3.0"):
    print(versao, atende(versao, ">=2.10, <3"))
print(atende("1.0", "==1.0.0"))
```

```saida
2.9 False
2.10 True
3.0 False
True
```

`next(..., None)` pega o primeiro sinal que serve, e o dicionário mantém a ordem em que foi escrito. Versões reais também têm formas como `3.0rc1` e `2.1.post2`. Em um programa de verdade, use o pacote `packaging`, mantido pela mesma equipe do pip.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Biblioteca padrão do Python](05-biblioteca-padrao.html)
- Próximo passo: [ambientes virtuais com venv](10-ambientes-virtuais.html)
- Documentação oficial: [instalando módulos](https://docs.python.org/pt-br/3/installing/index.html), a [documentação do pip](https://pip.pypa.io/en/stable/) e o [guia de pacotes](https://packaging.python.org/en/latest/), em inglês


=== modulos/08-modulos-pacotes/10-ambientes-virtuais.html | Ambientes virtuais com venv | Um Python separado para cada projeto, para que as necessidades de um não quebrem o outro.
## O que é {#o-que-e}

Um **ambiente virtual** é uma pasta com um Python próprio e uma pasta `site-packages` só dele. O que se instala ali não afeta nenhum outro projeto, e pode ser apagado sem consequências.

## Por que existe {#por-que-existe}

Cada pasta `site-packages` guarda **uma** versão de cada pacote. Imagine dois projetos no mesmo computador:

<figure class="diagrama"><svg viewBox="0 0 700 200" role="img" aria-label="Sem ambientes, o site de receitas e o robô de planilhas disputam o mesmo site-packages, que só comporta uma versão do pacote. Com ambientes, cada projeto tem a sua versão">
<text class="forte" x="10" y="20">Sem ambientes</text><text class="forte" x="370" y="20">Com ambientes</text>
<rect class="d-caixa" x="10" y="36" width="140" height="44" rx="6"/><text class="meio peq" x="80" y="54">receitas</text><text class="meio mono peq" x="80" y="70">cores&lt;2</text>
<rect class="d-caixa" x="180" y="36" width="140" height="44" rx="6"/><text class="meio peq" x="250" y="54">planilhas</text><text class="meio mono peq" x="250" y="70">cores&gt;=2</text>
<path class="d-seta" d="M80 80L130 127"/><path class="d-seta" d="M250 80L200 127"/>
<rect class="d-verm" x="70" y="130" width="190" height="48" rx="6"/><text class="meio mono peq" x="165" y="150">site-packages</text><text class="meio peq" x="165" y="168">cores 1.4 ou 2.0?</text>
<rect class="d-caixa" x="370" y="36" width="150" height="44" rx="6"/><text class="meio peq" x="445" y="54">receitas</text><text class="meio mono peq" x="445" y="70">cores&lt;2</text>
<rect class="d-caixa" x="540" y="36" width="150" height="44" rx="6"/><text class="meio peq" x="615" y="54">planilhas</text><text class="meio mono peq" x="615" y="70">cores&gt;=2</text>
<path class="d-seta" d="M445 80V127"/><path class="d-seta" d="M615 80V127"/>
<rect class="d-verde" x="370" y="130" width="150" height="48" rx="6"/><text class="meio mono peq" x="445" y="150">receitas\.venv</text><text class="meio peq" x="445" y="168">cores 1.4</text>
<rect class="d-verde" x="540" y="130" width="150" height="48" rx="6"/><text class="meio mono peq" x="615" y="150">planilhas\.venv</text><text class="meio peq" x="615" y="168">cores 2.0</text>
</svg><figcaption>Atualizar o pacote para um projeto quebraria o outro. Com um ambiente para cada um, não há disputa.</figcaption></figure>

Há outros ganhos. A lista de pacotes instalados corresponde exatamente ao que o projeto usa. E um ambiente estragado se resolve apagando a pasta e criando outra.

## Criar, ativar, usar {#passo-a-passo}

### 1. Criar {#criar}

Na pasta do projeto, uma vez só:

```terminal
python -m venv .venv
```

O comando leva alguns segundos e não mostra nada. O nome `.venv` é uma convenção que os editores reconhecem.

### 2. Ativar {#ativar}

A cada terminal novo:

| Terminal | Comando |
|---|---|
| PowerShell | `.venv\Scripts\Activate.ps1` |
| Prompt de Comando (cmd) | `.venv\Scripts\activate.bat` |
| macOS e Linux | `source .venv/bin/activate` |

O terminal passa a mostrar `(.venv)` no começo da linha.

:::atencao "A execução de scripts foi desabilitada neste sistema"
O PowerShell pode recusar o `Activate.ps1`. Você tem duas saídas:

- **Não ativar.** Chame o Python do ambiente pelo caminho: `.venv\Scripts\python programa.py`. Funciona sempre, sem mudar nenhuma configuração.
- Permitir scripts locais para o seu usuário, com `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`. É a forma citada na documentação do Python. Ela afrouxa uma proteção do Windows, e em um computador da empresa a decisão não é sua.
:::

### 3. Usar {#usar}

```sessao pular="1"
> python -m pip install emoji
...
Successfully installed emoji-2.16.0

> python -m pip list
Package Version
------- -------
emoji   2.16.0
pip     26.2.2
```

Só o que foi instalado neste projeto, e o próprio pip.

### 4. Sair {#sair}

`deactivate` devolve o terminal ao Python principal. Fechar a janela tem o mesmo efeito.

## O que a ativação faz {#ativacao}

Nada de mágico. Ela coloca a pasta `.venv\Scripts` no início do [`PATH`](/modulos/01-introducao/02-instalar-python.html#path), e por isso `python` passa a significar o Python do ambiente. Ativar é só uma comodidade: quem usa o caminho completo obtém o mesmo resultado.

Como saber em qual Python você está? `sys.prefix` é a pasta do Python em uso, e `sys.base_prefix`, a da instalação original. Em um ambiente, as duas são diferentes:

```python arquivo="onde.py"
import sys

if sys.prefix == sys.base_prefix:
    print("Python principal")
else:
    print("Ambiente virtual em", sys.prefix)
```

```saida
Python principal
```

```sessao pular="1"
> .venv\Scripts\python onde.py
Ambiente virtual em C:\estudos\.venv
```

## O que há dentro {#dentro}

```texto
.venv/
    pyvenv.cfg          de que Python ele nasceu
    .gitignore          impede que a pasta vá para o Git
    Scripts/            python.exe, pip.exe e os programas dos pacotes
    Lib/site-packages/  os pacotes
```

No macOS e no Linux, `Scripts` se chama `bin`, e os pacotes ficam em `lib/python3.15/site-packages`.

O ambiente **não** contém a biblioteca padrão. Ele aponta para o Python original, registrado em `pyvenv.cfg`. Três consequências:

- criar um ambiente é barato. Tenha um por projeto;
- ele **não pode ser movido** nem copiado para outro computador, porque guarda caminhos completos;
- se o Python original for removido, o ambiente para de funcionar.

Em todos esses casos, a solução é a mesma: apagar `.venv`, criar outro e reinstalar a partir da [lista de dependências](11-dependencias.html).

## No VS Code {#vscode}

Ao abrir uma pasta com `.venv`, o VS Code costuma detectá-la. Para escolher manualmente, pressione <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>, digite `Python: Select Interpreter` e selecione o que está em `.venv`. O interpretador em uso aparece na barra inferior, e os terminais novos já abrem com o ambiente ativado.

Um `import` sublinhado em amarelo, embora o pacote esteja instalado, quase sempre significa que o editor está usando outro Python.

## Exemplo prático: começar um projeto {#exemplo-pratico}

A sequência completa, do nada até o primeiro programa. Vale a pena repeti-la até ficar automática:

```terminal
mkdir mensagens
cd mensagens
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install emoji
python -m pip freeze > requirements.txt
```

```texto
mensagens/
    .venv/              criada pelo computador, e nunca editada
    requirements.txt    o que é preciso instalar
    mensagens.py        o seu código
```

O último comando grava a lista de pacotes em um arquivo, assunto do próximo capítulo. Com ele, outra pessoa refaz o mesmo ambiente em outro computador. O seu código e essa lista vão para o Git. O `.venv`, não.

## Erros comuns {#erros-comuns}

**Instalar antes de ativar.** O pacote vai para o Python principal. Confira o `(.venv)` antes de cada `pip install`.

**Colocar o código dentro de `.venv`.** A pasta é descartável. O que estiver nela será perdido.

**Dar ao ambiente o nome do projeto.** Com `.venv` em todos, os comandos são sempre os mesmos, e o editor os encontra.

**Um ambiente só para todos os projetos.** É o mesmo problema do Python principal, com outro nome.

**Copiar o `.venv` para outro computador.** Os caminhos internos não existirão lá. Copie o `requirements.txt`.

## Boas práticas {#boas-praticas}

- Criar o ambiente é o primeiro passo de qualquer projeto que use pacotes.
- `.venv` na lista do `.gitignore`.
- Estranhou um comportamento? Recrie o ambiente. Leva menos de um minuto.

:::nota Outras ferramentas
Você encontrará projetos que usam `uv`, `poetry` ou `conda`. Elas também criam ambientes e fazem mais coisas ao mesmo tempo. O `uv` cresceu bastante por ser muito rápido. Todas resolvem o problema deste capítulo, e quem entende o `venv` aprende qualquer uma em uma tarde.
:::

## Exercícios {#exercicios}

:::exercicio basico De memória
Sem consultar o texto, escreva os comandos para: criar um ambiente, ativá-lo no seu sistema, instalar o `emoji`, ver o que está instalado e sair. Depois execute-os em uma pasta nova.

:::solucao
```terminal
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install emoji
python -m pip list
deactivate
```

No macOS e no Linux, o segundo é `source .venv/bin/activate`.
:::
:::

:::exercicio basico Qual Python?
Diga que Python executa cada linha, e se `import emoji` funciona. O pacote foi instalado só em `.venv`.

```texto
1.  python a.py                        (terminal novo, sem ativar)
2.  (.venv) python a.py
3.  .venv\Scripts\python a.py          (sem ativar)
4.  python a.py                        (depois de deactivate)
```

:::solucao
1. O principal. `ModuleNotFoundError`.
2. O do ambiente. Funciona.
3. O do ambiente. Funciona: ativar é dispensável quando se usa o caminho.
4. O principal. `ModuleNotFoundError`.
:::
:::

:::exercicio basico Verdadeiro ou falso
(1) Cada ambiente ocupa o espaço de uma instalação completa do Python. (2) Apagar `.venv` apaga o meu código. (3) Posso renomear a pasta do projeto sem recriar o ambiente. (4) Dois projetos podem usar versões diferentes do mesmo pacote.

:::solucao
1. **Falso.** Ele aponta para a instalação original e não copia a biblioteca padrão.
2. **Falso**, desde que o código esteja fora dela, como deve ser.
3. **Falso.** Os programas em `Scripts` e a ativação guardam o caminho antigo. Recrie o ambiente.
4. **Verdadeiro.** É o motivo de existirem ambientes.
:::
:::

:::exercicio basico Aviso no começo
Escreva `exigir_ambiente()`, que encerra o programa com uma mensagem se ele não estiver em um ambiente virtual. Use `sys.exit` com um texto.

:::solucao
```python erro="Ative o ambiente"
import sys


def exigir_ambiente() -> None:
    """Encerra o programa se ele estiver usando o Python principal."""
    if sys.prefix == sys.base_prefix:
        sys.exit("Ative o ambiente antes: .venv\\Scripts\\Activate.ps1")


exigir_ambiente()
print("Tudo certo.")
```

```saida
Ative o ambiente antes: .venv\Scripts\Activate.ps1
```

É útil em ferramentas internas de uma equipe. Em um programa distribuído a outras pessoas, seria uma exigência indevida.
:::
:::

:::exercicio intermediario O projeto que veio por e-mail
Você recebeu uma pasta com `app.py`, `requirements.txt` e `.venv`, copiada do computador de um colega. `.venv\Scripts\python app.py` falha com uma mensagem sobre um Python que não existe. Explique a causa e escreva os comandos que resolvem. O que o colega deveria ter feito?

:::solucao
O `pyvenv.cfg` do ambiente aponta para a pasta do Python **no computador do colega**. Apague a pasta `.venv` pelo explorador de arquivos e refaça:

```terminal
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

O colega deveria ter enviado só o código e o `requirements.txt`, ou compartilhado um repositório Git com `.venv` no `.gitignore`.
:::
:::

:::exercicio desafiador Ambiente em um comando
Escreva `preparar.py`, que cria `.venv` na pasta atual, se ainda não existir, e instala o que estiver em `requirements.txt`, se o arquivo existir. Use `venv.create` e execute o pip do ambiente com `subprocess.run`, que inicia outro programa. Separe em uma função a descoberta do caminho do Python, que muda conforme o sistema.

:::solucao Travou? O que consultar
- `venv.create(pasta, with_pip=True)` cria um ambiente. Fora do Windows, `symlinks=True` repete o que `python -m venv` faz.
- `sys.platform == "win32"` identifica o Windows.
- `subprocess.run([programa, argumento, ...], check=True)` espera o programa terminar e lança `CalledProcessError` se o código de saída não for 0.
:::

:::solucao
```python arquivo="preparar.py" modulo="1"
"""Cria o ambiente do projeto e instala as dependências."""
import subprocess
import sys
import venv
from pathlib import Path


def python_do_ambiente(pasta: Path) -> Path:
    """Devolve o caminho do Python de um ambiente, conforme o sistema."""
    return pasta / "Scripts" / "python.exe" if sys.platform == "win32" else pasta / "bin" / "python"


def preparar(pasta: Path, lista: Path, com_pip: bool = True) -> Path:
    """Cria o ambiente, se faltar, e instala a lista, se existir."""
    python = python_do_ambiente(pasta)
    if not python.exists():
        print("Criando o ambiente...")
        venv.create(pasta, with_pip=com_pip, symlinks=sys.platform != "win32")
    if lista.exists():
        print("Instalando as dependências...")
        subprocess.run([python, "-m", "pip", "install", "-r", lista], check=True)
    return python


if __name__ == "__main__":
    python = preparar(Path(".venv"), Path("requirements.txt"))
    print(f"Pronto. Use: {python} seu_programa.py")
```

Para testar sem esperar a instalação do pip:

```python
import subprocess
from pathlib import Path

from preparar import preparar

python = preparar(Path(".venv"), Path("requirements.txt"), com_pip=False)
pergunta = "import sys; print(sys.prefix != sys.base_prefix)"
print(subprocess.run([python, "-c", pergunta], capture_output=True, text=True, check=True).stdout.strip())
print(preparar(Path(".venv"), Path("requirements.txt")) == python)
```

```saida
Criando o ambiente...
True
True
```

- A segunda chamada não recria nada. Um programa que pode ser repetido sem efeitos extras é chamado de **idempotente**, qualidade valiosa em automações.
- `subprocess.run` recebe uma **lista**, e não um texto único. Assim, um caminho com espaços não é dividido ao meio, e ninguém consegue injetar outro comando em um nome de arquivo.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Instalação do Python](/modulos/01-introducao/02-instalar-python.html)
- Próximo passo: [requirements.txt e pyproject.toml](11-dependencias.html)
- Documentação oficial: [`venv`](https://docs.python.org/pt-br/3/library/venv.html) e [ambientes virtuais e pacotes](https://docs.python.org/pt-br/3/tutorial/venv.html), do tutorial


=== modulos/08-modulos-pacotes/11-dependencias.html | requirements.txt, pyproject.toml e dependências | Como registrar do que o projeto precisa, para que ele funcione igual em outro computador e daqui a um ano.
## O que é {#o-que-e}

As **dependências** são os pacotes sem os quais o programa não funciona. Registrá-las em um arquivo transforma "aqui funciona" em uma lista que qualquer computador consegue seguir.

Há dois arquivos para isso:

| Arquivo | O que contém | Bom para |
|---|---|---|
| `requirements.txt` | Uma lista de pacotes | Refazer um ambiente |
| `pyproject.toml` | Tudo sobre o projeto: nome, versão, dependências, configurações | Programas que serão instalados ou que usam várias ferramentas |

## requirements.txt {#requirements}

Um pacote por linha, com a [condição de versão](09-pip-pypi.html#versoes):

```texto
# requirements.txt
emoji>=2.14,<3
humanize>=4.9,<5
```

```terminal
python -m pip install -r requirements.txt
```

O comando instala tudo de uma vez. Repetido, só instala o que faltar.

### Faixas ou versões exatas? {#congelar}

`pip freeze` mostra as versões **exatas** de tudo que está instalado, inclusive as dependências das dependências:

```sessao pular="1"
> python -m pip freeze
beautifulsoup4==4.15.0
soupsieve==4.1.6
typing_extensions==4.16.0
```

Só a primeira foi pedida. As outras duas vieram com ela. As duas formas respondem a perguntas diferentes:

| | Faixas escritas por você | Saída do `freeze` |
|---|---|---|
| Responde | De que o projeto **precisa**? | O que **funcionou** hoje? |
| Quem decide | Você | O pip |
| Daqui a um ano | Instala versões mais novas, talvez com surpresas | Instala exatamente o mesmo |
| Leitura | Clara: poucas linhas, cada uma com um motivo | Longa, sem dizer o que é essencial |

Muitos projetos mantêm os dois: a lista curta, editada por pessoas, e a completa, gerada a partir dela. A completa é chamada de **arquivo de trava** (*lock file*). Para os seus primeiros projetos, um `requirements.txt` com faixas é suficiente. Para algo que outras pessoas usam todos os dias, trave as versões.

### Ferramentas de desenvolvimento {#dev}

Quem **usa** o programa não precisa das ferramentas de quem o **escreve**, como as de teste e de formatação. Elas vão para outro arquivo, que inclui o primeiro:

```texto
# requirements-dev.txt
-r requirements.txt
ruff
pytest
```

## TOML {#toml}

O `pyproject.toml` usa o formato TOML, feito para configurações: fácil de ler, com comentários e tipos.

```texto arquivo="viagem.toml"
# Comentários começam com cerquilha
titulo = "Serra"
dias = 4
partida = 2026-07-10
pontos = ["mirante", "cachoeira"]

[hotel]
nome = "Pousada do Lago"
cafe = true
```

Cada `[seção]` vira um dicionário dentro do principal. A biblioteca padrão lê o formato com `tomllib`:

```python
import tomllib

with open("viagem.toml", "rb") as arquivo:
    viagem = tomllib.load(arquivo)

print(viagem["dias"] + 1, viagem["partida"].year, viagem["pontos"])
print(viagem["hotel"])
```

```saida
5 2026 ['mirante', 'cachoeira']
{'nome': 'Pousada do Lago', 'cafe': True}
```

O arquivo é aberto em **modo binário** (`"rb"`), porque o próprio formato define a codificação. Um arquivo malformado gera `TOMLDecodeError`, que é um `ValueError`. `tomllib` só lê. Para configurações editadas por pessoas, isso costuma bastar.

## pyproject.toml {#pyproject}

É o arquivo padrão para descrever um projeto de Python:

```texto arquivo="pyproject.toml"
[project]
name = "trilhas"
version = "1.0.0"
description = "Planeja trilhas pelo terminal"
requires-python = ">=3.12"
dependencies = ["humanize>=4.9,<5"]

[project.scripts]
trilhas = "trilhas.__main__:main"

[dependency-groups]
dev = ["ruff", "pytest"]

[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
include = ["trilhas*"]

[tool.ruff]
line-length = 120
```

| Seção | Para quê |
|---|---|
| `[project]` | Identidade, versão mínima do Python e dependências |
| `[project.scripts]` | Comandos criados na instalação. Aqui, `trilhas` chama a função `main` de `trilhas/__main__.py` |
| `[dependency-groups]` | Ferramentas de desenvolvimento. Instale com `pip install --group dev`, a partir do pip 25.1 |
| `[build-system]` | Que ferramenta transforma a pasta em um pacote instalável |
| `[tool.setuptools.packages.find]` | Que pastas fazem parte do pacote. Sem isso, uma pasta `testes` ao lado confundiria a ferramenta |
| `[tool.nome]` | Configurações de outras ferramentas, em um lugar só |

Só `name` e `version` são obrigatórios em `[project]`.

### Instalar o próprio projeto {#editavel}

Com o `pyproject.toml` na pasta:

```terminal
python -m pip install -e .
```

O ponto é a pasta atual. O `-e`, de *editable*, instala uma **ligação** para o seu código, e não uma cópia. Você ganha três coisas: as dependências são instaladas, `import trilhas` funciona a partir de qualquer pasta, e o comando `trilhas` passa a existir no terminal. Cada alteração no código vale na hora.

### Qual dos dois usar? {#qual}

| Situação | Escolha |
|---|---|
| Programa pequeno, só para você | `requirements.txt` |
| Site ou robô que roda em um servidor | `requirements.txt` com versões travadas, ou `pyproject.toml` com arquivo de trava |
| Pacote que outras pessoas vão instalar | `pyproject.toml` |
| Projeto que usa várias ferramentas | `pyproject.toml` |

## Atualizar sem susto {#atualizar}

Nunca atualizar é perigoso, porque falhas de segurança são corrigidas em versões novas. Atualizar tudo de uma vez também, porque não se sabe o que quebrou. Uma rotina que funciona:

1. `python -m pip list --outdated` mostra o que mudou.
2. Leia as notas de versão do que tiver mudado o primeiro número.
3. Atualize **um** pacote: `python -m pip install --upgrade humanize`.
4. Execute os testes e `python -m pip check`.
5. Atualize a condição no arquivo e faça um commit.

## Exemplo prático: o ambiente confere com a lista? {#exemplo-pratico}

Um colega atualizou o `requirements.txt`, você baixou o código e esqueceu de instalar. O programa falha de um jeito estranho. Este verificador aponta a diferença:

```python arquivo="conferir.py" modulo="1"
"""Compara o requirements.txt travado com o que está instalado."""
import sys
from collections.abc import Callable
from importlib import metadata
from pathlib import Path


def ler_travadas(texto: str) -> dict[str, str]:
    """Lê as linhas 'nome==versão'. Ignora comentários, opções e faixas."""
    travadas = {}
    for linha in texto.splitlines():
        nome, separador, versao = linha.partition("#")[0].partition("==")
        if separador:
            travadas[nome.strip()] = versao.strip()
    return travadas


def diferencas(travadas: dict[str, str], consultar: Callable[[str], str] = metadata.version) -> list[str]:
    """Descreve cada pacote ausente ou em outra versão."""
    problemas = []
    for nome, esperada in travadas.items():
        try:
            instalada = consultar(nome)
        except metadata.PackageNotFoundError:
            problemas.append(f"{nome}: não está instalado")
        else:
            if instalada != esperada:
                problemas.append(f"{nome}: esperava {esperada}, e há {instalada}")
    return problemas


def main() -> int:
    problemas = diferencas(ler_travadas(Path("requirements.txt").read_text(encoding="utf-8")))
    print(*problemas or ["Ambiente em dia."], sep="\n")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
```

Para testá-lo sem instalar nada, entregue uma consulta de mentira:

```python
from importlib import metadata

from conferir import diferencas, ler_travadas

instalados = {"emoji": "2.14.0", "humanize": "4.17.0"}


def consultar(nome: str) -> str:
    if nome not in instalados:
        raise metadata.PackageNotFoundError(nome)
    return instalados[nome]


lista = """# travado em maio
emoji==2.16.0
humanize==4.17.0   # datas por extenso
tzdata==2026.6
"""
for problema in diferencas(ler_travadas(lista), consultar):
    print(problema)
```

```saida
emoji: esperava 2.16.0, e há 2.14.0
tzdata: não está instalado
```

**Análise.**

- `consultar` é um parâmetro com um padrão. O programa usa `metadata.version`, e o teste, uma função que não depende do computador.
- `partition("==")` devolve um separador vazio se não o encontrar. Assim, comentários, linhas em branco e faixas são ignorados com um só `if`.
- O código de saída 1 permite usar o programa em uma automação.

## Erros comuns {#erros-comuns}

**Instalar e não registrar.** O programa funciona aqui e falha em todos os outros lugares. Anote na hora.

**`pip freeze` no Python principal.** A lista sai com dezenas de pacotes de outros projetos.

**Travar versões exatas em um pacote para outras pessoas.** `emoji==2.16.0` no seu pacote impede que ele conviva com qualquer outro que peça uma versão diferente. Em pacotes, use faixas. Em programas finais, trave.

**Editar a lista completa à mão.** Ela é gerada. Mude a curta e gere de novo.

**Acentos no `requirements.txt` com o PowerShell antigo.** O `>` do Windows PowerShell 5 grava em UTF-16. O pip entende esse formato, mas outras ferramentas não. No PowerShell 7, o arquivo sai em UTF-8.

## Boas práticas {#boas-praticas}

- A lista curta contém só o que você importa diretamente.
- Toda dependência tem um motivo que você sabe explicar.
- Ferramentas de desenvolvimento separadas.
- De vez em quando, recrie o ambiente do zero a partir do arquivo. É o único teste que prova que a lista está completa.

## Exercícios {#exercicios}

:::exercicio basico Escreva a lista
Um projeto importa `requests`, `csv`, `PIL` e `bs4`. Ele usa `ruff` para formatação. Escreva `requirements.txt` e `requirements-dev.txt`. Aceite qualquer versão 2 do `requests` a partir da 2.32.

:::solucao
```texto
# requirements.txt
requests>=2.32,<3
pillow
beautifulsoup4
```

```texto
# requirements-dev.txt
-r requirements.txt
ruff
```

`csv` é da biblioteca padrão. Os outros nomes são os do [PyPI](09-pip-pypi.html#nomes), e não os do `import`.
:::
:::

:::exercicio basico Leia o projeto
Com o `pyproject.toml` deste capítulo, responda: (1) o programa pode ser instalado no Python 3.11? (2) o que será instalado além dele? (3) que comando passa a existir? (4) `ruff` é instalado para quem só usa o programa?

:::solucao
1. Não. `requires-python` exige o 3.12 ou mais novo, e o pip recusa a instalação.
2. `humanize`, em uma versão entre 4.9 e antes da 5.
3. `trilhas`.
4. Não. Ele está em um grupo de desenvolvimento.
:::
:::

:::exercicio basico Ficha do projeto
Leia o `pyproject.toml` mostrado no capítulo e exiba `trilhas 1.0.0` e, em seguida, cada dependência, tanto a principal quanto as de desenvolvimento.

:::solucao
```python
import tomllib

with open("pyproject.toml", "rb") as arquivo:
    dados = tomllib.load(arquivo)

projeto = dados["project"]
print(projeto["name"], projeto["version"])
for dependencia in projeto["dependencies"]:
    print("usa", dependencia)
for ferramenta in dados["dependency-groups"]["dev"]:
    print("desenvolvimento:", ferramenta)
```

```saida
trilhas 1.0.0
usa humanize>=4.9,<5
desenvolvimento: ruff
desenvolvimento: pytest
```
:::
:::

:::exercicio basico Configuração de um jogo
Escreva `configuracao.toml` com a largura e a altura da janela, a lista de teclas permitidas e uma seção `[som]` com volume e uma opção de ligado ou desligado. Leia e mostre a área da janela e o volume, ou 0 se o som estiver desligado.

:::solucao
```texto arquivo="configuracao.toml"
largura = 800
altura = 600
teclas = ["a", "d", "espaço"]

[som]
ligado = false
volume = 7
```

```python
import tomllib

with open("configuracao.toml", "rb") as arquivo:
    jogo = tomllib.load(arquivo)

print(jogo["largura"] * jogo["altura"])
print(jogo["som"]["volume"] if jogo["som"]["ligado"] else 0)
```

```saida
480000
0
```

Os números e o `false` chegam com o tipo certo. Em um arquivo de texto comum, você teria de converter cada um.
:::
:::

:::exercicio intermediario O que ninguém usa
Com o tempo, a lista acumula pacotes que o código já não importa. Escreva `importados(codigo)`, que devolve os nomes de primeiro nível importados em um texto de código, e mostre quais itens de uma lista não aparecem. Considere que o nome do pacote e o do `import` são iguais. Use o módulo `ast`, que transforma o código em objetos: `ast.walk(ast.parse(codigo))` percorre todos, e interessam os do tipo `ast.Import`, com `no.names`, e `ast.ImportFrom`, com `no.module` e `no.level`.

:::solucao Travou? Um caminho
Cada item de `no.names` tem um atributo `name`, como `"os.path"`. O primeiro nível é o que vem antes do primeiro ponto. Nos imports relativos, `no.level` é maior que 0, e eles devem ser ignorados.
:::

:::solucao
```python
import ast


def importados(codigo: str) -> set[str]:
    """Devolve os módulos de primeiro nível importados, sem os relativos."""
    nomes = set()
    for no in ast.walk(ast.parse(codigo)):
        if isinstance(no, ast.Import):
            nomes.update(item.name for item in no.names)
        elif isinstance(no, ast.ImportFrom) and no.level == 0:
            nomes.add(no.module)
    return {nome.partition(".")[0] for nome in nomes}


codigo = '''
import os.path, emoji as e
from rich.table import Table
from . import telas
texto = "import humanize"
'''
print(sorted(importados(codigo)))
print(sorted({"emoji", "rich", "humanize"} - importados(codigo)))
```

```saida
['emoji', 'os', 'rich']
['humanize']
```

Uma busca por texto teria sido enganada pela última linha do código, em que `import` aparece dentro de uma string. Com `ast`, o próprio Python diz o que é um import.
:::
:::

:::exercicio desafiador De que o pacote precisa?
`metadata.requires(nome)` devolve as dependências de um pacote instalado, em textos como `"cores<2"` e `'colorama; sys_platform == "win32"'`, ou `None`. Escreva `arvore(nome, requisitos)`, que mostra as dependências com recuo, em qualquer profundidade. Um pacote já mostrado antes aparece com `(já visto)` e não é aberto de novo, o que também evita um laço infinito. `requisitos` é uma função, para poder ser trocada no teste. Ignore o que vem depois do nome.

:::solucao Travou? Uma dica
Uma [função recursiva](/modulos/04-funcoes/10-recursao.html) com o nível de recuo e um conjunto de vistos resolve. Para extrair o nome, `re.match(r"[\w.-]+", texto)` pega os caracteres permitidos no começo.
:::

:::solucao
```python
import re
from collections.abc import Callable


def arvore(nome: str, requisitos: Callable[[str], list[str] | None]) -> list[str]:
    """Lista as dependências, diretas e indiretas, com recuo."""
    linhas, vistos = [], set()

    def visitar(pacote: str, nivel: int) -> None:
        repetido = pacote in vistos
        linhas.append("  " * nivel + pacote + (" (já visto)" if repetido else ""))
        if not repetido:
            vistos.add(pacote)
            for texto in requisitos(pacote) or []:
                visitar(re.match(r"[\w.-]+", texto)[0], nivel + 1)

    visitar(nome, 0)
    return linhas


ficticios = {
    "painel": ["grafico>=1", "cores<2", 'colorama; sys_platform == "win32"'],
    "grafico": ["cores"],
}
print("\n".join(arvore("painel", ficticios.get)))
```

```saida
painel
  grafico
    cores
  cores (já visto)
  colorama
```

Com pacotes reais, passe `metadata.requires`. Ele lança `PackageNotFoundError` para dependências opcionais que não foram instaladas, e a sua função de consulta precisa tratar esse caso. Uma árvore grande explica por que instalar "um" pacote às vezes traz trinta.
:::
:::

## Conteúdos relacionados {#relacionados}

- [pip e PyPI](09-pip-pypi.html)
- Próximo passo: [estruturação de projetos](12-estrutura-de-projetos.html)
- Documentação oficial: [`tomllib`](https://docs.python.org/pt-br/3/library/tomllib.html) e o [guia do pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/), em inglês


=== modulos/08-modulos-pacotes/12-estrutura-de-projetos.html | Estruturação de projetos | Onde fica cada coisa em um projeto de Python, do primeiro arquivo ao pacote instalável.
## O que é {#o-que-e}

Estruturar um projeto é decidir onde ficam o código, os testes, os dados e as instruções. O Python não obriga a nada. Existem, porém, convenções que toda a comunidade conhece. Quem abre um projeto organizado por elas encontra tudo sem perguntar.

## Cresça por etapas {#etapas}

Não comece pela estrutura mais completa. Cada etapa resolve um incômodo **que já apareceu**:

| Etapa | O incômodo | A resposta |
|---|---|---|
| Um arquivo | Nenhum. Até umas 300 linhas, está ótimo | `tarefas.py` |
| Alguns módulos | Procurar uma função demora, e mudanças em um assunto afetam outro | Arquivos por assunto, na mesma pasta |
| Um pacote | Testes, dados e documentação se misturam ao código | Uma pasta para o código, e o resto em volta |
| Um pacote instalável | Outras pessoas usam, ou o comando precisa funcionar em qualquer pasta | `pyproject.toml` |

## A estrutura de um projeto {#estrutura}

```texto
clima/                      raiz do projeto: é aqui que você abre o terminal
    clima/                  o pacote, com o código
        __init__.py
        __main__.py
        cli.py
        medidas.py
        armazenamento.py
    testes/
        teste_medidas.py
    README.md               o que é e como usar
    pyproject.toml          ou requirements.txt
    .gitignore              o que não vai para o Git
    .venv/                  ambiente, fora do Git
```

| Item | Papel |
|---|---|
| Pasta da raiz | Tem o nome do projeto. Pode ter hífen: `meu-clima` |
| Pasta do pacote | Tem o nome do `import`. **Não** pode ter hífen nem espaço |
| `README.md` | Primeira coisa que alguém lê. Uma frase sobre o que faz, como instalar e um exemplo |
| `testes/` | Fora do pacote, porque quem usa o programa não precisa deles. Muitos projetos usam `tests/` |
| `.gitignore` | `.venv/`, `__pycache__/`, `.env` e os arquivos de dados da pessoa |

O nome repetido, `clima/clima`, estranha no começo. A pasta de fora é o **projeto**, e a de dentro, o **pacote**.

### Com src ou sem? {#src}

Você verá projetos em que o pacote fica dentro de uma pasta `src`:

```texto
clima/
    src/
        clima/
            __init__.py
    testes/
```

| | Pacote na raiz | Pacote em `src` |
|---|---|---|
| Executar | `python -m clima`, direto | Só depois de `pip install -e .` |
| Vantagem | Simples | Os testes usam o pacote **instalado**, e um arquivo esquecido na instalação aparece logo |
| Indicado para | Programas próprios, estudos | Pacotes publicados |

Este curso usa o pacote na raiz.

## Dividir o pacote {#dividir}

Uma divisão que serve para a maioria dos programas pequenos:

| Módulo | Responsabilidade | Pode usar `print` ou `input`? |
|---|---|---|
| `modelos.py` | As classes do assunto, com as regras de cada uma | Não |
| `servicos.py`, ou um nome do assunto | Operações que envolvem vários objetos | Não |
| `armazenamento.py` | Ler e gravar | Não |
| `erros.py` | As exceções próprias | Não |
| `configuracao.py` | Valores que mudam de um computador para outro | Não |
| `cli.py` | Argumentos, mensagens, códigos de saída | **Sim**, e só ele |
| `__main__.py` | Duas linhas que chamam `cli.main()` | Não |

CLI é a sigla de *command line interface*, a interface do terminal.

<figure class="diagrama"><svg viewBox="0 0 700 212" role="img" aria-label="cli importa servicos, armazenamento e configuracao. servicos e armazenamento importam modelos. modelos importa erros. Nenhuma seta sobe">
<rect class="d-azul" x="270" y="10" width="160" height="40" rx="6"/><text class="meio mono" x="350" y="35">cli.py</text>
<rect class="d-caixa" x="50" y="86" width="160" height="40" rx="6"/><text class="meio mono peq" x="130" y="110">armazenamento.py</text>
<rect class="d-caixa" x="270" y="86" width="160" height="40" rx="6"/><text class="meio mono peq" x="350" y="110">servicos.py</text>
<rect class="d-caixa" x="490" y="86" width="160" height="40" rx="6"/><text class="meio mono peq" x="570" y="110">configuracao.py</text>
<rect class="d-verde" x="160" y="162" width="160" height="40" rx="6"/><text class="meio mono peq" x="240" y="186">modelos.py</text>
<rect class="d-verde" x="420" y="162" width="160" height="40" rx="6"/><text class="meio mono peq" x="500" y="186">erros.py</text>
<path class="d-seta" d="M290 50L160 84"/><path class="d-seta" d="M350 50V83"/><path class="d-seta" d="M410 50L540 84"/>
<path class="d-seta" d="M150 126L210 160"/><path class="d-seta" d="M330 126L270 160"/><path class="d-seta" d="M390 126L470 160"/><path class="d-seta" d="M320 182H417"/>
</svg><figcaption>As importações descem. Os módulos de baixo não sabem quem os usa. Trocar o terminal por um site mexe só no de cima.</figcaption></figure>

O módulo 11 aprofunda essa separação em camadas. Por enquanto, guarde a regra: **só um módulo conversa com a pessoa, e nenhum outro o importa**.

## Onde ficam os dados {#dados}

Três tipos de arquivo, três lugares:

| Arquivo | Lugar | Como encontrar |
|---|---|---|
| Acompanha o programa e não muda, como uma tabela de estados | Dentro do pacote | [`Path(__file__).parent`](04-pacotes.html#dados) |
| Pertence à pessoa, como notas e cadastros | Na pasta dela | `Path.home() / ".clima"`, ou um caminho informado |
| Temporário | Pasta do sistema | [`tempfile`](/modulos/06-strings-datas-arquivos/13-pathlib.html) |

Um caminho como `Path("dados.json")` depende da pasta em que o terminal está. Em um programa chamado de qualquer lugar, isso cria um arquivo novo em cada pasta, e a pessoa acha que os dados sumiram. Aceite o caminho como [opção](08-linha-de-comando.html) ou [variável de ambiente](13-variaveis-de-ambiente.html), com um padrão fixo.

## Exemplo prático: um gerador de projetos {#exemplo-pratico}

Criar sempre as mesmas pastas à mão é trabalho para um programa:

```python arquivo="criar_projeto.py" modulo="1"
"""Cria a estrutura inicial de um projeto de Python."""
import argparse
import sys
from keyword import iskeyword
from pathlib import Path

MODELOS = {
    "README.md": "# {nome}\n\nO que o projeto faz, em uma frase.\n\n## Como usar\n\n    python -m {pacote}\n",
    ".gitignore": ".venv/\n__pycache__/\n.env\n",
    "requirements.txt": "",
    "{pacote}/__init__.py": '"""{nome}."""\n',
    "{pacote}/__main__.py": "import sys\n\nfrom .cli import main\n\nsys.exit(main())\n",
    "{pacote}/cli.py": 'def main() -> int:\n    print("{nome} funcionando.")\n    return 0\n',
    "testes/teste_cli.py": "from {pacote}.cli import main\n\nassert main() == 0\n",
}


def nome_de_pacote(nome: str) -> str:
    """Converte 'Meu Clima' em 'meu_clima'. Gera ValueError se o resultado não servir."""
    pacote = nome.strip().lower().replace("-", "_").replace(" ", "_")
    if not pacote.isidentifier() or iskeyword(pacote):
        raise ValueError(f"{nome!r} não pode virar nome de pacote")
    if pacote in sys.stdlib_module_names:
        raise ValueError(f"{pacote!r} é um módulo da biblioteca padrão")
    return pacote


def criar(nome: str, onde: Path) -> list[Path]:
    """Cria as pastas e os arquivos. Gera FileExistsError se o projeto já existir."""
    pacote = nome_de_pacote(nome)
    raiz = onde / pacote.replace("_", "-")
    raiz.mkdir(parents=True)
    criados = []
    for caminho, conteudo in MODELOS.items():
        arquivo = raiz / caminho.format(pacote=pacote)
        arquivo.parent.mkdir(exist_ok=True)
        arquivo.write_text(conteudo.format(nome=nome, pacote=pacote), encoding="utf-8")
        criados.append(arquivo)
    return criados


def main(argumentos: list[str] | None = None) -> int:
    leitor = argparse.ArgumentParser(description=__doc__)
    leitor.add_argument("nome")
    leitor.add_argument("--pasta", type=Path, default=Path("."), help="onde criar (padrão: a pasta atual)")
    opcoes = leitor.parse_args(argumentos)
    try:
        for arquivo in criar(opcoes.nome, opcoes.pasta):
            print(arquivo.as_posix())
    except (ValueError, FileExistsError) as erro:
        print(f"Não foi possível criar: {erro}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```sessao
> python criar_projeto.py "Meu Clima"
meu-clima/README.md
meu-clima/.gitignore
meu-clima/requirements.txt
meu-clima/meu_clima/__init__.py
meu-clima/meu_clima/__main__.py
meu-clima/meu_clima/cli.py
meu-clima/testes/teste_cli.py

> python criar_projeto.py Random
Não foi possível criar: 'random' é um módulo da biblioteca padrão
```

Dentro da pasta criada, o projeto já funciona:

```terminal
cd meu-clima
python -m meu_clima
```

**Análise.**

- `mkdir` **sem** `exist_ok=True` é uma decisão: se a pasta já existe, o programa para antes de sobrescrever qualquer coisa.
- `sys.stdlib_module_names` contém os nomes de todos os módulos da biblioteca padrão. Com ele, evita-se o [erro de sombra](02-import-from-alias.html#sombra) antes de acontecer. `iskeyword` recusa palavras reservadas, como `class`.
- Os modelos ficam em um dicionário de dados. Acrescentar um arquivo não muda a função.

## Executar os testes {#testes}

`testes/teste_cli.py` importa o pacote, que está na pasta de cima. Se você executar `python testes/teste_cli.py`, a busca começa em `testes`, e o pacote não é encontrado. A partir da raiz, use `-m`, que começa a busca na pasta atual:

```terminal
python -m testes.teste_cli
```

No módulo 12, o `pytest` encontra e executa todos os testes sozinho.

## Erros comuns {#erros-comuns}

**Começar pela estrutura completa.** Sete arquivos vazios não organizam nada, e escolhas feitas cedo demais costumam estar erradas.

**Uma pasta por classe.** Python não é uma linguagem em que cada classe exige um arquivo. Classes que mudam juntas ficam juntas.

**Nome com hífen no pacote.** `import meu-clima` é uma subtração para o Python, e gera `SyntaxError`.

**Dados da pessoa no Git.** Um `clientes.json` enviado por engano continua no histórico mesmo depois de apagado.

**README vazio.** Daqui a seis meses, a pessoa que não sabe como executar o projeto será você.

## Boas práticas {#boas-praticas}

- Terminal sempre aberto na raiz do projeto.
- Regras sem `print`, e um só módulo que conversa com a pessoa.
- Importações em uma direção só.
- README com um comando que funciona, copiado e testado.

## Exercícios {#exercicios}

:::exercicio basico Cada coisa em seu lugar
Distribua em uma estrutura de projeto: `calcular_rota`, a classe `Entrega`, `ler_pedidos` (de um CSV), a função que monta o `argparse`, uma tabela fixa de bairros, os pedidos do dia, a exceção `BairroDesconhecido` e um teste de `calcular_rota`.

:::solucao
```texto
entregas/
    entregas/
        __init__.py
        __main__.py
        cli.py              o argparse
        rotas.py            calcular_rota
        modelos.py          Entrega
        erros.py            BairroDesconhecido
        armazenamento.py    ler_pedidos
        bairros.csv         tabela fixa, que acompanha o programa
    testes/
        teste_rotas.py
    README.md
```

Os pedidos do dia não fazem parte do projeto. O caminho deles é informado na execução. Em um programa pequeno, a exceção poderia morar em `rotas.py` ou em `modelos.py`.
:::
:::

:::exercicio basico Nomes válidos
Quais destes servem para um pacote? Corrija os outros: `Meu Jogo`, `jogo2`, `2jogos`, `jogo-da-velha`, `email`, `class`.

:::solucao
| Nome | Situação |
|---|---|
| `Meu Jogo` | Espaço e maiúsculas: `meu_jogo` |
| `jogo2` | Serve |
| `2jogos` | Não pode começar com número: `jogos2` |
| `jogo-da-velha` | Hífen: `jogo_da_velha`, ou `velha` |
| `email` | Permitido, mas esconderia o módulo da biblioteca padrão: `correio` |
| `class` | Palavra reservada: `turma` |
:::
:::

:::exercicio basico O caminho certo
Um programa grava em `Path("historico.json")`. A pessoa reclama que o histórico some "às vezes". Explique e corrija com uma função `caminho_do_historico()`, que usa a pasta `.calculadora`, dentro da pasta da pessoa.

:::solucao
O caminho é relativo à pasta do terminal. Cada pasta de onde o programa é chamado ganha um histórico próprio.

```python
from pathlib import Path


def caminho_do_historico(casa: Path | None = None) -> Path:
    """Devolve o caminho do histórico e garante que a pasta exista."""
    pasta = (casa or Path.home()) / ".calculadora"
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta / "historico.json"


caminho = caminho_do_historico(Path("pessoa"))
print(caminho.as_posix(), caminho.parent.is_dir())
```

```saida
pessoa/.calculadora/historico.json True
```

O parâmetro permite testar sem criar nada na pasta verdadeira.
:::
:::

:::exercicio intermediario Mapa de um projeto
Escreva `desenhar(pasta)`, que devolve as linhas de uma árvore como as deste capítulo, com quatro espaços por nível, pastas antes de arquivos e uma barra no final das pastas. Ignore `.venv`, `__pycache__` e `.git`.

:::solucao
```python
from pathlib import Path

IGNORADAS = {".venv", "__pycache__", ".git"}


def desenhar(pasta: Path, nivel: int = 0) -> list[str]:
    """Desenha a árvore de uma pasta, com as subpastas primeiro."""
    linhas = [f"{'    ' * nivel}{pasta.name}/"]
    for item in sorted(pasta.iterdir(), key=lambda caminho: (caminho.is_file(), caminho.name.lower())):
        if item.is_dir():
            if item.name not in IGNORADAS:
                linhas += desenhar(item, nivel + 1)
        else:
            linhas.append(f"{'    ' * (nivel + 1)}{item.name}")
    return linhas


raiz = Path("clima")
for caminho in ("clima/__init__.py", "clima/__pycache__/x.pyc", "testes/teste.py", "README.md"):
    (raiz / caminho).parent.mkdir(parents=True, exist_ok=True)
    (raiz / caminho).touch()
print("\n".join(desenhar(raiz)))
```

```saida
clima/
    clima/
        __init__.py
    testes/
        teste.py
    README.md
```

A chave da ordenação aproveita que `False` vem antes de `True`: pastas têm `is_file()` falso.
:::
:::

:::exercicio desafiador Fiscal de camadas
Escreva `fiscalizar(pacote)`, que lê os módulos de um pacote e devolve as violações de duas regras: (1) só `cli.py` usa `print` ou `input`; (2) nenhum módulo importa `cli`, com exceção de `__main__.py`. Informe o arquivo e a linha. Use `ast`, como no [exercício do capítulo anterior](11-dependencias.html#exercicios).

:::solucao Travou? O que procurar na árvore
Uma chamada é um `ast.Call`. Em `print(...)`, `no.func` é um `ast.Name`, com o atributo `id`. Em `from .cli import main`, há um `ast.ImportFrom` com `module` igual a `"cli"`. Em `from . import cli`, `module` é `None`, e o nome está em `no.names`. Todo nó tem `lineno`.
:::

:::solucao
```python
import ast
from pathlib import Path


def fiscalizar(pacote: Path) -> list[str]:
    """Procura print e input fora da interface, e imports que apontam para ela."""
    violacoes = []
    for caminho in sorted(pacote.glob("*.py")):
        if caminho.name == "cli.py":
            continue
        for no in ast.walk(ast.parse(caminho.read_text(encoding="utf-8"))):
            if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id in ("print", "input"):
                violacoes.append(f"{caminho.name}:{no.lineno}: usa {no.func.id}")
            elif isinstance(no, (ast.Import, ast.ImportFrom)) and caminho.name != "__main__.py":
                nomes = [item.name for item in no.names] + [getattr(no, "module", None) or ""]
                if any(nome.split(".")[-1] == "cli" for nome in nomes):
                    violacoes.append(f"{caminho.name}:{no.lineno}: importa a interface")
    return violacoes


pacote = Path("loja")
pacote.mkdir()
(pacote / "cli.py").write_text("from .regras import total\nprint(total([1]))\n", encoding="utf-8")
(pacote / "__main__.py").write_text("from .cli import main\n", encoding="utf-8")
(pacote / "regras.py").write_text("from . import cli\n\ndef total(v):\n    print(v)\n    return sum(v)\n", encoding="utf-8")
print("\n".join(fiscalizar(pacote)))
```

```saida
regras.py:1: importa a interface
regras.py:4: usa print
```

Uma regra de organização que depende só da memória das pessoas é esquecida. Transformada em um programa, pode ser verificada a cada mudança. Ferramentas como o `ruff`, do módulo 12, trazem centenas de verificações desse tipo.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Pacotes e `__init__.py`](04-pacotes.html)
- [Separar responsabilidades](/modulos/05-poo/20-solid.html)
- Próximo passo: [variáveis de ambiente](13-variaveis-de-ambiente.html)
- Referência: [src e flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/), no guia de pacotes, em inglês


=== modulos/08-modulos-pacotes/13-variaveis-de-ambiente.html | Variáveis de ambiente e arquivos .env | Como entregar configurações e segredos a um programa sem escrevê-los no código.
## O que é {#o-que-e}

Uma **variável de ambiente** é um par de nome e texto que o sistema operacional entrega a cada programa quando ele começa. Você já conhece uma, o [`PATH`](/modulos/01-introducao/02-instalar-python.html#path).

Os programas as usam para receber o que **muda de um computador para outro**: a pasta dos dados, o endereço do banco, o idioma, uma senha.

## Por que existe {#por-que-existe}

Considere esta linha:

```texto
CHAVE = "sk-4f9a1c..."   # chave do serviço de mapas
```

Ela traz três problemas:

- o código vai para o Git, e **a chave vai junto**. Programas automáticos vasculham repositórios públicos à procura de chaves, e as encontram em minutos;
- cada pessoa da equipe precisa da própria chave e teria de editar o código;
- o servidor usa outra, e alguém precisa se lembrar de trocá-la.

A solução é separar: o **código** é o mesmo em todos os lugares, e a **configuração** vem de fora.

| Fica no código | Vem de fora |
|---|---|
| Regras e fórmulas | Senhas e chaves de acesso |
| Textos e mensagens | Endereços de servidores |
| Valores padrão razoáveis | Pastas de dados |

## Ler uma variável {#ler}

`os.environ` funciona como um dicionário:

```python arquivo="saudar.py" modulo="1"
import os

nome = os.environ.get("APELIDO", "visitante")
print(f"Olá, {nome}.")
```

```sessao
> python saudar.py
Olá, visitante.

> $env:APELIDO = "Lia"
> python saudar.py
Olá, Lia.
```

A forma de definir muda com o terminal:

| Terminal | Definir | Remover |
|---|---|---|
| PowerShell | `$env:APELIDO = "Lia"` | `Remove-Item Env:APELIDO` |
| cmd | `set APELIDO=Lia` | `set APELIDO=` |
| macOS e Linux | `export APELIDO=Lia` | `unset APELIDO` |

Ela vale para **aquela janela** e para os programas iniciados nela. Fechou, acabou.

:::nota O programa recebe uma cópia
Mudar `os.environ` dentro do Python afeta só o próprio programa e os que ele iniciar. O terminal não percebe nada. Por isso, um programa não consegue "devolver" uma variável para quem o chamou.
:::

### Obrigatória ou opcional? {#obrigatoria}

| Situação | Forma | Se faltar |
|---|---|---|
| Existe um padrão razoável | `os.environ.get("IDIOMA", "pt")` | Usa o padrão |
| O programa não funciona sem ela | `os.environ["CHAVE_MAPAS"]` | `KeyError`, logo no começo |

`os.getenv(nome, padrao)` é um atalho para a primeira. Para as obrigatórias, falhar cedo é melhor do que descobrir, meia hora depois, que a chave era `None`.

### Tudo é texto {#texto}

```python
import os

os.environ["TENTATIVAS"] = "5"
os.environ["MODO_TESTE"] = "False"

print(os.environ["TENTATIVAS"] * 2)
print(bool(os.environ["MODO_TESTE"]))
```

```saida
55
True
```

Os dois resultados estão errados. O número precisa de `int(...)`. E `"False"` é um texto não vazio, portanto verdadeiro. Para valores lógicos, compare com uma lista do que significa "sim":

```python
def sim_ou_nao(texto: str) -> bool:
    """Converte 'sim', '1', 'true' e parecidos. Gera ValueError para o que não reconhece."""
    texto = texto.strip().lower()
    if texto in {"1", "sim", "s", "true", "on"}:
        return True
    if texto in {"0", "nao", "não", "n", "false", "off", ""}:
        return False
    raise ValueError(f"esperava sim ou não, e recebi {texto!r}")


print(sim_ou_nao("False"), sim_ou_nao("Sim"))
```

```saida
False True
```

## Arquivos .env {#dotenv}

Definir cinco variáveis a cada terminal cansa. A convenção é guardá-las em um arquivo chamado `.env`, na raiz do projeto:

```texto
# .env
CHAVE_MAPAS=abc123
TENTATIVAS=5
SAUDACAO="Bom dia, pessoal"
```

O Python **não** lê esse arquivo sozinho. O pacote `python-dotenv` faz isso:

```terminal
python -m pip install python-dotenv
```

```python arquivo="mapas.py" pular="1"
import os

from dotenv import load_dotenv

load_dotenv()
chave = os.environ["CHAVE_MAPAS"]
```

`load_dotenv` procura o `.env` na pasta do programa e nas de cima, e acrescenta o que encontrar a `os.environ`. Uma variável que **já existe** não é trocada. Isso é proposital: no servidor, as variáveis verdadeiras têm precedência sobre um arquivo esquecido.

Chame-a uma vez, no começo do programa principal. Um módulo que a chama no `import` causa o tipo de [surpresa](03-modulos-proprios.html#efeitos) que se quer evitar.

### Três arquivos, duas regras {#regras}

| Arquivo | Conteúdo | Vai para o Git? |
|---|---|---|
| `.env` | Os valores verdadeiros | **Nunca** |
| `.env.exemplo` | Os mesmos nomes, com valores falsos e comentários | Sim |
| `.gitignore` | Uma linha com `.env` | Sim |

O `.env.exemplo` diz a quem chega o que precisa ser preenchido. Sem ele, só se descobre executando e lendo os erros.

Escreva a linha no `.gitignore` **antes** de criar o `.env`. Depois do primeiro commit, o arquivo já está no histórico.

## Se um segredo vazar {#vazou}

Apagar a linha e fazer outro commit **não resolve**. O valor continua no histórico, e pode já ter sido copiado. A ordem correta é:

1. **Revogue a chave** no site do serviço e gere outra. É a única etapa que interrompe o estrago.
2. Coloque a nova em uma variável de ambiente.
3. Verifique se houve uso indevido.
4. Só então pense em limpar o histórico.

Outras formas de vazar: mostrar a configuração inteira com `print`, incluir a chave em uma mensagem de erro, enviar uma captura de tela, passar o segredo como [argumento de linha de comando](08-linha-de-comando.html#erros-comuns).

Variáveis de ambiente também não são um cofre. Qualquer programa que você executa pode lê-las. Elas resolvem o problema de **não escrever segredos no código**, e empresas usam serviços próprios para guardar os mais importantes.

## Exemplo prático: configuração em um lugar só {#exemplo-pratico}

Com `os.environ.get(...)` espalhado por dez módulos, ninguém sabe o que o programa aceita. Reúna tudo em uma classe, que converte, valida e informa todos os problemas de uma vez:

```python arquivo="configuracao.py" modulo="1"
"""Configuração do programa, lida das variáveis de ambiente."""
import os
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path


class ConfiguracaoInvalida(Exception):
    """Faltam variáveis ou há valores errados."""


@dataclass(frozen=True)
class Configuracao:
    chave_mapas: str = field(repr=False)
    pasta: Path = Path("mapas")
    tentativas: int = 3

    @classmethod
    def do_ambiente(cls, ambiente: Mapping[str, str] = os.environ) -> "Configuracao":
        """Lê e valida as variáveis. Gera ConfiguracaoInvalida com todos os problemas."""
        problemas = []
        chave = ambiente.get("CHAVE_MAPAS", "")
        if not chave:
            problemas.append("CHAVE_MAPAS não foi definida")
        tentativas = ambiente.get("TENTATIVAS", "3")
        if not tentativas.isdecimal() or int(tentativas) == 0:
            problemas.append(f"TENTATIVAS deve ser um inteiro maior que zero, e não {tentativas!r}")
        if problemas:
            raise ConfiguracaoInvalida("; ".join(problemas))
        return cls(chave, Path(ambiente.get("PASTA_MAPAS", "mapas")), int(tentativas))
```

```python
from configuracao import Configuracao, ConfiguracaoInvalida

print(Configuracao.do_ambiente({"CHAVE_MAPAS": "abc123", "TENTATIVAS": "5"}))
try:
    Configuracao.do_ambiente({"TENTATIVAS": "muitas"})
except ConfiguracaoInvalida as erro:
    print(erro)
```

```saida
Configuracao(pasta=WindowsPath('mapas'), tentativas=5)
CHAVE_MAPAS não foi definida; TENTATIVAS deve ser um inteiro maior que zero, e não 'muitas'
```

**Análise.**

- `field(repr=False)` mantém a chave fora do texto do objeto. Um `print` descuidado não a revela.
- `do_ambiente` recebe qualquer **mapeamento**, isto é, algo que funcione como um dicionário. O programa usa `os.environ`, e o teste, um dicionário comum.
- Os outros módulos recebem um objeto com tipos corretos. Nenhum deles sabe o que é uma variável de ambiente.
- Todos os problemas aparecem juntos. Corrigir um por execução seria irritante.

## Erros comuns {#erros-comuns}

**Guardar um número.** `os.environ["TENTATIVAS"] = 5` gera `TypeError`. Só textos são aceitos.

**Espaços no `.env`.** Alguns leitores aceitam `CHAVE = abc`, e outros não. Escreva sem espaços em volta do `=`.

**Definir em uma janela e executar em outra.** Cada terminal tem as suas. Programas que já estavam abertos, como o VS Code, também não veem uma variável criada depois.

**Esquecer o `.env` ao mudar de computador.** Ele não está no Git, como deve ser. O `.env.exemplo` existe para esse momento.

**Publicar a chave no código do navegador.** Tudo que vai para uma página da internet pode ser lido por quem a visita. Segredos ficam no servidor.

## Boas práticas {#boas-praticas}

- Nenhum segredo no código, nem "só para testar".
- Um módulo lê o ambiente. Os outros recebem os valores prontos.
- Obrigatórias falham no começo, com uma mensagem que diz o nome.
- Um prefixo evita conflitos: `CLIMA_PASTA`, em vez de `PASTA`.

## Exercícios {#exercicios}

:::exercicio basico Código ou ambiente?
Diga onde cada valor deve ficar: (1) a senha do banco de dados; (2) o número de dias de uma semana; (3) a pasta em que os relatórios são gravados; (4) o texto da mensagem de boas-vindas; (5) a chave de um serviço de e-mail; (6) o endereço do servidor de testes.

:::solucao
Ambiente: **1**, **3**, **5** e **6**. O 3 merece um valor padrão no código, e o 1 e o 5 não podem ter nenhum.

Código: **2** e **4**. O 2 não muda nunca, e o 4 é parte do programa.
:::
:::

:::exercicio basico Cores do terminal
Muitos programas respeitam a variável `NO_COLOR`: se ela existir, com qualquer valor que não seja vazio, não usam cores. Escreva `usar_cores(ambiente)` e teste com três dicionários.

:::solucao
```python
from collections.abc import Mapping


def usar_cores(ambiente: Mapping[str, str]) -> bool:
    return not ambiente.get("NO_COLOR")


print(usar_cores({}), usar_cores({"NO_COLOR": "1"}), usar_cores({"NO_COLOR": ""}))
```

```saida
True False True
```

`"0"` também desliga as cores, porque a [convenção](https://no-color.org/) só olha se há algum valor. No programa, chame `usar_cores(os.environ)`.
:::
:::

:::exercicio basico Porta do servidor
Escreva `porta(ambiente)`, que lê `PORTA`, usa 8000 como padrão e gera `ValueError`, com uma mensagem clara, se o valor não for um inteiro de 1 a 65535.

:::solucao
```python
from collections.abc import Mapping


def porta(ambiente: Mapping[str, str]) -> int:
    """Lê PORTA. Gera ValueError se não for um inteiro de 1 a 65535."""
    texto = ambiente.get("PORTA", "8000")
    if not texto.isdecimal() or not 1 <= int(texto) <= 65535:
        raise ValueError(f"PORTA deve ser um inteiro de 1 a 65535, e não {texto!r}")
    return int(texto)


print(porta({}), porta({"PORTA": "5000"}))
for errada in ("oitenta", "70000", "-1"):
    try:
        porta({"PORTA": errada})
    except ValueError as erro:
        print(erro)
```

```saida
8000 5000
PORTA deve ser um inteiro de 1 a 65535, e não 'oitenta'
PORTA deve ser um inteiro de 1 a 65535, e não '70000'
PORTA deve ser um inteiro de 1 a 65535, e não '-1'
```
:::
:::

:::exercicio basico O que há de errado?
Aponte três problemas neste trecho, encontrado em um repositório público, e diga qual deve ser resolvido primeiro.

```texto
SENHA = os.environ.get("SENHA_BANCO", "admin123")
print("Conectando com", SENHA)
TESTE = bool(os.environ.get("TESTE", "False"))
```

:::solucao
1. A senha real serve de valor padrão. Ela está no código, e agora é pública. **Primeiro: trocar a senha do banco.**
2. O `print` mostra a senha na tela e em qualquer registro de execução.
3. `bool("False")` é `True`. O modo de teste está sempre ligado.

Depois da troca: `os.environ["SENHA_BANCO"]`, sem padrão e sem `print`, e uma função como `sim_ou_nao`.
:::
:::

:::exercicio intermediario Leitor de .env
Escreva `ler_env(texto)`, que devolve um dicionário. Ignore linhas vazias e comentários, aceite valores entre aspas simples ou duplas e valores que contenham `=`. Uma linha sem `=` gera `ValueError` com o número dela. Depois, escreva `aplicar(valores, ambiente)`, que acrescenta ao ambiente só o que ainda não existe.

:::solucao
```python
from collections.abc import MutableMapping


def ler_env(texto: str) -> dict[str, str]:
    """Lê o conteúdo de um arquivo .env. Gera ValueError com o número da linha errada."""
    valores = {}
    for numero, linha in enumerate(texto.splitlines(), start=1):
        linha = linha.strip()
        if not linha or linha.startswith("#"):
            continue
        nome, separador, valor = linha.partition("=")
        if not separador or not nome.strip():
            raise ValueError(f"linha {numero}: esperava NOME=valor")
        valor = valor.strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "'\"":
            valor = valor[1:-1]
        valores[nome.strip()] = valor
    return valores


def aplicar(valores: dict[str, str], ambiente: MutableMapping[str, str]) -> None:
    """Acrescenta os valores, sem trocar os que já existem."""
    for nome, valor in valores.items():
        ambiente.setdefault(nome, valor)


texto = '''
# serviço de mapas
CHAVE=abc=123==
SAUDACAO="Bom dia, pessoal"
IDIOMA=pt
'''
ambiente = {"IDIOMA": "es"}
aplicar(ler_env(texto), ambiente)
print(ambiente)
try:
    ler_env("A=1\nsem sinal")
except ValueError as erro:
    print(erro)
```

```saida
{'IDIOMA': 'es', 'CHAVE': 'abc=123==', 'SAUDACAO': 'Bom dia, pessoal'}
linha 2: esperava NOME=valor
```

`partition` corta só no **primeiro** `=`, e por isso a chave sobreviveu inteira. A mensagem de erro não mostra o conteúdo da linha: ele poderia ser um segredo. Em projetos reais, prefira o `python-dotenv`, que trata mais casos.
:::
:::

:::exercicio desafiador Procurador de segredos
Escreva `procurar(pasta)`, que percorre os arquivos `.py` e devolve os que parecem conter segredos: uma atribuição em que o nome contém `senha`, `chave`, `token` ou `secret`, com um texto fixo de oito caracteres ou mais. Informe arquivo, linha e nome, **sem** mostrar o valor. Ignore `.venv`. `senha = input(...)` e `CHAVE = os.environ["X"]` não podem ser acusados.

:::solucao Travou? Uma dica
Com `ast`, `NOME = "texto"` é um `ast.Assign`. Cada alvo está em `no.targets` e, se for um nome simples, é um `ast.Name`. O valor fixo é um `ast.Constant`, com o conteúdo em `no.value.value`. Uma atribuição com anotação de tipo é um `ast.AnnAssign`, com um só `no.target`.
:::

:::solucao
```python
import ast
from pathlib import Path

SUSPEITOS = ("senha", "chave", "token", "secret")


def procurar(pasta: Path) -> list[str]:
    """Aponta textos fixos atribuídos a nomes que sugerem segredos."""
    achados = []
    for caminho in sorted(pasta.rglob("*.py")):
        if ".venv" in caminho.parts:
            continue
        for no in ast.walk(ast.parse(caminho.read_text(encoding="utf-8"))):
            if not isinstance(no, (ast.Assign, ast.AnnAssign)) or not isinstance(no.value, ast.Constant):
                continue
            if not isinstance(no.value.value, str) or len(no.value.value) < 8:
                continue
            for alvo in no.targets if isinstance(no, ast.Assign) else [no.target]:
                if isinstance(alvo, ast.Name) and any(parte in alvo.id.lower() for parte in SUSPEITOS):
                    achados.append(f"{caminho.relative_to(pasta).as_posix()}:{no.lineno}: {alvo.id}")
    return achados


Path("projeto/app").mkdir(parents=True)
Path("projeto/app/mapas.py").write_text('''import os
CHAVE_MAPAS = "abc123def456"
TOKEN: str = "zzzzzzzzzz"
senha = input("Senha: ")
chave_segura = os.environ["CHAVE"]
senha_curta = "x"
''', encoding="utf-8")
print("\n".join(procurar(Path("projeto"))))
```

```saida
app/mapas.py:2: CHAVE_MAPAS
app/mapas.py:3: TOKEN
```

O programa não encontra tudo: um segredo dentro de um dicionário ou com um nome inocente passa. E pode acusar quem não deve, como `chave_de_ordenacao = "sobrenome"`. Ferramentas desse tipo são uma rede de segurança, e não um substituto para o cuidado.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Argumentos de linha de comando](08-linha-de-comando.html)
- Próximo passo: [exercícios do módulo 8](14-exercicios.html)
- Documentação oficial: [`os.environ`](https://docs.python.org/pt-br/3/library/os.html#os.environ)


=== modulos/08-modulos-pacotes/14-exercicios.html | Exercícios do módulo 8 | Dezoito problemas sobre dividir programas, usar o que já existe e entregar algo que outra pessoa consiga executar.
## Como aproveitar {#como-aproveitar}

- Use uma pasta para cada exercício com mais de um arquivo, e o terminal aberto nela.
- Antes de escrever uma função genérica, procure na [biblioteca padrão](05-biblioteca-padrao.html#mapa).
- Em cada programa, pergunte: se eu importar este arquivo, acontece alguma coisa? Não deveria.
- As soluções mostram um caminho. Se o seu passa nos mesmos testes, compare a organização, e não as linhas.

## Básico {#basico}

:::exercicio basico 1. Preveja a saída
Há dois arquivos. O que aparece ao executar `principal.py`?

```python arquivo="contador.py" modulo="1"
print("carregando")
total = 0


def somar(n):
    global total
    total += n
```

```python arquivo="principal.py"
import contador
from contador import somar, total

somar(5)
somar(2)
print(total, contador.total)
import contador
```

:::solucao
```texto
carregando
0 7
```

- O módulo é executado uma vez, no primeiro `import`. Os outros dois só criam nomes.
- `from contador import total` copiou a **referência** que `total` tinha naquele momento, o 0. `somar` fez o nome `total`, de dentro do módulo, apontar para outro número. `contador.total` consulta o módulo e vê o valor atual.
- Para um valor que muda, importe o módulo ou, melhor ainda, use um objeto.
:::
:::

:::exercicio basico 2. Arrume o começo
Reescreva os imports deste arquivo conforme as convenções do [capítulo 2](02-import-from-alias.html#ordem). `receitas` é um módulo do próprio projeto, e o código usa `sqrt`, `pi`, `Path`, `emojize` e três funções de `receitas`.

```texto
from math import *
import receitas as r, sys
from emoji import emojize
import os
from pathlib import Path
```

:::solucao
```texto
from math import pi, sqrt
from pathlib import Path

from emoji import emojize

import receitas
```

- Três grupos, separados por uma linha: biblioteca padrão, pacotes de terceiros e módulos próprios.
- `sys` e `os` não são usados. Saem.
- O asterisco dá lugar aos nomes, e `r` era um apelido que só o autor entenderia.
:::
:::

:::exercicio basico 3. Aves no parque
Em duas manhãs, um grupo anotou as aves que viu. Mostre o total de cada espécie nas duas manhãs, da mais vista para a menos vista, e quais apareceram **mais** na segunda manhã, com a diferença.

```texto
sabado  = ["sabiá", "bem-te-vi", "sabiá", "joão-de-barro"]
domingo = ["bem-te-vi", "sabiá", "bem-te-vi", "bem-te-vi", "garça"]
```

:::solucao
```python
from collections import Counter

sabado = Counter(["sabiá", "bem-te-vi", "sabiá", "joão-de-barro"])
domingo = Counter(["bem-te-vi", "sabiá", "bem-te-vi", "bem-te-vi", "garça"])

for ave, vezes in (sabado + domingo).most_common():
    print(f"{ave}: {vezes}")
print("Mais no domingo:", dict(domingo - sabado))
```

```saida
bem-te-vi: 4
sabiá: 3
joão-de-barro: 1
garça: 1
Mais no domingo: {'bem-te-vi': 2, 'garça': 1}
```

A subtração já descarta quem empatou ou diminuiu.
:::
:::

:::exercicio basico 4. Roda-gigante
Cada cabine leva até quatro pessoas. Dada a fila `["Ana", "Bia", "Caio", "Davi", "Eva", "Fábio"]`, mostre quem vai em cada cabine e quantos lugares ficam vazios na última.

:::solucao
```python
from itertools import batched

fila = ["Ana", "Bia", "Caio", "Davi", "Eva", "Fábio"]
LUGARES = 4
cabines = list(batched(fila, LUGARES))
for numero, pessoas in enumerate(cabines, start=1):
    print(f"Cabine {numero}: {', '.join(pessoas)}")
print("Lugares vazios:", LUGARES - len(cabines[-1]))
```

```saida
Cabine 1: Ana, Bia, Caio, Davi
Cabine 2: Eva, Fábio
Lugares vazios: 2
```

Com a fila vazia, `cabines[-1]` geraria `IndexError`. Se isso puder acontecer, `-len(fila) % LUGARES` calcula os lugares vazios sem consultar a lista.
:::
:::

:::exercicio basico 5. Passos em quilômetros
Escreva `passos.py`, que recebe uma quantidade de passos e as opções `--passada`, em centímetros, com padrão 70, e `--meta`, em quilômetros, sem padrão. Mostre a distância e, se houver meta, se ela foi atingida.

:::solucao
```python arquivo="passos.py" modulo="1"
"""Converte passos em quilômetros."""
import argparse


def em_km(passos: int, passada: float) -> float:
    return passos * passada / 100_000


def main(argumentos: list[str] | None = None) -> None:
    leitor = argparse.ArgumentParser(description=__doc__)
    leitor.add_argument("passos", type=int)
    leitor.add_argument("--passada", type=float, default=70, metavar="CM", help="padrão: %(default)s")
    leitor.add_argument("--meta", type=float, metavar="KM")
    opcoes = leitor.parse_args(argumentos)

    distancia = em_km(opcoes.passos, opcoes.passada)
    print(f"{distancia:.1f} km")
    if opcoes.meta is not None:
        print("Meta atingida." if distancia >= opcoes.meta else f"Faltam {opcoes.meta - distancia:.1f} km.")


if __name__ == "__main__":
    main()
```

```sessao
> python passos.py 8000
5.6 km

> python passos.py 8000 --passada 62.5 --meta 6
5.0 km
Faltam 1.0 km.
```

`is not None` é necessário. Com um simples `if opcoes.meta`, a meta 0 seria ignorada.
:::
:::

:::exercicio basico 6. Quais comandos funcionam?
`total.py` define uma função, `__main__.py` tem `from .total import somar`, e `principal.py` tem `from vendas.total import somar`. Diga o resultado de cada comando.

```texto
loja/
    principal.py
    vendas/
        __init__.py
        __main__.py
        total.py
```

1. Em `loja`: `python principal.py`
2. Em `loja`: `python vendas/__main__.py`
3. Em `loja`: `python -m vendas`
4. Em `loja`: `python -m vendas.total.py`
5. Em `vendas`: `python -m vendas`

:::solucao
1. Funciona. A busca começa em `loja`, e `vendas` está lá.
2. Falha: `attempted relative import with no known parent package`. O arquivo foi executado sem o pacote.
3. Funciona. É a forma certa.
4. Falha. Depois de `-m` vai um **nome**, e não um arquivo. A própria mensagem sugere retirar o `.py`.
5. Falha: `No module named vendas`. Dentro da pasta, ela mesma não está à vista.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 7. Pódio com empate
Recebendo um dicionário de nome para tempo, em segundos, devolva uma lista de `(posição, nomes)`, em que pessoas com o mesmo tempo dividem a posição e a seguinte é pulada: depois de dois segundos lugares vem o quarto. Teste com `{"Lia": 62, "Rui": 58, "Ana": 62, "Caio": 71}`.

:::solucao
```python
from itertools import groupby


def classificar(tempos: dict[str, int]) -> list[tuple[int, list[str]]]:
    """Agrupa os empatados. A posição conta quantas pessoas foram mais rápidas."""
    classificacao, posicao = [], 1
    for _, grupo in groupby(sorted(tempos, key=tempos.get), key=tempos.get):
        nomes = list(grupo)
        classificacao.append((posicao, nomes))
        posicao += len(nomes)
    return classificacao


for posicao, nomes in classificar({"Lia": 62, "Rui": 58, "Ana": 62, "Caio": 71}):
    print(f"{posicao}º {' e '.join(nomes)}")
```

```saida
1º Rui
2º Lia e Ana
4º Caio
```

A mesma chave ordena e agrupa. Se fossem diferentes, um empate apareceria em pedaços.
:::
:::

:::exercicio intermediario 8. Que versão agrada a todos?
Salve a função `atende`, do [capítulo de pip](09-pip-pypi.html#exercicios), em `versoes.py`. Em outro arquivo, escreva `melhor_versao(disponiveis, pedidos)`, em que `pedidos` é um dicionário de quem pede para a condição. Devolva a versão mais nova que atende a todos. Se não houver, lance `Conflito` com os pedidos que discordam.

:::solucao
```python arquivo="versoes.py" modulo="1"
"""Comparação de versões formadas por números e pontos."""
import operator

COMPARACOES = {
    ">=": operator.ge, "<=": operator.le, "==": operator.eq,
    "!=": operator.ne, ">": operator.gt, "<": operator.lt,
}


def partes(versao: str) -> tuple[int, ...]:
    """Converte '2.10.0' em (2, 10). Os zeros finais não contam."""
    numeros = [int(parte) for parte in versao.strip().split(".")]
    while numeros and numeros[-1] == 0:
        numeros.pop()
    return tuple(numeros)


def atende(versao: str, regra: str) -> bool:
    """Diz se a versão obedece a todas as condições, separadas por vírgula."""
    for condicao in regra.split(","):
        condicao = condicao.strip()
        sinal = next((s for s in COMPARACOES if condicao.startswith(s)), None)
        if sinal is None:
            raise ValueError(f"condição desconhecida: {condicao!r}")
        if not COMPARACOES[sinal](partes(versao), partes(condicao.removeprefix(sinal))):
            return False
    return True
```

```python arquivo="escolher.py"
from versoes import atende, partes


class Conflito(Exception):
    """Nenhuma versão atende a todos os pedidos."""


def melhor_versao(disponiveis: list[str], pedidos: dict[str, str]) -> str:
    """Devolve a versão mais nova aceita por todos. Gera Conflito."""
    boas = [versao for versao in disponiveis if all(atende(versao, regra) for regra in pedidos.values())]
    if not boas:
        raise Conflito("; ".join(f"{quem} pede {regra}" for quem, regra in pedidos.items()))
    return max(boas, key=partes)


existentes = ["1.9", "1.10", "2.0", "2.1"]
print(melhor_versao(existentes, {"grafico": "<2", "meu projeto": ">=1.5"}))
try:
    melhor_versao(existentes, {"grafico": "<2", "painel": ">=2"})
except Conflito as erro:
    print(erro)
```

```saida
1.10
grafico pede <2; painel pede >=2
```

`max(..., key=partes)` é indispensável: entre os textos, `"1.9"` seria maior que `"1.10"`.
:::
:::

:::exercicio intermediario 9. Configuração em camadas
Um jogo tem valores padrão, que podem ser trocados por um arquivo TOML, depois por variáveis de ambiente com o prefixo `JOGO_` e, por fim, por argumentos. Cada camada vence a anterior. Escreva:

- `do_ambiente(ambiente, padrao)`, que procura `JOGO_LARGURA`, `JOGO_IDIOMA` e assim por diante, e converte para o tipo do valor padrão;
- `juntar(padrao, *camadas)`, que ignora valores `None` e recusa nomes desconhecidos com `ValueError`.

:::solucao
```python
import tomllib
from collections.abc import Mapping

PADRAO = {"largura": 800, "altura": 600, "idioma": "pt"}


def do_ambiente(ambiente: Mapping[str, str], padrao: dict) -> dict:
    """Lê as variáveis JOGO_*, com o tipo do valor padrão."""
    return {
        nome: type(valor)(ambiente[f"JOGO_{nome.upper()}"])
        for nome, valor in padrao.items()
        if f"JOGO_{nome.upper()}" in ambiente
    }


def juntar(padrao: dict, *camadas: dict) -> dict:
    """Aplica as camadas em ordem. Gera ValueError para nomes desconhecidos."""
    resultado = dict(padrao)
    for camada in camadas:
        if desconhecidos := camada.keys() - padrao.keys():
            raise ValueError(f"opção desconhecida: {', '.join(sorted(desconhecidos))}")
        resultado |= {nome: valor for nome, valor in camada.items() if valor is not None}
    return resultado


arquivo = tomllib.loads('largura = 1024\nidioma = "es"')
ambiente = {"JOGO_IDIOMA": "en", "JOGO_ALTURA": "768", "PATH": "..."}
argumentos = {"largura": None, "altura": 900, "idioma": None}
print(juntar(PADRAO, arquivo, do_ambiente(ambiente, PADRAO), argumentos))
try:
    juntar(PADRAO, {"larguar": 10})
except ValueError as erro:
    print(erro)
```

```saida
{'largura': 1024, 'altura': 900, 'idioma': 'en'}
opção desconhecida: larguar
```

- Opções do `argparse` que não foram digitadas valem `None`, e por isso não podem vencer.
- A recusa de nomes desconhecidos transforma um erro de digitação silencioso em uma mensagem.
- `type(valor)(texto)` funciona para `int`, `float` e `str`, mas **não** para `bool`, pelo motivo visto no [capítulo 13](13-variaveis-de-ambiente.html#texto).
:::
:::

:::exercicio intermediario 10. Da gaveta ao armário
Este programa diz que plantas precisam de água. Transforme-o no pacote `horta`, executado com `python -m horta 2026-05-10`. A regra não pode conhecer o arquivo, e nada pode acontecer em um `import`.

```texto
# rega.py
import json, sys
from datetime import date, timedelta

plantas = json.load(open("plantas.json", encoding="utf-8"))
hoje = date.fromisoformat(sys.argv[1])
for p in plantas:
    proxima = date.fromisoformat(p["ultima"]) + timedelta(days=p["intervalo"])
    if proxima <= hoje:
        print("Regar", p["nome"], "- atraso de", (hoje - proxima).days, "dia(s)")
```

```json arquivo="plantas.json"
[
  {"nome": "alface", "ultima": "2026-05-08", "intervalo": 1},
  {"nome": "alecrim", "ultima": "2026-05-06", "intervalo": 7},
  {"nome": "tomate", "ultima": "2026-05-07", "intervalo": 3}
]
```

:::solucao
```python arquivo="horta/__init__.py" modulo="1"
"""Controle de rega."""
```

```python arquivo="horta/plantas.py" modulo="1"
"""A regra: quando cada planta precisa de água."""
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class Planta:
    nome: str
    ultima: date
    intervalo: int

    @property
    def proxima(self) -> date:
        return self.ultima + timedelta(days=self.intervalo)


def para_regar(plantas: list[Planta], hoje: date) -> list[Planta]:
    """Devolve as plantas com rega vencida, a começar pela mais atrasada."""
    return sorted((planta for planta in plantas if planta.proxima <= hoje), key=lambda planta: planta.proxima)
```

```python arquivo="horta/arquivo.py" modulo="1"
"""Lê as plantas de um arquivo JSON."""
import json
from datetime import date
from pathlib import Path

from .plantas import Planta


def ler(caminho: Path) -> list[Planta]:
    registros = json.loads(caminho.read_text(encoding="utf-8"))
    return [Planta(item["nome"], date.fromisoformat(item["ultima"]), item["intervalo"]) for item in registros]
```

```python arquivo="horta/__main__.py" modulo="1"
"""Mostra o que regar: python -m horta [DIA] [--arquivo CAMINHO]"""
import argparse
from datetime import date
from pathlib import Path

from .arquivo import ler
from .plantas import para_regar


def main() -> None:
    leitor = argparse.ArgumentParser(prog="horta")
    leitor.add_argument("dia", nargs="?", type=date.fromisoformat, default=date.today())
    leitor.add_argument("--arquivo", type=Path, default=Path("plantas.json"))
    opcoes = leitor.parse_args()
    for planta in para_regar(ler(opcoes.arquivo), opcoes.dia):
        print(f"Regar {planta.nome} - atraso de {(opcoes.dia - planta.proxima).days} dia(s)")


if __name__ == "__main__":
    main()
```

```sessao
> python -m horta 2026-05-10
Regar alface - atraso de 1 dia(s)
Regar tomate - atraso de 0 dia(s)
```

`date.fromisoformat` serve de `type` sem nenhuma adaptação: recebe um texto e gera `ValueError`. Com o dia opcional, o uso mais comum ficou mais curto: `python -m horta`.
:::
:::

:::exercicio intermediario 11. O que aconteceu aqui?
Para cada mensagem, diga a causa mais provável e a correção.

```texto
A. ModuleNotFoundError: No module named 'requests'
   (o pip diz "Requirement already satisfied")
B. AttributeError: module 'statistics' has no attribute 'mean'
   (consider renaming 'C:\estudos\statistics.py' since it has the same name
   as the standard library module named 'statistics' ...)
C. ImportError: attempted relative import with no known parent package
D. ModuleNotFoundError: No module named 'vendas.total.somar'; 'vendas.total' is not a package
E. AttributeError: module 'vendas' has no attribute 'total'
F. error: externally-managed-environment
```

:::solucao
| | Causa | Correção |
|---|---|---|
| A | O pacote está em outro Python | `python -m pip install requests`, com o ambiente do projeto ativado |
| B | Um arquivo seu esconde o da biblioteca padrão | Renomear `statistics.py` |
| C | Um arquivo de pacote foi executado pelo caminho | `python -m pacote.modulo`, a partir da raiz |
| D | `import vendas.total.somar` trata uma função como módulo | `from vendas.total import somar` |
| E | `import vendas` não carrega os módulos de dentro | `import vendas.total`, ou `from vendas import total` |
| F | O Python do sistema operacional não aceita instalações | Criar um ambiente virtual |
:::
:::

:::exercicio intermediario 12. Quantas linhas?
Escreva `linhas.py`, que recebe uma pasta e conta, em cada arquivo `.py`, as linhas de código, de comentário (que começam com `#`) e em branco. Mostre uma tabela, do arquivo com mais código para o que tem menos, e o total. Ignore `.venv`. A opção `--ext` muda a extensão.

```python arquivo="jogo/mapa.py" modulo="1"
# Mapa do jogo
LARGURA = 10

ALTURA = 8
SAIDA = (9, 7)
```

```python arquivo="jogo/telas/menu.py" modulo="1"
# Opções
OPCOES = ["jogar", "sair"]
```

:::solucao
```python arquivo="linhas.py" modulo="1"
"""Conta as linhas de código de uma pasta."""
import argparse
from collections import Counter
from pathlib import Path


def contar(texto: str) -> Counter[str]:
    """Classifica cada linha em código, comentário ou branco."""
    def tipo(linha: str) -> str:
        if not linha.strip():
            return "branco"
        return "comentário" if linha.lstrip().startswith("#") else "código"

    return Counter(tipo(linha) for linha in texto.splitlines())


def main(argumentos: list[str] | None = None) -> None:
    leitor = argparse.ArgumentParser(description=__doc__)
    leitor.add_argument("pasta", type=Path)
    leitor.add_argument("--ext", default=".py", help="extensão (padrão: %(default)s)")
    opcoes = leitor.parse_args(argumentos)

    contagens = {
        caminho.relative_to(opcoes.pasta).as_posix(): contar(caminho.read_text(encoding="utf-8"))
        for caminho in opcoes.pasta.rglob(f"*{opcoes.ext}")
        if ".venv" not in caminho.parts
    }
    em_ordem = sorted(contagens.items(), key=lambda par: (-par[1]["código"], par[0]))
    print(f"{'arquivo':<16}{'código':>8}{'coment.':>9}{'branco':>8}")
    for nome, contagem in [*em_ordem, ("total", sum(contagens.values(), Counter()))]:
        print(f"{nome:<16}{contagem['código']:>8}{contagem['comentário']:>9}{contagem['branco']:>8}")


if __name__ == "__main__":
    main()
```

```sessao
> python linhas.py jogo
arquivo           código  coment.  branco
mapa.py                3        1       1
telas/menu.py          1        1       0
total                  4        2       1
```

- Um `Counter` responde 0 para o que não contou. Por isso, `menu.py` não precisa de um caso especial.
- `sum` aceita um valor inicial. Com `Counter()`, soma contagens em vez de números.
- Docstrings entram como código. Distingui-las exigiria o módulo `ast`.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 13. Quem importa quem
Escreva `dependencias(pacote)`, que lê os arquivos de uma pasta e devolve um dicionário de módulo para o conjunto de módulos **do mesmo pacote** que ele importa, na forma `from .nome import ...`. Depois, com a classe `TopologicalSorter`, do módulo `graphlib`, mostre uma ordem em que cada módulo aparece depois dos que ele usa, ou o círculo, se houver.

:::solucao Travou? O que consultar
- `ast.ImportFrom` tem `level`, que vale 1 para um ponto, e `module`.
- `TopologicalSorter(dicionario).static_order()` produz a ordem. Com um círculo, gera `graphlib.CycleError`, e o caminho está em `erro.args[1]`.
:::

:::solucao
```python
import ast
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


def dependencias(pacote: Path) -> dict[str, set[str]]:
    """Mapeia cada módulo para os do mesmo pacote que ele importa."""
    return {
        caminho.stem: {
            no.module for no in ast.walk(ast.parse(caminho.read_text(encoding="utf-8")))
            if isinstance(no, ast.ImportFrom) and no.level == 1 and no.module
        }
        for caminho in sorted(pacote.glob("*.py"))
    }


def descrever(grafo: dict[str, set[str]]) -> str:
    try:
        return "ordem: " + ", ".join(TopologicalSorter(grafo).static_order())
    except CycleError as erro:
        return "círculo: " + " - ".join(erro.args[1])


pasta = Path("loja")
pasta.mkdir()
for nome, codigo in {
    "erros": "", "precos": "from .erros import Invalido", "cli": "from .precos import total\nimport sys",
}.items():
    (pasta / f"{nome}.py").write_text(codigo, encoding="utf-8")
print(descrever(dependencias(pasta)))

(pasta / "erros.py").write_text("from .cli import mostrar", encoding="utf-8")
print("círculo" in descrever(dependencias(pasta)))
```

```saida
ordem: erros, precos, cli
True
```

Essa é também a ordem em que vale a pena **escrever** os módulos, e a ordem em que o pip instala pacotes que dependem uns dos outros. A mesma ideia serve para receitas, obras e disciplinas com pré-requisitos.
:::
:::

:::exercicio desafiador 14. Fila do supermercado
Cada cliente tem o minuto de chegada e a duração do atendimento. Há uma fila única e vários caixas: quem está na frente vai para o primeiro que ficar livre. Escreva `simular(clientes, caixas)`, que devolve a espera média e o minuto em que tudo termina. Depois, descubra o menor número de caixas com espera média de até 3 minutos.

```texto
clientes = [(0, 8), (1, 5), (2, 9), (2, 3), (4, 7), (6, 4), (7, 6)]
```

:::solucao Travou? O raciocínio
Não simule minuto a minuto. Guarde em um heap o momento em que **cada caixa ficará livre**, todos começando em 0. Para cada cliente, na ordem de chegada, retire o menor. O atendimento começa nesse momento ou na chegada do cliente, o que for mais tarde. Devolva ao heap o novo momento em que o caixa ficará livre.
:::

:::solucao
```python
import heapq
import statistics
from itertools import count


def simular(clientes: list[tuple[int, int]], caixas: int) -> tuple[float, int]:
    """Devolve a espera média e o minuto em que o último cliente sai."""
    livres, esperas = [0] * caixas, []
    for chegada, duracao in sorted(clientes, key=lambda cliente: cliente[0]):
        inicio = max(chegada, heapq.heappop(livres))
        esperas.append(inicio - chegada)
        heapq.heappush(livres, inicio + duracao)
    return statistics.mean(esperas), max(livres)


clientes = [(0, 8), (1, 5), (2, 9), (2, 3), (4, 7), (6, 4), (7, 6)]
for caixas in (1, 2, 3):
    espera, fim = simular(clientes, caixas)
    print(f"{caixas} caixa(s): espera de {espera:.1f} min, fim no minuto {fim}")
print("bastam", next(caixas for caixas in count(1) if simular(clientes, caixas)[0] <= 3))
```

```saida
1 caixa(s): espera de 16.3 min, fim no minuto 42
2 caixa(s): espera de 5.3 min, fim no minuto 24
3 caixa(s): espera de 2.1 min, fim no minuto 17
bastam 3
```

- `[0] * caixas` já é um heap válido, porque todos os valores são iguais.
- A chave da ordenação usa só a chegada. Sem ela, entre dois clientes que chegaram juntos, o mais rápido passaria na frente.
- `next` com `count` procura o primeiro número que serve. A busca termina, porque com um caixa para cada cliente a espera é zero.
:::
:::

:::exercicio desafiador 15. Um pip em miniatura
Com o `versoes.py` do exercício 8, escreva `resolver(pedidos, indice)`, que escolhe uma versão de cada pacote, incluindo as dependências das dependências. Prefira sempre a mais nova. Se uma escolha levar a um conflito, **volte atrás** e tente a anterior. Sem saída, lance `SemSolucao`.

```texto
indice = {
    "site":    {"2.0": {"molde": ">=2"}, "1.0": {"molde": "<2"}},
    "grafico": {"1.0": {"molde": "<2"}},
    "molde":   {"2.1": {}, "1.9": {}, "1.10": {}},
}
pedidos = {"site": ">=1", "grafico": ">=1"}
```

:::solucao Travou? O raciocínio
Use [recursão](/modulos/04-funcoes/10-recursao.html). Os parâmetros são a lista do que falta resolver e o que já foi escolhido. Pegue o primeiro item da lista:

- se o pacote já foi escolhido, confira se a versão serve. Se servir, siga. Se não, lance `SemSolucao`;
- se não, tente cada versão que atenda, da mais nova para a mais antiga. Para cada uma, chame a função com as dependências dela acrescentadas à lista. Se a chamada lançar `SemSolucao`, passe para a próxima versão.

Nunca altere o dicionário de escolhidos. Crie outro, e voltar atrás não exigirá desfazer nada.
:::

:::solucao
```python arquivo="instalador.py"
from versoes import atende, partes

Indice = dict[str, dict[str, dict[str, str]]]


class SemSolucao(Exception):
    """Nenhuma combinação de versões atende a todos."""


def resolver(pedidos: dict[str, str], indice: Indice) -> dict[str, str]:
    """Escolhe as versões, preferindo as mais novas. Gera SemSolucao."""
    def tentar(pendentes: list[tuple[str, str]], escolhidos: dict[str, str]) -> dict[str, str]:
        if not pendentes:
            return escolhidos
        (nome, regra), *resto = pendentes
        if nome in escolhidos:
            if atende(escolhidos[nome], regra):
                return tentar(resto, escolhidos)
            raise SemSolucao(f"{nome} {escolhidos[nome]} não atende a {regra}")
        for versao in sorted(indice.get(nome, {}), key=partes, reverse=True):
            if atende(versao, regra):
                try:
                    return tentar([*resto, *indice[nome][versao].items()], {**escolhidos, nome: versao})
                except SemSolucao:
                    continue
        raise SemSolucao(f"nenhuma versão de {nome} serve")

    return tentar(list(pedidos.items()), {})


indice = {
    "site": {"2.0": {"molde": ">=2"}, "1.0": {"molde": "<2"}},
    "grafico": {"1.0": {"molde": "<2"}},
    "molde": {"2.1": {}, "1.9": {}, "1.10": {}},
}
print(resolver({"site": ">=1"}, indice))
print(resolver({"site": ">=1", "grafico": ">=1"}, indice))
try:
    resolver({"site": ">=2", "grafico": ">=1"}, indice)
except SemSolucao as erro:
    print(erro)
```

```saida
{'site': '2.0', 'molde': '2.1'}
{'site': '1.0', 'grafico': '1.0', 'molde': '1.10'}
nenhuma versão de site serve
```

- No segundo caso, `site 2.0` foi tentado primeiro. Ele exige `molde` 2, `grafico` recusa, e a função voltou até `site 1.0`. A técnica se chama **retrocesso** (*backtracking*) e resolve também sudokus e labirintos.
- `except SemSolucao: continue` não é um erro engolido: a falha de uma tentativa é esperada, e há outra a fazer.
- No pior caso, o número de combinações explode. É por isso que o pip às vezes demora, e que faixas de versão bem escolhidas ajudam.
:::
:::

:::exercicio desafiador 16. O sensor mentiroso
Um sensor de temperatura às vezes envia um valor absurdo. Escreva `anomalias(leituras, janela=5, tolerancia=3.0)`, que devolve `(posição, valor)` das leituras que se afastam mais que a tolerância da **mediana** das últimas leituras boas. Uma leitura estranha não entra na janela. Mas **três seguidas** indicam uma mudança real, como um aquecedor ligado: elas não são anomalias, e a janela recomeça com elas.

:::solucao Travou? Uma dica
Mantenha um `deque` com `maxlen` para as leituras boas e uma lista de suspeitas. Uma leitura normal confirma que as suspeitas eram anomalias. A terceira suspeita seguida absolve todas. Cuidado com as suspeitas que restarem no final.
:::

:::solucao
```python
import statistics
from collections import deque


def anomalias(leituras: list[float], janela: int = 5, tolerancia: float = 3.0) -> list[tuple[int, float]]:
    """Aponta leituras isoladas que fogem da mediana recente."""
    recentes: deque[float] = deque(maxlen=janela)
    achadas, suspeitas = [], []
    for posicao, valor in enumerate(leituras):
        if recentes and abs(valor - statistics.median(recentes)) > tolerancia:
            suspeitas.append((posicao, valor))
            if len(suspeitas) == 3:
                recentes = deque((valor for _, valor in suspeitas), maxlen=janela)
                suspeitas = []
        else:
            achadas += suspeitas
            suspeitas = []
            recentes.append(valor)
    return achadas + suspeitas


print(anomalias([20.1, 20.3, 35.0, 20.2, 20.4, -50.0, 99.0, 20.5]))
print(anomalias([20.1, 20.3, 26.0, 26.2, 26.1, 26.3, 20.0]))
print(anomalias([]))
```

```saida
[(2, 35.0), (5, -50.0), (6, 99.0)]
[(6, 20.0)]
[]
```

- A mediana resiste a um valor absurdo. Com a média, um único 99 estragaria as comparações seguintes.
- Há um ponto fraco conhecido: se a **primeira** leitura for absurda, ela vira a referência, e as três seguintes, corretas, é que a corrigem. Diga isso na documentação de uma função como esta.
:::
:::

:::exercicio desafiador 17. Convites personalizados
Crie o pacote `convites`, que lê uma planilha CSV e grava um arquivo de texto para cada linha, a partir de um modelo que acompanha o pacote. Use `string.Template`, em que `$nome` é trocado por um valor. Requisitos:

- `python -m convites lista.csv --saida prontos`, e `--simular`, que só mostra os nomes dos arquivos;
- o nome do arquivo vem do nome da pessoa, sem acentos nem espaços: `joao-avila.txt`;
- se faltar uma coluna, ou se duas pessoas gerarem o mesmo arquivo, **nada** é gravado, e o código de saída é 1.

```texto arquivo="lista.csv"
nome,mesa
João Ávila,4
Lia Prado,2
```

```texto arquivo="convites/modelo.txt"
Olá, $nome!
Seu lugar é na mesa $mesa.
```

:::solucao Travou? Uma dica por parte
- O modelo está ao lado do módulo: `Path(__file__).parent / "modelo.txt"`.
- `Template(texto).substitute(dados)` gera `KeyError` se faltar um campo. `erro.args[0]` é o nome dele.
- Monte **todos** os convites em um dicionário de nome de arquivo para texto. Só depois crie a pasta e grave.
:::

:::solucao
```python arquivo="convites/__init__.py" modulo="1"
"""Gera convites a partir de uma planilha."""
```

```python arquivo="convites/textos.py" modulo="1"
"""Monta os convites. Não grava nada."""
import re
import unicodedata
from pathlib import Path
from string import Template

_MODELO = Path(__file__).parent / "modelo.txt"


class ConviteInvalido(Exception):
    """A planilha não permite montar todos os convites."""


def nome_de_arquivo(nome: str) -> str:
    """Converte 'João Ávila' em 'joao-avila.txt'."""
    sem_acentos = unicodedata.normalize("NFD", nome).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sem_acentos.lower()).strip("-") + ".txt"


def montar(pessoas: list[dict[str, str]]) -> dict[str, str]:
    """Devolve o texto de cada arquivo. Gera ConviteInvalido."""
    modelo, convites = Template(_MODELO.read_text(encoding="utf-8")), {}
    for pessoa in pessoas:
        try:
            arquivo, texto = nome_de_arquivo(pessoa["nome"]), modelo.substitute(pessoa)
        except KeyError as erro:
            raise ConviteInvalido(f"falta a coluna {erro.args[0]}") from None
        if arquivo in convites:
            raise ConviteInvalido(f"mais de uma pessoa geraria {arquivo}")
        convites[arquivo] = texto
    return convites
```

```python arquivo="convites/__main__.py" modulo="1"
"""Interface: python -m convites PLANILHA --saida PASTA"""
import argparse
import csv
import sys
from pathlib import Path

from .textos import ConviteInvalido, montar


def main(argumentos: list[str] | None = None) -> int:
    leitor = argparse.ArgumentParser(prog="convites", description="Gera um convite para cada linha da planilha.")
    leitor.add_argument("planilha", type=Path)
    leitor.add_argument("--saida", type=Path, default=Path("convites-prontos"), metavar="PASTA")
    leitor.add_argument("--simular", action="store_true", help="mostra os nomes, sem gravar")
    opcoes = leitor.parse_args(argumentos)
    try:
        with open(opcoes.planilha, encoding="utf-8-sig", newline="") as arquivo:
            convites = montar(list(csv.DictReader(arquivo)))
        if not opcoes.simular:
            opcoes.saida.mkdir(parents=True, exist_ok=True)
            for nome, texto in convites.items():
                (opcoes.saida / nome).write_text(texto, encoding="utf-8")
    except (ConviteInvalido, OSError, UnicodeDecodeError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1
    print(*convites, sep="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```texto arquivo="repetida.csv"
nome,mesa
Lia Prado,2
LIA PRADO,5
```

```sessao
> python -m convites lista.csv --saida prontos
joao-avila.txt
lia-prado.txt

> python -c "print(open('prontos/joao-avila.txt', encoding='utf-8').read())"
Olá, João Ávila!
Seu lugar é na mesa 4.

> python -m convites repetida.csv
Erro: mais de uma pessoa geraria lia-prado.txt

> echo $LASTEXITCODE
1
```

Um nome escrito só com letras que o ASCII não conhece, como `李`, viraria `.txt`. Para uma lista internacional, acrescente o número da linha ao nome do arquivo.
:::
:::

:::exercicio desafiador 18. Revisão de código
Uma pessoa da equipe enviou este pacote para revisão. Ele deveria acrescentar um sócio com `python -m clube NOME` e recusar quando o clube estiver cheio. Encontre ao menos oito problemas, separe os que **impedem** o funcionamento dos que causarão dor mais tarde, e reescreva-o.

```texto
# clube/__init__.py
from .banco import *
from .painel import iniciar
iniciar()

# clube/banco.py
import os, json
from painel import mostrar
SENHA = os.environ.get("CLUBE_SENHA", "clube2026")
dados = json.load(open("socios.json"))

def salvar():
    json.dump(dados, open("socios.json", "w"))
    mostrar("salvo")

# clube/painel.py
import sys
from .banco import dados, salvar

def mostrar(x):
    print(x)

def iniciar():
    limite = os.environ["CLUBE_LIMITE"]
    if len(dados) < limite:
        dados.append(sys.argv[1])
        salvar()

# requirements.txt
json
```

:::solucao
**Impedem o funcionamento:**

1. `from painel import mostrar`, sem o ponto: o módulo não é encontrado.
2. Com o ponto, `banco` e `painel` se importariam em círculo.
3. Não há `__main__.py`, e `python -m clube` não tem o que executar.
4. `painel.py` usa `os` sem importar.
5. `limite` é um texto, e `<` entre `int` e `str` gera `TypeError`.
6. `json` no `requirements.txt`: é da biblioteca padrão, e o pip para por não encontrar esse pacote.
7. Na primeira vez, `socios.json` não existe, e o programa para.

**Causarão dor mais tarde:**

8. `iniciar()` no `__init__.py`: qualquer `import clube` altera os dados.
9. A leitura acontece no `import`, com o arquivo aberto, sem codificação definida e com um caminho que depende do terminal.
10. A senha tem um valor padrão no código. Além disso, ela não é usada.
11. Gravar com `open(..., "w")` direto pode deixar o arquivo pela metade.
12. Com o clube cheio, o programa não diz nada, e o código de saída é 0.
13. O módulo de dados mostra mensagens.

```python arquivo="clube/__init__.py" modulo="1"
"""Cadastro de sócios de um clube."""
```

```python arquivo="clube/socios.py" modulo="1"
"""A regra de admissão."""


class ClubeCheio(Exception):
    """O limite de sócios foi atingido."""


def admitir(socios: list[str], nome: str, limite: int) -> list[str]:
    """Devolve uma lista com o novo sócio. Gera ClubeCheio."""
    if len(socios) >= limite:
        raise ClubeCheio(f"o clube já tem {limite} sócio(s)")
    return [*socios, nome]
```

```python arquivo="clube/arquivo.py" modulo="1"
"""Lê e grava a lista de sócios."""
import json
from pathlib import Path


def ler(caminho: Path) -> list[str]:
    try:
        return json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []


def gravar(caminho: Path, socios: list[str]) -> None:
    temporario = caminho.with_name(caminho.name + ".tmp")
    temporario.write_text(json.dumps(socios, ensure_ascii=False, indent=2), encoding="utf-8")
    temporario.replace(caminho)
```

```python arquivo="clube/__main__.py" modulo="1"
"""Admite um sócio: python -m clube NOME"""
import argparse
import os
import sys
from pathlib import Path

from .arquivo import gravar, ler
from .socios import ClubeCheio, admitir


def main(argumentos: list[str] | None = None) -> int:
    leitor = argparse.ArgumentParser(prog="clube")
    leitor.add_argument("nome")
    leitor.add_argument("--arquivo", type=Path, default=Path("socios.json"))
    leitor.add_argument("--limite", type=int, default=os.environ.get("CLUBE_LIMITE", "100"))
    opcoes = leitor.parse_args(argumentos)
    try:
        gravar(opcoes.arquivo, admitir(ler(opcoes.arquivo), opcoes.nome, opcoes.limite))
    except (ClubeCheio, OSError, ValueError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1
    print(f"{opcoes.nome} agora é sócio.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```sessao
> $env:CLUBE_LIMITE = "1"
> python -m clube Lia
Lia agora é sócio.

> python -m clube Rui
Erro: o clube já tem 1 sócio(s)

> $env:CLUBE_LIMITE = "dez"
> python -m clube Rui
usage: clube [-h] [--arquivo ARQUIVO] [--limite LIMITE] nome
clube: error: argument --limite: invalid int value: 'dez'
```

- O `argparse` aplica `type` também ao valor padrão, quando ele é um texto. Assim, a variável de ambiente é validada sem código extra.
- Uma boa revisão explica a **consequência** de cada problema. "Falta `encoding`" convence menos do que "os acentos mudarão em outro computador".
- O `requirements.txt` correto é não ter um: o programa só usa a biblioteca padrão.
:::
:::

## O que você já deve saber {#autoavaliacao}

- Explicar o que acontece em um `import`, e por que ele só executa o módulo uma vez.
- Dividir um programa em módulos com uma frase para cada um, e sem importações em círculo.
- Criar um pacote, escolher entre import relativo e absoluto e executá-lo com `python -m`.
- Encontrar um módulo da biblioteca padrão e usá-lo a partir da documentação.
- Escolher entre `Counter`, `defaultdict`, `deque` e `heapq`.
- Escrever um programa com argumentos, ajuda, subcomandos e código de saída.
- Criar um ambiente virtual, instalar pacotes e registrar as dependências.
- Manter segredos e configurações fora do código.

Se a diferença entre executar um arquivo e executar um módulo ainda parecer confusa, releia o capítulo [4](04-pacotes.html#executar) antes do projeto.

## Conteúdos relacionados {#relacionados}

- [Projeto 5: Sistema de biblioteca](15-projeto-biblioteca.html), o próximo passo
- [Exercícios do módulo 7](/modulos/07-excecoes/10-exercicios.html), para revisar as exceções
- [Trilha de estudos](/trilha.html)


=== modulos/08-modulos-pacotes/15-projeto-biblioteca.html | Projeto 5: Sistema de biblioteca | Livros, leitores e empréstimos em um pacote com vários módulos, executado por comandos.
## Objetivo {#objetivo}

Construir o controle de empréstimos de uma biblioteca como um **pacote**: cada assunto em um módulo, importações em uma só direção e um único arquivo que conversa com a pessoa.

Os projetos anteriores cabiam em um arquivo e mostravam um menu. Este tem oito módulos e é usado por comandos, como as ferramentas de trabalho. O desafio deixa de ser só escrever as regras. Passa a ser também decidir onde cada uma mora.

**Você vai praticar:** [módulos](03-modulos-proprios.html), [pacotes](04-pacotes.html), [argumentos](08-linha-de-comando.html), [estrutura de projetos](12-estrutura-de-projetos.html), [variáveis de ambiente](13-variaveis-de-ambiente.html), [exceções próprias](/modulos/07-excecoes/06-excecoes-personalizadas.html), [dataclasses](/modulos/05-poo/18-dataclasses.html) e [JSON](/modulos/06-strings-datas-arquivos/11-json.html).

## Requisitos {#requisitos}

1. Um livro tem título, autor e uma quantidade de exemplares. Um leitor tem um nome. Os dois recebem um código automático.
2. Um empréstimo tem um prazo, contado a partir da retirada.
3. Um empréstimo é **recusado** se o leitor tiver um livro atrasado, se já estiver com o mesmo livro, se tiver atingido o limite ou se não houver exemplar na estante.
4. Cada motivo de recusa tem a própria exceção.
5. Na devolução, cada dia de atraso gera uma multa. Devolver no último dia do prazo não é atraso.
6. Prazo, limite, multa e local do arquivo podem ser mudados sem editar o código.
7. Os dados ficam em JSON. Um arquivo ilegível nunca é sobrescrito.
8. O programa é usado por comandos, com código de saída 0 quando dá certo e diferente de 0 quando não dá.

### Exemplo de uso {#exemplo-de-uso}

```sessao quando="pronto"
> $env:BIBLIOTECA_ARQUIVO = "dados.json"
> python -m biblioteca novo-livro "Vidas Secas" "Graciliano Ramos"
Livro 1 cadastrado: Vidas Secas.

> python -m biblioteca novo-livro "Dom Casmurro" "Machado de Assis" --exemplares 2
Livro 2 cadastrado: Dom Casmurro.

> python -m biblioteca novo-leitor "Lia Prado"
Leitor 1 cadastrado: Lia Prado.

> python -m biblioteca novo-leitor "Rui Lima"
Leitor 2 cadastrado: Rui Lima.

> python -m biblioteca emprestar 1 1 --data 2/3/2026
Vidas Secas emprestado. Devolver até 16/03/2026.

> python -m biblioteca emprestar 1 2 --data 3/3/2026
Erro: Vidas Secas não tem exemplar na estante, e o próximo prazo vence em 16/03/2026.

> python -m biblioteca livros machado
  2  Dom Casmurro, de Machado de Assis (2 de 2 na estante)

> python -m biblioteca atrasos --data 20/3/2026
Lia Prado: Vidas Secas, 4 dia(s)

> python -m biblioteca devolver 1 1 --data 20/3/2026
Vidas Secas devolvido com 4 dia(s) de atraso. Multa: R$ 2,00.
```

## Planejamento {#planejamento}

### Os módulos {#modulos}

```texto
sistema-biblioteca/
    biblioteca/
        __init__.py
        __main__.py
        erros.py
        modelos.py
        acervo.py
        armazenamento.py
        configuracao.py
        cli.py
    testes/
        teste_biblioteca.py
    conferencia.py
```

| Módulo | Responsabilidade | O que ele **não** sabe |
|---|---|---|
| `erros.py` | Dar nome a cada recusa | Quem vai mostrá-la |
| `modelos.py` | `Livro`, `Leitor`, `Emprestimo` e `Regras`, sempre válidos | Que existem outros objetos |
| `acervo.py` | As regras que envolvem vários objetos | Que há um arquivo e uma tela |
| `armazenamento.py` | Converter o acervo em JSON e de volta | Por que um empréstimo foi recusado |
| `configuracao.py` | Ler as variáveis de ambiente | Como os valores serão usados |
| `cli.py` | Argumentos, mensagens e código de saída | Como se calcula e como se grava |

<figure class="diagrama"><svg viewBox="0 0 700 222" role="img" aria-label="main importa cli. cli importa configuracao, armazenamento e acervo. armazenamento importa acervo. acervo, armazenamento e configuracao importam modelos, que importa erros. Nenhuma seta sobe">
<rect class="d-caixa" x="10" y="12" width="130" height="38" rx="6"/><text class="meio mono peq" x="75" y="35">__main__.py</text>
<rect class="d-azul" x="270" y="12" width="160" height="38" rx="6"/><text class="meio mono" x="350" y="36">cli.py</text>
<rect class="d-caixa" x="20" y="92" width="170" height="38" rx="6"/><text class="meio mono peq" x="105" y="115">configuracao.py</text>
<rect class="d-caixa" x="265" y="92" width="170" height="38" rx="6"/><text class="meio mono peq" x="350" y="115">armazenamento.py</text>
<rect class="d-aqui" x="510" y="92" width="170" height="38" rx="6"/><text class="meio mono peq" x="595" y="115">acervo.py</text>
<rect class="d-verde" x="180" y="172" width="150" height="38" rx="6"/><text class="meio mono peq" x="255" y="195">modelos.py</text>
<rect class="d-verde" x="440" y="172" width="150" height="38" rx="6"/><text class="meio mono peq" x="515" y="195">erros.py</text>
<path class="d-seta" d="M140 31H267"/><path class="d-seta" d="M290 50L130 90"/><path class="d-seta" d="M350 50V89"/><path class="d-seta" d="M410 50L570 90"/><path class="d-seta" d="M435 111H507"/>
<path class="d-seta" d="M120 130L215 170"/><path class="d-seta" d="M340 130L280 170"/><path class="d-seta" d="M570 130L320 171"/><path class="d-seta" d="M330 191H437"/>
</svg><figcaption>As importações só descem ou vão para o lado. cli, configuracao, armazenamento e acervo usam também erros.py, e essas setas foram omitidas. Construa de baixo para cima: cada módulo só depende dos que já estão prontos.</figcaption></figure>

### Decisões {#decisoes}

**O empréstimo guarda códigos, e não objetos.** `Emprestimo(livro=1, leitor=2, ...)` vai para o JSON sem tradução, e corrigir o título de um livro não exige procurar cópias dele. O custo é precisar consultar o acervo para mostrar o nome.

**"Atrasado" não é um campo.** Ninguém vira a chave à meia-noite. O atraso é calculado a partir do prazo e de uma data. Guardar o que pode ser calculado abre espaço para contradições.

**A multa é um campo.** Parece o contrário da decisão anterior, mas o valor depende da tarifa **do dia da devolução**. Se a biblioteca aumentar a multa amanhã, as antigas não podem mudar.

**A data de hoje é sempre recebida.** Nenhum módulo além de `cli.py` consulta o relógio. Assim, um teste pode avançar dez dias em uma linha.

**Livros e leitores não são excluídos.** Empréstimos antigos apontam para eles. Um sistema real os marcaria como inativos.

## Construção em etapas {#etapas}

Crie a pasta `sistema-biblioteca`, com a pasta `biblioteca` dentro. Abra o terminal na primeira e fique nela até o fim. O projeto não usa pacotes de terceiros, portanto o ambiente virtual é opcional.

As conferências ficam em `conferencia.py`, **fora** do pacote. Ao terminar uma etapa, acrescente a conferência dela ao final do arquivo e execute `python conferencia.py`. Se nada aparecer, tudo passou: [grave a versão com Git](/modulos/04-funcoes/15-projeto-cadastro.html#git) e siga. Tente cada etapa antes de abrir os blocos, e abra primeiro a dica.

### Etapa 1: erros e modelos {#etapa-1}

Crie `biblioteca/__init__.py`, só com a docstring e a versão, e dois módulos:

- `erros.py`, com a base `ErroDaBiblioteca` e uma exceção para cada situação dos requisitos. As quatro recusas de empréstimo descendem de `EmprestimoRecusado`. `SemExemplar` guarda a data prevista para o próximo exemplar.
- `modelos.py`, com quatro dataclasses imutáveis: `Regras`, `Livro`, `Leitor` e `Emprestimo`. As três últimas recusam dados sem sentido com `DadoInvalido`. `Emprestimo` tem a property `aberto` e o método `atraso(hoje)`.

:::solucao Travou? Uma dica por parte
- Quase todas as exceções só precisam da docstring. `SemExemplar` tem um `__init__`, que monta a mensagem e a entrega a `super().__init__`.
- As validações ficam em `__post_init__`.
- `devolucao` é `date | None`, com `None` enquanto o livro está com o leitor.
- `atraso`: subtraia o prazo da data de devolução ou, se não houver, de `hoje`. Um resultado negativo vira zero com `max`.
:::

:::solucao Ver uma solução para a etapa 1
```python arquivo="biblioteca/__init__.py" modulo="1"
"""Sistema de empréstimos de uma biblioteca."""

__version__ = "1.0.0"
```

```python arquivo="biblioteca/erros.py" modulo="1"
"""As recusas do sistema. Toda mensagem está pronta para ser mostrada a uma pessoa."""
from datetime import date


class ErroDaBiblioteca(Exception):
    """Base de todas. Permite tratar qualquer recusa com um só except."""


class DadoInvalido(ErroDaBiblioteca):
    """Um campo está vazio ou fora do permitido."""


class NaoEncontrado(ErroDaBiblioteca):
    """Não há livro ou leitor com o código informado."""


class EmprestimoInexistente(ErroDaBiblioteca):
    """O leitor não está com o livro que tenta devolver."""


class EmprestimoRecusado(ErroDaBiblioteca):
    """Uma regra impede o empréstimo. As subclasses dizem qual."""


class LeitorComAtraso(EmprestimoRecusado):
    """O leitor precisa devolver um livro atrasado antes."""


class LimiteAtingido(EmprestimoRecusado):
    """O leitor já está com o máximo de livros."""


class LivroRepetido(EmprestimoRecusado):
    """O leitor já está com um exemplar do mesmo livro."""


class SemExemplar(EmprestimoRecusado):
    """Todos os exemplares estão emprestados. Guarda a previsão do próximo."""

    def __init__(self, titulo: str, previsao: date) -> None:
        super().__init__(f"{titulo} não tem exemplar na estante, e o próximo prazo vence em {previsao:%d/%m/%Y}")
        self.previsao = previsao


class ArquivoInvalido(ErroDaBiblioteca):
    """O arquivo existe, mas não contém um acervo."""


class ConfiguracaoInvalida(ErroDaBiblioteca):
    """Uma variável de ambiente tem um valor que não serve."""
```

```python arquivo="biblioteca/modelos.py" modulo="1"
"""O que a biblioteca registra: livros, leitores e empréstimos."""
from dataclasses import dataclass
from datetime import date

from .erros import DadoInvalido


@dataclass(frozen=True)
class Regras:
    """O que cada biblioteca pode decidir. A multa é em centavos por dia."""
    prazo_dias: int = 14
    limite: int = 3
    multa_diaria: int = 50


@dataclass(frozen=True)
class Livro:
    codigo: int
    titulo: str
    autor: str
    exemplares: int = 1

    def __post_init__(self) -> None:
        if not self.titulo.strip() or not self.autor.strip():
            raise DadoInvalido("o livro precisa de título e autor")
        if self.exemplares < 1:
            raise DadoInvalido("o livro precisa de ao menos um exemplar")


@dataclass(frozen=True)
class Leitor:
    codigo: int
    nome: str

    def __post_init__(self) -> None:
        if not self.nome.strip():
            raise DadoInvalido("o leitor precisa de um nome")


@dataclass(frozen=True)
class Emprestimo:
    """Liga um livro a um leitor pelos códigos. A multa é definida na devolução."""
    livro: int
    leitor: int
    retirada: date
    prazo: date
    devolucao: date | None = None
    multa: int = 0

    def __post_init__(self) -> None:
        if self.devolucao is not None and self.devolucao < self.retirada:
            raise DadoInvalido(f"a devolução não pode ser anterior à retirada, em {self.retirada:%d/%m/%Y}")

    @property
    def aberto(self) -> bool:
        return self.devolucao is None

    def atraso(self, hoje: date) -> int:
        """Conta os dias de atraso até hoje ou, se o livro já voltou, até a devolução."""
        return max(0, ((self.devolucao or hoje) - self.prazo).days)
```
:::

```python arquivo="conferencia.py"
from datetime import date, timedelta

from biblioteca.erros import DadoInvalido, EmprestimoRecusado, ErroDaBiblioteca, SemExemplar
from biblioteca.modelos import Emprestimo, Leitor, Livro, Regras


def recusa(acao, excecao) -> bool:
    """Executa a ação e informa se ela gerou exatamente essa exceção."""
    try:
        acao()
    except ErroDaBiblioteca as erro:
        return type(erro) is excecao
    return False


assert recusa(lambda: Livro(1, " ", "Autor"), DadoInvalido)
assert recusa(lambda: Livro(1, "Título", "Autor", exemplares=0), DadoInvalido)
assert recusa(lambda: Leitor(1, ""), DadoInvalido)

retirada, prazo = date(2026, 3, 2), date(2026, 3, 16)
aberto = Emprestimo(1, 1, retirada, prazo)
assert aberto.aberto and aberto.atraso(prazo) == 0
assert aberto.atraso(date(2026, 3, 20)) == 4
devolvido = Emprestimo(1, 1, retirada, prazo, devolucao=date(2026, 3, 18))
assert not devolvido.aberto and devolvido.atraso(date(2030, 1, 1)) == 2
assert recusa(lambda: Emprestimo(1, 1, retirada, prazo, devolucao=date(2026, 3, 1)), DadoInvalido)
assert issubclass(SemExemplar, EmprestimoRecusado) and SemExemplar("X", prazo).previsao == prazo
```

- Os imports dentro do pacote são relativos: `from .erros import DadoInvalido`. Executar `python biblioteca/modelos.py` daria o [erro do capítulo 4](04-pacotes.html#sem-pacote). Por isso, quem executa é a conferência, do lado de fora.
- Para um livro já devolvido, o atraso não cresce mais: a data da devolução substitui `hoje`.
- `Regras` tem valores padrão. Ela reúne o que cada biblioteca decide, e quem calcula recebe um objeto só, em vez de três números soltos.

### Etapa 2: o acervo {#etapa-2}

Em `acervo.py`, escreva a função `simplificar`, do projeto 4, e a classe `Acervo`. Ela recebe as regras e, opcionalmente, livros, leitores e empréstimos já existentes. Nesta etapa, faça:

- `incluir_livro(titulo, autor, exemplares=1)` e `incluir_leitor(nome)`, que criam o código, guardam e devolvem o objeto;
- `livro(codigo)` e `leitor(codigo)`, que devolvem o objeto ou geram `NaoEncontrado`;
- `buscar(texto="")`, que procura no título e no autor;
- as properties `leitores` e `emprestimos`, que devolvem **cópias** das listas.

:::solucao Travou? Uma dica por parte
- Guarde livros e leitores em dicionários de código para objeto. Os empréstimos ficam em uma lista.
- Como nada é excluído, o próximo código é o tamanho do dicionário mais 1.
- `Livro` já valida os dados. Crie o objeto **antes** de guardá-lo, e um dado inválido não deixará rastro.
- Qualquer texto contém o texto vazio. Por isso, `buscar()` devolve todos sem nenhum `if`.
:::

:::solucao Ver uma solução para a etapa 2
```python arquivo="biblioteca/acervo.py" modulo="1"
"""As regras da biblioteca. Este módulo não grava arquivos nem mostra mensagens."""
import unicodedata
from collections.abc import Iterable

from .erros import NaoEncontrado
from .modelos import Emprestimo, Leitor, Livro, Regras


def simplificar(texto: str) -> str:
    """Devolve o texto sem acentos e sem diferença de maiúsculas, para comparar."""
    separado = unicodedata.normalize("NFD", " ".join(texto.casefold().split()))
    return "".join(c for c in separado if not unicodedata.combining(c))


class Acervo:
    """Reúne livros, leitores e empréstimos, e só aceita mudanças que respeitem as regras."""

    def __init__(
        self,
        regras: Regras,
        livros: Iterable[Livro] = (),
        leitores: Iterable[Leitor] = (),
        emprestimos: Iterable[Emprestimo] = (),
    ) -> None:
        self.regras = regras
        self._livros = {livro.codigo: livro for livro in livros}
        self._leitores = {leitor.codigo: leitor for leitor in leitores}
        self._emprestimos = list(emprestimos)

    @property
    def leitores(self) -> list[Leitor]:
        return list(self._leitores.values())

    @property
    def emprestimos(self) -> list[Emprestimo]:
        return list(self._emprestimos)

    def incluir_livro(self, titulo: str, autor: str, exemplares: int = 1) -> Livro:
        livro = Livro(len(self._livros) + 1, titulo, autor, exemplares)
        self._livros[livro.codigo] = livro
        return livro

    def incluir_leitor(self, nome: str) -> Leitor:
        leitor = Leitor(len(self._leitores) + 1, nome)
        self._leitores[leitor.codigo] = leitor
        return leitor

    def livro(self, codigo: int) -> Livro:
        """Devolve o livro. Gera NaoEncontrado."""
        if codigo not in self._livros:
            raise NaoEncontrado(f"não há livro com o código {codigo}")
        return self._livros[codigo]

    def leitor(self, codigo: int) -> Leitor:
        """Devolve o leitor. Gera NaoEncontrado."""
        if codigo not in self._leitores:
            raise NaoEncontrado(f"não há leitor com o código {codigo}")
        return self._leitores[codigo]

    def buscar(self, texto: str = "") -> list[Livro]:
        """Procura no título e no autor, sem diferenciar acentos. Um texto vazio traz todos."""
        procurado = simplificar(texto)
        return [
            livro for livro in self._livros.values()
            if procurado in simplificar(livro.titulo) or procurado in simplificar(livro.autor)
        ]
```
:::

```python arquivo="conferencia.py"
from biblioteca.acervo import Acervo
from biblioteca.erros import NaoEncontrado

acervo = Acervo(Regras(prazo_dias=7, limite=2, multa_diaria=50))
assert acervo.incluir_livro("Vidas Secas", "Graciliano Ramos").codigo == 1
assert acervo.incluir_livro("Dom Casmurro", "Machado de Assis", 3).codigo == 2
assert acervo.incluir_livro("Capitães da Areia", "Jorge Amado").codigo == 3
assert recusa(lambda: acervo.incluir_livro("", "Alguém"), DadoInvalido)
assert [livro.codigo for livro in acervo.buscar()] == [1, 2, 3]
assert [livro.codigo for livro in acervo.buscar("CAPITAES")] == [3]
assert [livro.codigo for livro in acervo.buscar("machado")] == [2]
for nome in ("Lia", "Rui", "Ana"):
    acervo.incluir_leitor(nome)
assert acervo.leitor(2).nome == "Rui"
assert recusa(lambda: acervo.livro(9), NaoEncontrado) and recusa(lambda: acervo.leitor(0), NaoEncontrado)
acervo.leitores.clear()
assert len(acervo.leitores) == 3
```

A última verificação tenta esvaziar a lista por fora. Como a property devolve uma cópia, o acervo não é afetado.

### Etapa 3: emprestar {#etapa-3}

Acrescente à classe:

- `abertos(leitor=None)`, com os empréstimos não devolvidos, de um leitor ou de todos, em ordem de prazo;
- `disponiveis(livro)`, com a quantidade de exemplares na estante;
- `emprestar(livro, leitor, hoje)`, que aplica as regras nesta ordem:

<figure class="diagrama"><svg viewBox="0 0 700 176" role="img" aria-label="As verificações acontecem em sequência: livro e leitor existem, leitor sem atraso, livro não repetido, limite não atingido, exemplar na estante. Cada uma que falha gera a própria exceção. Se todas passam, o empréstimo é registrado">
<rect class="d-caixa" x="6" y="20" width="106" height="50" rx="6"/><text class="meio peq" x="59" y="42">livro e leitor</text><text class="meio peq" x="59" y="58">existem?</text>
<rect class="d-caixa" x="140" y="20" width="106" height="50" rx="6"/><text class="meio peq" x="193" y="42">leitor sem</text><text class="meio peq" x="193" y="58">atraso?</text>
<rect class="d-caixa" x="274" y="20" width="106" height="50" rx="6"/><text class="meio peq" x="327" y="42">ainda não tem</text><text class="meio peq" x="327" y="58">este livro?</text>
<rect class="d-caixa" x="408" y="20" width="106" height="50" rx="6"/><text class="meio peq" x="461" y="42">abaixo do</text><text class="meio peq" x="461" y="58">limite?</text>
<rect class="d-caixa" x="542" y="20" width="106" height="50" rx="6"/><text class="meio peq" x="595" y="42">há exemplar</text><text class="meio peq" x="595" y="58">na estante?</text>
<path class="d-seta" d="M112 45H137"/><path class="d-seta" d="M246 45H271"/><path class="d-seta" d="M380 45H405"/><path class="d-seta" d="M514 45H539"/><path class="d-seta" d="M648 45H690"/><text class="meio peq" x="668" y="36">ok</text>
<path class="d-seta" d="M59 70V107"/><path class="d-seta" d="M193 70V107"/><path class="d-seta" d="M327 70V107"/><path class="d-seta" d="M461 70V107"/><path class="d-seta" d="M595 70V107"/>
<rect class="d-verm" x="2" y="110" width="114" height="30" rx="5"/><text class="meio mono peq" x="59" y="129">NaoEncontrado</text>
<rect class="d-verm" x="131" y="110" width="124" height="30" rx="5"/><text class="meio mono peq" x="193" y="129">LeitorComAtraso</text>
<rect class="d-verm" x="270" y="110" width="114" height="30" rx="5"/><text class="meio mono peq" x="327" y="129">LivroRepetido</text>
<rect class="d-verm" x="401" y="110" width="120" height="30" rx="5"/><text class="meio mono peq" x="461" y="129">LimiteAtingido</text>
<rect class="d-verm" x="540" y="110" width="110" height="30" rx="5"/><text class="meio mono peq" x="595" y="129">SemExemplar</text>
<text class="meio peq" x="327" y="164">Nenhuma dessas saídas altera o acervo.</text>
</svg><figcaption>Primeiro tudo é verificado. Só depois da última pergunta o empréstimo entra na lista.</figcaption></figure>

:::solucao Travou? Uma dica por parte
- `abertos`: `leitor in (None, item.leitor)` é verdadeiro quando não se pediu um leitor ou quando é o pedido.
- `disponiveis`: o total de exemplares menos a quantidade de empréstimos abertos daquele livro. Não crie um contador. Ele precisaria ser corrigido em vários lugares.
- `emprestar`: comece por `self.livro(livro)` e `self.leitor(leitor)`, que já geram `NaoEncontrado`. Guarde os empréstimos abertos do leitor em uma variável, porque três regras dependem dela.
:::

:::solucao Ver uma solução para a etapa 3
Troque o import de `.erros`, acrescente o de `datetime` e inclua os três métodos no final da classe:

```python arquivo="biblioteca/acervo.py" modulo="altera"
from datetime import date, timedelta
from .erros import LeitorComAtraso, LimiteAtingido, LivroRepetido, NaoEncontrado, SemExemplar


class Acervo:
    def abertos(self, leitor: int | None = None) -> list[Emprestimo]:
        """Devolve os empréstimos não devolvidos, de um leitor ou de todos, a começar pelo prazo mais antigo."""
        return sorted(
            (item for item in self._emprestimos if item.aberto and leitor in (None, item.leitor)),
            key=lambda item: item.prazo,
        )

    def disponiveis(self, livro: int) -> int:
        """Conta os exemplares que estão na estante."""
        return self.livro(livro).exemplares - sum(item.livro == livro for item in self.abertos())

    def emprestar(self, livro: int, leitor: int, hoje: date) -> Emprestimo:
        """Registra um empréstimo. Gera NaoEncontrado ou uma subclasse de EmprestimoRecusado."""
        titulo, nome = self.livro(livro).titulo, self.leitor(leitor).nome
        com_o_leitor = self.abertos(leitor)
        if any(item.atraso(hoje) for item in com_o_leitor):
            raise LeitorComAtraso(f"{nome} tem livro atrasado")
        if any(item.livro == livro for item in com_o_leitor):
            raise LivroRepetido(f"{nome} já está com um exemplar de {titulo}")
        if len(com_o_leitor) >= self.regras.limite:
            raise LimiteAtingido(f"{nome} já atingiu o limite de {self.regras.limite} livro(s)")
        if self.disponiveis(livro) <= 0:
            previsao = min(item.prazo for item in self.abertos() if item.livro == livro)
            raise SemExemplar(titulo, previsao)
        novo = Emprestimo(livro, leitor, hoje, hoje + timedelta(days=self.regras.prazo_dias))
        self._emprestimos.append(novo)
        return novo
```
:::

```python arquivo="conferencia.py"
from biblioteca.erros import LeitorComAtraso, LimiteAtingido, LivroRepetido

hoje = date(2026, 3, 2)
assert acervo.emprestar(1, 1, hoje).prazo == date(2026, 3, 9)
assert acervo.disponiveis(1) == 0 and acervo.disponiveis(2) == 3
assert recusa(lambda: acervo.emprestar(1, 2, hoje), SemExemplar)
assert recusa(lambda: acervo.emprestar(1, 1, hoje), LivroRepetido)
acervo.emprestar(2, 1, hoje + timedelta(days=1))
assert recusa(lambda: acervo.emprestar(3, 1, hoje), LimiteAtingido)
assert recusa(lambda: acervo.emprestar(3, 1, date(2026, 3, 10)), LeitorComAtraso)
assert recusa(lambda: acervo.emprestar(9, 1, hoje), NaoEncontrado)
assert recusa(lambda: acervo.emprestar(1, 9, hoje), NaoEncontrado)
assert [item.livro for item in acervo.abertos(1)] == [1, 2] and acervo.abertos(2) == []
assert len(acervo.emprestimos) == 2
```

- A última linha é a mais importante. Depois de seis recusas, o acervo continua com dois empréstimos.
- A ordem das perguntas define a mensagem. Quem tem um livro atrasado e também atingiu o limite precisa ouvir primeiro sobre o atraso, que é o que deve resolver.

### Etapa 4: devolver {#etapa-4}

Acrescente `devolver(livro, leitor, hoje)`, que encerra o empréstimo, registra a multa e devolve o registro atualizado, e `atrasados(hoje)`.

:::solucao Travou? Uma dica
`Emprestimo` é imutável. Crie outro com `replace`, do módulo `dataclasses`, e coloque-o no lugar do antigo na lista. Para isso, percorra com `enumerate`. `replace` executa `__post_init__` de novo e recusa uma devolução anterior à retirada.
:::

:::solucao Ver uma solução para a etapa 4
```python arquivo="biblioteca/acervo.py" modulo="altera"
from dataclasses import replace
from .erros import EmprestimoInexistente, LeitorComAtraso, LimiteAtingido, LivroRepetido, NaoEncontrado, SemExemplar


class Acervo:
    def devolver(self, livro: int, leitor: int, hoje: date) -> Emprestimo:
        """Encerra o empréstimo e fixa a multa. Gera NaoEncontrado, EmprestimoInexistente ou DadoInvalido."""
        titulo, nome = self.livro(livro).titulo, self.leitor(leitor).nome
        for posicao, item in enumerate(self._emprestimos):
            if item.aberto and item.livro == livro and item.leitor == leitor:
                multa = item.atraso(hoje) * self.regras.multa_diaria
                self._emprestimos[posicao] = replace(item, devolucao=hoje, multa=multa)
                return self._emprestimos[posicao]
        raise EmprestimoInexistente(f"{nome} não está com {titulo}")

    def atrasados(self, hoje: date) -> list[Emprestimo]:
        """Devolve os empréstimos abertos com prazo vencido."""
        return [item for item in self.abertos() if item.atraso(hoje)]
```
:::

```python arquivo="conferencia.py"
from biblioteca.erros import EmprestimoInexistente

assert recusa(lambda: acervo.devolver(3, 1, hoje), EmprestimoInexistente)
assert recusa(lambda: acervo.devolver(1, 1, date(2026, 3, 1)), DadoInvalido)
assert acervo.atrasados(date(2026, 3, 9)) == []
assert [item.livro for item in acervo.atrasados(date(2026, 3, 10))] == [1]
assert acervo.devolver(1, 1, date(2026, 3, 9)).multa == 0
assert acervo.devolver(2, 1, date(2026, 3, 13)).multa == 150
assert recusa(lambda: acervo.devolver(1, 1, hoje), EmprestimoInexistente)
assert acervo.disponiveis(1) == 1 and len(acervo.emprestimos) == 2
```

O livro 1 venceu no dia 9 e foi devolvido no dia 9, sem multa. O livro 2 venceu no dia 10 e voltou no dia 13: três dias, a 50 centavos cada. Os testes dos limites encontram os erros de "um dia a mais".

### Etapa 5: gravar e recuperar {#etapa-5}

Em `armazenamento.py`, escreva `salvar(acervo, caminho)`, que usa um arquivo temporário, como no projeto 4, e `carregar(caminho, regras)`. Sem o arquivo, `carregar` devolve um acervo vazio. Com um conteúdo que não serve, por qualquer motivo, gera `ArquivoInvalido`.

:::solucao Travou? Uma dica por parte
- `dataclasses.asdict` converte cada objeto. As datas são o único tipo que o JSON recusa: o parâmetro `default` de `json.dumps` recebe a função que as converte, `date.isoformat`.
- Separe a leitura do arquivo, que pode não existir, da montagem dos objetos, que pode encontrar dados errados.
- Uma função que receba o registro e os tipos esperados, como `_conferir(item, codigo=int, nome=str)`, serve para livros, leitores e empréstimos.
- Empréstimos podem apontar para um livro que não existe. `acervo.livro(codigo)` já sabe reclamar disso.
:::

:::solucao Ver uma solução para a etapa 5
```python arquivo="biblioteca/armazenamento.py" modulo="1"
"""Grava o acervo em JSON e o reconstrói, com validação."""
import json
from dataclasses import asdict
from datetime import date
from pathlib import Path
from typing import Any

from .acervo import Acervo
from .erros import ArquivoInvalido, ErroDaBiblioteca
from .modelos import Emprestimo, Leitor, Livro, Regras

VERSAO = 1


def salvar(acervo: Acervo, caminho: Path) -> None:
    """Grava tudo em um arquivo temporário e só então troca o definitivo."""
    dados = {
        "versao": VERSAO,
        "livros": [asdict(livro) for livro in acervo.buscar()],
        "leitores": [asdict(leitor) for leitor in acervo.leitores],
        "emprestimos": [asdict(item) for item in acervo.emprestimos],
    }
    temporario = caminho.with_name(caminho.name + ".tmp")
    temporario.write_text(json.dumps(dados, ensure_ascii=False, indent=2, default=date.isoformat), encoding="utf-8")
    temporario.replace(caminho)


def carregar(caminho: Path, regras: Regras) -> Acervo:
    """Lê o acervo. Sem o arquivo, devolve um vazio. Gera ArquivoInvalido se o conteúdo não servir."""
    try:
        return _montar(json.loads(caminho.read_text(encoding="utf-8")), regras)
    except FileNotFoundError:
        return Acervo(regras)
    except (KeyError, TypeError, ValueError, ErroDaBiblioteca) as erro:
        raise ArquivoInvalido(f"{caminho} não contém um acervo válido ({type(erro).__name__}: {erro})") from erro


def _montar(dados: dict[str, Any], regras: Regras) -> Acervo:
    if dados["versao"] != VERSAO:
        raise ValueError(f"versão {dados['versao']!r} desconhecida")
    livros = [Livro(**_conferir(item, codigo=int, titulo=str, autor=str, exemplares=int)) for item in dados["livros"]]
    leitores = [Leitor(**_conferir(item, codigo=int, nome=str)) for item in dados["leitores"]]
    emprestimos = [_ler_emprestimo(item) for item in dados["emprestimos"]]
    for registros in (livros, leitores):
        if [item.codigo for item in registros] != list(range(1, len(registros) + 1)):
            raise ValueError("os códigos não estão em sequência")
    acervo = Acervo(regras, livros, leitores, emprestimos)
    for item in emprestimos:
        acervo.livro(item.livro)
        acervo.leitor(item.leitor)
    return acervo


def _conferir(item: dict[str, Any], **tipos: type) -> dict[str, Any]:
    """Confere se o registro tem exatamente os campos e os tipos esperados."""
    certo = isinstance(item, dict) and item.keys() == tipos.keys()
    if not certo or any(type(item[nome]) is not tipo for nome, tipo in tipos.items()):
        raise ValueError(f"registro inesperado: {item}")
    return item


def _ler_emprestimo(item: dict[str, Any]) -> Emprestimo:
    devolucao = item["devolucao"]
    tipos = {"livro": int, "leitor": int, "retirada": str, "prazo": str, "devolucao": str, "multa": int}
    _conferir({**item, "devolucao": devolucao or ""}, **tipos)
    return Emprestimo(
        item["livro"],
        item["leitor"],
        date.fromisoformat(item["retirada"]),
        date.fromisoformat(item["prazo"]),
        None if devolucao is None else date.fromisoformat(devolucao),
        item["multa"],
    )
```
:::

```python arquivo="conferencia.py"
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from biblioteca.armazenamento import carregar, salvar
from biblioteca.erros import ArquivoInvalido

with TemporaryDirectory() as pasta:
    caminho = Path(pasta) / "dados.json"
    assert carregar(caminho, Regras()).buscar() == []
    salvar(acervo, caminho)
    lido = carregar(caminho, acervo.regras)
    assert lido.buscar() == acervo.buscar() and lido.emprestimos == acervo.emprestimos

    certo = json.loads(caminho.read_text(encoding="utf-8"))
    for estragado in ({}, [], {**certo, "versao": 9}, {**certo, "livros": []}, {**certo, "leitores": ["Lia"]}):
        caminho.write_text(json.dumps(estragado), encoding="utf-8")
        assert recusa(lambda: carregar(caminho, Regras()), ArquivoInvalido), estragado
    caminho.write_text("{", encoding="utf-8")
    assert recusa(lambda: carregar(caminho, Regras()), ArquivoInvalido)
```

- As dataclasses são comparadas campo por campo. Por isso, a ida e a volta cabem em uma linha.
- `carregar` transforma quatro tipos de falha em um só, com `raise ... from erro`. Quem chama só precisa saber que o arquivo não serve, e a causa fica guardada para quem investigar.
- `except FileNotFoundError` vem separado. Um arquivo ausente é normal no primeiro uso. Um arquivo estragado nunca é.

### Etapa 6: configuração {#etapa-6}

Em `configuracao.py`, crie a dataclass `Configuracao`, com o caminho do arquivo e as `Regras`, e o método de classe `do_ambiente(ambiente=os.environ)`:

| Variável | Padrão | Aceita |
|---|---|---|
| `BIBLIOTECA_ARQUIVO` | `biblioteca.json`, na pasta da pessoa | Um caminho |
| `BIBLIOTECA_PRAZO` | 14 | 1 a 9999 |
| `BIBLIOTECA_LIMITE` | 3 | 1 a 9999 |
| `BIBLIOTECA_MULTA` | 50 | 0 a 9999, em centavos |

:::solucao Travou? Uma dica
Três variáveis seguem o mesmo roteiro: vazia usa o padrão, fora da faixa gera `ConfiguracaoInvalida`. Escreva uma função que receba o nome, o padrão e o mínimo. Os padrões já estão em `Regras()`. Não os repita.
:::

:::solucao Ver uma solução para a etapa 6
```python arquivo="biblioteca/configuracao.py" modulo="1"
"""Lê das variáveis de ambiente o que muda de uma biblioteca para outra."""
import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Self

from .erros import ConfiguracaoInvalida
from .modelos import Regras


@dataclass(frozen=True)
class Configuracao:
    arquivo: Path
    regras: Regras

    @classmethod
    def do_ambiente(cls, ambiente: Mapping[str, str] = os.environ) -> Self:
        """Lê as variáveis BIBLIOTECA_*. Gera ConfiguracaoInvalida."""
        padrao = Regras()
        return cls(
            Path(ambiente.get("BIBLIOTECA_ARQUIVO") or Path.home() / "biblioteca.json"),
            Regras(
                _inteiro(ambiente, "BIBLIOTECA_PRAZO", padrao.prazo_dias, minimo=1),
                _inteiro(ambiente, "BIBLIOTECA_LIMITE", padrao.limite, minimo=1),
                _inteiro(ambiente, "BIBLIOTECA_MULTA", padrao.multa_diaria, minimo=0),
            ),
        )


def _inteiro(ambiente: Mapping[str, str], nome: str, padrao: int, minimo: int) -> int:
    texto = ambiente.get(nome, "")
    if not texto:
        return padrao
    if not texto.isdecimal() or not minimo <= int(texto) <= 9999:
        raise ConfiguracaoInvalida(f"{nome} deve ser um inteiro de {minimo} a 9999, e não {texto!r}")
    return int(texto)
```
:::

```python arquivo="conferencia.py"
from biblioteca.configuracao import Configuracao
from biblioteca.erros import ConfiguracaoInvalida

assert Configuracao.do_ambiente({}).regras == Regras()
lida = Configuracao.do_ambiente({"BIBLIOTECA_MULTA": "0", "BIBLIOTECA_ARQUIVO": "x.json"})
assert lida.regras.multa_diaria == 0 and lida.arquivo == Path("x.json")
for nome, valor in (("PRAZO", "0"), ("LIMITE", "muitos"), ("MULTA", "-1"), ("PRAZO", "99999")):
    assert recusa(lambda: Configuracao.do_ambiente({f"BIBLIOTECA_{nome}": valor}), ConfiguracaoInvalida), valor
```

`.get(...) or ...` trata do mesmo modo a variável ausente e a vazia. Um caminho vazio não serviria para nada.

### Etapa 7: os comandos {#etapa-7}

Falta a interface. Em `cli.py`:

1. Uma função por comando, que recebe o acervo e os argumentos e **devolve** o texto a mostrar: `novo_livro`, `novo_leitor`, `livros`, `leitores`, `emprestar`, `devolver` e `atrasos`.
2. `criar_leitor()`, que monta o `argparse`, com um subcomando para cada função.
3. `main(argumentos=None) -> int`, que lê a configuração, carrega, executa, grava se for preciso e mostra a mensagem.

`emprestar`, `devolver` e `atrasos` aceitam `--data`, para registrar na segunda-feira o que aconteceu no sábado. Datas no futuro são recusadas.

Por último, `__main__.py` chama `main`.

:::solucao Travou? Uma dica por parte
- Comece com **um** comando, `novo-livro`, e faça-o funcionar do começo ao fim. Depois acrescente os outros.
- `comando.set_defaults(acao=novo_livro, grava=True)` guarda a função e a informação de que ela altera os dados.
- `data` é uma função de conversão para o `type` do `argparse`, como a do [capítulo 8](08-linha-de-comando.html#type).
- `main` tem um único `try`, com `except (ErroDaBiblioteca, OSError)`. A mensagem vai para `sys.stderr`.
- Grave **antes** de mostrar a mensagem de sucesso. Por isso as funções devolvem o texto, em vez de usar `print`.
:::

:::solucao Ver uma solução para a etapa 7
```python arquivo="biblioteca/cli.py" modulo="1"
"""A interface do terminal. Só este módulo lê argumentos e mostra mensagens."""
import argparse
import sys
from datetime import date, datetime

from .acervo import Acervo
from .armazenamento import carregar, salvar
from .configuracao import Configuracao
from .erros import ErroDaBiblioteca


def em_reais(centavos: int) -> str:
    return f"R$ {centavos // 100},{centavos % 100:02}"


def data(texto: str) -> date:
    """Converte '5/3/2026', para o argparse. Recusa o futuro: um ano errado criaria uma multa enorme."""
    try:
        convertida = datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        raise argparse.ArgumentTypeError(f"{texto!r} não é uma data como 5/3/2026") from None
    if convertida > date.today():
        raise argparse.ArgumentTypeError(f"{texto} está no futuro")
    return convertida


# ---------- Uma função por comando. Cada uma devolve o texto a mostrar ----------

def novo_livro(acervo: Acervo, opcoes: argparse.Namespace) -> str:
    livro = acervo.incluir_livro(opcoes.titulo, opcoes.autor, opcoes.exemplares)
    return f"Livro {livro.codigo} cadastrado: {livro.titulo}."


def novo_leitor(acervo: Acervo, opcoes: argparse.Namespace) -> str:
    leitor = acervo.incluir_leitor(opcoes.nome)
    return f"Leitor {leitor.codigo} cadastrado: {leitor.nome}."


def livros(acervo: Acervo, opcoes: argparse.Namespace) -> str:
    linhas = []
    for livro in acervo.buscar(opcoes.texto):
        estante = f"{acervo.disponiveis(livro.codigo)} de {livro.exemplares} na estante"
        linhas.append(f"{livro.codigo:>3}  {livro.titulo}, de {livro.autor} ({estante})")
    return "\n".join(linhas) or "Nenhum livro encontrado."


def leitores(acervo: Acervo, opcoes: argparse.Namespace) -> str:
    linhas = []
    for leitor in acervo.leitores:
        linhas.append(f"{leitor.codigo:>3}  {leitor.nome} ({len(acervo.abertos(leitor.codigo))} livro(s))")
    return "\n".join(linhas) or "Nenhum leitor cadastrado."


def emprestar(acervo: Acervo, opcoes: argparse.Namespace) -> str:
    novo = acervo.emprestar(opcoes.livro, opcoes.leitor, opcoes.data)
    return f"{acervo.livro(novo.livro).titulo} emprestado. Devolver até {novo.prazo:%d/%m/%Y}."


def devolver(acervo: Acervo, opcoes: argparse.Namespace) -> str:
    encerrado = acervo.devolver(opcoes.livro, opcoes.leitor, opcoes.data)
    titulo, dias = acervo.livro(encerrado.livro).titulo, encerrado.atraso(opcoes.data)
    if dias == 0:
        return f"{titulo} devolvido no prazo."
    return f"{titulo} devolvido com {dias} dia(s) de atraso. Multa: {em_reais(encerrado.multa)}."


def atrasos(acervo: Acervo, opcoes: argparse.Namespace) -> str:
    linhas = []
    for item in acervo.atrasados(opcoes.data):
        nome, titulo = acervo.leitor(item.leitor).nome, acervo.livro(item.livro).titulo
        linhas.append(f"{nome}: {titulo}, {item.atraso(opcoes.data)} dia(s)")
    return "\n".join(linhas) or "Nenhum atraso."


def criar_leitor() -> argparse.ArgumentParser:
    leitor = argparse.ArgumentParser(prog="biblioteca", description="Controla os empréstimos de uma biblioteca.")
    comandos = leitor.add_subparsers(title="comandos", metavar="comando", required=True)

    comando = comandos.add_parser("novo-livro", help="cadastra um livro")
    comando.add_argument("titulo")
    comando.add_argument("autor")
    comando.add_argument("--exemplares", type=int, default=1, help="quantidade (padrão: %(default)s)")
    comando.set_defaults(acao=novo_livro, grava=True)

    comando = comandos.add_parser("novo-leitor", help="cadastra um leitor")
    comando.add_argument("nome")
    comando.set_defaults(acao=novo_leitor, grava=True)

    comando = comandos.add_parser("livros", help="lista ou procura livros")
    comando.add_argument("texto", nargs="?", default="", help="parte do título ou do autor")
    comando.set_defaults(acao=livros, grava=False)

    comando = comandos.add_parser("leitores", help="lista os leitores")
    comando.set_defaults(acao=leitores, grava=False)

    for acao, ajuda in ((emprestar, "registra um empréstimo"), (devolver, "registra uma devolução")):
        comando = comandos.add_parser(acao.__name__, help=ajuda)
        comando.add_argument("livro", type=int, help="código do livro")
        comando.add_argument("leitor", type=int, help="código do leitor")
        comando.set_defaults(acao=acao, grava=True)
        com_data(comando)

    comando = comandos.add_parser("atrasos", help="lista os livros atrasados")
    comando.set_defaults(acao=atrasos, grava=False)
    com_data(comando)
    return leitor


def com_data(comando: argparse.ArgumentParser) -> None:
    comando.add_argument("--data", type=data, default=date.today(), help="dia da operação (padrão: hoje)")


def main(argumentos: list[str] | None = None) -> int:
    """Executa um comando e devolve o código de saída."""
    opcoes = criar_leitor().parse_args(argumentos)
    try:
        configuracao = Configuracao.do_ambiente()
        acervo = carregar(configuracao.arquivo, configuracao.regras)
        mensagem = opcoes.acao(acervo, opcoes)
        if opcoes.grava:
            salvar(acervo, configuracao.arquivo)
    except (ErroDaBiblioteca, OSError) as erro:
        print(f"Erro: {erro}.", file=sys.stderr)
        return 1
    print(mensagem)
    return 0
```

```python arquivo="biblioteca/__main__.py" modulo="1"
"""Executa o sistema: python -m biblioteca"""
import sys

from .cli import main

sys.exit(main())
```
:::

```python arquivo="conferencia.py"
import os
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from biblioteca.cli import main


def executar(*argumentos) -> tuple[int, str]:
    """Executa um comando e devolve o código de saída e o que apareceu na tela."""
    tela = StringIO()
    with redirect_stdout(tela), redirect_stderr(tela):
        codigo = main(list(argumentos))
    return codigo, tela.getvalue()


with TemporaryDirectory() as pasta:
    os.environ["BIBLIOTECA_ARQUIVO"] = str(Path(pasta) / "dados.json")
    assert executar("livros") == (0, "Nenhum livro encontrado.\n")
    assert executar("novo-livro", "Vidas Secas", "Graciliano Ramos")[0] == 0
    assert executar("novo-leitor", "Lia")[0] == 0
    assert "16/03/2026" in executar("emprestar", "1", "1", "--data", "2/3/2026")[1]
    assert "0 de 1 na estante" in executar("livros", "secas")[1]
    assert "Multa: R$ 2,00" in executar("devolver", "1", "1", "--data", "20/3/2026")[1]
    codigo, mensagem = executar("devolver", "1", "1")
    assert codigo == 1 and mensagem == "Erro: Lia não está com Vidas Secas.\n"
```

Agora use o programa de verdade, com os comandos do [exemplo de uso](#exemplo-de-uso). `python -m biblioteca --help` mostra todos:

```sessao quando="pronto"
> python -m biblioteca --help
usage: biblioteca [-h] comando ...

Controla os empréstimos de uma biblioteca.

options:
  -h, --help     show this help message and exit

comandos:
  comando
    novo-livro   cadastra um livro
    novo-leitor  cadastra um leitor
    livros       lista ou procura livros
    leitores     lista os leitores
    emprestar    registra um empréstimo
    devolver     registra uma devolução
    atrasos      lista os livros atrasados
```

Em `__main__.py`, a condição `if __name__ == "__main__":` é dispensável. Ninguém tem motivo para importar esse arquivo.

### Etapa 8: entregar {#etapa-8}

Um projeto termina quando outra pessoa consegue usá-lo. Acrescente à pasta `sistema-biblioteca`:

- `README.md`, com uma frase sobre o programa, três comandos de exemplo e a tabela de variáveis da etapa 6;
- `.gitignore`, com `.venv/`, `__pycache__/`, `.env` e `*.json`;
- `pyproject.toml`, que transforma o pacote em um programa instalável:

```texto arquivo="pyproject.toml"
[project]
name = "sistema-biblioteca"
version = "1.0.0"
description = "Controla os empréstimos de uma biblioteca"
requires-python = ">=3.12"

[project.scripts]
biblioteca = "biblioteca.cli:main"

[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
include = ["biblioteca*"]
```

Em um [ambiente virtual](10-ambientes-virtuais.html), `python -m pip install -e .` cria o comando. A partir daí, `biblioteca livros` funciona em qualquer pasta. O valor devolvido por `main` vira o código de saída.

## Solução completa {#solucao}

Sete dos oito módulos já aparecem inteiros nas etapas: [`__init__.py`, `erros.py` e `modelos.py`](#etapa-1), [`armazenamento.py`](#etapa-5), [`configuracao.py`](#etapa-6), [`cli.py` e `__main__.py`](#etapa-7). O acervo foi construído em três partes. Este é o arquivo final:

:::solucao Ver acervo.py completo
```python arquivo="biblioteca/acervo.py" modulo="1"
"""As regras da biblioteca. Este módulo não grava arquivos nem mostra mensagens."""
import unicodedata
from collections.abc import Iterable
from dataclasses import replace
from datetime import date, timedelta

from .erros import EmprestimoInexistente, LeitorComAtraso, LimiteAtingido, LivroRepetido, NaoEncontrado, SemExemplar
from .modelos import Emprestimo, Leitor, Livro, Regras


def simplificar(texto: str) -> str:
    """Devolve o texto sem acentos e sem diferença de maiúsculas, para comparar."""
    separado = unicodedata.normalize("NFD", " ".join(texto.casefold().split()))
    return "".join(c for c in separado if not unicodedata.combining(c))


class Acervo:
    """Reúne livros, leitores e empréstimos, e só aceita mudanças que respeitem as regras."""

    def __init__(
        self,
        regras: Regras,
        livros: Iterable[Livro] = (),
        leitores: Iterable[Leitor] = (),
        emprestimos: Iterable[Emprestimo] = (),
    ) -> None:
        self.regras = regras
        self._livros = {livro.codigo: livro for livro in livros}
        self._leitores = {leitor.codigo: leitor for leitor in leitores}
        self._emprestimos = list(emprestimos)

    @property
    def leitores(self) -> list[Leitor]:
        return list(self._leitores.values())

    @property
    def emprestimos(self) -> list[Emprestimo]:
        return list(self._emprestimos)

    def incluir_livro(self, titulo: str, autor: str, exemplares: int = 1) -> Livro:
        livro = Livro(len(self._livros) + 1, titulo, autor, exemplares)
        self._livros[livro.codigo] = livro
        return livro

    def incluir_leitor(self, nome: str) -> Leitor:
        leitor = Leitor(len(self._leitores) + 1, nome)
        self._leitores[leitor.codigo] = leitor
        return leitor

    def livro(self, codigo: int) -> Livro:
        """Devolve o livro. Gera NaoEncontrado."""
        if codigo not in self._livros:
            raise NaoEncontrado(f"não há livro com o código {codigo}")
        return self._livros[codigo]

    def leitor(self, codigo: int) -> Leitor:
        """Devolve o leitor. Gera NaoEncontrado."""
        if codigo not in self._leitores:
            raise NaoEncontrado(f"não há leitor com o código {codigo}")
        return self._leitores[codigo]

    def buscar(self, texto: str = "") -> list[Livro]:
        """Procura no título e no autor, sem diferenciar acentos. Um texto vazio traz todos."""
        procurado = simplificar(texto)
        return [
            livro for livro in self._livros.values()
            if procurado in simplificar(livro.titulo) or procurado in simplificar(livro.autor)
        ]

    def abertos(self, leitor: int | None = None) -> list[Emprestimo]:
        """Devolve os empréstimos não devolvidos, de um leitor ou de todos, a começar pelo prazo mais antigo."""
        return sorted(
            (item for item in self._emprestimos if item.aberto and leitor in (None, item.leitor)),
            key=lambda item: item.prazo,
        )

    def disponiveis(self, livro: int) -> int:
        """Conta os exemplares que estão na estante."""
        return self.livro(livro).exemplares - sum(item.livro == livro for item in self.abertos())

    def emprestar(self, livro: int, leitor: int, hoje: date) -> Emprestimo:
        """Registra um empréstimo. Gera NaoEncontrado ou uma subclasse de EmprestimoRecusado."""
        titulo, nome = self.livro(livro).titulo, self.leitor(leitor).nome
        com_o_leitor = self.abertos(leitor)
        if any(item.atraso(hoje) for item in com_o_leitor):
            raise LeitorComAtraso(f"{nome} tem livro atrasado")
        if any(item.livro == livro for item in com_o_leitor):
            raise LivroRepetido(f"{nome} já está com um exemplar de {titulo}")
        if len(com_o_leitor) >= self.regras.limite:
            raise LimiteAtingido(f"{nome} já atingiu o limite de {self.regras.limite} livro(s)")
        if self.disponiveis(livro) <= 0:
            previsao = min(item.prazo for item in self.abertos() if item.livro == livro)
            raise SemExemplar(titulo, previsao)
        novo = Emprestimo(livro, leitor, hoje, hoje + timedelta(days=self.regras.prazo_dias))
        self._emprestimos.append(novo)
        return novo

    def devolver(self, livro: int, leitor: int, hoje: date) -> Emprestimo:
        """Encerra o empréstimo e fixa a multa. Gera NaoEncontrado, EmprestimoInexistente ou DadoInvalido."""
        titulo, nome = self.livro(livro).titulo, self.leitor(leitor).nome
        for posicao, item in enumerate(self._emprestimos):
            if item.aberto and item.livro == livro and item.leitor == leitor:
                multa = item.atraso(hoje) * self.regras.multa_diaria
                self._emprestimos[posicao] = replace(item, devolucao=hoje, multa=multa)
                return self._emprestimos[posicao]
        raise EmprestimoInexistente(f"{nome} não está com {titulo}")

    def atrasados(self, hoje: date) -> list[Emprestimo]:
        """Devolve os empréstimos abertos com prazo vencido."""
        return [item for item in self.abertos() if item.atraso(hoje)]
```
:::

## Análise {#analise}

- **As regras cabem em um arquivo sem distrações.** `acervo.py` não tem `print`, caminhos nem JSON. Para saber o que a biblioteca permite, basta lê-lo.
- **Uma mudança, um módulo.** Trocar JSON por banco de dados mexe em `armazenamento.py`. Criar um site acrescenta um módulo ao lado de `cli.py`. Mudar o prazo não mexe em nenhum: é uma variável de ambiente.
- **As exceções atravessam três módulos sem serem tocadas.** `acervo.py` lança, `armazenamento.py` e as funções de comando ignoram, e `main` trata. É a [propagação](/modulos/07-excecoes/07-capturar-ou-propagar.html) do módulo 7, agora entre arquivos.
- **`except ErroDaBiblioteca` não esconde defeitos.** Um `TypeError` causado por um erro de programação continua aparecendo com o traceback completo.
- **Há um limite conhecido.** Se duas pessoas executarem um comando no mesmo instante, a última gravação vence, e a outra se perde. Um arquivo JSON serve a um usuário por vez. O módulo 10 resolve isso com um banco de dados.

## Testes {#testes}

Salve em `testes/teste_biblioteca.py` e execute a partir da pasta do projeto. O terminal inteiro é testado, sem tocar no arquivo verdadeiro:

```python arquivo="testes/teste_biblioteca.py" modulo="1"
"""Testa as regras, o arquivo e o terminal. Execute com: python -m testes.teste_biblioteca"""
import json
import os
from contextlib import redirect_stderr, redirect_stdout
from datetime import date, timedelta
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from biblioteca.acervo import Acervo
from biblioteca.armazenamento import carregar, salvar
from biblioteca.cli import main
from biblioteca.configuracao import Configuracao
from biblioteca.erros import (
    ArquivoInvalido, ConfiguracaoInvalida, DadoInvalido, EmprestimoInexistente, LeitorComAtraso,
    LimiteAtingido, LivroRepetido, NaoEncontrado, SemExemplar,
)
from biblioteca.modelos import Regras


def recusa(acao, excecao) -> bool:
    """Executa a ação e informa se ela gerou exatamente essa exceção."""
    try:
        acao()
    except Exception as erro:
        return type(erro) is excecao
    return False


hoje = date(2026, 3, 2)

# Cada regra, com a exceção dela
acervo = Acervo(Regras(prazo_dias=7, limite=2, multa_diaria=50))
for titulo, exemplares in (("Vidas Secas", 1), ("Dom Casmurro", 3), ("Capitães da Areia", 1)):
    acervo.incluir_livro(titulo, "Autor", exemplares)
for nome in ("Lia", "Rui", "Ana"):
    acervo.incluir_leitor(nome)
acervo.emprestar(1, 1, hoje)
assert recusa(lambda: acervo.emprestar(1, 2, hoje), SemExemplar)
assert recusa(lambda: acervo.emprestar(1, 1, hoje), LivroRepetido)
acervo.emprestar(2, 1, hoje)
assert recusa(lambda: acervo.emprestar(3, 1, hoje), LimiteAtingido)
assert recusa(lambda: acervo.emprestar(3, 1, hoje + timedelta(days=8)), LeitorComAtraso)
assert recusa(lambda: acervo.emprestar(9, 1, hoje), NaoEncontrado)
assert recusa(lambda: acervo.emprestar(1, 9, hoje), NaoEncontrado)
assert recusa(lambda: acervo.devolver(3, 1, hoje), EmprestimoInexistente)
assert recusa(lambda: acervo.devolver(1, 1, hoje - timedelta(days=1)), DadoInvalido)
assert len(acervo.emprestimos) == 2, "uma recusa não pode alterar o acervo"

# O último dia do prazo não é atraso
assert acervo.atrasados(hoje + timedelta(days=7)) == []
assert len(acervo.atrasados(hoje + timedelta(days=8))) == 2
assert acervo.devolver(1, 1, hoje + timedelta(days=7)).multa == 0
assert acervo.devolver(2, 1, hoje + timedelta(days=10)).multa == 150
assert acervo.disponiveis(1) == 1 and acervo.abertos() == []

with TemporaryDirectory() as pasta:
    caminho = Path(pasta) / "dados.json"

    # Ida e volta
    assert carregar(caminho, acervo.regras).buscar() == []
    salvar(acervo, caminho)
    lido = carregar(caminho, acervo.regras)
    assert (lido.buscar(), lido.leitores, lido.emprestimos) == (acervo.buscar(), acervo.leitores, acervo.emprestimos)

    # Conteúdo estragado: sempre ArquivoInvalido, e o arquivo continua como estava
    certo = json.loads(caminho.read_text(encoding="utf-8"))
    livro, emprestimo = certo["livros"][0], certo["emprestimos"][0]
    ruins = [
        {}, [], {**certo, "versao": 2}, {**certo, "livros": None},
        {**certo, "livros": ["x"]}, {**certo, "livros": []},
        {**certo, "livros": [livro, livro]}, {**certo, "livros": [{**livro, "exemplares": "2"}]},
        {**certo, "livros": [{**livro, "titulo": " "}]}, {**certo, "leitores": [{"codigo": 1}]},
        *({**certo, "emprestimos": [{**emprestimo, **troca}]} for troca in (
            {"livro": 99}, {"retirada": "2026-02-30"}, {"devolucao": 0},
            {"devolucao": "2020-01-01"}, {"multa": "1"}, {"extra": 1},
        )),
    ]
    os.environ["BIBLIOTECA_ARQUIVO"] = str(caminho)
    for texto in ["", "{", *map(json.dumps, ruins)]:
        caminho.write_text(texto, encoding="utf-8")
        assert recusa(lambda: carregar(caminho, acervo.regras), ArquivoInvalido), texto
        with redirect_stderr(StringIO()):
            assert main(["novo-leitor", "Caio"]) == 1
        assert caminho.read_text(encoding="utf-8") == texto

    # O terminal, do começo ao fim
    caminho.unlink()
    tela = StringIO()
    with redirect_stdout(tela), redirect_stderr(tela):
        codigos = [main(comando) for comando in (
            ["novo-livro", "Vidas Secas", "Graciliano Ramos"], ["novo-leitor", "Lia"],
            ["emprestar", "1", "1", "--data", "2/3/2026"], ["devolver", "1", "1", "--data", "20/3/2026"],
            ["devolver", "1", "1"], ["livros", "secas"],
        )]
    assert codigos == [0, 0, 0, 0, 1, 0]
    assert "Multa: R$ 2,00" in tela.getvalue() and "1 de 1 na estante" in tela.getvalue()

# Configuração
assert Configuracao.do_ambiente({}).regras == Regras()
assert Configuracao.do_ambiente({"BIBLIOTECA_MULTA": "0"}).regras.multa_diaria == 0
for nome, valor in (("PRAZO", "0"), ("LIMITE", "muitos"), ("MULTA", "-1"), ("PRAZO", "99999")):
    assert recusa(lambda: Configuracao.do_ambiente({f"BIBLIOTECA_{nome}": valor}), ConfiguracaoInvalida), valor

print("Todos os testes passaram.")
```

```sessao quando="pronto"
> python -m testes.teste_biblioteca
Todos os testes passaram.
```

Confira à mão o que depende do computador:

| Situação | Como testar | Resultado esperado |
|---|---|---|
| Padrão do arquivo | Executar sem `BIBLIOTECA_ARQUIVO` | `biblioteca.json` criado na sua pasta de usuário |
| Outra pasta | Chamar de outro lugar, depois de instalar | Os mesmos dados |
| Configuração errada | `$env:BIBLIOTECA_LIMITE = "dez"` | Mensagem com o nome da variável e código 1 |
| Comando incompleto | `python -m biblioteca emprestar 1` | Ajuda do `argparse` e código 2 |
| Arquivo estragado | Apagar o final do JSON no editor | Mensagem, e o arquivo fica como estava |

## Erros comuns neste projeto {#erros-comuns}

- **Abrir o terminal dentro de `biblioteca`.** `python -m biblioteca` responde `No module named biblioteca`. Volte uma pasta.
- **Usar `print` em `acervo.py`.** O teste fica poluído, e um futuro site não teria o que fazer com a mensagem.
- **Importar `cli` em outro módulo.** Provavelmente alguma função está no lugar errado. `em_reais` é da tela, e `atraso`, das regras.
- **Registrar antes de verificar tudo.** Uma recusa no meio deixa um empréstimo pela metade.
- **Chamar `date.today()` nas regras.** Os testes passam hoje e falham na semana que vem.
- **Mostrar "emprestado" antes de gravar.** Se o disco estiver cheio, a pessoa leva o livro, e o sistema não sabe.
- **Repetir os padrões.** Com o 14 em `modelos.py` e também em `configuracao.py`, um dia alguém muda só um deles.

## Desafios extras {#desafios}

:::exercicio basico Renovar
Acrescente `renovar(livro, leitor, hoje)` ao acervo. O novo prazo conta a partir de hoje. Um empréstimo atrasado não pode ser renovado e gera `LeitorComAtraso`. Depois, crie o comando.

:::solucao
```python arquivo="biblioteca/acervo.py" modulo="altera"
class Acervo:
    def renovar(self, livro: int, leitor: int, hoje: date) -> Emprestimo:
        """Estende o prazo a partir de hoje. Gera EmprestimoInexistente ou LeitorComAtraso."""
        titulo, nome = self.livro(livro).titulo, self.leitor(leitor).nome
        for posicao, item in enumerate(self._emprestimos):
            if item.aberto and item.livro == livro and item.leitor == leitor:
                if item.atraso(hoje):
                    raise LeitorComAtraso(f"{titulo} está atrasado e não pode ser renovado")
                self._emprestimos[posicao] = replace(item, prazo=hoje + timedelta(days=self.regras.prazo_dias))
                return self._emprestimos[posicao]
        raise EmprestimoInexistente(f"{nome} não está com {titulo}")
```

```python arquivo="teste_renovar.py"
from datetime import date

from biblioteca.acervo import Acervo
from biblioteca.erros import LeitorComAtraso
from biblioteca.modelos import Regras

acervo = Acervo(Regras())
acervo.incluir_livro("Vidas Secas", "Graciliano Ramos")
acervo.incluir_leitor("Lia")
acervo.emprestar(1, 1, date(2026, 3, 2))
print(acervo.renovar(1, 1, date(2026, 3, 16)).prazo)
try:
    acervo.renovar(1, 1, date(2026, 3, 31))
except LeitorComAtraso as erro:
    print(erro)
```

```saida
2026-03-30
Vidas Secas está atrasado e não pode ser renovado
```

Em `cli.py`, acrescente `(renovar, "estende o prazo")` à tupla que cria `emprestar` e `devolver`, e uma função `renovar` que devolva o texto com o novo prazo. A procura do empréstimo aberto agora aparece duas vezes. É hora de levá-la para um método `_posicao(livro, leitor)`, usado por `devolver` e `renovar`.
:::
:::

:::exercicio basico Os mais procurados
Escreva `mais_emprestados(acervo, quantidade)` em um novo módulo, `relatorios.py`. Ela devolve pares de título e número de empréstimos, incluindo os já devolvidos.

:::solucao
```python arquivo="biblioteca/relatorios.py" modulo="proximo"
"""Estatísticas do acervo."""
from collections import Counter

from .acervo import Acervo


def mais_emprestados(acervo: Acervo, quantidade: int = 3) -> list[tuple[str, int]]:
    """Devolve os títulos mais emprestados, do maior para o menor."""
    contagem = Counter(item.livro for item in acervo.emprestimos)
    return [(acervo.livro(codigo).titulo, vezes) for codigo, vezes in contagem.most_common(quantidade)]
```

```python arquivo="teste_relatorios.py"
from datetime import date

from biblioteca.acervo import Acervo
from biblioteca.modelos import Regras
from biblioteca.relatorios import mais_emprestados

acervo = Acervo(Regras())
for titulo in ("Vidas Secas", "Dom Casmurro"):
    acervo.incluir_livro(titulo, "Autor", 2)
for codigo, nome in enumerate(("Lia", "Rui"), start=1):
    acervo.incluir_leitor(nome)
    acervo.emprestar(2, codigo, date(2026, 3, 2))
acervo.emprestar(1, 1, date(2026, 3, 2))
acervo.devolver(2, 1, date(2026, 3, 5))
print(mais_emprestados(acervo))
```

```saida
[('Dom Casmurro', 2), ('Vidas Secas', 1)]
```

Um relatório só lê. Por isso ele fica fora de `Acervo`, que continua tratando apenas das regras.
:::
:::

:::exercicio intermediario Teto para a multa
A multa nunca deve passar de um teto, com padrão de R$ 20,00, mudado por `BIBLIOTECA_MULTA_MAXIMA`. Liste os módulos que precisam mudar **antes** de escrever, e compare depois.

:::solucao
São três: `modelos.py` ganha um campo em `Regras`, `acervo.py` muda uma linha, e `configuracao.py` lê a variável. `cli.py` e `armazenamento.py` não mudam.

```python arquivo="biblioteca/modelos.py" modulo="altera"
@dataclass(frozen=True)
class Regras:
    """O que cada biblioteca pode decidir. As multas são em centavos."""
    prazo_dias: int = 14
    limite: int = 3
    multa_diaria: int = 50
    multa_maxima: int = 2000
```

Em `devolver`:

```texto
multa = min(item.atraso(hoje) * self.regras.multa_diaria, self.regras.multa_maxima)
```

Em `configuracao.py`, mais uma linha em `Regras(...)`:

```texto
_inteiro(ambiente, "BIBLIOTECA_MULTA_MAXIMA", padrao.multa_maxima, minimo=0),
```

Se você precisou mexer em mais módulos do que previu, procure a regra que está no lugar errado.
:::
:::

:::exercicio desafiador Fila de reservas
Um leitor pode **reservar** um livro sem exemplar na estante. Quando um exemplar volta, só o primeiro da fila pode retirá-lo, e os outros recebem `LivroReservado`. Ao retirar, ele sai da fila. Não se reserva um livro que está na estante, nem duas vezes o mesmo, nem um que já está com o leitor: nos três casos, `ReservaRecusada`. Faça a regra em `acervo.py`. Depois, planeje a mudança em `armazenamento.py`: o que fazer com os arquivos já gravados?

:::solucao Travou? Um caminho
1. Guarde em `self._filas` um `defaultdict(list)` de código do livro para códigos de leitores, na ordem.
2. Um exemplar que voltou está prometido ao primeiro da fila. Com dois exemplares na estante e dois na fila, os dois primeiros podem retirar. Em geral, podem retirar os `disponiveis` primeiros da fila, e quem não está nela, só se sobrar.
3. Em `emprestar`, acrescente a verificação depois de `SemExemplar`.
4. `carregar` precisa aceitar as versões 1 e 2. A versão 1 é um acervo sem reservas.
:::

:::solucao
As duas exceções novas, em `erros.py`:

```python arquivo="biblioteca/erros.py" modulo="altera"
class LivroReservado(EmprestimoRecusado):
    """Os exemplares da estante estão prometidos a quem reservou antes."""


class ReservaRecusada(ErroDaBiblioteca):
    """A reserva não faz sentido: o livro está na estante, com o leitor ou já reservado por ele."""
```

Em `acervo.py`, o `__init__` ganha `self._filas = defaultdict(list)`, e a classe, dois métodos:

```python arquivo="biblioteca/acervo.py" modulo="altera"
from collections import defaultdict
from .erros import (
    EmprestimoInexistente, LeitorComAtraso, LimiteAtingido, LivroRepetido, LivroReservado,
    NaoEncontrado, ReservaRecusada, SemExemplar,
)


class Acervo:
    def __init__(
        self,
        regras: Regras,
        livros: Iterable[Livro] = (),
        leitores: Iterable[Leitor] = (),
        emprestimos: Iterable[Emprestimo] = (),
    ) -> None:
        self.regras = regras
        self._livros = {livro.codigo: livro for livro in livros}
        self._leitores = {leitor.codigo: leitor for leitor in leitores}
        self._emprestimos = list(emprestimos)
        self._filas: defaultdict[int, list[int]] = defaultdict(list)

    def reservar(self, livro: int, leitor: int) -> int:
        """Coloca o leitor na fila e devolve a posição. Gera NaoEncontrado ou ReservaRecusada."""
        titulo, nome = self.livro(livro).titulo, self.leitor(leitor).nome
        if any(item.livro == livro for item in self.abertos(leitor)):
            raise ReservaRecusada(f"{nome} já está com {titulo}")
        if leitor in self._filas[livro]:
            raise ReservaRecusada(f"{nome} já reservou {titulo}")
        if self.disponiveis(livro) > len(self._filas[livro]):
            raise ReservaRecusada(f"{titulo} está na estante")
        self._filas[livro].append(leitor)
        return len(self._filas[livro])

    def _conferir_fila(self, livro: int, leitor: int) -> None:
        """Gera LivroReservado se os exemplares da estante forem de outros leitores."""
        fila, na_estante = self._filas[livro], self.disponiveis(livro)
        if leitor in fila[:na_estante] or na_estante > len(fila):
            return
        raise LivroReservado(f"{self.livro(livro).titulo} está reservado para {self.leitor(fila[0]).nome}")
```

`emprestar` ganha uma linha antes de criar o empréstimo e duas depois de acrescentá-lo à lista:

```python arquivo="biblioteca/acervo.py" modulo="altera"
class Acervo:
    def emprestar(self, livro: int, leitor: int, hoje: date) -> Emprestimo:
        """Registra um empréstimo. Gera NaoEncontrado ou uma subclasse de EmprestimoRecusado."""
        titulo, nome = self.livro(livro).titulo, self.leitor(leitor).nome
        com_o_leitor = self.abertos(leitor)
        if any(item.atraso(hoje) for item in com_o_leitor):
            raise LeitorComAtraso(f"{nome} tem livro atrasado")
        if any(item.livro == livro for item in com_o_leitor):
            raise LivroRepetido(f"{nome} já está com um exemplar de {titulo}")
        if len(com_o_leitor) >= self.regras.limite:
            raise LimiteAtingido(f"{nome} já atingiu o limite de {self.regras.limite} livro(s)")
        if self.disponiveis(livro) <= 0:
            previsao = min(item.prazo for item in self.abertos() if item.livro == livro)
            raise SemExemplar(titulo, previsao)
        self._conferir_fila(livro, leitor)
        novo = Emprestimo(livro, leitor, hoje, hoje + timedelta(days=self.regras.prazo_dias))
        self._emprestimos.append(novo)
        if leitor in self._filas[livro]:
            self._filas[livro].remove(leitor)
        return novo
```

```python arquivo="teste_reservas.py"
from datetime import date

from biblioteca.acervo import Acervo
from biblioteca.erros import ErroDaBiblioteca
from biblioteca.modelos import Regras

acervo, hoje = Acervo(Regras()), date(2026, 3, 2)
acervo.incluir_livro("Vidas Secas", "Graciliano Ramos")
for nome in ("Lia", "Rui", "Ana"):
    acervo.incluir_leitor(nome)


def tentar(acao) -> None:
    try:
        print("ok", acao())
    except ErroDaBiblioteca as erro:
        print(f"{type(erro).__name__}: {erro}")


tentar(lambda: acervo.reservar(1, 2))
acervo.emprestar(1, 1, hoje)
tentar(lambda: acervo.reservar(1, 2))
tentar(lambda: acervo.reservar(1, 2))
tentar(lambda: acervo.reservar(1, 3))
acervo.devolver(1, 1, hoje)
tentar(lambda: acervo.emprestar(1, 3, hoje))
tentar(lambda: acervo.emprestar(1, 2, hoje).leitor)
```

```saida
ReservaRecusada: Vidas Secas está na estante
ok 1
ReservaRecusada: Rui já reservou Vidas Secas
ok 2
LivroReservado: Vidas Secas está reservado para Rui
ok 2
```

Para a gravação, acrescente a chave `"reservas"`, com registros de livro e leitor na ordem da fila, e mude `VERSAO` para 2. Ao ler, um arquivo da versão 1 é válido e tem zero reservas: `reservas = dados["reservas"] if dados["versao"] == 2 else []`. O próximo `salvar` já o grava no formato novo. Foi para este momento que o número da versão entrou no arquivo.
:::
:::

## Lista de conclusão {#conclusao}

- `python conferencia.py` e `python -m testes.teste_biblioteca` passam.
- Só `cli.py` usa `print`, e nenhum módulo além de `__main__.py` o importa.
- Nenhuma regra consulta o relógio.
- Cada motivo de recusa tem a própria exceção, e nenhuma recusa altera os dados.
- O local do arquivo e as regras mudam sem editar o código.
- Um arquivo estragado gera uma mensagem e continua como estava.
- Consigo explicar por que o atraso é calculado, e a multa, guardada.
- O `README.md` permite que outra pessoa use o programa sem me perguntar nada.

## Conteúdos relacionados {#relacionados}

- [Projeto 4: Gerenciamento financeiro](/modulos/06-strings-datas-arquivos/17-projeto-financeiro.html), o anterior
- [Página dos projetos](/projetos.html#projeto-5)
- [Exercícios do módulo 8](14-exercicios.html)
