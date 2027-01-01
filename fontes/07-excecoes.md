=== modulos/07-excecoes/01-o-que-voce-ja-sabe.html | O que você já sabe sobre exceções | Um diagnóstico rápido, o vocabulário do assunto e o caminho que a exceção percorre até alguém reagir.
## Antes de começar {#antes-de-comecar}

Três problemas do módulo 6, para resolver sem consultar. Se dois deles travarem, revise os capítulos indicados antes de seguir.

:::exercicio basico Aquecimento: dias de viagem
Uma viagem começa em 28 de dezembro de 2026 e termina em 4 de janeiro de 2027. Mostre quantas noites ela tem e o dia de volta no formato `04/01/2027`.

:::solucao
```python
from datetime import date

ida = date(2026, 12, 28)
volta = date(2027, 1, 4)
print((volta - ida).days, "noites")
print(f"{volta:%d/%m/%Y}")
```

```saida
7 noites
04/01/2027
```

Para revisar: [timedelta](/modulos/06-strings-datas-arquivos/05-timedelta.html).
:::
:::

:::exercicio basico Aquecimento: a trilha mais longa
Leia o arquivo abaixo com `csv.DictReader` e mostre o nome da trilha mais longa.

```texto arquivo="trilhas.csv"
nome,km
Pedra Azul,7
Vale do Sol,12
Mirante,4
```

:::solucao
```python
import csv

with open("trilhas.csv", encoding="utf-8", newline="") as arquivo:
    trilhas = list(csv.DictReader(arquivo))

maior = max(trilhas, key=lambda trilha: int(trilha["km"]))
print(maior["nome"])
```

```saida
Vale do Sol
```

Sem `int`, a comparação seria entre textos, e `"7"` é maior que `"12"`. Para revisar: [arquivos CSV](/modulos/06-strings-datas-arquivos/10-csv.html).
:::
:::

:::exercicio basico Aquecimento: recordes de um jogo
Escreva `carregar(caminho)`, que lê um dicionário de um arquivo JSON. Na primeira vez que o jogo é aberto, o arquivo ainda não existe, e a função deve devolver `{}`.

:::solucao
```python
import json
from pathlib import Path


def carregar(caminho: Path) -> dict[str, int]:
    """Lê os recordes. Sem arquivo, devolve um dicionário vazio."""
    try:
        return json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


caminho = Path("recordes.json")
print(carregar(caminho))
caminho.write_text('{"Lia": 320}', encoding="utf-8")
print(carregar(caminho))
```

```saida
{}
{'Lia': 320}
```

Para revisar: [arquivos JSON](/modulos/06-strings-datas-arquivos/11-json.html) e [erros com arquivos](/modulos/06-strings-datas-arquivos/15-erros-com-arquivos.html).
:::
:::

## De onde você parte {#ponto-de-partida}

Você convive com exceções desde o módulo 1. Este módulo não recomeça do zero:

| Onde | O que você aprendeu |
|---|---|
| [Módulo 1](/modulos/01-introducao/12-erros.html#traceback) | Ler um traceback, de baixo para cima |
| [Módulo 2](/modulos/02-fundamentos/23-validacao.html#try-except) | `try` e `except ValueError`, para repetir uma pergunta |
| [Módulo 4](/modulos/04-funcoes/03-return.html#assert) | `assert`, para conferir o próprio código |
| [Módulo 5](/modulos/05-poo/04-init-e-self.html) | `raise ValueError(...)`, para recusar um objeto inválido |
| [Módulo 6](/modulos/06-strings-datas-arquivos/15-erros-com-arquivos.html) | Vários `except`, `OSError` e a diferença entre tratar e esconder |

Com isso, você já escreveu programas que resistem a uma digitação errada e a um arquivo corrompido. Falta entender o mecanismo por completo: por que um `except` serve para vários erros, como criar os seus próprios tipos, como contar a história inteira de uma falha e, o mais difícil, **em que parte do programa** reagir.

## O vocabulário {#vocabulario}

Estes termos aparecem na documentação e em conversas de trabalho. O restante do módulo os usa com este sentido:

| Termo | Significado |
|---|---|
| **Exceção** | Um objeto que descreve algo que impediu a operação |
| **Lançar** (ou gerar) | Criar o sinal e interromper o fluxo normal. Em inglês, *raise* |
| **Propagar** | Passar de uma função para quem a chamou, até encontrar um `except` que sirva |
| **Capturar** | Interromper a propagação com um `except` |
| **Tratar** | Fazer algo útil depois de capturar: perguntar de novo, usar um padrão, avisar |
| **Traceback** | O relatório com o caminho que a exceção percorreu |

Capturar e tratar não são sinônimos. Um `except` com `pass` captura e não trata nada.

## O caminho de uma exceção {#caminho}

Uma exceção não fica parada na linha em que nasceu. Ela abandona a função atual, depois a que chamou essa, e assim por diante. Acompanhe:

:::rastreador

```python
def converter(texto):
    numero = int(texto)
    return numero

def somar(textos):
    total = 0
    for texto in textos:
        total += converter(texto)
    return total

try:
    resultado = somar(["4", "x", "9"])
    print("Total:", resultado)
except ValueError as erro:
    print("Falhou:", erro)
print("Fim")
```

```passos
A função converter é definida. Nada é executado ainda.
A função somar é definida.
O bloco try começa. A partir daqui, um ValueError pode ser capturado.
somar é chamada com três textos.
Dentro de somar, o acumulador começa em zero.
O laço pega o primeiro texto, "4".
converter é chamada com "4".
A conversão funciona, e numero vale 4.
converter devolve 4, que é somado ao total.
O laço pega o segundo texto, "x".
converter é chamada com "x".
int("x") lança ValueError. converter é abandonada, e somar também. O return de cada uma nunca acontece.
O Python procura um except que sirva. Este serve, e erro passa a ser o objeto da exceção.
A mensagem da exceção é exibida. O print do total foi pulado.
O programa continua normalmente depois do try. Repare que a variável erro deixou de existir.
```

:::

Três consequências:

- O `"9"` nunca foi examinado. Uma exceção interrompe também o laço.
- `converter` e `somar` não têm `try`, e mesmo assim ninguém recebeu um resultado errado. **Não tratar também é uma decisão**, e muitas vezes a melhor.
- O total parcial, 4, se perdeu com as variáveis de `somar`. Se ele fosse importante, o tratamento precisaria estar dentro do laço. O [capítulo 3](03-try-e-except.html#dentro-ou-fora) compara as duas formas.

Se nenhum `except` servir, a exceção chega ao topo do programa. O Python mostra o traceback e encerra.

## Diagnóstico {#exercicios}

Responda sem executar. Os capítulos indicados nas respostas são os que merecem mais atenção.

:::exercicio basico Oito perguntas
1. O que `except LookupError` captura: `[][0]`, `{}["a"]`, ou os dois?
2. Um bloco tem `except OSError` e, abaixo, `except FileNotFoundError`. O arquivo não existe. Qual dos dois executa?
3. Um programa tem `except:` em volta do laço principal. O que acontece quando a pessoa pressiona <kbd>Ctrl</kbd> + <kbd>C</kbd>?
4. Depois do bloco `except ValueError as erro:`, a variável `erro` ainda existe?
5. Uma função tem `return` dentro do `try` e um `finally`. O `finally` executa?
6. Dentro de um `except`, o que faz a palavra `raise` sozinha?
7. Seu programa captura `ValueError` para avisar "código inválido". Um defeito **seu** também gera `ValueError`. O que a pessoa vê?
8. Uma função que procura um contato não o encontra. Ela deve devolver `None` ou lançar uma exceção?

:::solucao
| Pergunta | Resposta | Onde é explicado |
|---|---|---|
| 1 | Os dois. `IndexError` e `KeyError` são tipos de `LookupError` | [Hierarquia](02-hierarquia.html) |
| 2 | `except OSError`, porque é testado primeiro e também serve. O segundo nunca executa | [try e except](03-try-e-except.html#ordem) |
| 3 | Nada, ou pior: o programa trata a interrupção como mais um erro e continua | [O que nunca capturar](08-boas-praticas.html#nunca-capturar) |
| 4 | Não. O Python a apaga ao sair do bloco | [try e except](03-try-e-except.html#objeto) |
| 5 | Sim, antes de o valor ser entregue | [else e finally](04-else-e-finally.html#finally) |
| 6 | Relança a mesma exceção, que continua a propagar | [raise](05-raise-e-encadeamento.html#relancar) |
| 7 | "Código inválido", e o defeito fica escondido | [Exceções personalizadas](06-excecoes-personalizadas.html) |
| 8 | Depende: não encontrar é um resultado normal dessa busca? | [Capturar ou propagar](07-capturar-ou-propagar.html#none-ou-excecao) |

Com seis acertos ou mais, leia os capítulos 2 a 4 em ritmo rápido e concentre-se do 5 em diante. Com menos, siga na ordem.
:::
:::

:::exercicio intermediario Encontre os problemas
Este código funciona quando tudo está certo. Anote tudo que você mudaria nele e guarde a lista. No [capítulo 8](08-boas-praticas.html#exercicios), você vai reescrevê-lo e comparar.

```python
def carregar_recordes(caminho):
    try:
        recordes = []
        with open(caminho) as arquivo:
            for linha in arquivo:
                nome, pontos = linha.split(";")
                recordes.append((nome, int(pontos)))
        return recordes
    except:
        print("Erro")
        return []


print(carregar_recordes("recordes.txt"))
```

```saida
Erro
[]
```

:::solucao
Não há resposta aqui de propósito. Uma pista: imagine três situações (o arquivo ainda não existe, uma linha está estragada, o arquivo está aberto em outro programa) e pergunte o que a pessoa vê e o que acontece com os dados em cada uma.
:::
:::

## Conteúdos relacionados {#relacionados}

- Próximo passo: [Erros de sintaxe, exceções e hierarquia](02-hierarquia.html)
- [Erros de sintaxe e erros de execução](/modulos/01-introducao/12-erros.html)
- Documentação oficial: [erros e exceções](https://docs.python.org/pt-br/3/tutorial/errors.html), do tutorial


=== modulos/07-excecoes/02-hierarquia.html | Erros de sintaxe, exceções e hierarquia | Por que um except serve para vários erros: toda exceção é um objeto, e toda classe de exceção pertence a uma família.
## O que é {#o-que-e}

Toda exceção é um **objeto**, e o tipo dela é uma **classe**. Essas classes formam uma árvore de herança, como as que você construiu no [módulo 5](/modulos/05-poo/10-heranca.html). Conhecer a árvore é o que permite capturar exatamente o que interessa: nem de menos, nem de mais.

Antes dela, uma distinção.

## Erro de sintaxe não é como os outros {#sintaxe}

O Python lê o arquivo **inteiro** antes de executar a primeira linha. Se a escrita estiver errada, nada é executado, nem o `try` que deveria proteger o trecho:

```python erro="SyntaxError"
print("Começou")
try:
    total = 3 +
except SyntaxError:
    print("Capturado")
```

```saida
  File "C:\estudos\programa.py", line 3
    total = 3 +
               ^
SyntaxError: invalid syntax
```

Nem `Começou` apareceu. Compare os três momentos em que um programa pode falhar:

| Momento | Exemplo | Pode ser capturado? |
|---|---|---|
| Antes de executar | `SyntaxError`, `IndentationError` | Não, dentro do próprio arquivo |
| Durante a execução | `ValueError`, `FileNotFoundError` | Sim |
| Nunca avisa | Fórmula errada, condição invertida | Não há o que capturar. Só testes revelam |

`SyntaxError` também é uma classe de exceção, e é possível capturá-la quando o código com defeito está em **outro** arquivo, no momento do `import`. Na prática, não faça isso: um erro de sintaxe se corrige, e não se trata.

## Uma exceção é um objeto {#objeto}

Você pode criar uma exceção, guardá-la em uma variável e examiná-la, sem que nada seja interrompido:

```repl
>>> erro = ValueError("idade inválida", -3)
>>> type(erro)
<class 'ValueError'>
>>> erro.args
('idade inválida', -3)
>>> str(ValueError("idade inválida"))
'idade inválida'
>>> ValueError("idade inválida")
ValueError('idade inválida')
```

- `args` é uma tupla com o que foi passado ao criar o objeto.
- `str(erro)`, que o `print` usa, dá a mensagem.
- `repr(erro)` mostra também o tipo, e por isso é mais útil ao investigar.

Criar não é lançar. Quem interrompe o programa é a instrução `raise`.

## A árvore {#arvore}

<figure class="diagrama"><svg viewBox="0 0 700 430" role="img" aria-label="Árvore das exceções. BaseException tem como filhas SystemExit, KeyboardInterrupt e Exception. De Exception descendem LookupError, com IndexError e KeyError; ArithmeticError, com ZeroDivisionError e OverflowError; ValueError, com UnicodeDecodeError e JSONDecodeError; OSError, com FileNotFoundError, FileExistsError e PermissionError; e outras, como TypeError, NameError e AttributeError">
<rect class="d-caixa" x="270" y="10" width="160" height="34" rx="6"/><text class="meio mono" x="350" y="32">BaseException</text>
<path class="d-traco" d="M350 44V62M110 78V62H590V78M350 62V78"/>
<rect class="d-verm" x="20" y="78" width="180" height="34" rx="6"/><text class="meio mono" x="110" y="100">KeyboardInterrupt</text>
<rect class="d-aqui" x="270" y="78" width="160" height="34" rx="6"/><text class="meio mono forte" x="350" y="100">Exception</text>
<rect class="d-verm" x="510" y="78" width="160" height="34" rx="6"/><text class="meio mono" x="590" y="100">SystemExit</text>
<text class="meio peq" x="110" y="130">Ctrl + C</text><text class="meio peq" x="590" y="130">sys.exit()</text>
<path class="d-traco" d="M350 112V160M85 176V160H617V176M262 160V176M440 160V176"/>
<rect class="d-azul" x="10" y="176" width="150" height="34" rx="6"/><text class="meio mono" x="85" y="198">LookupError</text>
<rect class="d-azul" x="187" y="176" width="150" height="34" rx="6"/><text class="meio mono" x="262" y="198">ArithmeticError</text>
<rect class="d-azul" x="365" y="176" width="150" height="34" rx="6"/><text class="meio mono" x="440" y="198">ValueError</text>
<rect class="d-azul" x="542" y="176" width="150" height="34" rx="6"/><text class="meio mono" x="617" y="198">OSError</text>
<path class="d-traco" d="M85 210V226M262 210V226M440 210V226M617 210V226"/>
<text class="meio mono peq" x="85" y="244">IndexError</text><text class="meio mono peq" x="85" y="264">KeyError</text>
<text class="meio mono peq" x="262" y="244">ZeroDivisionError</text><text class="meio mono peq" x="262" y="264">OverflowError</text>
<text class="meio mono peq" x="440" y="244">UnicodeDecodeError</text><text class="meio mono peq" x="440" y="264">JSONDecodeError</text>
<text class="meio mono peq" x="617" y="244">FileNotFoundError</text><text class="meio mono peq" x="617" y="264">FileExistsError</text><text class="meio mono peq" x="617" y="284">PermissionError</text>
<path class="d-traco" d="M350 160V322"/>
<rect class="d-caixa" x="60" y="322" width="580" height="60" rx="6"/><text class="meio mono peq" x="350" y="346">TypeError   NameError   AttributeError   AssertionError   ImportError</text><text class="meio mono peq" x="350" y="368">RuntimeError   SyntaxError   EOFError   MemoryError</text>
<text class="meio peq" x="350" y="410">As de cima, em azul, reúnem uma família. Estas descendem direto de Exception.</text>
</svg><figcaption>Uma seleção das classes mais frequentes. Tudo que o seu programa deve tratar está abaixo de <code>Exception</code>.</figcaption></figure>

Um objeto de uma subclasse **é também** um objeto da superclasse. Por isso, `except LookupError` captura `IndexError` e `KeyError`: o `except` funciona como um `isinstance`.

```python
def pegar(colecao, chave):
    """Devolve o item, ou None se a posição ou a chave não existir."""
    try:
        return colecao[chave]
    except LookupError:
        return None


print(pegar(["a", "b"], 1), pegar(["a", "b"], 7), pegar({"x": 1}, "y"))
```

```saida
b None None
```

## As famílias {#familias}

| Classe | Captura também | Quando aparece |
|---|---|---|
| `LookupError` | `IndexError`, `KeyError` | Posição ou chave inexistente |
| `ArithmeticError` | `ZeroDivisionError`, `OverflowError` | Conta impossível ou grande demais |
| `ValueError` | `UnicodeDecodeError`, `json.JSONDecodeError` | Tipo certo, conteúdo inaceitável |
| `OSError` | `FileNotFoundError`, `PermissionError`, `ConnectionError`, `TimeoutError` | O sistema operacional ou a rede recusou |
| `ImportError` | `ModuleNotFoundError` | O `import` falhou |
| `RuntimeError` | `RecursionError`, `NotImplementedError` | Problemas que não cabem nas outras |
| `NameError` | `UnboundLocalError` | Nome que não existe. É sempre um defeito do código |
| `TypeError` | nenhuma | Operação incompatível com o tipo. Quase sempre é um defeito |

A última coluna sugere uma divisão que vai orientar o módulo inteiro. `OSError` e a maioria dos `ValueError` vêm de **fora**: da pessoa, do disco, da rede. Um programa correto precisa conviver com eles. `NameError`, `TypeError` e `AttributeError` vêm de **dentro**: são defeitos, e a resposta certa é corrigir o código.

## O que fica fora de Exception {#fora}

`KeyboardInterrupt` e `SystemExit` descendem direto de `BaseException`. Não são erros: são **pedidos de encerramento**. O primeiro acontece quando a pessoa pressiona <kbd>Ctrl</kbd> + <kbd>C</kbd>. O segundo, quando o programa chama `sys.exit()`.

Eles ficaram de fora para que `except Exception` não os capture por acidente:

```python erro="Encerrado a pedido"
import sys

try:
    sys.exit("Encerrado a pedido.")
except Exception:
    print("Isto não aparece")
print("Nem isto")
```

```saida
Encerrado a pedido.
```

:::nota Opcional na primeira leitura
Há mais duas classes fora de `Exception`. `GeneratorExit` é usada internamente pelos generators, do módulo 9. `BaseExceptionGroup` e `ExceptionGroup` reúnem várias exceções em uma só, para programas que executam tarefas simultâneas. São capturadas com uma forma própria, `except*`. Você não precisará delas neste módulo.
:::

## Consultar a família {#consultar}

`issubclass` compara classes, e `__mro__`, a [ordem de busca](/modulos/05-poo/10-heranca.html) das superclasses, mostra a linhagem completa:

```repl
>>> issubclass(KeyError, LookupError)
True
>>> issubclass(KeyError, ValueError)
False
>>> [classe.__name__ for classe in FileNotFoundError.__mro__]
['FileNotFoundError', 'OSError', 'Exception', 'BaseException', 'object']
```

Para uma biblioteca que você não conhece, essa consulta diz em um segundo quais `except` servem.

## Exemplo prático: a linhagem de cada falha {#exemplo-pratico}

O programa provoca sete falhas e mostra a família de cada uma:

```python
import json
from collections.abc import Callable


def linhagem(erro: BaseException) -> str:
    """Descreve a família do erro, da classe mais geral à mais específica."""
    classes = type(erro).__mro__[:-1]
    return " > ".join(classe.__name__ for classe in reversed(classes))


operacoes: dict[str, Callable[[], object]] = {
    "converter": lambda: int("doze"),
    "posição": lambda: [10, 20][5],
    "chave": lambda: {"a": 1}["b"],
    "número enorme": lambda: 10**400 / 3,
    "arquivo": lambda: open("nada.txt", encoding="utf-8"),
    "JSON": lambda: json.loads("{"),
    "tipos": lambda: "idade: " + 30,
}

for nome, operacao in operacoes.items():
    try:
        operacao()
    except Exception as erro:
        print(f"{nome}: {linhagem(erro).removeprefix('BaseException > Exception > ')}")
```

```saida
converter: ValueError
posição: LookupError > IndexError
chave: LookupError > KeyError
número enorme: ArithmeticError > OverflowError
arquivo: OSError > FileNotFoundError
JSON: ValueError > JSONDecodeError
tipos: TypeError
```

**Análise.**

- `__mro__` termina em `object`, e a fatia `[:-1]` o retira.
- `10**400` é um inteiro válido, mas o resultado da divisão seria um `float`, que não chega a esse tamanho.
- O `except Exception` é aceitável aqui porque o objetivo é justamente examinar qualquer falha. Em um programa comum, ele costuma ser um engano, como mostra o [capítulo 8](08-boas-praticas.html).

## Erros comuns {#erros-comuns}

**Procurar o tipo pelo nome em português.** O nome da classe está na última linha do traceback. Copie-o de lá.

**Achar que `except ValueError` captura `TypeError`.** São irmãs, e não mãe e filha. `int("x")` gera a primeira, e `int([])`, a segunda.

**Capturar a família quando só um membro interessa.** `except OSError` inclui disco cheio e falta de permissão. Se a reação serve só para arquivo ausente, use `FileNotFoundError`.

**Esperar capturar um erro de sintaxe do próprio arquivo.** Ele impede a execução inteira.

## Boas práticas {#boas-praticas}

- Capture a classe mais específica para a qual a sua reação faz sentido.
- Use a superclasse quando a reação for a mesma para toda a família.
- Na dúvida sobre que erro uma função gera, provoque-o no modo interativo e leia a última linha.

## Exercícios {#exercicios}

:::exercicio basico Quem captura?
Para cada falha, diga quais destas classes a capturariam: `Exception`, `LookupError`, `ValueError`, `OSError`.

1. `"abc".index("z")`
2. `["a", "b"][2]`
3. `Path("x").read_text()`, com uma pasta chamada `x`
4. `b"\xff".decode("utf-8")`
5. `"5" + 5`

:::solucao
1. `ValueError` e `Exception`. O método `index` avisa com `ValueError` que não encontrou.
2. `LookupError` e `Exception`. O erro é `IndexError`.
3. `OSError` e `Exception`. No Windows, aparece `PermissionError`, e em outros sistemas, `IsADirectoryError`. Capturar a família resolve os dois.
4. `ValueError` e `Exception`. O erro é `UnicodeDecodeError`.
5. Só `Exception`, porque é `TypeError`.
:::
:::

:::exercicio basico Um parentesco
Com `issubclass`, mostre se cada uma destas classes é um tipo de `OSError`: `TimeoutError`, `KeyError` e `ConnectionError`.

:::solucao
```python
for classe in (TimeoutError, KeyError, ConnectionError):
    print(classe.__name__, issubclass(classe, OSError))
```

```saida
TimeoutError True
KeyError False
ConnectionError True
```

Classes são objetos comuns e podem ficar em uma tupla. Repare que `classe` aparece sem parênteses: nada está sendo criado.
:::
:::

:::exercicio basico Conta protegida
Escreva `calcular(operacao)`, que recebe uma função sem parâmetros, executa-a e devolve o resultado. Se a conta for impossível ou grande demais, devolve `"impossível"`, com **um só** `except`. Teste com `lambda: 10 / 4`, `lambda: 10 / 0` e `lambda: 10.0**400`.

:::solucao
```python
def calcular(operacao):
    """Executa a conta. Devolve "impossível" em qualquer erro de aritmética."""
    try:
        return operacao()
    except ArithmeticError:
        return "impossível"


print(calcular(lambda: 10 / 4))
print(calcular(lambda: 10 / 0))
print(calcular(lambda: 10.0**400))
```

```saida
2.5
impossível
impossível
```

`ArithmeticError` é a família de `ZeroDivisionError` e de `OverflowError`. Um erro de outra família, como `"a" / 2`, continuaria aparecendo, e é o que se quer.
:::
:::

:::exercicio intermediario Desenhar a árvore
Toda classe tem o método `__subclasses__()`, que devolve a lista das subclasses diretas. Escreva `desenhar(classe)`, recursiva, que mostra a classe e as descendentes, com dois espaços a mais por nível e em ordem alfabética. Teste com `ArithmeticError` e com `ConnectionError`.

:::solucao
```python
def desenhar(classe: type, nivel: int = 0) -> None:
    """Mostra a classe e todas as subclasses, com recuo por nível."""
    print("  " * nivel + classe.__name__)
    for filha in sorted(classe.__subclasses__(), key=lambda c: c.__name__):
        desenhar(filha, nivel + 1)


desenhar(ArithmeticError)
desenhar(ConnectionError)
```

```saida
ArithmeticError
  FloatingPointError
  OverflowError
  ZeroDivisionError
ConnectionError
  BrokenPipeError
  ConnectionAbortedError
  ConnectionRefusedError
  ConnectionResetError
```

O caso base está escondido no `for`: uma classe sem filhas devolve uma lista vazia, e o laço não executa. Experimente com `Exception`. A lista muda conforme os módulos importados, porque bibliotecas criam as próprias classes, como `json.JSONDecodeError`.
:::
:::

:::exercicio desafiador Um except que nunca executa
Escreva `inuteis(classes)`, que recebe as classes de uma sequência de `except`, na ordem em que aparecem, e devolve os nomes das que nunca serão usadas, por já estarem cobertas por uma anterior. Teste com `[FileNotFoundError, OSError, PermissionError, ValueError, UnicodeDecodeError]`.

:::solucao
```python
def inuteis(classes: list[type[BaseException]]) -> list[str]:
    """Devolve as classes já cobertas por outra que veio antes."""
    encontradas = []
    for posicao, classe in enumerate(classes):
        if any(issubclass(classe, anterior) for anterior in classes[:posicao]):
            encontradas.append(classe.__name__)
    return encontradas


print(inuteis([FileNotFoundError, OSError, PermissionError, ValueError, UnicodeDecodeError]))
print(inuteis([KeyError, LookupError, Exception]))
```

```saida
['PermissionError', 'UnicodeDecodeError']
[]
```

`FileNotFoundError` antes de `OSError` está certo: o específico vem primeiro. `PermissionError` depois de `OSError` nunca é alcançado. `issubclass(X, X)` é verdadeiro, e por isso uma classe repetida também é apontada.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Herança](/modulos/05-poo/10-heranca.html)
- Próximo passo: [try e except em detalhe](03-try-e-except.html)
- Documentação oficial: [exceções embutidas](https://docs.python.org/pt-br/3/library/exceptions.html), com a [hierarquia completa](https://docs.python.org/pt-br/3/library/exceptions.html#exception-hierarchy)


=== modulos/07-excecoes/03-try-e-except.html | try e except em detalhe | O que executa, o que é pulado e em que ordem, com vários except, acesso ao objeto da exceção e o tamanho certo do try.
## O que é {#o-que-e}

Você usa `try` e `except` desde o módulo 2. Este capítulo fecha as lacunas: o que acontece quando há vários `except`, como extrair informação da exceção e quanto código deve ficar dentro do `try`. São detalhes que separam um tratamento que ajuda de um que esconde defeitos.

## Como funciona {#como-funciona}

```texto
try:
    operação que pode falhar
except TipoA:
    reação à falha A
except (TipoB, TipoC) as erro:
    reação às falhas B e C, com acesso ao objeto
```

As regras, na ordem em que o Python as aplica:

1. O bloco `try` executa linha a linha. Se nada falhar, todos os `except` são ignorados.
2. Na primeira exceção, o restante do `try` é **abandonado**. Não há como voltar a ele.
3. Os `except` são testados de cima para baixo. Executa **o primeiro** que servir, e só ele.
4. Se nenhum servir, a exceção se propaga, como se o `try` não existisse.
5. Depois do `except`, o programa continua abaixo da estrutura inteira.

## Uma reação para cada falha {#varios}

```python
def dividir_pizza(fatias: str, pessoas: str) -> str:
    """Informa quantas fatias cabem a cada pessoa."""
    try:
        cada_uma = int(fatias) // int(pessoas)
    except ValueError:
        return "Use números inteiros."
    except ZeroDivisionError:
        return "É preciso ter alguém para comer."
    return f"{cada_uma} fatia(s) para cada pessoa."


print(dividir_pizza("8", "3"))
print(dividir_pizza("oito", "3"))
print(dividir_pizza("8", "0"))
```

```saida
2 fatia(s) para cada pessoa.
Use números inteiros.
É preciso ter alguém para comer.
```

Quando a reação é a mesma, reúna os tipos entre **parênteses**:

```python
def item_do_menu(opcoes: list[str], resposta: str) -> str | None:
    """Converte o número digitado na opção correspondente."""
    try:
        return opcoes[int(resposta) - 1]
    except (ValueError, IndexError):
        return None


menu = ["Jogar", "Recordes", "Sair"]
print(item_do_menu(menu, "2"), item_do_menu(menu, "dois"), item_do_menu(menu, "9"))
```

```saida
Recordes None None
```

:::nota Com ou sem parênteses
A partir do Python 3.14, `except ValueError, IndexError:` também é aceito, desde que não haja `as`. Você verá as duas formas. A versão com parênteses funciona em todas as versões e em todos os casos.
:::

Um detalhe deste exemplo: a resposta `"0"` devolveria `Sair`, porque a posição seria -1, que é válida em uma lista. Nenhuma exceção ocorre, e nenhum `except` ajuda. **Exceções só revelam o que o Python considera impossível.** As regras do seu programa continuam sendo responsabilidade de um `if`.

## A ordem importa {#ordem}

Como vale o primeiro que servir, o mais específico precisa vir antes:

```python
def abrir(nome: str) -> str:
    try:
        with open(nome, encoding="utf-8") as arquivo:
            return arquivo.read()
    except OSError:
        return "Falha do sistema."
    except FileNotFoundError:
        return "Arquivo não encontrado. Confira o nome."


print(abrir("nada.txt"))
```

```saida
Falha do sistema.
```

A mensagem útil nunca aparece, e o Python não avisa. Com as duas cláusulas trocadas de lugar, o resultado seria `Arquivo não encontrado. Confira o nome.`

## O objeto da exceção {#objeto}

Com `as`, a exceção fica disponível em uma variável. Além da mensagem, muitos tipos guardam **dados** sobre a falha:

```python
import json

try:
    json.loads('{"nome": "Lia",\n "pontos": }')
except json.JSONDecodeError as erro:
    print(f"Linha {erro.lineno}, coluna {erro.colno}: {erro.msg}")

try:
    open("fotos.txt", encoding="utf-8")
except OSError as erro:
    print(f"Arquivo: {erro.filename}. Motivo: {erro.strerror}")
```

```saida
Linha 2, coluna 12: Expecting value
Arquivo: fotos.txt. Motivo: No such file or directory
```

| Tipo | Atributos úteis |
|---|---|
| Todos | `args` |
| `OSError` | `filename`, `strerror` e `errno`, o número do erro no sistema |
| `json.JSONDecodeError` | `lineno`, `colno` e `msg` |
| `UnicodeDecodeError` | `start`, a posição do byte, e `encoding` |

Use os atributos em vez de procurar palavras dentro da mensagem. O texto pode mudar de uma versão do Python para outra. Os atributos, não.

**O caso do `KeyError`.** A mensagem é só a chave, com aspas, e isso confunde:

```python
precos = {"café": 5}
try:
    print(precos["chá"])
except KeyError as erro:
    print("Mostrado com print:", erro)
    print("Use o atributo:", erro.args[0])
```

```saida
Mostrado com print: 'chá'
Use o atributo: chá
```

**A variável é apagada.** Ao sair do `except`, o nome usado no `as` deixa de existir:

```python erro="NameError"
try:
    int("x")
except ValueError as erro:
    print("Dentro:", erro)
print("Fora:", erro)
```

```saida
Dentro: invalid literal for int() with base 10: 'x'
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 5, in <module>
    print("Fora:", erro)
                   ^^^^
NameError: name 'erro' is not defined
```

A exceção guarda uma referência às variáveis das funções por onde passou, e apagá-la libera essa memória. Se precisar dela depois, guarde o que interessa em outra variável, como `problema = str(erro)`.

## O tamanho do try {#tamanho}

O `try` deve conter a operação que pode falhar **da forma que o `except` espera**, e quase nada mais. Este programa ajusta a posição de um corredor:

```python
LARGADA = ["Ana", "Bia", "Caio"]


def trocar_raia(nome: str, nova: str) -> str:
    try:
        raia = int(nova)
        atual = LARGADA.index(nome)
        return f"{nome} vai da raia {atual + 1} para a {raia}."
    except ValueError:
        return "A raia precisa ser um número."


print(trocar_raia("Bia", "3"))
print(trocar_raia("Bia", "três"))
print(trocar_raia("Davi", "3"))
```

```saida
Bia vai da raia 2 para a 3.
A raia precisa ser um número.
A raia precisa ser um número.
```

A última mensagem está errada. A raia era um número. Quem falhou foi `index`, que também gera `ValueError` ao não encontrar o nome. Com um `try` para cada operação, cada falha recebe a própria explicação:

```python
LARGADA = ["Ana", "Bia", "Caio"]


def trocar_raia(nome: str, nova: str) -> str:
    try:
        raia = int(nova)
    except ValueError:
        return "A raia precisa ser um número."
    if nome not in LARGADA:
        return f"{nome} não está na prova."
    return f"{nome} vai da raia {LARGADA.index(nome) + 1} para a {raia}."


print(trocar_raia("Davi", "3"))
```

```saida
Davi não está na prova.
```

A pergunta a fazer para cada linha dentro do `try` é: **se esta linha gerar este erro, a reação continua correta?** Se não, ela deve sair.

## Dentro ou fora do laço {#dentro-ou-fora}

A posição do `try` decide o que acontece com os itens seguintes:

```python
leituras = ["21.5", "erro", "23.0"]

# Fora: a primeira falha encerra tudo
validas = []
try:
    for leitura in leituras:
        validas.append(float(leitura))
except ValueError:
    print("Interrompido.")
print("Fora: ", validas)

# Dentro: cada item falha sozinho
validas = []
for leitura in leituras:
    try:
        validas.append(float(leitura))
    except ValueError:
        print("Ignorada:", repr(leitura))
print("Dentro:", validas)
```

```saida
Interrompido.
Fora:  [21.5]
Ignorada: 'erro'
Dentro: [21.5, 23.0]
```

| Posição | Quando usar |
|---|---|
| **Fora** do laço | Um item ruim invalida o conjunto, como um passo de uma receita ou uma transferência |
| **Dentro** do laço | Os itens são independentes, como linhas de um relatório ou fotos de uma pasta |

Com o `try` dentro, conte ou liste o que foi ignorado. Um relatório que perde linhas em silêncio é pior do que um que não sai.

## Exemplo prático: uma calculadora que explica {#exemplo-pratico}

```python arquivo="calculadora.py"
OPERACOES = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "x": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


def calcular(expressao: str) -> float:
    """Calcula algo como '12 / 4'.

    Gera ValueError se o formato estiver errado, KeyError se a operação
    não existir e ZeroDivisionError se o divisor for zero.
    """
    esquerda, sinal, direita = expressao.replace(",", ".").split()
    return OPERACOES[sinal](float(esquerda), float(direita))


def responder(expressao: str) -> str:
    """Devolve o resultado ou uma explicação do que corrigir."""
    try:
        resultado = calcular(expressao)
    except ZeroDivisionError:
        return "Não existe divisão por zero."
    except KeyError as erro:
        return f"Não conheço a operação {erro.args[0]}. Use {', '.join(OPERACOES)}."
    except ValueError:
        return "Escreva dois números e uma operação, com espaços: 12 / 4"
    return f"{resultado:g}".replace(".", ",")


for expressao in ("12 / 4", "2,5 x 3", "7 / 0", "2 ^ 8", "12/4", "dois + 2"):
    print(f"{expressao:<9} {responder(expressao)}")
```

```saida
12 / 4    3
2,5 x 3   7,5
7 / 0     Não existe divisão por zero.
2 ^ 8     Não conheço a operação ^. Use +, -, x, /.
12/4      Escreva dois números e uma operação, com espaços: 12 / 4
dois + 2  Escreva dois números e uma operação, com espaços: 12 / 4
```

**Análise.**

- `calcular` tem duas linhas e nenhum `try`. Ela descreve o caso normal, e a documentação diz o que pode dar errado.
- `ValueError` cobre duas falhas: quantidade errada de partes, ao desempacotar, e número inválido, em `float`. A reação é a mesma, e por isso não há motivo para separá-las.
- Os três tipos não têm parentesco entre si, e a ordem dos `except` é livre.
- O `try` protege só a chamada. A formatação do resultado ficou fora.

## Erros comuns {#erros-comuns}

**Escrever `except ValueError or TypeError`.** O Python calcula `ValueError or TypeError`, que resulta em `ValueError`, e só esse é capturado. Use uma tupla.

**Supor que o `try` recomeça.** Depois do `except`, o programa segue em frente. Para tentar outra vez, é preciso um laço.

**Usar no `except` uma variável criada no `try`.** Se a falha aconteceu antes da atribuição, a variável não existe, e surge um `NameError` no lugar da explicação.

**Mostrar a mensagem original à pessoa.** `invalid literal for int() with base 10: 'x'` é para quem programa.

## Boas práticas {#boas-praticas}

- Um `try` curto, um tipo específico, uma reação útil. Se faltar um dos três, repense.
- Documente na docstring as exceções que a função gera de propósito.
- Do mais específico para o mais geral.
- Dados da falha vêm dos atributos, e não do texto da mensagem.

## Exercícios {#exercicios}

:::exercicio basico Preveja a saída
```python
def testar(valor):
    try:
        print("A", end=" ")
        resultado = 10 / int(valor)
        print("B", end=" ")
    except ValueError:
        print("C", end=" ")
    except ZeroDivisionError:
        print("D", end=" ")
    print("E")


testar("5")
testar("cinco")
testar("0")
```

:::solucao
```texto
A B E
A C E
A D E
```

O `A` aparece sempre, porque vem antes do ponto da falha. O `B`, só quando nada falha. Em cada chamada, no máximo um `except` executa.
:::
:::

:::exercicio basico Idade em meses
Escreva `em_meses(texto)`, que recebe uma idade em anos e devolve o total de meses. Se o texto não for um número inteiro, devolve `None`.

:::solucao
```python
def em_meses(texto: str) -> int | None:
    """Converte anos em meses, ou devolve None."""
    try:
        anos = int(texto)
    except ValueError:
        return None
    return anos * 12


print(em_meses("7"), em_meses("sete"), em_meses(""))
```

```saida
84 None None
```

A multiplicação ficou fora do `try`, porque não pode gerar `ValueError`.
:::
:::

:::exercicio basico Música pelo número
Com `faixas = ["Abertura", "Chuva", "Estrada"]`, escreva `tocar(numero)`, que recebe um texto. Mostre `Tocando: Chuva`, `Digite um número.` ou `Não existe a faixa 9.`, conforme o caso.

:::solucao
```python
faixas = ["Abertura", "Chuva", "Estrada"]


def tocar(numero: str) -> None:
    try:
        posicao = int(numero)
    except ValueError:
        print("Digite um número.")
        return
    if not 1 <= posicao <= len(faixas):
        print(f"Não existe a faixa {posicao}.")
        return
    print("Tocando:", faixas[posicao - 1])


tocar("2")
tocar("dois")
tocar("9")
tocar("0")
```

```saida
Tocando: Chuva
Digite um número.
Não existe a faixa 9.
Não existe a faixa 0.
```

Capturar `IndexError` funcionaria para 9, mas não para 0: `faixas[-1]` existe. O `if` cobre os dois.
:::
:::

:::exercicio basico Onde está o defeito do JSON
Escreva `conferir(texto)`, que devolve `"ok"` se o texto for um JSON válido ou uma mensagem como `linha 2, coluna 1`. Teste com `"[1, 2]"` e com `"[1,\n]"`.

:::solucao
```python
import json


def conferir(texto: str) -> str:
    try:
        json.loads(texto)
    except json.JSONDecodeError as erro:
        return f"linha {erro.lineno}, coluna {erro.colno}"
    return "ok"


print(conferir("[1, 2]"))
print(conferir("[1,\n]"))
```

```saida
ok
linha 1, coluna 3
```

O segundo resultado aponta a vírgula da linha 1, e não o colchete da linha 2. É a vírgula que sobra antes do fechamento que o JSON não aceita. Uma posição de erro indica onde o leitor desistiu, e o defeito pode estar ali ou um pouco antes.
:::
:::

:::exercicio intermediario Conserte os três problemas
A função abaixo deveria calcular a média das notas de um aluno. Encontre os três problemas do tratamento de erros e corrija.

```python
NOTAS = {"Ana": [8, 9], "Rui": []}


def media(nome):
    try:
        notas = NOTAS[nome]
        resultado = sum(notas) / len(notas)
        return f"{nome}: {resultado:.1f}"
    except Exception:
        return "Erro"
    except KeyError:
        return "Aluno não encontrado"


print(media("Ana"), media("Rui"), media("Lia"), sep="\n")
```

```saida
Ana: 8.5
Erro
Erro
```

:::solucao
1. `except Exception` vem primeiro e torna o `KeyError` inalcançável.
2. `"Erro"` não diz nada, e a captura ampla esconderia também um defeito do código.
3. Uma lista vazia não foi prevista. `ZeroDivisionError` é só o sintoma: a situação real é "sem notas", e um `if` a descreve melhor.

```python
NOTAS = {"Ana": [8, 9], "Rui": []}


def media(nome: str) -> str:
    try:
        notas = NOTAS[nome]
    except KeyError:
        return f"{nome}: não encontrado"
    if not notas:
        return f"{nome}: sem notas"
    return f"{nome}: {sum(notas) / len(notas):.1f}"


print(media("Ana"), media("Rui"), media("Lia"), sep="\n")
```

```saida
Ana: 8.5
Rui: sem notas
Lia: não encontrado
```
:::
:::

:::exercicio intermediario Tudo ou nada
Uma receita só pode ser preparada se todas as quantidades forem válidas. Escreva `ler_receita(linhas)`, que recebe textos como `"farinha: 200"` e devolve um dicionário. Se uma linha estiver errada, nada é devolvido: a função gera `ValueError` com o número e o conteúdo da linha. Depois responda: por que aqui o erro não pode ser apenas ignorado?

:::solucao
```python
def ler_receita(linhas: list[str]) -> dict[str, int]:
    """Converte 'ingrediente: gramas'. Uma linha inválida invalida a receita."""
    receita = {}
    for numero, linha in enumerate(linhas, start=1):
        nome, separador, gramas = linha.partition(":")
        if not separador or not nome.strip() or not gramas.strip().isdecimal():
            raise ValueError(f"linha {numero} inválida: {linha!r}")
        receita[nome.strip()] = int(gramas)
    return receita


for linhas in (["farinha: 200", "açúcar: 50"], ["farinha: 200", "açúcar: um pouco"]):
    try:
        print(ler_receita(linhas))
    except ValueError as erro:
        print("Receita recusada,", erro)
```

```saida
{'farinha': 200, 'açúcar': 50}
Receita recusada, linha 2 inválida: 'açúcar: um pouco'
```

Ignorar a linha produziria um bolo sem açúcar, e ninguém seria avisado. Quando os itens dependem uns dos outros, uma resposta incompleta é pior do que nenhuma.
:::
:::

:::exercicio desafiador Caminho dentro dos dados
Respostas de serviços da internet chegam como dicionários e listas aninhados. Escreva `buscar(dados, caminho, padrao=None)`, em que `caminho` é um texto como `"usuario.cidades.0.nome"`. Números indicam posições de listas. Se qualquer parte não existir, devolve o padrão. Um valor `None` que **existe** nos dados deve ser devolvido, e não confundido com ausência.

:::solucao Travou? Uma dica
Comece com `atual = dados` e avance uma parte por vez. Liste o que pode falhar em cada passo: a chave não existe, a posição não existe, o texto não é um número e o valor atual não aceita colchetes. São quatro tipos de exceção, e a reação é a mesma.
:::

:::solucao
```python
from typing import Any


def buscar(dados: Any, caminho: str, padrao: Any = None) -> Any:
    """Segue o caminho pelos dados aninhados, ou devolve o padrão."""
    atual = dados
    for parte in caminho.split("."):
        try:
            atual = atual[int(parte)] if isinstance(atual, list) else atual[parte]
        except (KeyError, IndexError, ValueError, TypeError):
            return padrao
    return atual


resposta = {"usuario": {"nome": "Lia", "fone": None, "cidades": [{"nome": "Natal"}, {"nome": "Recife"}]}}
print(buscar(resposta, "usuario.cidades.1.nome"))
print(buscar(resposta, "usuario.cidades.5.nome", "?"))
print(buscar(resposta, "usuario.cidades.nome", "?"))
print(buscar(resposta, "usuario.nome.primeiro", "?"))
print(buscar(resposta, "usuario.fone", "?"))
```

```saida
Recife
?
?
?
None
```

- `"usuario.cidades.nome"` gera `ValueError`, porque `int("nome")` falha.
- `"usuario.nome.primeiro"` gera `TypeError`, porque uma string não aceita texto entre colchetes.
- Capturar `TypeError` é raro e, aqui, justificado: os dados vêm de fora, e o formato deles é justamente a dúvida. O `try` tem uma linha só, e não há outro defeito que ele possa esconder.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Hierarquia de exceções](02-hierarquia.html)
- Próximo passo: [else e finally](04-else-e-finally.html)
- [Validação de entradas](/modulos/02-fundamentos/23-validacao.html)
- Documentação oficial: [a instrução `try`](https://docs.python.org/pt-br/3/reference/compound_stmts.html#the-try-statement)


=== modulos/07-excecoes/04-else-e-finally.html | else e finally | O que fazer só quando tudo deu certo e o que fazer de qualquer jeito.
## O que é {#o-que-e}

A estrutura `try` aceita mais duas partes, ambas opcionais:

- `else` executa quando o `try` termina **sem** exceção;
- `finally` executa **sempre**, com exceção ou sem ela.

```texto
try:
    operação que pode falhar
except Tipo:
    reação à falha
else:
    continuação, só se não houve falha
finally:
    limpeza, em qualquer caso
```

A ordem é fixa: `try`, `except`, `else`, `finally`. O `else` exige ao menos um `except`. O `finally` pode acompanhar um `try` sem `except`.

## Os caminhos possíveis {#caminhos}

```python
def testar(texto):
    print(f"[{texto}]", end=" ")
    try:
        numero = int(texto)
    except ValueError:
        print("except", end=" ")
    else:
        print(f"else com {numero}", end=" ")
    finally:
        print("finally", end=" ")
    print("depois")


testar("7")
testar("sete")
```

```saida
[7] else com 7 finally depois
[sete] except finally depois
```

<figure class="diagrama"><svg viewBox="0 0 700 250" role="img" aria-label="Três caminhos a partir do try. Sem falha: else, finally e depois. Com falha capturada: except, finally e depois. Com falha não capturada: finally, e a exceção continua a propagar">
<rect class="d-caixa" x="10" y="95" width="110" height="50" rx="6"/><text class="meio mono forte" x="65" y="125">try</text>
<path class="d-seta" d="M120 105L207 47"/><path class="d-seta" d="M120 120H207"/><path class="d-seta" d="M120 135L207 205"/>
<text class="meio peq" x="140" y="62">sem falha</text><text class="meio peq" x="165" y="112">capturada</text><text class="meio peq" x="130" y="190">não capturada</text>
<rect class="d-verde" x="210" y="22" width="120" height="46" rx="6"/><text class="meio mono" x="270" y="50">else</text>
<rect class="d-verm" x="210" y="97" width="120" height="46" rx="6"/><text class="meio mono" x="270" y="125">except</text>
<path class="d-seta" d="M330 45L417 102"/><path class="d-seta" d="M330 120H417"/><path class="d-seta" d="M213 207H395L422 145"/>
<rect class="d-aqui" x="420" y="97" width="120" height="46" rx="6"/><text class="meio mono forte" x="480" y="125">finally</text>
<path class="d-seta" d="M540 112L587 72"/><path class="d-seta" d="M540 130L587 170"/>
<rect class="d-caixa" x="590" y="40" width="102" height="50" rx="6"/><text class="meio peq" x="641" y="62">o programa</text><text class="meio peq" x="641" y="78">continua</text>
<rect class="d-verm" x="590" y="152" width="102" height="50" rx="6"/><text class="meio peq" x="641" y="174">a exceção</text><text class="meio peq" x="641" y="190">segue subindo</text>
</svg><figcaption>Todos os caminhos passam pelo <code>finally</code>, inclusive o da falha que ninguém capturou.</figcaption></figure>

## else: manter o try pequeno {#else}

O `else` resolve um problema do capítulo anterior. Você quer proteger **uma** linha, mas há trabalho a fazer em seguida que só faz sentido se ela funcionou. Colocar esse trabalho dentro do `try` o deixaria protegido por engano:

```python
import json


def resumir(texto: str) -> str:
    """Resume uma lista de tarefas em JSON."""
    try:
        tarefas = json.loads(texto)
    except ValueError:
        resumo = "conteúdo inválido"
    else:
        feitas = sum(1 for tarefa in tarefas if tarefa["feita"])
        resumo = f"{feitas} de {len(tarefas)} concluídas"
    return resumo


print(resumir('[{"nome": "Lixo", "feita": true}, {"nome": "Louça", "feita": false}]'))
print(resumir("[{"))
```

```saida
1 de 2 concluídas
conteúdo inválido
```

Uma exceção gerada no `else` **não** é capturada pelos `except` da mesma estrutura. É exatamente o que se quer: o que falhar ali não tem nada a ver com a leitura do JSON.

**Quando ele é dispensável.** Se o `except` termina com `return`, `continue` ou `raise`, o código que vem depois já só executa em caso de sucesso:

```texto
try:                                try:
    numero = int(texto)                 numero = int(texto)
except ValueError:                  except ValueError:
    return None                         print("inválido")
return numero * 2                   else:
                                        print(numero * 2)
   sem else                            com else
```

As duas formas são corretas. Muitos programadores preferem a da esquerda, por ter menos recuo. Use o `else` quando o `except` **não** interrompe o fluxo.

## finally: a limpeza garantida {#finally}

O `finally` serve para **desfazer** algo que o programa fez: fechar, apagar um arquivo temporário, devolver uma configuração ao estado anterior. Ele executa até quando há um `return` no caminho:

```python
def contar() -> str:
    try:
        print("1. dentro do try")
        return "3. valor devolvido"
    finally:
        print("2. no finally, antes de entregar o valor")


print(contar())
```

```saida
1. dentro do try
2. no finally, antes de entregar o valor
3. valor devolvido
```

E quando a exceção não é capturada:

```python erro="ZeroDivisionError"
def medir(distancia, tempo):
    print("Sensor ligado")
    try:
        return distancia / tempo
    finally:
        print("Sensor desligado")


medir(100, 0)
```

```saida
Sensor ligado
Sensor desligado
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 9, in <module>
    medir(100, 0)
    ~~~~~^^^^^^^^
  File "C:\estudos\programa.py", line 4, in medir
    return distancia / tempo
           ~~~~~~~~~~^~~~~~~
ZeroDivisionError: division by zero
```

O `finally` **não trata** nada. Ele limpa e deixa a exceção seguir. Por isso, `try` com `finally` e sem `except` é uma combinação comum: "não sei resolver, mas não vou deixar bagunça".

:::nota Existe algo que impeça o finally?
Sim: queda de energia, o encerramento forçado pelo sistema e a função `os._exit`. O `finally` é uma garantia dentro do programa, e não contra o mundo exterior.
:::

## finally ou with? {#finally-ou-with}

O `with`, do [módulo 6](/modulos/06-strings-datas-arquivos/08-with-e-context-managers.html), é um `try` com `finally` pronto, guardado dentro de um objeto. Use-o sempre que existir um gerenciador de contexto para o recurso, como no caso dos arquivos. O `finally` é para o que não tem um, ou para uma limpeza que só acontece naquele lugar.

## Exemplo prático: um programa por vez {#exemplo-pratico}

Um programa de backup não pode ser executado duas vezes ao mesmo tempo, ou as cópias se misturam. Uma solução simples é criar um **arquivo de trava** no início e apagá-lo no final. Se ele já existir, outra execução está em andamento:

```python arquivo="backup.py"
from collections.abc import Callable
from pathlib import Path

TRAVA = Path("backup.trava")


def executar_sozinho(tarefa: Callable[[], None]) -> bool:
    """Executa a tarefa se nenhuma outra estiver em andamento. Informa se executou."""
    try:
        open(TRAVA, "x").close()
    except FileExistsError:
        return False
    try:
        tarefa()
    finally:
        TRAVA.unlink()
    return True


def copiar() -> None:
    print("Copiando. A trava existe?", TRAVA.exists())
    print("Uma segunda execução agora:", executar_sozinho(lambda: print("não deveria aparecer")))


def copiar_com_defeito() -> None:
    raise OSError("disco cheio")


print("Executou:", executar_sozinho(copiar))
try:
    executar_sozinho(copiar_com_defeito)
except OSError as erro:
    print(f"Falhou ({erro}), e a trava ficou para trás? {TRAVA.exists()}")
```

```saida
Copiando. A trava existe? True
Uma segunda execução agora: False
Executou: True
Falhou (disco cheio), e a trava ficou para trás? False
```

**Análise.**

- O modo `"x"` cria o arquivo **ou** falha, em uma só operação. Verificar antes com `exists()` deixaria uma brecha entre a pergunta e a criação.
- São dois `try` separados, e a separação é essencial. Se a criação da trava estivesse no mesmo bloco do `finally`, a segunda execução, ao ser recusada, apagaria a trava da **primeira**.
- `executar_sozinho` não sabe o que fazer com um disco cheio, e não finge saber. Só garante que a trava não fique para trás.
- Há um limite: se faltar energia, a trava permanece e bloqueia a próxima execução. Programas reais guardam nela a data ou o número do processo, para reconhecer uma trava abandonada.

## Erros comuns {#erros-comuns}

**`return` dentro do `finally`.** Ele substitui o valor que seria devolvido e, pior, **descarta a exceção** que estivesse a caminho. Desde o Python 3.14, a linha gera um aviso, `SyntaxWarning`:

```python erro="SyntaxWarning"
def converter(texto):
    try:
        return int(texto)
    finally:
        return 0


print(converter("42"), converter("quarenta"))
```

```texto
0 0
```

O 42 desapareceu, e a falha de `"quarenta"` também. O mesmo vale para `break` e `continue` que saiam do `finally`.

**Colocar no `finally` o que só vale em caso de sucesso.** Uma mensagem como "Gravado!" no `finally` aparece até quando a gravação falhou. O lugar dela é o `else`.

**Preparar o recurso dentro do `try`.** Se `arquivo = open(...)` estiver dentro do `try` e falhar, o `finally` tentará fechar uma variável que não existe. Prepare antes, proteja depois.

**Uma limpeza que também pode falhar.** Uma exceção gerada no `finally` ocupa o lugar da original. Mantenha-o curto.

## Boas práticas {#boas-praticas}

- `finally` só para limpeza, sem `return` e sem decisões.
- `with` quando houver um gerenciador de contexto.
- `else` quando o `except` não sai da função nem do laço.
- Uma estrutura com as quatro partes costuma estar fazendo demais. Veja se cabe dividi-la em duas funções.

## Exercícios {#exercicios}

:::exercicio basico Preveja a saída
```python
def etapa(n):
    try:
        if n == 2:
            raise ValueError
        print(n, "ok")
    except ValueError:
        print(n, "falhou")
    else:
        print(n, "seguiu")
    finally:
        print(n, "limpou")


for n in (1, 2):
    etapa(n)
```

:::solucao
```texto
1 ok
1 seguiu
1 limpou
2 falhou
2 limpou
```

`raise ValueError`, sem parênteses, também é válido: o Python cria o objeto sozinho, sem mensagem.
:::
:::

:::exercicio basico Cada linha no seu lugar
Distribua estas quatro ações entre `try`, `except`, `else` e `finally`, para enviar uma foto: `mostrar("Enviada!")`, `enviar(foto)`, `esconder_barra_de_progresso()` e `mostrar("Sem conexão")`.

:::solucao
```texto
try:
    enviar(foto)
except ConnectionError:
    mostrar("Sem conexão")
else:
    mostrar("Enviada!")
finally:
    esconder_barra_de_progresso()
```

A barra precisa sumir nos dois casos. A mensagem de sucesso, só em um.
:::
:::

:::exercicio basico Quantas deram certo
Com `respostas = ["12", "x", "7", ""]`, percorra a lista somando os números válidos. Use `else` para somar e contar. Ao final, mostre `2 válidas, soma 19`.

:::solucao
```python
respostas = ["12", "x", "7", ""]
validas = soma = 0
for resposta in respostas:
    try:
        numero = int(resposta)
    except ValueError:
        print("Ignorada:", repr(resposta))
    else:
        validas += 1
        soma += numero
print(f"{validas} válidas, soma {soma}")
```

```saida
Ignorada: 'x'
Ignorada: ''
2 válidas, soma 19
```

Sem o `else`, seria preciso um `continue` no `except`. As duas formas servem.
:::
:::

:::exercicio basico Luz acesa
Crie `com_luz(acao)`, que mostra `Luz acesa`, executa a ação e mostra `Luz apagada`, mesmo que a ação falhe. Ela não captura nada. Teste com uma ação que funciona e com outra que gera `ValueError`, capturado por quem chamou.

:::solucao
```python
def com_luz(acao):
    """Acende, executa e apaga, em qualquer caso."""
    print("Luz acesa")
    try:
        acao()
    finally:
        print("Luz apagada")


com_luz(lambda: print("  lendo"))
try:
    com_luz(lambda: int("página"))
except ValueError:
    print("A leitura falhou.")
```

```saida
Luz acesa
  lendo
Luz apagada
Luz acesa
Luz apagada
A leitura falhou.
```

A luz foi apagada **antes** de o `except` de fora executar. A limpeza acontece no caminho da exceção.
:::
:::

:::exercicio intermediario Configuração emprestada
O objeto abaixo representa a tela de um aplicativo. Escreva `com_zoom(tela, zoom, acao)`, que muda o zoom, executa a ação, devolve o resultado dela e restaura o zoom **anterior**, qualquer que fosse, mesmo em caso de falha.

```python
class Tela:
    def __init__(self, zoom: int = 100) -> None:
        self.zoom = zoom
```

:::solucao
```python
from collections.abc import Callable
from typing import Any


class Tela:
    def __init__(self, zoom: int = 100) -> None:
        self.zoom = zoom


def com_zoom(tela: Tela, zoom: int, acao: Callable[[], Any]) -> Any:
    """Executa a ação com outro zoom e devolve a tela ao estado anterior."""
    anterior = tela.zoom
    tela.zoom = zoom
    try:
        return acao()
    finally:
        tela.zoom = anterior


tela = Tela(125)
print(com_zoom(tela, 300, lambda: f"foto com zoom {tela.zoom}"), "| depois:", tela.zoom)
try:
    com_zoom(tela, 50, lambda: 1 / 0)
except ZeroDivisionError:
    print("falhou | depois:", tela.zoom)
```

```saida
foto com zoom 300 | depois: 125
falhou | depois: 125
```

Guardar o valor anterior é o que faz a função servir para qualquer tela. Restaurar sempre para 100 seria um defeito difícil de notar, porque funcionaria na maioria dos testes.
:::
:::

:::exercicio desafiador Do finally ao with
Transforme a trava do exemplo prático em uma classe `Trava(caminho)`, usada assim:

```texto
with Trava(Path("backup.trava")):
    copiar()
```

Se a trava já existir, entrar no bloco gera `RuntimeError` com a mensagem `já existe uma execução em andamento`, **sem** apagar a trava da outra execução. Mostre que a trava some em caso de falha.

:::solucao Travou? Uma dica
`__enter__` cria o arquivo, e `__exit__` o apaga. Se `__enter__` gerar uma exceção, o Python não chama `__exit__`. Essa regra resolve sozinha a parte mais difícil do enunciado.
:::

:::solucao
```python
from pathlib import Path
from typing import Self


class Trava:
    """Impede duas execuções ao mesmo tempo, com um arquivo."""

    def __init__(self, caminho: Path) -> None:
        self._caminho = caminho

    def __enter__(self) -> Self:
        try:
            open(self._caminho, "x").close()
        except FileExistsError:
            raise RuntimeError("já existe uma execução em andamento")
        return self

    def __exit__(self, tipo, erro, rastro) -> None:
        self._caminho.unlink()


caminho = Path("backup.trava")
with Trava(caminho):
    print("Primeira execução")
    try:
        with Trava(caminho):
            print("não deveria aparecer")
    except RuntimeError as erro:
        print("Segunda:", erro)
    print("A trava da primeira continua lá?", caminho.exists())

try:
    with Trava(caminho):
        raise OSError("disco cheio")
except OSError:
    print("Depois da falha, existe?", caminho.exists())
```

```saida
Primeira execução
Segunda: já existe uma execução em andamento
A trava da primeira continua lá? True
Depois da falha, existe? False
```

O `with` só assume a responsabilidade de limpar **depois** que a preparação termina. Por isso, a segunda execução não apaga a trava alheia. O `raise` dentro do `except` é o assunto do próximo capítulo, que mostra como completá-lo.
:::
:::

## Conteúdos relacionados {#relacionados}

- [with e context managers](/modulos/06-strings-datas-arquivos/08-with-e-context-managers.html)
- Próximo passo: [raise e encadeamento](05-raise-e-encadeamento.html)
- Documentação oficial: [definindo ações de limpeza](https://docs.python.org/pt-br/3/tutorial/errors.html#defining-clean-up-actions)


=== modulos/07-excecoes/05-raise-e-encadeamento.html | raise e encadeamento com raise from | Lançar a exceção certa com a mensagem certa, deixar passar o que não é seu e explicar uma falha sem perder a causa.
## O que é {#o-que-e}

`raise` lança uma exceção. Você já o usa para recusar valores. Aqui ele ganha três usos novos: **relançar** uma exceção depois de fazer algo com ela, **traduzir** um erro técnico em outro mais claro sem perder o original e **acrescentar informação** a uma falha em andamento.

## Por que lançar {#por-que-existe}

Uma função que não consegue cumprir o que promete tem três saídas:

| Saída | O que acontece se quem chamou esquecer de conferir |
|---|---|
| Devolver um valor especial, como `-1` ou `None` | O valor errado entra nos cálculos seguintes |
| Exibir uma mensagem e continuar | Ninguém sabe que houve um problema |
| Lançar uma exceção | O programa para no ponto exato, com o motivo |

A exceção é a única que **não pode ser ignorada por esquecimento**. Este é o preço de ignorar:

```python
def posicao_de(nome, fila):
    """Devolve a posição, ou -1 se não encontrar."""
    return fila.index(nome) if nome in fila else -1


fila = ["Ana", "Bia", "Caio"]
atendido = fila.pop(posicao_de("Davi", fila))
print("Atendido:", atendido)
```

```saida
Atendido: Caio
```

Davi não está na fila, e Caio foi atendido no lugar dele, porque `-1` é uma posição válida. Nada indicou o engano.

## Sintaxe {#sintaxe}

```texto
raise ValueError("mensagem")      lança um objeto novo
raise                             dentro de um except, relança o atual
raise Novo("mensagem") from erro  lança um novo e registra a causa
raise Novo("mensagem") from None  lança um novo e oculta o original
```

## Escolher o tipo {#tipo}

| Situação | Tipo |
|---|---|
| O valor tem o tipo certo, mas não serve | `ValueError` |
| O argumento é de um tipo que não serve | `TypeError` |
| A chave ou a posição não existe | `KeyError` ou `IndexError` |
| A operação não cabe no estado atual do objeto, como retirar de uma pilha vazia | `RuntimeError` ou uma exceção própria |
| Uma regra do seu programa foi violada | Uma exceção própria, assunto do [próximo capítulo](06-excecoes-personalizadas.html) |

Evite `raise Exception("...")`. Quem quiser capturá-la será obrigado a capturar tudo.

## Uma boa mensagem {#mensagem}

Uma mensagem útil responde a três perguntas: o que não serve, qual valor chegou e o que era esperado.

| Mensagem | Problema |
|---|---|
| `"erro"` | Não diz nada |
| `"valor inválido"` | Qual? Inválido por quê? |
| `f"volume inválido: {volume}"` | Com um texto vazio, aparece `volume inválido: ` e parece que falta algo |
| `f"volume deve estar entre 0 e 100, e não {volume!r}"` | Completa. `!r` mostra as aspas e revela textos vazios e espaços |

## Relançar: fazer algo e deixar passar {#relancar}

Às vezes, você precisa reagir a uma falha sem pretender resolvê-la. `raise` sozinho, dentro do `except`, devolve a **mesma** exceção ao caminho, com o traceback original:

```python
def baixar(fotos, acao):
    """Aplica a ação a cada foto. Se uma falhar, informa o progresso e deixa o erro passar."""
    for feitas, foto in enumerate(fotos):
        try:
            acao(foto)
        except ConnectionError:
            print(f"Interrompido depois de {feitas} de {len(fotos)} fotos.")
            raise


def rede_instavel(foto):
    if foto == "praia.jpg":
        raise ConnectionError("conexão perdida")


try:
    baixar(["lua.jpg", "gato.jpg", "praia.jpg", "bolo.jpg"], rede_instavel)
except ConnectionError as erro:
    print("Tente mais tarde:", erro)
```

```saida
Interrompido depois de 2 de 4 fotos.
Tente mais tarde: conexão perdida
```

Qual a diferença para o `finally`? O `finally` executa sempre. O `except` com `raise`, só na falha, e só na falha daquele tipo.

## Uma exceção dentro da outra {#contexto}

O que acontece se uma exceção surgir **durante** o tratamento de outra? O Python guarda as duas. Aqui, o `except` tem um erro de digitação:

```python arquivo="placar.py" erro="NameError"
def ler_pontos(texto):
    try:
        return int(texto)
    except ValueError:
        print("Pontuação inválida:", txeto)


ler_pontos("dez")
```

```saida
Traceback (most recent call last):
  File "C:\estudos\placar.py", line 3, in ler_pontos
    return int(texto)
ValueError: invalid literal for int() with base 10: 'dez'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\estudos\placar.py", line 8, in <module>
    ler_pontos("dez")
    ~~~~~~~~~~^^^^^^^
  File "C:\estudos\placar.py", line 5, in ler_pontos
    print("Pontuação inválida:", txeto)
                                 ^^^^^
NameError: name 'txeto' is not defined. Did you mean: 'texto'?
```

A frase do meio significa: "durante o tratamento da exceção acima, ocorreu outra". Em geral, ela indica um **acidente** no código do `except`. Comece a leitura pelo último bloco, que é o defeito a corrigir.

## raise from: traduzir sem perder a causa {#from}

Agora, de propósito. `int` não sabe que o texto era uma idade. A sua função sabe. Ela pode lançar uma exceção mais clara e registrar a original como **causa**:

```python arquivo="inscricao.py" erro="ValueError"
def ler_idade(texto):
    try:
        return int(texto)
    except ValueError as erro:
        raise ValueError(f"a idade deve ser um número, e não {texto!r}") from erro


ler_idade("doze")
```

```saida
Traceback (most recent call last):
  File "C:\estudos\inscricao.py", line 3, in ler_idade
    return int(texto)
ValueError: invalid literal for int() with base 10: 'doze'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\estudos\inscricao.py", line 8, in <module>
    ler_idade("doze")
    ~~~~~~~~~^^^^^^^^
  File "C:\estudos\inscricao.py", line 5, in ler_idade
    raise ValueError(f"a idade deve ser um número, e não {texto!r}") from erro
ValueError: a idade deve ser um número, e não 'doze'
```

A frase mudou para "a exceção acima foi a causa direta da seguinte". Quem lê sabe que foi uma tradução, e não um acidente. As duas partes têm públicos diferentes: a última linha explica, e o primeiro bloco ajuda a investigar.

A causa fica no atributo `__cause__` da nova exceção:

```python
def ler_idade(texto):
    try:
        return int(texto)
    except ValueError as erro:
        raise ValueError(f"a idade deve ser um número, e não {texto!r}") from erro


try:
    ler_idade("doze")
except ValueError as erro:
    print("Para a pessoa:", erro)
    print("Para quem investiga:", repr(erro.__cause__))
```

```saida
Para a pessoa: a idade deve ser um número, e não 'doze'
Para quem investiga: ValueError("invalid literal for int() with base 10: 'doze'")
```

### Ocultar com from None {#from-none}

Quando o erro original não acrescenta nada, `from None` o retira do relatório:

```python arquivo="idioma.py" erro="ValueError"
SAUDACOES = {"pt": "Olá", "es": "Hola", "en": "Hello"}


def saudar(idioma):
    try:
        return SAUDACOES[idioma]
    except KeyError:
        raise ValueError(f"idioma {idioma!r} desconhecido. Use {', '.join(SAUDACOES)}") from None


print(saudar("es"))
saudar("fr")
```

```saida
Hola
Traceback (most recent call last):
  File "C:\estudos\idioma.py", line 12, in <module>
    saudar("fr")
    ~~~~~~^^^^^^
  File "C:\estudos\idioma.py", line 8, in saudar
    raise ValueError(f"idioma {idioma!r} desconhecido. Use {', '.join(SAUDACOES)}") from None
ValueError: idioma 'fr' desconhecido. Use pt, es, en
```

O `KeyError: 'fr'` só repetiria a mesma informação. Na dúvida, prefira `from erro`: informação demais incomoda, informação de menos impede a correção.

### Qual usar {#qual-usar}

| No `except` | O relatório mostra | Quando |
|---|---|---|
| `raise` | Só a original | Você não tem nada a acrescentar |
| `raise Novo(...) from erro` | As duas, como causa e consequência | Você traduz o erro para outra linguagem |
| `raise Novo(...) from None` | Só a nova | A original é um detalhe interno sem valor |
| `raise Novo(...)` | As duas, como se fosse um acidente | Evite: a frase engana quem lê |

## Acrescentar uma nota {#nota}

O método `add_note` anexa um texto à exceção, sem trocar o tipo nem a mensagem. É a forma mais simples de dizer **onde** a falha aconteceu quando a função que falhou não tem como saber:

```python arquivo="soma.py" erro="ValueError"
def somar(linhas):
    total = 0
    for numero, linha in enumerate(linhas, start=1):
        try:
            total += float(linha)
        except ValueError as erro:
            erro.add_note(f"Na linha {numero} do arquivo de medidas.")
            raise
    return total


somar(["2.5", "3,1"])
```

```saida
Traceback (most recent call last):
  File "C:\estudos\soma.py", line 12, in <module>
    somar(["2.5", "3,1"])
    ~~~~~^^^^^^^^^^^^^^^^
  File "C:\estudos\soma.py", line 5, in somar
    total += float(linha)
             ~~~~~^^^^^^^
ValueError: could not convert string to float: '3,1'
Na linha 2 do arquivo de medidas.
```

A nota aparece no traceback, mas **não** faz parte de `str(erro)`. As notas ficam na lista `erro.__notes__`.

## Exemplo prático: configuração de um jogo {#exemplo-pratico}

Um jogo lê preferências de um arquivo JSON que o jogador pode editar. Cada falha precisa de uma explicação diferente:

```python arquivo="config.py"
import json
from pathlib import Path

PADRAO = {"volume": 70, "idioma": "pt"}


def carregar_config(caminho: Path) -> dict:
    """Lê as preferências. Sem arquivo, usa o padrão.

    Gera ValueError se o conteúdo não servir.
    """
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return dict(PADRAO)
    except ValueError as erro:
        raise ValueError(f"{caminho.name} não é um JSON válido") from erro
    if not isinstance(dados, dict):
        raise ValueError(f"{caminho.name} deve conter um objeto, entre chaves")

    config = {**PADRAO, **dados}
    volume = config["volume"]
    if type(volume) is not int or not 0 <= volume <= 100:
        raise ValueError(f"volume deve ser um inteiro de 0 a 100, e não {volume!r}")
    return config


caminho = Path("config.json")
print("sem arquivo:", carregar_config(caminho))
for conteudo in ('{"volume": 30}', '{"volume": 30', "[30]", '{"volume": "alto"}', '{"volume": 300}'):
    caminho.write_text(conteudo, encoding="utf-8")
    try:
        print("certo:", carregar_config(caminho))
    except ValueError as erro:
        print("recusado:", erro)
        if erro.__cause__:
            print("  causa:", erro.__cause__)
```

```saida
sem arquivo: {'volume': 70, 'idioma': 'pt'}
certo: {'volume': 30, 'idioma': 'pt'}
recusado: config.json não é um JSON válido
  causa: Expecting ',' delimiter: line 1 column 14 (char 13)
recusado: config.json deve conter um objeto, entre chaves
recusado: volume deve ser um inteiro de 0 a 100, e não 'alto'
recusado: volume deve ser um inteiro de 0 a 100, e não 300
```

**Análise.**

- A ausência do arquivo não é um erro: é a primeira vez que a pessoa joga. A função resolve ali mesmo.
- O JSON inválido é **traduzido**. A causa técnica, com a linha e a coluna, continua disponível.
- As regras próprias são conferidas com `if` e lançadas sem `from`, porque não há exceção anterior.
- `dict(PADRAO)` devolve uma cópia. Devolver a própria constante permitiria que alguém a alterasse.
- `type(volume) is not int` recusa também `true`, porque `bool` é um tipo de `int`.
- `PermissionError` não aparece no código. Se acontecer, seguirá com a mensagem do sistema, que já é clara.

## Erros comuns {#erros-comuns}

**`raise erro` no lugar de `raise`.** Funciona, mas acrescenta a linha do `raise` ao traceback. Para relançar, a palavra sozinha basta.

**`raise` fora de um `except`.** Sem exceção em andamento, gera `RuntimeError: No active exception to reraise`.

**`return ValueError("...")`.** Devolve o objeto, e nada é interrompido. O erro só aparecerá quando alguém tentar usar o resultado.

**Traduzir e esquecer o `from`.** O relatório diz "durante o tratamento", e quem lê procura um defeito no lugar errado.

**Traduzir tudo.** Se a mensagem nova não diz nada além da original, deixe a exceção passar.

## Boas práticas {#boas-praticas}

- Confira os argumentos no começo da função e lance antes de alterar qualquer coisa.
- Inclua o valor recebido na mensagem, com `!r`.
- Use `from erro` ao trocar de tipo ou de mensagem.
- Não coloque senhas nem dados pessoais na mensagem. Ela vai parar em registros e telas.

## Exercícios {#exercicios}

:::exercicio basico Avaliação com estrelas
Escreva `avaliar(estrelas)`, que devolve os símbolos, como `★★★`. Se o argumento não for um `int`, lance `TypeError`. Se não estiver entre 1 e 5, `ValueError`. As mensagens devem incluir o valor recebido.

:::solucao
```python
def avaliar(estrelas: int) -> str:
    """Devolve de 1 a 5 estrelas."""
    if not isinstance(estrelas, int):
        raise TypeError(f"estrelas deve ser um int, e não {estrelas!r}")
    if not 1 <= estrelas <= 5:
        raise ValueError(f"estrelas deve estar entre 1 e 5, e não {estrelas}")
    return "★" * estrelas


for valor in (3, 9, "4"):
    try:
        print(avaliar(valor))
    except (TypeError, ValueError) as erro:
        print(f"{type(erro).__name__}: {erro}")
```

```saida
★★★
ValueError: estrelas deve estar entre 1 e 5, e não 9
TypeError: estrelas deve ser um int, e não '4'
```

O tipo é conferido primeiro. Com a ordem trocada, `1 <= "4"` geraria outro `TypeError`, com uma mensagem menos clara. No dia a dia, conferir tipos em toda função é exagero, e os type hints costumam bastar. Reserve isso para funções que recebem dados de fora.
:::
:::

:::exercicio basico Escolha o tipo
Que exceção você lançaria? (1) `agendar(dia=32)`; (2) `Pilha().retirar()`, sem nada na pilha; (3) `repetir("oi", "3")`, em que o segundo deveria ser um número; (4) `contato("Lia")`, e Lia não está na agenda, que funciona como um dicionário.

:::solucao
1. `ValueError`: é um inteiro, como deveria, mas não existe dia 32.
2. `IndexError`, como as listas fazem, ou uma exceção própria, como `PilhaVazia`. `RuntimeError` também é aceitável: o problema é o estado do objeto, e não o argumento.
3. `TypeError`: chegou um texto onde se esperava um número.
4. `KeyError`, para seguir o comportamento dos dicionários.
:::
:::

:::exercicio basico Mensagens que ajudam
Reescreva cada mensagem para que ela diga o que não serve, o que chegou e o que era esperado.

1. `raise ValueError("data errada")`, para `data = "2026-13-01"`
2. `raise ValueError("limite")`, quando `peso` é 52 e o máximo é 30
3. `raise ValueError(f"nome inválido: {nome}")`, para `nome = "  "`

:::solucao
```python
data, peso, nome = "2026-13-01", 52, "  "
print(f"a data deve existir e estar no formato AAAA-MM-DD, e não {data!r}")
print(f"a bagagem pode ter até 30 kg, e esta tem {peso} kg")
print(f"o nome não pode ficar em branco, e chegou {nome!r}")
```

```saida
a data deve existir e estar no formato AAAA-MM-DD, e não '2026-13-01'
a bagagem pode ter até 30 kg, e esta tem 52 kg
o nome não pode ficar em branco, e chegou '  '
```

No terceiro caso, sem `!r` a pessoa veria a mensagem terminar em nada.
:::
:::

:::exercicio basico Anotar e deixar passar
Escreva `vigiar(acao, diario)`, que executa a ação e devolve o resultado. Se ela falhar com `ValueError`, acrescenta a mensagem à lista `diario` e **deixa a exceção seguir**.

:::solucao
```python
def vigiar(acao, diario):
    """Executa a ação. Anota os ValueError e os relança."""
    try:
        return acao()
    except ValueError as erro:
        diario.append(str(erro))
        raise


diario = []
print(vigiar(lambda: int("42"), diario))
try:
    vigiar(lambda: int("?"), diario)
except ValueError:
    print("A falha chegou até aqui.")
print(diario)
```

```saida
42
A falha chegou até aqui.
["invalid literal for int() with base 10: '?'"]
```

Sem o `raise`, `vigiar` devolveria `None`, e quem chamou seguiria com um valor que não existe.
:::
:::

:::exercicio basico Duração de um filme
Escreva `em_minutos(texto)`, que converte `"1h45"` em 105. Se o formato estiver errado, lance `ValueError` com a mensagem `duração inválida: '1:45'. Use 1h45`, mantendo a original como causa.

:::solucao
```python
def em_minutos(texto: str) -> int:
    """Converte '1h45' em minutos."""
    try:
        horas, minutos = texto.split("h")
        return int(horas) * 60 + int(minutos)
    except ValueError as erro:
        raise ValueError(f"duração inválida: {texto!r}. Use 1h45") from erro


print(em_minutos("1h45"))
for texto in ("1:45", "1hx"):
    try:
        em_minutos(texto)
    except ValueError as erro:
        print(erro, "| causa:", erro.__cause__)
```

```saida
105
duração inválida: '1:45'. Use 1h45 | causa: not enough values to unpack (expected 2, got 1)
duração inválida: '1hx'. Use 1h45 | causa: invalid literal for int() with base 10: 'x'
```

A mensagem é a mesma nos dois casos, e a causa mostra que os motivos foram diferentes.
:::
:::

:::exercicio intermediario Leia o relatório duplo
Responda: (1) qual foi a falha original? (2) ela foi traduzida de propósito ou houve um acidente? (3) em que linha está o que precisa ser corrigido?

```texto
Traceback (most recent call last):
  File "C:\estudos\clima.py", line 8, in media
    return soma / len(leituras)
           ~~~~~^~~~~~~~~~~~~~~
ZeroDivisionError: division by zero

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\estudos\clima.py", line 14, in <module>
    print(media([]))
          ~~~~~^^^^
  File "C:\estudos\clima.py", line 10, in media
    return "Sem leituras em " + data
                                ^^^^
NameError: name 'data' is not defined
```

:::solucao
1. Uma divisão por zero, porque a lista de leituras estava vazia.
2. Um acidente. A frase é "during handling", e a segunda exceção é um `NameError`, que ninguém lança de propósito.
3. Na linha 10: o `except` usa `data`, um nome que não existe. A linha 8 já estava prevista pelo tratamento.

Há ainda algo a melhorar no projeto da função. `media` devolve um número ou um texto, e quem a usa precisa adivinhar qual. Um `if not leituras` no começo, com `raise ValueError("sem leituras")`, deixaria tudo mais claro.
:::
:::

:::exercicio intermediario De qual arquivo?
`ler_nota(texto)` abaixo não sabe de onde veio o texto. Escreva `ler_todas(pasta)`, que lê cada arquivo `.txt` da pasta, em ordem alfabética, e devolve um dicionário do nome para a nota. Se um arquivo tiver conteúdo inválido, a exceção original deve sair com uma nota que diga o nome dele.

```python
def ler_nota(texto: str) -> float:
    nota = float(texto)
    if not 0 <= nota <= 10:
        raise ValueError(f"nota fora do intervalo: {nota}")
    return nota
```

:::solucao
```python
from pathlib import Path


def ler_nota(texto: str) -> float:
    nota = float(texto)
    if not 0 <= nota <= 10:
        raise ValueError(f"nota fora do intervalo: {nota}")
    return nota


def ler_todas(pasta: Path) -> dict[str, float]:
    """Lê uma nota de cada .txt. Uma falha informa o arquivo."""
    notas = {}
    for caminho in sorted(pasta.glob("*.txt")):
        try:
            notas[caminho.stem] = ler_nota(caminho.read_text(encoding="utf-8"))
        except ValueError as erro:
            erro.add_note(f"Arquivo: {caminho.name}")
            raise
    return notas


pasta = Path("notas")
pasta.mkdir()
(pasta / "ana.txt").write_text("8.5", encoding="utf-8")
print(ler_todas(pasta))
(pasta / "rui.txt").write_text("85", encoding="utf-8")
try:
    ler_todas(pasta)
except ValueError as erro:
    print(erro, erro.__notes__)
```

```saida
{'ana': 8.5}
nota fora do intervalo: 85.0 ['Arquivo: rui.txt']
```

A nota serve tanto para o erro de `float` quanto para o da regra. Com `raise ... from`, seria preciso inventar uma mensagem que valesse para os dois.
:::
:::

:::exercicio desafiador A causa raiz
Uma exceção pode ter uma causa, que tem outra causa, e assim por diante. Escreva `corrente(erro)`, que devolve a lista das mensagens, da mais recente à mais antiga. Siga `__cause__` e, se ela não existir, `__context__`, o atributo em que o Python guarda a exceção que estava em tratamento. Respeite o `from None`, que liga o atributo `__suppress_context__`.

:::solucao Travou? Uma dica
É um laço `while erro is not None`. Em cada volta, guarde a mensagem e descubra qual é o próximo. `from None` deixa `__cause__` igual a `None` e `__suppress_context__` igual a `True`: nesse caso, não há próximo.
:::

:::solucao
```python
def corrente(erro: BaseException | None) -> list[str]:
    """Descreve a exceção e tudo que a causou, da mais recente à mais antiga."""
    mensagens = []
    while erro is not None:
        mensagens.append(f"{type(erro).__name__}: {erro}")
        if erro.__cause__ is None and not erro.__suppress_context__:
            erro = erro.__context__
        else:
            erro = erro.__cause__
    return mensagens


def ler(texto):
    try:
        return int(texto)
    except ValueError as erro:
        raise ValueError(f"idade inválida: {texto!r}") from erro


def inscrever(texto):
    try:
        return ler(texto)
    except ValueError as erro:
        raise RuntimeError("a inscrição não foi feita") from erro


def resumir(texto):
    try:
        return inscrever(texto)
    except RuntimeError:
        raise RuntimeError("tente de novo") from None


for funcao in (inscrever, resumir):
    try:
        funcao("doze")
    except RuntimeError as erro:
        print(*corrente(erro), sep="\n  ")
```

```saida
RuntimeError: a inscrição não foi feita
  ValueError: idade inválida: 'doze'
  ValueError: invalid literal for int() with base 10: 'doze'
RuntimeError: tente de novo
```

O último item da lista é a causa raiz. Programas que registram falhas fazem algo parecido para mostrar um resumo em poucas linhas.
:::
:::

## Conteúdos relacionados {#relacionados}

- [try e except em detalhe](03-try-e-except.html)
- Próximo passo: [exceções personalizadas](06-excecoes-personalizadas.html)
- Documentação oficial: [a instrução `raise`](https://docs.python.org/pt-br/3/reference/simple_stmts.html#the-raise-statement) e [encadeamento de exceções](https://docs.python.org/pt-br/3/tutorial/errors.html#exception-chaining)


=== modulos/07-excecoes/06-excecoes-personalizadas.html | Exceções personalizadas | Dar nome às regras do seu programa, para que ninguém confunda uma recusa prevista com um defeito.
## O que é {#o-que-e}

Uma exceção personalizada é uma classe sua que herda de `Exception`. Na forma mais simples, tem duas linhas:

```python
class LugarOcupado(Exception):
    """O lugar pedido já foi reservado."""


try:
    raise LugarOcupado("o lugar A3 já foi reservado")
except LugarOcupado as erro:
    print(type(erro).__name__, "|", erro)
```

```saida
LugarOcupado | o lugar A3 já foi reservado
```

Nenhum método é necessário: a mensagem, o traceback e o `except` funcionam por herança. A docstring ocupa o corpo da classe e dispensa o `pass`.

## Por que existe {#por-que-existe}

`ValueError` é genérico demais para carregar uma regra do seu programa. Veja uma bilheteria que o usa para dizer que o lugar está ocupado:

```python
PRECOS = {"inteira": "40", "meia": "2O"}


def comprar(lugar, tipo, ocupados):
    if lugar in ocupados:
        raise ValueError("lugar ocupado")
    return int(PRECOS[tipo])


for tipo in ("inteira", "meia"):
    try:
        print("Total:", comprar("A3", tipo, {"A1"}))
    except ValueError:
        print("Esse lugar está ocupado. Escolha outro.")
```

```saida
Total: 40
Esse lugar está ocupado. Escolha outro.
```

O lugar A3 está **livre**. A segunda mensagem é falsa. O preço da meia foi digitado com a letra O no lugar do zero, `int` gerou `ValueError`, e o `except` o confundiu com a regra. A pessoa tentará todos os lugares da sala, e o defeito pode ficar meses escondido.

Com um tipo próprio, a confusão é impossível:

```python erro="ValueError"
PRECOS = {"inteira": "40", "meia": "2O"}


class LugarOcupado(Exception):
    """O lugar pedido já foi reservado."""


def comprar(lugar, tipo, ocupados):
    if lugar in ocupados:
        raise LugarOcupado(lugar)
    return int(PRECOS[tipo])


try:
    print("Total:", comprar("A3", "meia", {"A1"}))
except LugarOcupado:
    print("Esse lugar está ocupado. Escolha outro.")
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 15, in <module>
    print("Total:", comprar("A3", "meia", {"A1"}))
                    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "C:\estudos\programa.py", line 11, in comprar
    return int(PRECOS[tipo])
ValueError: invalid literal for int() with base 10: '2O'
```

Agora o programa para, e a última linha mostra o valor defeituoso. **Parar com a verdade é melhor do que continuar com uma explicação falsa.**

## Uma família para o programa {#familia}

Com mais de uma regra, crie uma classe base e faça as outras herdarem dela:

```python
class ErroDeReserva(Exception):
    """Base dos problemas que a bilheteria sabe explicar."""


class LugarInexistente(ErroDeReserva):
    """O lugar pedido não existe na sala."""


class LugarOcupado(ErroDeReserva):
    """O lugar pedido já foi reservado."""
```

<figure class="diagrama"><svg viewBox="0 0 700 250" role="img" aria-label="ErroDeReserva herda de Exception e tem duas subclasses, LugarInexistente e LugarOcupado. ValueError também herda de Exception, mas está em outro ramo">
<rect class="d-caixa" x="270" y="10" width="160" height="38" rx="6"/><text class="meio mono" x="350" y="34">Exception</text>
<path class="d-traco" d="M350 48V70M210 92V70H560V92"/>
<rect class="d-aqui" x="125" y="92" width="170" height="38" rx="6"/><text class="meio mono forte" x="210" y="116">ErroDeReserva</text>
<rect class="d-caixa" x="480" y="92" width="160" height="38" rx="6"/><text class="meio mono" x="560" y="116">ValueError</text>
<path class="d-traco" d="M210 130V152M110 174V152H310V174"/>
<rect class="d-azul" x="20" y="174" width="180" height="38" rx="6"/><text class="meio mono" x="110" y="198">LugarInexistente</text>
<rect class="d-azul" x="220" y="174" width="180" height="38" rx="6"/><text class="meio mono" x="310" y="198">LugarOcupado</text>
<text class="meio peq" x="210" y="238">o que o programa previu</text><text class="meio peq" x="560" y="154">conversões, bibliotecas</text><text class="meio peq" x="560" y="170">e defeitos</text>
</svg><figcaption>A base separa em dois ramos o que é regra sua e todo o resto.</figcaption></figure>

Quem usa o seu código escolhe a precisão: `except LugarOcupado` para oferecer outro lugar, ou `except ErroDeReserva` para qualquer recusa. Se amanhã surgir uma terceira regra, o segundo `except` já a cobre.

**Nomes.** A [PEP 8](https://peps.python.org/pep-0008/#exception-names) recomenda terminar o nome em `Error` quando a exceção representa um erro, como `SeatTakenError`. Em português, este curso usa `ErroDe...` para a classe base e o nome da situação para as demais.

## Levar dados, e não só texto {#dados}

Uma mensagem serve para ser lida. Se quem captura precisar **agir**, entregue os dados em atributos:

```python
class BagagemPesada(Exception):
    """A mala passa do limite da companhia."""

    def __init__(self, peso: float, limite: float) -> None:
        super().__init__(f"a mala tem {peso} kg, e o limite é {limite} kg")
        self.peso = peso
        self.limite = limite

    @property
    def excesso(self) -> float:
        return self.peso - self.limite


def despachar(peso: float) -> None:
    if peso > 23:
        raise BagagemPesada(peso, 23)


try:
    despachar(26.5)
except BagagemPesada as erro:
    print(erro)
    print(f"Retire {erro.excesso} kg ou pague R$ {erro.excesso * 50:.2f}.")
```

```saida
a mala tem 26.5 kg, e o limite é 23 kg
Retire 3.5 kg ou pague R$ 175.00.
```

- `super().__init__(mensagem)` entrega a mensagem a `Exception`, e é ela que `print(erro)` mostra.
- A mensagem é montada em **um** lugar. Quem lança só informa os números.
- Quem captura calcula a multa a partir de `erro.excesso`, sem decifrar um texto.

## Quando criar uma classe {#quando}

O critério é a **reação**. Crie um tipo quando alguém for reagir a ele de um modo diferente:

| Situação | Decisão |
|---|---|
| Lugar ocupado oferece outro, e sessão lotada oferece outro horário | Duas classes |
| Nome curto demais e nome longo demais mostram a mensagem e pedem de novo | Uma classe, com mensagens diferentes |
| Uma função auxiliar recebe um número negativo por engano de quem programa | `ValueError` é suficiente |
| Um script de vinte linhas | Nenhuma. As embutidas bastam |

Vinte classes que recebem sempre o mesmo tratamento são só vinte nomes para decorar.

:::nota Opcional na primeira leitura
Uma exceção própria pode herdar também de uma embutida: `class CupomInvalido(ErroDaLoja, ValueError)`. Assim, um código antigo que já captura `ValueError` continua funcionando. O preço é trazer de volta a confusão do início do capítulo. Use para manter compatibilidade, e não por hábito.
:::

## Exemplo prático: a bilheteria {#exemplo-pratico}

```python arquivo="cinema.py"
class ErroDeReserva(Exception):
    """Base dos problemas que a bilheteria sabe explicar."""


class PedidoGrande(ErroDeReserva):
    """O pedido passa do limite por pessoa."""


class LugarInexistente(ErroDeReserva):
    """O lugar pedido não existe na sala."""


class LugarOcupado(ErroDeReserva):
    """O lugar pedido já foi reservado. Informa os que restam na mesma fila."""

    def __init__(self, lugar: str, livres_na_fila: list[str]) -> None:
        super().__init__(f"o lugar {lugar} está ocupado")
        self.lugar = lugar
        self.livres_na_fila = livres_na_fila


class Sessao:
    """Uma sala de cinema em um horário."""

    LIMITE = 4

    def __init__(self, filas: str, por_fila: int) -> None:
        self._lugares: dict[str, str | None] = {
            f"{fila}{numero}": None for fila in filas for numero in range(1, por_fila + 1)
        }

    def livres(self, fila: str) -> list[str]:
        return [lugar for lugar, pessoa in self._lugares.items() if pessoa is None and lugar[0] == fila]

    def reservar(self, pessoa: str, lugares: list[str]) -> None:
        """Reserva todos os lugares pedidos ou nenhum.

        Gera PedidoGrande, LugarInexistente ou LugarOcupado.
        """
        if len(lugares) > self.LIMITE:
            raise PedidoGrande(f"o limite é de {self.LIMITE} lugares, e foram pedidos {len(lugares)}")
        for lugar in lugares:
            if lugar not in self._lugares:
                raise LugarInexistente(f"não existe o lugar {lugar}")
            if self._lugares[lugar] is not None:
                raise LugarOcupado(lugar, self.livres(lugar[0]))
        for lugar in lugares:
            self._lugares[lugar] = pessoa


def atender(sessao: Sessao, pessoa: str, pedido: str) -> str:
    """Interpreta um pedido como 'A1 A2' e devolve a resposta da bilheteria."""
    lugares = pedido.upper().split()
    try:
        sessao.reservar(pessoa, lugares)
    except LugarOcupado as erro:
        opcoes = ", ".join(erro.livres_na_fila) or "nenhum"
        return f"O lugar {erro.lugar} está ocupado. Livres na mesma fila: {opcoes}."
    except ErroDeReserva as erro:
        return f"Reserva não realizada: {erro}."
    return f"Reservado para {pessoa}: {', '.join(lugares)}."


sessao = Sessao("ABC", 5)
for pessoa, pedido in (
    ("Lia", "a1 a2"), ("Rui", "a3 a2"), ("Rui", "a3 a4"), ("Ana", "z9"), ("Ivo", "b1 b2 b3 b4 b5"),
):
    print(atender(sessao, pessoa, pedido))
print("Fila A:", sessao.livres("A"))
```

```saida
Reservado para Lia: A1, A2.
O lugar A2 está ocupado. Livres na mesma fila: A3, A4, A5.
Reservado para Rui: A3, A4.
Reserva não realizada: não existe o lugar Z9.
Reserva não realizada: o limite é de 4 lugares, e foram pedidos 5.
Fila A: ['A5']
```

**Análise.**

- Só `LugarOcupado` tem `__init__` próprio, porque só ela provoca uma reação que precisa de dados. As outras duas usam a mensagem.
- O `except` específico vem antes do geral, como manda a [regra da ordem](03-try-e-except.html#ordem).
- `reservar` verifica **todos** os lugares antes de alterar o primeiro. No segundo pedido, A3 estava livre, mas não foi ocupado, porque A2 falhou. Uma exceção no meio de uma alteração deixaria o objeto pela metade.
- As classes ficam no começo do arquivo, antes de quem as usa. Em projetos com vários arquivos, costumam ter um só para elas, como você verá no [projeto do módulo 8](/modulos/08-modulos-pacotes/15-projeto-biblioteca.html#etapa-1).

## Erros comuns {#erros-comuns}

**Herdar de `BaseException`.** A exceção escaparia de `except Exception`, como se fosse um pedido de encerramento. Herde de `Exception`.

**Esquecer `super().__init__(mensagem)`.** A exceção guarda os argumentos recebidos, e `print(erro)` mostra algo como `('A3', ['A4'])` no lugar da frase.

**Repetir a mensagem em cada `raise`.** Se o mesmo texto aparece em três lugares, monte-o no `__init__`.

**Criar a base e nunca usá-la.** Se ninguém escreve `except ErroDeReserva`, talvez uma classe bastasse.

**Uma classe por campo do formulário.** `NomeInvalido`, `IdadeInvalida` e `EmailInvalido` recebem a mesma reação. Uma `DadoInvalido` com o atributo `campo` resolve.

## Boas práticas {#boas-praticas}

- Uma classe base por programa ou biblioteca.
- Docstring em cada classe, com a situação em que ela ocorre.
- Atributos para os dados, e a mensagem para pessoas.
- Cite as exceções na docstring de quem as lança. Elas fazem parte do contrato, como os parâmetros.

## Exercícios {#exercicios}

:::exercicio basico Senha fraca
Crie a exceção `SenhaFraca` e a função `conferir(senha)`, que a lança quando a senha tem menos de 8 caracteres ou nenhum número, com mensagens diferentes. Teste com `"sol"`, `"girassol"` e `"girassol7"`.

:::solucao
```python
class SenhaFraca(Exception):
    """A senha não atende aos requisitos mínimos."""


def conferir(senha: str) -> None:
    if len(senha) < 8:
        raise SenhaFraca("use ao menos 8 caracteres")
    if not any(caractere.isdecimal() for caractere in senha):
        raise SenhaFraca("inclua ao menos um número")


for senha in ("sol", "girassol", "girassol7"):
    try:
        conferir(senha)
        print("aceita")
    except SenhaFraca as erro:
        print("recusada:", erro)
```

```saida
recusada: use ao menos 8 caracteres
recusada: inclua ao menos um número
aceita
```

Uma classe basta, porque a reação é a mesma. Note que a mensagem não repete a senha: ela poderia acabar gravada em um registro.
:::
:::

:::exercicio basico Livro emprestado
Crie `LivroEmprestado(titulo, volta)`, em que `volta` é um `date`. A mensagem deve ser `"Dom Casmurro" volta em 15/03/2026`. Lance-a e, ao capturar, mostre a mensagem e quantos dias faltam, considerando que hoje é 10 de março de 2026.

:::solucao
```python
from datetime import date


class LivroEmprestado(Exception):
    """O livro está com outra pessoa."""

    def __init__(self, titulo: str, volta: date) -> None:
        super().__init__(f'"{titulo}" volta em {volta:%d/%m/%Y}')
        self.titulo = titulo
        self.volta = volta


try:
    raise LivroEmprestado("Dom Casmurro", date(2026, 3, 15))
except LivroEmprestado as erro:
    print(erro)
    print("Faltam", (erro.volta - date(2026, 3, 10)).days, "dias")
```

```saida
"Dom Casmurro" volta em 15/03/2026
Faltam 5 dias
```

O atributo guarda um `date`, e não um texto. Por isso, a conta é possível.
:::
:::

:::exercicio basico Drone
Crie `ErroDeVoo` e duas subclasses, `BateriaBaixa` e `VentoForte`. A função `decolar(bateria, vento)` lança a primeira abaixo de 20% e a segunda acima de 40 km/h. Teste três situações com **um só** `except`, que mostre o tipo e a mensagem.

:::solucao
```python
class ErroDeVoo(Exception):
    """Base dos motivos para não decolar."""


class BateriaBaixa(ErroDeVoo):
    """Não há carga para ir e voltar."""


class VentoForte(ErroDeVoo):
    """O vento passa do limite seguro."""


def decolar(bateria: int, vento: int) -> str:
    if bateria < 20:
        raise BateriaBaixa(f"carga de {bateria}%")
    if vento > 40:
        raise VentoForte(f"{vento} km/h")
    return "No ar."


for bateria, vento in ((80, 10), (12, 10), (90, 55)):
    try:
        print(decolar(bateria, vento))
    except ErroDeVoo as erro:
        print(f"{type(erro).__name__}: {erro}")
```

```saida
No ar.
BateriaBaixa: carga de 12%
VentoForte: 55 km/h
```

Para reagir de outro modo só à bateria, como voltar à base, bastaria acrescentar um `except BateriaBaixa` **antes** do geral.
:::
:::

:::exercicio basico Própria ou embutida?
Decida e justifique: (1) uma função `area(raio)` recebe um raio negativo; (2) um aplicativo de transporte não encontra motoristas, e a tela deve oferecer agendamento; (3) a leitura de um arquivo que o usuário apagou; (4) uma biblioteca sua de mapas pode falhar por cinco motivos, e outros programas a usarão.

:::solucao
1. **Embutida**, `ValueError`. É um engano de quem programou, e ninguém terá uma reação especial.
2. **Própria**, como `SemMotoristas`. Há uma reação específica.
3. **Embutida**. `FileNotFoundError` já existe e já diz tudo. Traduza só se quem chama não souber que há um arquivo.
4. **Própria**, com uma base como `ErroDeMapa`. Quem usa a biblioteca poderá capturar tudo que vem dela sem capturar o resto.
:::
:::

:::exercicio intermediario Elevador
Crie a classe `Elevador(andares, limite)`, que começa no térreo, 0, e a família `ErroDeElevador`, com `AndarInexistente` e `PesoExcedido`, esta com o atributo `excesso`. O método `ir(andar, peso)` move o elevador. Uma recusa não muda o andar. Escreva `chamar(elevador, andar, peso)`, que devolve uma frase para cada caso.

:::solucao
```python
class ErroDeElevador(Exception):
    """Base dos motivos para o elevador não sair."""


class AndarInexistente(ErroDeElevador):
    """O prédio não tem o andar pedido."""


class PesoExcedido(ErroDeElevador):
    """As pessoas somam mais que o limite."""

    def __init__(self, peso: int, limite: int) -> None:
        super().__init__(f"{peso} kg, para um limite de {limite} kg")
        self.excesso = peso - limite


class Elevador:
    def __init__(self, andares: int, limite: int) -> None:
        self._andares = andares
        self._limite = limite
        self.atual = 0

    def ir(self, andar: int, peso: int) -> None:
        """Gera AndarInexistente ou PesoExcedido, sem sair do lugar."""
        if not 0 <= andar <= self._andares:
            raise AndarInexistente(f"o prédio vai do 0 ao {self._andares}")
        if peso > self._limite:
            raise PesoExcedido(peso, self._limite)
        self.atual = andar


def chamar(elevador: Elevador, andar: int, peso: int) -> str:
    try:
        elevador.ir(andar, peso)
    except PesoExcedido as erro:
        return f"É preciso descer {erro.excesso} kg."
    except ErroDeElevador as erro:
        return f"Não foi possível: {erro}."
    return f"Andar {elevador.atual}."


elevador = Elevador(andares=8, limite=450)
print(chamar(elevador, 5, 300))
print(chamar(elevador, 2, 520))
print(chamar(elevador, 12, 80))
print("Parado no", elevador.atual)
```

```saida
Andar 5.
É preciso descer 70 kg.
Não foi possível: o prédio vai do 0 ao 8.
Parado no 5
```

`ir` verifica tudo antes da única linha que altera o objeto.
:::
:::

:::exercicio desafiador Jogo da velha com regras
Crie a classe `Partida`, com o método `jogar(posicao)`, em que as posições vão de 1 a 9. O primeiro a jogar é o X, e a vez alterna. Crie a família `JogadaInvalida`, com `ForaDoTabuleiro`, `CasaOcupada` e `PartidaEncerrada`. Uma jogada recusada não passa a vez. `vencedor` devolve `"X"`, `"O"` ou `None`. Simule a sequência 5, 1, 1, 12, 3, 7, 4, 6, 2, 8, 9 e mostre o que houve em cada jogada recusada.

:::solucao Travou? Uma dica
- Guarde o tabuleiro em uma lista de nove textos, com `" "` nas casas vazias.
- As oito linhas vencedoras cabem em uma constante, com tuplas de posições de 0 a 8.
- A vez pode ser calculada pela quantidade de casas ocupadas: par é X, ímpar é O. Assim, uma jogada recusada não tem como passar a vez.
:::

:::solucao
```python
class JogadaInvalida(Exception):
    """Base das jogadas que as regras recusam."""


class ForaDoTabuleiro(JogadaInvalida):
    """A posição não está entre 1 e 9."""


class CasaOcupada(JogadaInvalida):
    """Já existe uma marca na posição."""


class PartidaEncerrada(JogadaInvalida):
    """Alguém venceu ou não há casas livres."""


class Partida:
    """Um jogo da velha. As posições vão de 1 a 9."""

    LINHAS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))

    def __init__(self) -> None:
        self._casas = [" "] * 9

    @property
    def vez(self) -> str:
        ocupadas = 9 - self._casas.count(" ")
        return "X" if ocupadas % 2 == 0 else "O"

    @property
    def vencedor(self) -> str | None:
        for a, b, c in self.LINHAS:
            if self._casas[a] == self._casas[b] == self._casas[c] != " ":
                return self._casas[a]
        return None

    def jogar(self, posicao: int) -> None:
        """Marca a casa para quem está na vez, ou gera JogadaInvalida."""
        if self.vencedor or " " not in self._casas:
            raise PartidaEncerrada("a partida já terminou")
        if not 1 <= posicao <= 9:
            raise ForaDoTabuleiro(f"não existe a casa {posicao}")
        if self._casas[posicao - 1] != " ":
            raise CasaOcupada(f"a casa {posicao} já tem {self._casas[posicao - 1]}")
        self._casas[posicao - 1] = self.vez

    def __str__(self) -> str:
        return "\n".join("|".join(self._casas[i : i + 3]) for i in (0, 3, 6))


partida = Partida()
for posicao in (5, 1, 1, 12, 3, 7, 4, 6, 2, 8, 9):
    vez = partida.vez
    try:
        partida.jogar(posicao)
    except JogadaInvalida as erro:
        print(f"{vez} na casa {posicao}: {type(erro).__name__}, {erro}")
print(partida)
print("Vencedor:", partida.vencedor)
```

```saida
X na casa 1: CasaOcupada, a casa 1 já tem O
X na casa 12: ForaDoTabuleiro, não existe a casa 12
O|X|X
X|X|O
O|O|X
Vencedor: None
```

A partida empatou. A vez é **calculada**, e não guardada, e por isso não existe o defeito de alterná-la em uma jogada recusada. Para testar `PartidaEncerrada`, acrescente mais uma posição à sequência.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Herança](/modulos/05-poo/10-heranca.html)
- Próximo passo: [quando capturar e quando propagar](07-capturar-ou-propagar.html)
- Documentação oficial: [exceções definidas pelo usuário](https://docs.python.org/pt-br/3/tutorial/errors.html#user-defined-exceptions)


=== modulos/07-excecoes/07-capturar-ou-propagar.html | Quando capturar e quando propagar | A decisão mais importante do assunto: em que ponto do programa reagir a uma falha.
## O que é {#o-que-e}

Até aqui, você viu **como** capturar. A pergunta que resta é **onde**. Um programa com um `try` em cada função é tão ruim quanto um sem nenhum: as falhas são tratadas cedo demais, por quem não sabe o que fazer com elas.

A regra cabe em uma frase: **captura quem pode fazer algo útil a respeito**. Todos os outros deixam passar.

## Três perguntas {#perguntas}

Diante de uma operação que pode falhar, pergunte nesta ordem:

<figure class="diagrama"><svg viewBox="0 0 700 260" role="img" aria-label="Fluxo de decisão. Sei resolver aqui? Se sim, capture e resolva. Se não, sei explicar melhor do que a exceção original? Se sim, traduza com raise from. Se não, deixe passar">
<rect class="d-caixa" x="10" y="20" width="290" height="50" rx="6"/><text class="meio forte" x="155" y="42">1. Sei resolver aqui?</text><text class="meio peq" x="155" y="60">repetir, usar um padrão, pular o item</text>
<rect class="d-caixa" x="10" y="110" width="290" height="50" rx="6"/><text class="meio forte" x="155" y="132">2. Sei explicar melhor?</text><text class="meio peq" x="155" y="150">quem chama não entenderia o original</text>
<rect class="d-aqui" x="10" y="200" width="290" height="46" rx="6"/><text class="meio forte" x="155" y="228">3. Deixe passar</text>
<path class="d-seta" d="M155 70V107"/><path class="d-seta" d="M155 160V197"/><text class="peq" x="166" y="93">não</text><text class="peq" x="166" y="183">não</text>
<path class="d-seta" d="M300 45H397"/><path class="d-seta" d="M300 135H397"/><text class="meio peq" x="348" y="36">sim</text><text class="meio peq" x="348" y="126">sim</text>
<rect class="d-verde" x="400" y="20" width="290" height="50" rx="6"/><text class="meio forte" x="545" y="42">Capture e resolva</text><text class="meio peq" x="545" y="60">o programa segue com um valor correto</text>
<rect class="d-azul" x="400" y="110" width="290" height="50" rx="6"/><text class="meio forte" x="545" y="132">Capture e traduza</text><text class="meio mono peq" x="545" y="150">raise Novo(...) from erro</text>
<text class="peq" x="400" y="220">É a resposta mais comum. Não escreva nada:</text><text class="peq" x="400" y="238">alguém acima terá o que dizer.</text>
</svg><figcaption>Um <code>except</code> que não resolve nem explica melhor não deveria existir.</figcaption></figure>

"Resolver" não é mostrar uma mensagem. É deixar o programa em condições corretas de continuar. Uma função de cálculo que exibe "erro" e devolve 0 não resolveu nada: passou adiante um número falso.

## Cada camada tem um papel {#camadas}

Nos projetos 3 e 4, você separou o programa em partes: as regras, os arquivos e o terminal. O papel de cada uma diante de uma falha é diferente:

| Camada | Papel | Exemplo |
|---|---|---|
| Arquivos e serviços | **Traduz** o erro técnico para a linguagem do programa | `JSONDecodeError` vira `ArquivoIlegivel` |
| Regras | **Lança** quando uma regra é violada. Quase nunca captura | `raise LugarOcupado(...)` |
| Terminal ou tela | **Captura** e conversa com a pessoa | `except ErroDeReserva as erro: print(erro)` |

Uma consequência prática: se `print` e `except` aparecem dentro de uma regra, ela só serve para o terminal. Quando o mesmo cálculo for usado em um site, não haverá ninguém para ler a mensagem.

## Uma fronteira, um tratamento {#fronteira}

Nos [exercícios do módulo 4](/modulos/04-funcoes/14-exercicios.html#desafiador), o interpretador de comandos devolvia um texto para cada problema e ainda falhava com `somar dois 3`. Cada comando precisaria validar os próprios argumentos e inventar uma forma de avisar. Com uma exceção própria, todos lançam, e **um único** lugar responde:

```python arquivo="comandos.py"
class ErroDeComando(Exception):
    """Algo que quem digitou o comando pode corrigir."""


def numero(texto: str) -> float:
    try:
        return float(texto)
    except ValueError:
        raise ErroDeComando(f"{texto!r} não é um número") from None


def somar(a: str, b: str) -> str:
    return f"{numero(a) + numero(b):g}"


def inverter(texto: str) -> str:
    return texto[::-1]


def repetir(texto: str, vezes: str) -> str:
    if not vezes.isdecimal() or len(vezes) > 2:
        raise ErroDeComando(f"a quantidade deve ser um inteiro de 0 a 99, e não {vezes!r}")
    return texto * int(vezes)


COMANDOS = {"somar": (somar, 2), "inverter": (inverter, 1), "repetir": (repetir, 2)}


def executar(linha: str) -> str:
    """Interpreta 'comando arg1 arg2'. Gera ErroDeComando se algo estiver errado."""
    if not linha.strip():
        raise ErroDeComando("digite um comando")
    nome, *argumentos = linha.split()
    if nome not in COMANDOS:
        raise ErroDeComando(f"comando desconhecido: {nome}. Use {', '.join(COMANDOS)}")
    funcao, quantidade = COMANDOS[nome]
    if len(argumentos) != quantidade:
        raise ErroDeComando(f"{nome} precisa de {quantidade} argumento(s), e não de {len(argumentos)}")
    return funcao(*argumentos)


for linha in ("somar 2 3", "somar dois 3", "repetir ha 3", "repetir ha muitas", "inverter", "voar", ""):
    try:
        print(executar(linha))
    except ErroDeComando as erro:
        print("Erro:", erro)
```

```saida
5
Erro: 'dois' não é um número
hahaha
Erro: a quantidade deve ser um inteiro de 0 a 99, e não 'muitas'
Erro: inverter precisa de 1 argumento(s), e não de 0
Erro: comando desconhecido: voar. Use somar, inverter, repetir
Erro: digite um comando
```

O laço é uma **fronteira**: o ponto em que o programa encontra a pessoa. Um comando novo só precisa lançar `ErroDeComando`, e a resposta já está pronta. E, como o `except` não captura `ValueError`, um defeito em `somar` continuaria visível.

## As fronteiras mais comuns {#fronteiras}

| Fronteira | O que captura | O que faz |
|---|---|---|
| A volta de um menu ou de um laço de comandos | Os erros do programa | Mostra a mensagem e espera a próxima opção |
| Cada item de um lote | Os erros daquele item | Anota e passa ao seguinte |
| A entrada de uma camada | O erro técnico | Traduz |
| `main` | O que sobrou | Explica, registra e encerra com um código de falha |

Entre uma fronteira e outra, o código fica livre de `try`.

## Avisar quem chamou o programa {#codigo-de-saida}

Muitos programas não conversam com ninguém. São executados por um agendador ou por outro programa, que precisa saber se deu certo. Há dois canais para isso.

**O código de saída** é um número que o processo entrega ao terminar. Zero significa sucesso, e qualquer outro valor, falha. Uma exceção não capturada encerra com 1, e `sys.exit(n)` encerra com o código que você escolher.

**A saída de erros** (`sys.stderr`) é um canal separado da saída normal. Se alguém gravar o resultado do programa em um arquivo, as mensagens de erro continuam aparecendo na tela, sem se misturar aos dados:

```python arquivo="conversor.py" erro="Use números"
import sys


def main(medidas: list[str]) -> int:
    """Converte polegadas em centímetros. Devolve o código de saída."""
    try:
        valores = [float(medida) * 2.54 for medida in medidas]
    except ValueError:
        print("Use números, como 15.6.", file=sys.stderr)
        return 1
    for valor in valores:
        print(f"{valor:.1f} cm")
    return 0


if __name__ == "__main__":
    sys.exit(main(["15.6", "grande"]))
```

```saida
Use números, como 15.6.
```

Para ver o código do último programa, no PowerShell:

```terminal
python conversor.py
echo $LASTEXITCODE
```

No macOS e no Linux, a segunda linha é `echo $?`.

`sys.exit` também aceita um texto: `sys.exit("Arquivo ausente.")` mostra a mensagem na saída de erros e encerra com código 1.

## None ou exceção? {#none-ou-excecao}

Uma busca que não encontra nada deve devolver `None` ou lançar? Depende do que a função **promete**:

| Pergunta | Se sim | Exemplos no Python |
|---|---|---|
| Não encontrar é um resultado normal e esperado? | Devolva `None` ou uma coleção vazia | `dict.get`, `re.search`, `str.find` (que devolve -1) |
| Quem chama pressupõe que existe? | Lance | `dict[chave]`, `list.index`, `open` |

O próprio Python oferece as duas versões para dicionários. Você pode fazer o mesmo, com nomes que deixem clara a promessa:

```python
CONTATOS = {"Lia": "lia@exemplo.com"}


def procurar_email(nome: str) -> str | None:
    """Devolve o e-mail, ou None se o contato não existir."""
    return CONTATOS.get(nome)


def email_de(nome: str) -> str:
    """Devolve o e-mail. Gera LookupError se o contato não existir."""
    email = procurar_email(nome)
    if email is None:
        raise LookupError(f"não há contato chamado {nome!r}")
    return email


print(procurar_email("Rui"), email_de("Lia"))
```

```saida
None lia@exemplo.com
```

O que não pode acontecer é a função devolver um valor que **parece** correto, como `""`, `0` ou `-1`, sem que a documentação avise.

## Exemplo prático: processar uma pasta {#exemplo-pratico}

Um programa sem menu: calcula a temperatura média registrada por cada sensor de uma casa, um arquivo por sensor. Dois arquivos têm problemas:

```texto arquivo="sensores/cozinha.txt"
24.5
26.1
25.4
```

```texto arquivo="sensores/porao.txt"
17.2
--
16.8
```

```texto arquivo="sensores/quarto.txt"
21.0
999
```

```texto arquivo="sensores/sala.txt"
22.8
23.0
```

```python arquivo="relatorio.py" erro="IGNORADO"
"""Mostra a temperatura média de cada sensor da pasta 'sensores'."""
import sys
from pathlib import Path


class LeituraInvalida(Exception):
    """O arquivo de um sensor não pode ser usado."""


def media_do_sensor(caminho: Path) -> float:
    """Calcula a média. Gera LeituraInvalida se o conteúdo não servir."""
    try:
        valores = [float(linha) for linha in caminho.read_text(encoding="utf-8").split()]
    except ValueError as erro:
        raise LeituraInvalida("há uma linha que não é número") from erro
    if not valores:
        raise LeituraInvalida("o arquivo está vazio")
    if not all(-50 <= valor <= 60 for valor in valores):
        raise LeituraInvalida("há uma temperatura impossível")
    return sum(valores) / len(valores)


def processar(pasta: Path) -> tuple[dict[str, float], dict[str, str]]:
    """Devolve as médias e, separadamente, o motivo de cada falha."""
    medias, falhas = {}, {}
    for caminho in sorted(pasta.glob("*.txt")):
        try:
            medias[caminho.stem] = media_do_sensor(caminho)
        except (LeituraInvalida, OSError) as erro:
            falhas[caminho.name] = str(erro)
    return medias, falhas


def main() -> int:
    medias, falhas = processar(Path("sensores"))
    for sensor, media in medias.items():
        print(f"{sensor:<10}{media:>6.1f} °C")
    for nome, motivo in falhas.items():
        print(f"IGNORADO {nome}: {motivo}", file=sys.stderr)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
```

```saida
cozinha     25.3 °C
sala        22.9 °C
IGNORADO porao.txt: há uma linha que não é número
IGNORADO quarto.txt: há uma temperatura impossível
```

**Análise.**

- **Três papéis.** `media_do_sensor` traduz e lança. `processar` é a fronteira de cada item. `main` conversa com o mundo.
- Um sensor com problema não impede o relatório dos outros, e nada é omitido em silêncio: cada falha aparece, e o código de saída é 1.
- O `except` de `processar` lista exatamente o que se espera de um arquivo ruim. Um `NameError` em `media_do_sensor` interromperia tudo, como deve ser.
- `processar` **devolve** as falhas em vez de exibi-las. Assim, pode ser testada sem examinar o que apareceu na tela.
- A comparação `-50 <= valor <= 60` recusa também `nan`, que `float` aceita e que arruinaria a média.

## Erros comuns {#erros-comuns}

**Capturar para exibir e devolver `None`.** A mensagem aparece, e o programa quebra três funções depois, com `TypeError: 'NoneType'...`, longe da causa.

**Capturar na camada que não conhece a situação.** Uma função que lê um arquivo não sabe se ele é essencial. Quem a chamou sabe.

**Capturar duas vezes.** Se a função interna mostra a mensagem e relança, e a externa mostra de novo, a pessoa vê o mesmo erro repetido. Registre ou relance: escolha um.

**Encerrar o programa dentro de uma regra.** `sys.exit()` em uma função de cálculo derruba o site inteiro que a usar. O encerramento pertence a `main`.

## Boas práticas {#boas-praticas}

- Escreva primeiro o código sem `try`. Depois, procure as fronteiras e acrescente ali.
- Em lotes, separe resultados e falhas, e informe os dois.
- `main` devolve um número, e uma só linha chama `sys.exit(main())`.
- Ao escrever um `except`, complete a frase: "aqui eu sei que...". Se não conseguir, retire-o.

## Exercícios {#exercicios}

:::exercicio basico Onde vai o try?
Em cada situação, diga em que função o `except` deve ficar.

1. `main` chama `importar`, que chama `ler_planilha`. Sem a planilha, o programa não tem o que fazer.
2. `tela_de_login` chama `verificar_senha`, que lança `SenhaIncorreta`. A tela deve permitir outra tentativa.
3. `gerar_albuns` chama `reduzir_foto` para mil fotos. Uma foto danificada não deve impedir as outras.
4. `tocar` chama `baixar_capa`. Sem a capa do disco, a música toca do mesmo jeito, com uma imagem padrão.

:::solucao
1. Em `main`, que explica e encerra. As outras duas deixam passar.
2. Em `tela_de_login`, dentro do laço de tentativas.
3. Em `gerar_albuns`, dentro do laço, em volta da chamada de `reduzir_foto`.
4. Em `tocar`. É ela que sabe que a capa é dispensável. Se `baixar_capa` capturasse, serviria mal a uma tela que exista só para mostrar capas.
:::
:::

:::exercicio basico Separar o que serve
Escreva `converter_todos(textos)`, que devolve duas listas: os números convertidos com `float` e os textos que não puderam ser convertidos. Teste com `["3.5", "abc", "10", ""]`.

:::solucao
```python
def converter_todos(textos: list[str]) -> tuple[list[float], list[str]]:
    """Separa os números válidos dos textos recusados."""
    numeros, recusados = [], []
    for texto in textos:
        try:
            numeros.append(float(texto))
        except ValueError:
            recusados.append(texto)
    return numeros, recusados


numeros, recusados = converter_todos(["3.5", "abc", "10", ""])
print(numeros)
print(recusados)
```

```saida
[3.5, 10.0]
['abc', '']
```

Quem chama decide se os recusados são um aviso ou um motivo para parar. A função não tem como saber.
:::
:::

:::exercicio basico Faltou algum arquivo?
Escreva um programa com `main()`, que confere se existem `mapa.png`, `sons.zip` e `fases.json`. Mostre os ausentes na saída de erros e termine com código 1 se faltar algum, ou 0 se estiver tudo certo.

:::solucao
```python arquivo="conferir.py" erro="Faltam"
import sys
from pathlib import Path

NECESSARIOS = ("mapa.png", "sons.zip", "fases.json")


def main() -> int:
    ausentes = [nome for nome in NECESSARIOS if not Path(nome).exists()]
    if ausentes:
        print("Faltam:", ", ".join(ausentes), file=sys.stderr)
        return 1
    print("Tudo certo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```saida
Faltam: mapa.png, sons.zip, fases.json
```

Aqui `exists()` é adequado, porque o objetivo é informar, e não abrir os arquivos em seguida.
:::
:::

:::exercicio basico Duas promessas
Com `capitais = {"CE": "Fortaleza", "PA": "Belém"}`, escreva `procurar_capital(uf)`, que devolve `None` se não conhecer a sigla, e `capital_de(uf)`, que lança `ValueError` com a sigla recebida. Use a primeira dentro da segunda.

:::solucao
```python
capitais = {"CE": "Fortaleza", "PA": "Belém"}


def procurar_capital(uf: str) -> str | None:
    return capitais.get(uf)


def capital_de(uf: str) -> str:
    capital = procurar_capital(uf)
    if capital is None:
        raise ValueError(f"sigla desconhecida: {uf!r}")
    return capital


print(procurar_capital("XX"), capital_de("PA"))
try:
    capital_de("XX")
except ValueError as erro:
    print(erro)
```

```saida
None Belém
sigla desconhecida: 'XX'
```

Use a primeira quando for conferir o resultado, e a segunda quando a sigla **deveria** existir.
:::
:::

:::exercicio intermediario Traduzir na borda
A classe abaixo guarda uma lista de compras em JSON. Hoje, quem a usa precisa conhecer `JSONDecodeError`, `OSError` e o formato interno. Crie `ListaIndisponivel` e faça `carregar` traduzir as falhas de leitura, mantendo a causa. Arquivo ausente continua significando lista vazia.

```texto
class ListaDeCompras:
    def __init__(self, caminho):
        self._caminho = caminho

    def carregar(self):
        return json.loads(self._caminho.read_text(encoding="utf-8"))
```

:::solucao
```python
import json
from pathlib import Path


class ListaIndisponivel(Exception):
    """A lista existe, mas não pôde ser lida."""


class ListaDeCompras:
    def __init__(self, caminho: Path) -> None:
        self._caminho = caminho

    def carregar(self) -> list[str]:
        """Lê os itens. Gera ListaIndisponivel se o arquivo não puder ser usado."""
        try:
            itens = json.loads(self._caminho.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        except (OSError, ValueError) as erro:
            raise ListaIndisponivel(f"não foi possível ler {self._caminho.name}") from erro
        if not isinstance(itens, list):
            raise ListaIndisponivel(f"{self._caminho.name} não contém uma lista")
        return itens


caminho = Path("compras.json")
lista = ListaDeCompras(caminho)
print(lista.carregar())
for conteudo in ('["arroz", "uva"]', '["arroz", ', '{"arroz": 1}'):
    caminho.write_text(conteudo, encoding="utf-8")
    try:
        print(lista.carregar())
    except ListaIndisponivel as erro:
        print(erro, "| causa:", type(erro.__cause__).__name__)
```

```saida
[]
['arroz', 'uva']
não foi possível ler compras.json | causa: JSONDecodeError
compras.json não contém uma lista | causa: NoneType
```

Se amanhã a lista for guardada em um banco de dados, só esta classe muda. O terminal continuará capturando `ListaIndisponivel`.

O `try` contém duas operações, a leitura e a interpretação, e isso não contraria a regra do [try pequeno](03-try-e-except.html#tamanho): a reação é a mesma e continua correta para as duas.
:::
:::

:::exercicio intermediario Try demais
Este programa avisa duas vezes do mesmo problema e ainda termina com um erro diferente. Explique o motivo e reescreva com um só `except`.

```python erro="TypeError"
def ler(texto):
    try:
        return int(texto)
    except ValueError:
        print("Erro ao ler.")


def dobrar(texto):
    try:
        return ler(texto) * 2
    except ValueError:
        print("Erro ao dobrar.")


try:
    print(dobrar("dez"))
except ValueError:
    print("Erro no programa.")
```

:::solucao
`ler` captura, mostra uma mensagem e devolve `None`. Em `dobrar`, `None * 2` gera `TypeError`, que ninguém espera. Os dois `except` de fora estão prontos para um `ValueError` que nunca chegará até eles.

```python
def ler(texto: str) -> int:
    return int(texto)


def dobrar(texto: str) -> int:
    return ler(texto) * 2


for texto in ("10", "dez"):
    try:
        print(dobrar(texto))
    except ValueError:
        print(f"{texto!r} não é um número inteiro.")
```

```saida
20
'dez' não é um número inteiro.
```

O programa ficou menor e mais correto. Retirar um `except` costuma ser uma melhoria.
:::
:::

:::exercicio desafiador Tudo ou nada com arquivos
Escreva `renomear_todos(trocas)`, que recebe pares `(antigo, novo)` de `Path` e renomeia cada arquivo. Se algum falhar, ou se o destino já existir, os que já foram renomeados **voltam** ao nome original, e a exceção segue para quem chamou. Mostre que, depois de uma falha no terceiro arquivo, a pasta está como no início.

:::solucao Travou? Uma dica
Guarde em uma lista os pares que deram certo. No `except OSError`, percorra essa lista **de trás para a frente**, desfazendo, e termine com `raise`.
:::

:::solucao
```python
from pathlib import Path


def renomear_todos(trocas: list[tuple[Path, Path]]) -> None:
    """Renomeia todos os arquivos ou nenhum. Gera OSError se não for possível."""
    feitas = []
    try:
        for antigo, novo in trocas:
            if novo.exists():
                raise FileExistsError(f"{novo.name} já existe")
            antigo.rename(novo)
            feitas.append((antigo, novo))
    except OSError:
        for antigo, novo in reversed(feitas):
            novo.rename(antigo)
        raise


pasta = Path("fotos")
pasta.mkdir()
for nome in ("a.jpg", "b.jpg", "c.jpg", "praia-3.jpg"):
    (pasta / nome).touch()

trocas = [(pasta / f"{letra}.jpg", pasta / f"praia-{n}.jpg") for n, letra in enumerate("abc", start=1)]
try:
    renomear_todos(trocas)
except OSError as erro:
    print("Nada foi alterado:", erro)
print(sorted(caminho.name for caminho in pasta.iterdir()))

(pasta / "praia-3.jpg").unlink()
renomear_todos(trocas)
print(sorted(caminho.name for caminho in pasta.iterdir()))
```

```saida
Nada foi alterado: praia-3.jpg já existe
['a.jpg', 'b.jpg', 'c.jpg', 'praia-3.jpg']
['praia-1.jpg', 'praia-2.jpg', 'praia-3.jpg']
```

- O `except` com `raise` tem um trabalho útil: restaurar o estado. Não explica nem esconde.
- A ordem inversa importa quando um arquivo ocupa o nome que outro deixou livre.
- Desfazer também pode falhar, e nesse caso a pasta ficaria pela metade. Os bancos de dados resolvem isso com **transações**, assunto do módulo 10.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Erros em operações com arquivos](/modulos/06-strings-datas-arquivos/15-erros-com-arquivos.html#onde-tratar)
- [Organização do código em funções](/modulos/04-funcoes/13-organizacao.html#camadas)
- Próximo passo: [boas práticas e o que nunca capturar](08-boas-praticas.html)
- Documentação oficial: [`sys.exit`](https://docs.python.org/pt-br/3/library/sys.html#sys.exit) e [`sys.stderr`](https://docs.python.org/pt-br/3/library/sys.html#sys.stderr)


=== modulos/07-excecoes/08-boas-praticas.html | Boas práticas e o que nunca capturar | Os hábitos que escondem defeitos, as exceções que não são suas e a única situação em que capturar tudo é correto.
## O que é {#o-que-e}

Um tratamento de erros mal feito é pior do que nenhum. Sem ele, o programa para e mostra onde. Com ele, o programa continua, com dados errados e sem deixar pistas. Este capítulo reúne os padrões a evitar, com a correção de cada um, e serve como lista de conferência para o seu código e para o dos outros.

## O que nunca capturar {#nunca-capturar}

| Exceção | Por quê |
|---|---|
| `KeyboardInterrupt` e `SystemExit` | São pedidos de encerramento. Capture só para se despedir, e encerre |
| `NameError`, `AttributeError` | Um nome errado no seu código. Corrija-o |
| `TypeError` | Quase sempre é um defeito. A ressalva são os dados de fora, com formato incerto |
| `AssertionError` | Uma conferência sua falhou. Silenciá-la desliga a conferência |
| `SyntaxError` | O código não está escrito corretamente |
| `MemoryError`, `RecursionError` | O programa já está em um estado ruim. Trate a causa, limitando o tamanho dos dados |

O `except:` sem tipo captura **todas**, inclusive as da primeira linha:

```python
import sys

for volta in range(3):
    try:
        if volta == 1:
            sys.exit("Encerrando a pedido.")
        print("Trabalhando na volta", volta)
    except:
        print("Ocorreu um erro. Continuando.")
```

```saida
Trabalhando na volta 0
Ocorreu um erro. Continuando.
Trabalhando na volta 2
```

O programa se recusou a encerrar. Com <kbd>Ctrl</kbd> + <kbd>C</kbd> aconteceria o mesmo. Em um laço sem fim, só restaria fechar a janela.

## Os padrões a evitar {#evitar}

### 1. Silenciar {#silenciar}

```texto
try:
    enviar_backup()
except Exception:
    pass
```

Durante meses, ninguém saberá que o backup parou de funcionar. Se ignorar for mesmo a decisão certa, diga **qual** exceção e por quê. O `contextlib.suppress`, que você viu no [módulo 6](/modulos/06-strings-datas-arquivos/08-with-e-context-managers.html), deixa a intenção explícita:

```python
from contextlib import suppress
from pathlib import Path

# O rascunho pode já ter sido apagado, e o objetivo é que ele não exista.
with suppress(FileNotFoundError):
    Path("rascunho.txt").unlink()
print("Sem rascunho.")
```

```saida
Sem rascunho.
```

### 2. Devolver um valor que mente {#valor-que-mente}

```python
def media(notas):
    try:
        return sum(notas) / len(notas)
    except ZeroDivisionError:
        return 0


print("Média da turma nova:", media([]))
```

```saida
Média da turma nova: 0
```

A turma não tirou zero: ela ainda não tem notas. Quem calcular a média das turmas incluirá esse zero e chegará a um número falso. Devolva `None`, ou lance uma exceção, e deixe claro na documentação.

### 3. Capturar de mais {#capturar-de-mais}

```python
def total(itens):
    try:
        return sum(item["preco"] * item["quantidade"] for item in itens)
    except Exception:
        return "Carrinho inválido"


print(total([{"preco": 5, "quantidade": 2}]))
print(total([{"preco": 5, "quantidad": 2}]))
```

```saida
10
Carrinho inválido
```

O carrinho estava certo. Alguém digitou `quantidad` em outra parte do programa, e o `KeyError`, que mostraria o nome errado em um segundo, virou uma frase vaga. Retire o `try`.

### 4. Usar assert para validar {#assert}

`assert` desaparece quando o Python é executado com `-O`. Ele confere o que **você** acredita ser sempre verdade. Para dados que vêm de fora, use `if` com `raise`:

| Situação | Ferramenta |
|---|---|
| A pessoa digitou uma idade negativa | `raise ValueError(...)` |
| Depois de ordenar, a lista precisa ter o mesmo tamanho | `assert len(ordenada) == len(original)` |

### 5. Mostrar detalhes internos {#detalhes}

Há dois públicos, e cada um precisa de uma informação:

| Para a pessoa que usa | Para quem mantém |
|---|---|
| O que não foi possível e o que fazer agora | Tipo, mensagem, traceback, data e dados envolvidos |
| "Não consegui salvar. Feche a planilha e tente de novo." | `PermissionError: [Errno 13] ... 'vendas.xlsx'` |
| Na tela | Em um arquivo de registro |

Um traceback na tela confunde quem usa e, em um site, revela caminhos e nomes de tabelas a quem quiser atacá-lo.

## Quando capturar tudo é correto {#ultima-fronteira}

Existe uma situação: a **última fronteira**, em `main`, para registrar o que ninguém previu e encerrar com uma mensagem decente. Três condições precisam ser cumpridas: capturar `Exception`, e não tudo; **guardar o traceback completo**; e encerrar, sem tentar continuar.

```python arquivo="main.py" erro="Erro inesperado"
import sys
import traceback
from datetime import datetime
from pathlib import Path

REGISTRO = Path("erros.log")


def registrar(erro: Exception) -> None:
    """Acrescenta o traceback completo ao arquivo de registro."""
    with open(REGISTRO, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"--- {datetime.now():%Y-%m-%d %H:%M:%S}\n")
        arquivo.writelines(traceback.format_exception(erro))


def executar() -> None:
    pontos = {"Lia": 10}
    print("Pontos de Rui:", pontos["Rui"])


def main() -> int:
    try:
        executar()
    except KeyboardInterrupt:
        print("\nInterrompido.", file=sys.stderr)
        return 130
    except Exception as erro:
        registrar(erro)
        print(f"Erro inesperado. Os detalhes estão em {REGISTRO}.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    codigo = main()
    print("Última linha do registro:", REGISTRO.read_text(encoding="utf-8").splitlines()[-1])
    sys.exit(codigo)
```

```saida
Última linha do registro: KeyError: 'Rui'
Erro inesperado. Os detalhes estão em erros.log.
```

- `traceback.format_exception(erro)` devolve as mesmas linhas que o Python mostraria na tela, inclusive causas e notas.
- `KeyboardInterrupt` é capturado só para uma saída limpa. O código 130 é a convenção do macOS e do Linux para programas interrompidos pelo teclado, e serve também no Windows.
- Durante o desenvolvimento, esse `except Exception` atrapalha mais do que ajuda. Acrescente-o quando o programa for entregue a outras pessoas.

O módulo 11 apresenta o `logging`, que faz esse registro com níveis de gravidade e rodízio de arquivos.

## Tentar de novo {#tentar-de-novo}

Algumas falhas são **passageiras**: a rede oscilou, o servidor estava ocupado, o antivírus segurou o arquivo por um instante. Repetir resolve, desde que haja um limite, uma pausa e a lista dos tipos que valem a repetição:

```python
import time
from collections.abc import Callable
from typing import Any


def insistir(acao: Callable[[], Any], tentativas: int = 3, pausa: float = 0.01) -> Any:
    """Repete a ação em falhas de conexão. Na última tentativa, deixa o erro passar."""
    for restantes in range(tentativas - 1, -1, -1):
        try:
            return acao()
        except (ConnectionError, TimeoutError) as erro:
            if restantes == 0:
                raise
            print(f"{erro}. Nova tentativa...")
            time.sleep(pausa)


respostas = [ConnectionError("sem sinal"), TimeoutError("demorou demais"), "12 mensagens"]


def consultar() -> str:
    resposta = respostas.pop(0)
    if isinstance(resposta, Exception):
        raise resposta
    return resposta


print(insistir(consultar))
```

```saida
sem sinal. Nova tentativa...
demorou demais. Nova tentativa...
12 mensagens
```

Repetir só faz sentido se a operação puder ser feita duas vezes sem prejuízo. Consultar mensagens pode. Enviar um pagamento, não: a primeira tentativa talvez tenha funcionado, e só a resposta se perdeu.

## Lista de conferência {#conferencia}

Para cada `except` do seu código:

1. O tipo é o mais específico possível?
2. O `try` contém só o que pode gerar esse tipo **por esse motivo**?
3. A reação deixa o programa em um estado correto?
4. Alguém fica sabendo que houve uma falha?
5. A mensagem diz o que fazer?
6. Ao traduzir, há um `from`?
7. Se você apagar o `except`, o programa fica pior? Se não, apague.

E para cada função que lança: a docstring diz qual exceção, e a verificação acontece antes de qualquer alteração?

## Exercícios {#exercicios}

:::exercicio basico Qual é o problema?
Identifique o padrão ruim de cada trecho e diga como corrigir.

```texto
# 1
try:
    salvar(documento)
except:
    print("Erro")
print("Documento salvo!")

# 2
def preco(produto):
    try:
        return TABELA[produto]
    except KeyError:
        return 0

# 3
def sacar(conta, valor):
    assert valor > 0, "valor inválido"
    conta.saldo -= valor

# 4
except ValueError as erro:
    print(f"Falha em C:\\sistema\\db.py: {erro!r}")
```

:::solucao
1. Captura tudo, não explica e mostra "Documento salvo!" mesmo quando falha. Use `except OSError as erro`, diga o que fazer e coloque a mensagem de sucesso no `else`.
2. O valor mente: um produto com o nome errado sairia de graça. Deixe o `KeyError` passar, ou traduza para `ProdutoDesconhecido`.
3. `assert` validando um dado de fora. Com `python -O`, um saque negativo aumentaria o saldo. Use `if valor <= 0: raise ValueError(...)`.
4. Detalhes internos na tela de quem usa. Registre o técnico e mostre uma orientação.
:::
:::

:::exercicio basico Silêncio justificado
Um programa apaga `cache.tmp` ao começar. O arquivo pode não existir, e isso não é um problema. Escreva de duas formas: com `suppress` e com `missing_ok`. Qual das duas você usaria se fosse preciso ignorar também um arquivo em uso?

:::solucao
```python
from contextlib import suppress
from pathlib import Path

cache = Path("cache.tmp")
with suppress(FileNotFoundError):
    cache.unlink()
cache.unlink(missing_ok=True)
print(cache.exists())
```

```saida
False
```

`missing_ok` é mais curto, mas cobre só a ausência. Para ignorar também um arquivo em uso, `suppress(FileNotFoundError, PermissionError)`. Antes, confirme que o programa funciona bem com o cache antigo no lugar.
:::
:::

:::exercicio basico Uma média honesta
Reescreva a função `media` do [segundo padrão](#valor-que-mente) para devolver `None` quando não há notas. Depois, mostre `Turma A: 7.5` e `Turma B: sem notas`, a partir de `{"Turma A": [7, 8], "Turma B": []}`.

:::solucao
```python
def media(notas: list[float]) -> float | None:
    """Devolve a média, ou None se não houver notas."""
    return sum(notas) / len(notas) if notas else None


turmas = {"Turma A": [7, 8], "Turma B": []}
for turma, notas in turmas.items():
    valor = media(notas)
    print(f"{turma}: {'sem notas' if valor is None else valor}")
```

```saida
Turma A: 7.5
Turma B: sem notas
```

O teste é `valor is None`, e não `if valor`: uma média 0 é falsa em uma condição, mas é uma média de verdade.
:::
:::

:::exercicio intermediario O carregador de recordes
Volte à função do [capítulo 1](01-o-que-voce-ja-sabe.html#exercicios) e à lista que você anotou. Reescreva-a para que: sem o arquivo, devolva uma lista vazia; com uma linha errada, gere uma exceção que informe o número da linha; qualquer outra falha apareça como é.

:::solucao
Problemas do original: `except:` sem tipo; uma lista vazia tanto para "não há recordes" quanto para "não consegui ler", o que levaria o jogo a gravar por cima; a mensagem "Erro"; um `try` com a função inteira; falta de `encoding`; nenhuma indicação da linha com problema; e um `print` em uma função que lê dados.

```python
from pathlib import Path


class RecordesIlegiveis(Exception):
    """O arquivo existe, mas uma linha está fora do formato."""


def carregar_recordes(caminho: Path) -> list[tuple[str, int]]:
    """Lê linhas 'nome;pontos'. Sem arquivo, devolve uma lista vazia.

    Gera RecordesIlegiveis se uma linha estiver errada.
    """
    try:
        linhas = caminho.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        return []
    recordes = []
    for numero, linha in enumerate(linhas, start=1):
        try:
            nome, pontos = linha.split(";")
            recordes.append((nome, int(pontos)))
        except ValueError as erro:
            raise RecordesIlegiveis(f"{caminho.name}, linha {numero}: {linha!r}") from erro
    return recordes


caminho = Path("recordes.txt")
print(carregar_recordes(caminho))
caminho.write_text("Lia;320\nRui;280\n", encoding="utf-8")
print(carregar_recordes(caminho))
caminho.write_text("Lia;320\nRui 280\n", encoding="utf-8")
try:
    carregar_recordes(caminho)
except RecordesIlegiveis as erro:
    print("Recusado:", erro)
```

```saida
[]
[('Lia', 320), ('Rui', 280)]
Recusado: recordes.txt, linha 2: 'Rui 280'
```

Um arquivo em outra codificação gera `UnicodeDecodeError`, que passa como é. Traduzi-lo também seria razoável. Compare com a sua lista: o que você viu no primeiro dia e o que só apareceu agora?
:::
:::

:::exercicio intermediario Mensagens para dois públicos
Escreva `explicar(erro)`, que recebe uma exceção de arquivo e devolve uma orientação para quem usa o programa: arquivo ausente, sem permissão ou em uso, e as demais falhas de `OSError`. Outros tipos geram `TypeError`, porque não deveriam ter chegado ali. Inclua o nome do arquivo quando ele estiver disponível no atributo `filename`.

:::solucao
```python
def explicar(erro: OSError) -> str:
    """Traduz uma falha de arquivo em uma orientação."""
    if not isinstance(erro, OSError):
        raise TypeError(f"esperava um OSError, e não {erro!r}")
    nome = erro.filename or "o arquivo"
    if isinstance(erro, FileNotFoundError):
        return f"Não encontrei {nome}. Confira o nome e a pasta."
    if isinstance(erro, PermissionError):
        return f"Não posso usar {nome}. Feche-o em outros programas e tente de novo."
    return f"Não consegui acessar {nome}. Verifique se há espaço no disco."


try:
    open("viagem.txt", encoding="utf-8")
except OSError as erro:
    print(explicar(erro))
print(explicar(PermissionError("em uso")))
print(explicar(OSError("disco cheio")))
```

```saida
Não encontrei viagem.txt. Confira o nome e a pasta.
Não posso usar o arquivo. Feche-o em outros programas e tente de novo.
Não consegui acessar o arquivo. Verifique se há espaço no disco.
```

Com uma só função para isso, todas as telas do programa falam do mesmo modo. A ordem dos `if` segue a regra dos `except`: do específico para o geral.
:::
:::

:::exercicio desafiador Caixa-preta
Crie o gerenciador de contexto `CaixaPreta(caminho)`. Se o bloco falhar com um `Exception`, ele acrescenta ao arquivo o nome da etapa em andamento e o traceback, e deixa a exceção seguir. `KeyboardInterrupt` e `SystemExit` passam sem registro. O bloco informa a etapa com o método `etapa(nome)`.

:::solucao Travou? Uma dica
`__exit__` recebe o tipo, a exceção e o rastro, ou três `None`. Use `isinstance(erro, Exception)` para decidir se registra. Devolver um valor falso, ou nada, faz a exceção seguir.
:::

:::solucao
```python
import traceback
from pathlib import Path
from typing import Self


class CaixaPreta:
    """Registra em arquivo a falha de um bloco, sem impedir que ela siga."""

    def __init__(self, caminho: Path) -> None:
        self._caminho = caminho
        self._etapa = "início"

    def etapa(self, nome: str) -> None:
        """Informa o que o bloco está prestes a fazer."""
        self._etapa = nome

    def __enter__(self) -> Self:
        return self

    def __exit__(self, tipo, erro, rastro) -> None:
        if isinstance(erro, Exception):
            with open(self._caminho, "a", encoding="utf-8") as arquivo:
                arquivo.write(f"Falha na etapa: {self._etapa}\n")
                arquivo.writelines(traceback.format_exception(erro))


registro = Path("voo.log")
with CaixaPreta(registro) as caixa:
    caixa.etapa("decolagem")
print("Sem falha, há registro?", registro.exists())

try:
    with CaixaPreta(registro) as caixa:
        caixa.etapa("decolagem")
        caixa.etapa("pouso")
        int("pista 2")
except ValueError:
    print("A exceção passou.")

linhas = registro.read_text(encoding="utf-8").splitlines()
print(linhas[0], "|", linhas[-1])

try:
    with CaixaPreta(registro):
        raise KeyboardInterrupt
except KeyboardInterrupt:
    print("Linhas novas depois do Ctrl+C:", len(registro.read_text(encoding="utf-8").splitlines()) - len(linhas))
```

```saida
Sem falha, há registro? False
A exceção passou.
Falha na etapa: pouso | ValueError: invalid literal for int() with base 10: 'pista 2'
Linhas novas depois do Ctrl+C: 0
```

Nada além da falha é alterado: quem usa o `with` continua recebendo a mesma exceção. Registrar e tratar são responsabilidades diferentes, e a classe cuida só da primeira.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Quando capturar e quando propagar](07-capturar-ou-propagar.html)
- Próximo passo: [refatorar o Gerenciamento financeiro](09-refatoracao-financeiro.html)
- Documentação oficial: [módulo `traceback`](https://docs.python.org/pt-br/3/library/traceback.html) e [`contextlib.suppress`](https://docs.python.org/pt-br/3/library/contextlib.html#contextlib.suppress)


=== modulos/07-excecoes/09-refatoracao-financeiro.html | Refatoração: erros no Gerenciamento financeiro | O projeto 4 funciona, mas confunde três tipos de falha. Seis etapas curtas resolvem isso, sem que ele deixe de funcionar em nenhuma delas.
## Objetivo {#objetivo}

O [Gerenciamento financeiro](/modulos/06-strings-datas-arquivos/17-projeto-financeiro.html) atende a todos os requisitos e passa nos testes. Mesmo assim, o tratamento de erros dele tem falhas que só aparecem em situações que os testes não cobrem. Neste capítulo, você vai encontrá-las, corrigi-las e praticar uma habilidade de trabalho: **melhorar um programa que já funciona sem quebrá-lo**.

Se você ainda não fez o projeto 4, comece por ele, ou copie a [solução completa](/modulos/06-strings-datas-arquivos/17-projeto-financeiro.html#solucao) para um arquivo `financas.py`.

**Você vai praticar:** [exceções personalizadas](06-excecoes-personalizadas.html), [`raise ... from`](05-raise-e-encadeamento.html#from), [`else` e `finally`](04-else-e-finally.html), e a escolha de [onde capturar](07-capturar-ou-propagar.html).

## Encontrar os problemas {#sondagem}

Antes de mudar qualquer coisa, prove que há um problema. Este programa provoca três situações:

```python arquivo="sondagem.py" base="06-strings-datas-arquivos/17-projeto-financeiro.html" pular="1" entrada="3|03/2026|0"
from pathlib import Path
from tempfile import TemporaryDirectory

from financas import ArquivoJson, Carteira, Terminal, abrir


class CarteiraComDefeito(Carteira):
    """Simula um erro de programação em uma das consultas."""

    def do_periodo(self, periodo):
        return max([])


with TemporaryDirectory() as pasta:
    arquivo = ArquivoJson(Path(pasta) / "financas.json")

    print("--- 1. Um arquivo cortado pela metade")
    arquivo.caminho.write_text('{"versao": 1, "lanc', encoding="utf-8")
    abrir(arquivo)

    print("--- 2. Um arquivo em ordem, de uma versão mais nova")
    arquivo.caminho.write_text('{"versao": 2, "lancamentos": []}', encoding="utf-8")
    abrir(arquivo)

    print("--- 3. Um defeito no código, ao pedir o extrato")
    Terminal(CarteiraComDefeito(), arquivo).executar()
```

```saida
--- 1. Um arquivo cortado pela metade
Não foi possível ler financas.json: Unterminated string starting at: line 1 column 15 (char 14).
O original foi guardado como financas-ilegivel-1.json.
--- 2. Um arquivo em ordem, de uma versão mais nova
Não foi possível ler financas.json: o arquivo é da versão 2, e este programa só lê a 1.
O original foi guardado como financas-ilegivel-2.json.
--- 3. Um defeito no código, ao pedir o extrato
=== GERENCIAMENTO FINANCEIRO ===
0 lançamento(s) carregado(s).

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 3
Mês (vazio = atual): 03/2026
Extrato de 01/03/2026 a 31/03/2026
  Saldo anterior                                                    R$ 0,00
max() iterable argument is empty

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 0
Até logo!
```

| Situação | O que aconteceu | O que deveria acontecer |
|---|---|---|
| 1. Arquivo cortado | Uma frase em inglês, com colunas e caracteres, para quem só quer ver as contas | Uma explicação clara, com a causa técnica guardada |
| 2. Versão mais nova | Um arquivo **em perfeito estado** foi renomeado como ilegível, e a pessoa recomeçou do zero | Parar e avisar, sem tocar no arquivo |
| 3. Defeito no código | A mensagem do defeito apareceu como se fosse uma regra, e o programa seguiu | Mostrar o traceback, para que o defeito seja corrigido |

A origem é uma só: **`ValueError` está fazendo três papéis**. Ele significa "a pessoa digitou algo inválido", "o arquivo não serve" e, por ser o que o Python usa, também "há um defeito". Quem captura não consegue distinguir.

Há um quarto problema, que se vê à mão: pressione <kbd>Ctrl</kbd> + <kbd>C</kbd> no menu. O programa termina com um traceback e, se houvesse uma gravação pendente, ela se perderia.

## Planejar {#planejamento}

Cada papel ganha um nome. O critério é o do [capítulo 6](06-excecoes-personalizadas.html#quando): um tipo para cada reação diferente.

| Exceção | Quem lança | Quem captura | Reação |
|---|---|---|---|
| `DadoInvalido` | As conversões e as regras | `Terminal` | Mostra a mensagem e pergunta de novo, ou volta ao menu |
| `ArquivoIlegivel` | `ArquivoJson.carregar` | `abrir` | Preserva o original e começa do zero |
| `VersaoIncompativel` | `ArquivoJson.carregar` | `main` | Avisa e encerra, sem tocar no arquivo |
| Qualquer outro `ValueError` | Um defeito | Ninguém | Traceback |

<figure class="diagrama"><svg viewBox="0 0 700 270" role="img" aria-label="Caminho de cada exceção. ArquivoJson lança ArquivoIlegivel, capturada por abrir, e VersaoIncompativel, que passa por abrir e é capturada por main. As regras lançam DadoInvalido, capturada por Terminal">
<rect class="d-caixa" x="10" y="20" width="150" height="230" rx="6"/><text class="meio mono forte" x="85" y="44">main()</text>
<rect class="d-verde" x="22" y="92" width="126" height="44" rx="6"/><text class="meio peq" x="85" y="111">avisa e encerra,</text><text class="meio peq" x="85" y="127">com código 1</text>
<rect class="d-caixa" x="250" y="20" width="170" height="130" rx="6"/><text class="meio mono forte" x="335" y="44">abrir()</text>
<rect class="d-verde" x="262" y="58" width="146" height="34" rx="6"/><text class="meio peq" x="335" y="80">preserva e recomeça</text>
<rect class="d-azul" x="530" y="20" width="160" height="130" rx="6"/><text class="meio mono forte" x="610" y="90">ArquivoJson</text>
<path class="d-seta" d="M530 75H411"/><text class="meio mono peq" x="476" y="66">Ilegivel</text>
<path class="d-seta" d="M530 114H151"/><text class="meio mono peq" x="476" y="132">Versao</text><text class="meio peq" x="335" y="132">passa direto</text>
<rect class="d-caixa" x="250" y="180" width="170" height="70" rx="6"/><text class="meio mono forte" x="335" y="200">Terminal</text>
<rect class="d-verde" x="262" y="208" width="146" height="34" rx="6"/><text class="meio peq" x="335" y="230">mostra e pergunta</text>
<rect class="d-azul" x="530" y="180" width="160" height="70" rx="6"/><text class="meio forte" x="610" y="212">conversões</text><text class="meio forte" x="610" y="230">e regras</text>
<path class="d-seta" d="M530 225H411"/><text class="meio mono peq" x="476" y="216">Dado</text>
</svg><figcaption>Cada exceção para em um lugar só, o que sabe o que fazer com ela. Os nomes nas setas estão abreviados: <code>Ilegivel</code> é <code>ArquivoIlegivel</code>, e assim por diante.</figcaption></figure>

## Preparar a rede de segurança {#preparacao}

Refatorar sem testes é apostar. Antes da primeira mudança:

1. Execute o `testes.py` do projeto 4. Ele precisa passar.
2. Grave a versão atual com Git, para poder voltar: `git add .` e `git commit -m "Antes de refatorar os erros"`.
3. Trabalhe em etapas pequenas, em que o programa **continua funcionando** ao final de cada uma. Grave ao fim de cada etapa.

Crie também um arquivo de conferência novo. Ele confirma não só que houve uma recusa, mas **de que tipo**:

```python arquivo="conferencia.py" pular="1"
from tempfile import TemporaryDirectory

from financas import *


def recusa(acao, tipo: type[Exception]) -> Exception | None:
    """Executa a ação. Devolve a exceção, se ela for do tipo esperado."""
    try:
        acao()
    except tipo as erro:
        return erro
    return None
```

Se a exceção for de outro tipo, ela passa e interrompe a conferência, com o traceback. É o comportamento que se quer.

## Refatorar em etapas {#etapas}

### Etapa 1: dar nome às falhas {#etapa-1}

Crie as classes logo depois das constantes, antes da função `limpar`. Há um detalhe temporário: a base herda de `ValueError`.

```python arquivo="financas.py" pular="1"
class ErroFinanceiro(ValueError):
    """Base do que o programa sabe explicar à pessoa."""


class DadoInvalido(ErroFinanceiro):
    """Algo digitado, ou lido de um arquivo, não atende às regras."""


class ArquivoIlegivel(ErroFinanceiro):
    """O arquivo existe, mas não contém uma carteira que se possa usar."""


class VersaoIncompativel(ErroFinanceiro):
    """O arquivo está em ordem, mas foi gravado por outra versão do programa."""
```

Depois, troque o tipo lançado em todo o arquivo. No VS Code, <kbd>Ctrl</kbd> + <kbd>H</kbd> abre a substituição. São dezesseis ocorrências:

```texto troca="financas.py"
Localizar:       raise ValueError(
Substituir por:  raise DadoInvalido(
```

A docstring de `Lancamento.de_dict` também cita a exceção, e ela faz parte do contrato:

```texto troca="financas.py"
Localizar:       Gera ValueError se faltar um campo
Substituir por:  Gera DadoInvalido se faltar um campo
```

Não troque os `except ValueError`. Como `DadoInvalido` **é** um `ValueError`, por enquanto, eles continuam funcionando, e o programa inteiro também. Execute os testes do projeto 4: devem passar sem nenhuma alteração.

:::solucao Conferência da etapa 1
```python arquivo="conferencia.py" pular="1"
hoje = date(2026, 3, 10)
assert recusa(lambda: para_centavos("doze"), DadoInvalido)
assert recusa(lambda: ler_data("31/02/2026", hoje), DadoInvalido)
assert recusa(lambda: Periodo(date(2026, 3, 2), date(2026, 3, 1)), DadoInvalido)
assert recusa(lambda: Carteira().buscar("9"), DadoInvalido)
```
:::

### Etapa 2: traduzir ao ler o arquivo {#etapa-2}

Reescreva `ArquivoJson.carregar` para que toda falha de conteúdo saia como `ArquivoIlegivel`, com a causa, e a de versão, como `VersaoIncompativel`. Há três origens de `ValueError` aqui: a interpretação do JSON, a data de um lançamento e as regras de `Lancamento`.

:::solucao Travou? Uma dica
- São dois `try`: um para ler e interpretar, outro para criar os lançamentos. Entre eles ficam as verificações com `if`.
- Confira a versão **antes** da lista de lançamentos. Uma versão futura pode guardá-los de outra forma.
- `{"versao": "1"}` ou um arquivo sem versão não é "outra versão": é um conteúdo estranho.
:::

:::solucao Ver uma solução para a etapa 2
```python arquivo="financas.py" pular="1"
class ArquivoJson:
    # VERSAO, __init__, salvar e isolar não mudam

    def carregar(self) -> Carteira:
        """Lê a carteira. Se o arquivo não existir, devolve uma vazia.

        Gera ArquivoIlegivel se o conteúdo não servir e VersaoIncompativel se ele for de outra versão.
        """
        try:
            dados = json.loads(self.caminho.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return Carteira()
        except ValueError as erro:
            raise ArquivoIlegivel("o conteúdo não é um JSON válido") from erro
        if not isinstance(dados, dict) or type(dados.get("versao")) is not int:
            raise ArquivoIlegivel("o conteúdo não é o de uma carteira")
        if dados["versao"] != self.VERSAO:
            raise VersaoIncompativel(f"o arquivo é da versão {dados['versao']}, e este programa só lê a {self.VERSAO}")
        if not isinstance(dados.get("lancamentos"), list):
            raise ArquivoIlegivel("a lista de lançamentos não foi encontrada")
        try:
            return Carteira(Lancamento.de_dict(item) for item in dados["lancamentos"])
        except (DadoInvalido, ValueError) as erro:
            raise ArquivoIlegivel("há um lançamento inválido") from erro
```

- O primeiro `except ValueError` cobre o JSON malformado e uma codificação errada, porque `UnicodeDecodeError` também é um `ValueError`.
- No segundo, `DadoInvalido` vem das regras, e `ValueError`, de `date.fromisoformat`, com uma data como 30 de fevereiro. Por enquanto os dois nomes são redundantes. Deixarão de ser na etapa 6.
- `PermissionError` não aparece. Não poder **ler** o arquivo não quer dizer que ele esteja estragado, e renomeá-lo seria um erro.

```python arquivo="conferencia.py" pular="1"
with TemporaryDirectory() as pasta:
    arquivo = ArquivoJson(Path(pasta) / "financas.json")
    assert len(arquivo.carregar()) == 0
    completo = '{"codigo": 1, "data": "%s", "descricao": "a", "categoria": "b", "centavos": 5}'
    for conteudo in (
        "", "{", "[]", "{}", '{"versao": "1"}', '{"versao": 1}', '{"versao": 1, "lancamentos": [{}]}',
        '{"versao": 1, "lancamentos": [' + completo % "2026-02-30" + "]}",
    ):
        arquivo.caminho.write_text(conteudo, encoding="utf-8")
        assert recusa(arquivo.carregar, ArquivoIlegivel), conteudo
    arquivo.caminho.write_bytes(b"\xff\xfe")
    assert isinstance(recusa(arquivo.carregar, ArquivoIlegivel).__cause__, UnicodeDecodeError)
    arquivo.caminho.write_text('{"versao": 2}', encoding="utf-8")
    assert recusa(arquivo.carregar, VersaoIncompativel)
```
:::

### Etapa 3: cada um no seu lugar {#etapa-3}

`abrir` deve reagir **só** ao arquivo ilegível. A versão incompatível passa e chega a `main`, que avisa na saída de erros e termina com código 1. Aproveite para tratar ali o arquivo que existe, mas não pode ser usado.

:::solucao Travou? Uma dica
`main` passa a devolver um `int`, e a última linha vira `sys.exit(main())`. Proteja apenas a chamada de `abrir`: um defeito dentro do terminal não deve ser confundido com uma falha de abertura.
:::

:::solucao Ver uma solução para a etapa 3
```python arquivo="financas.py" pular="1"
import sys


def abrir(arquivo: ArquivoJson) -> Carteira:
    """Carrega os dados. Se estiverem ilegíveis, preserva o original e começa do zero.

    Deixa passar VersaoIncompativel: o arquivo está em ordem, e não deve ser renomeado.
    """
    try:
        return arquivo.carregar()
    except ArquivoIlegivel as erro:
        copia = arquivo.isolar()
        print(f"Não foi possível ler {arquivo.caminho.name}: {erro}.")
        print(f"O original foi guardado como {copia.name}.")
        return Carteira()


def main() -> int:
    arquivo = ArquivoJson(Path(__file__).resolve().parent / "financas.json")
    try:
        carteira = abrir(arquivo)
    except VersaoIncompativel as erro:
        print(f"{arquivo.caminho.name} não foi aberto: {erro}.", file=sys.stderr)
        return 1
    except OSError as erro:
        print(f"Não foi possível usar {arquivo.caminho.name} ({type(erro).__name__}).", file=sys.stderr)
        return 1
    Terminal(carteira, arquivo).executar()
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

A conferência mostra os dois avisos de `abrir`, e isso é esperado:

```python arquivo="conferencia.py" pular="1"
with TemporaryDirectory() as pasta:
    arquivo = ArquivoJson(Path(pasta) / "financas.json")
    arquivo.caminho.write_text('{"versao": 2}', encoding="utf-8")
    assert recusa(lambda: abrir(arquivo), VersaoIncompativel)
    assert [item.name for item in Path(pasta).iterdir()] == ["financas.json"]  # intacto
    arquivo.caminho.write_text("{", encoding="utf-8")
    assert len(abrir(arquivo)) == 0
    assert [item.name for item in Path(pasta).iterdir()] == ["financas-ilegivel-1.json"]
```
:::

### Etapa 4: o terminal captura só o que é dele {#etapa-4}

Três mudanças em `Terminal`:

1. `_perguntar` captura `DadoInvalido`, e o menu, `ErroFinanceiro`.
2. `_salvar` liga o aviso de pendência **antes** de tentar e o desliga só se tudo der certo.
3. `executar` encerra com uma despedida em caso de <kbd>Ctrl</kbd> + <kbd>C</kbd>, depois de gravar o que estiver pendente. O laço do menu vai para um método próprio, `_repetir_menu`.

:::solucao Travou? Uma dica
- `EOFError` é o que `input` gera quando não há mais de onde ler. Trate-o junto com `KeyboardInterrupt`.
- Em `_salvar`, a linha que desliga a pendência cabe no `else`.
- Não é preciso reescrever o menu. Mude o nome do método atual e crie o novo `executar`, que o chama.
:::

:::solucao Ver uma solução para a etapa 4
```python arquivo="financas.py" pular="1"
class Terminal:
    # os outros métodos não mudam

    @staticmethod
    def _perguntar(rotulo: str, converter: Callable[[str], Any]) -> Any:
        """Repete a pergunta até a conversão aceitar a resposta."""
        while True:
            try:
                return converter(input(rotulo))
            except DadoInvalido as erro:
                print(f"  {erro}")

    def _salvar(self) -> None:
        """Grava a carteira. Se falhar, avisa e deixa a gravação pendente."""
        self._pendente = True
        try:
            self._arquivo.salvar(self._carteira)
        except OSError as erro:
            print(f"ATENÇÃO: não foi possível salvar ({type(erro).__name__}). Os dados estão só na memória.")
        else:
            self._pendente = False

    def executar(self) -> None:
        """Repete o menu até a pessoa sair. Ctrl+C também encerra, mas antes grava o que estiver pendente."""
        try:
            self._repetir_menu()
        except (KeyboardInterrupt, EOFError):
            print("\nInterrompido.")
            if self._pendente:
                self._salvar()

    def _repetir_menu(self) -> None:
        opcoes: dict[str, tuple[str, Callable[[], None]]] = {
            "1": ("Receita", lambda: self._lancar(1)),
            "2": ("Despesa", lambda: self._lancar(-1)),
            "3": ("Extrato", self._mostrar_extrato),
            "4": ("Resumo", self._resumir),
            "5": ("Excluir", self._excluir),
            "6": ("Exportar", self._exportar),
        }
        menu = "  ".join(f"{tecla} {titulo}" for tecla, (titulo, _) in opcoes.items())
        print("=== GERENCIAMENTO FINANCEIRO ===")
        print(f"{len(self._carteira)} lançamento(s) carregado(s).")
        while True:
            print(f"\n{menu}  0 Sair")
            opcao = input("Opção: ").strip()
            if opcao == "0":
                if self._pode_sair():
                    break
                continue
            if opcao not in opcoes:
                print("Opção inexistente.")
                continue
            _, acao = opcoes[opcao]
            try:
                acao()
            except ErroFinanceiro as erro:
                print(erro)
            except OSError as erro:
                print(f"Não foi possível gravar ({type(erro).__name__}). O arquivo está aberto em outro programa?")
        print("Até logo!")
```

Por que ligar `_pendente` antes? Se a interrupção acontecer **durante** a gravação, nenhuma linha depois dela executa. Na versão anterior, a pendência só era ligada no `except OSError`, e um <kbd>Ctrl</kbd> + <kbd>C</kbd> naquele instante passaria sem registro. Quando uma variável descreve um risco, ligue-a antes de correr o risco.

Repita a terceira situação da sondagem. O defeito agora escapa do menu:

```python arquivo="defeito.py" pular="1" entrada="3|03/2026"
from pathlib import Path

from financas import ArquivoJson, Carteira, Terminal


class CarteiraComDefeito(Carteira):
    def do_periodo(self, periodo):
        return max([])


try:
    Terminal(CarteiraComDefeito(), ArquivoJson(Path("financas.json"))).executar()
except ValueError as erro:
    print("O programa parou:", erro)
```

```saida
=== GERENCIAMENTO FINANCEIRO ===
0 lançamento(s) carregado(s).

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 3
Mês (vazio = atual): 03/2026
Extrato de 01/03/2026 a 31/03/2026
  Saldo anterior                                                    R$ 0,00
O programa parou: max() iterable argument is empty
```
:::

### Etapa 5: não deixar restos {#etapa-5}

Se a gravação falhar no meio, o arquivo temporário fica na pasta. Não causa perda de dados, mas é lixo, e pode confundir quem o encontrar. Garanta que ele seja apagado em qualquer caso, **sem** esconder a falha original.

:::solucao Travou? Uma dica
`try` com `finally`, sem `except`. Depois de um `replace` bem-sucedido, o temporário já não existe, e a tentativa de apagá-lo não pode gerar outro erro: `suppress(OSError)` cuida disso.
:::

:::solucao Ver uma solução para a etapa 5
```python arquivo="financas.py" pular="1"
from contextlib import suppress


class ArquivoJson:
    def salvar(self, carteira: Carteira) -> None:
        """Substitui o arquivo de uma vez: ou o antigo permanece, ou o novo está completo."""
        dados = {"versao": self.VERSAO, "lancamentos": [item.para_dict() for item in carteira]}
        texto = json.dumps(dados, ensure_ascii=False, indent=2)
        temporario = self.caminho.with_name(self.caminho.name + ".tmp")
        try:
            temporario.write_text(texto + "\n", encoding="utf-8")
            temporario.replace(self.caminho)
        finally:
            # Depois do replace, o temporário já não existe. Só há o que apagar se algo falhou.
            with suppress(OSError):
                temporario.unlink()
```

Aqui o `suppress` é justificado: a falha que importa é a da gravação, e ela continua a caminho. Uma exceção ao apagar o temporário ocuparia o lugar dela.

Para simular a falha, a conferência coloca uma **pasta** onde deveria estar o arquivo, e a troca se torna impossível:

```python arquivo="conferencia.py" pular="1"
with TemporaryDirectory() as pasta:
    arquivo = ArquivoJson(Path(pasta) / "financas.json")
    arquivo.caminho.mkdir()
    assert recusa(lambda: arquivo.salvar(Carteira()), OSError)
    assert [item.name for item in Path(pasta).iterdir()] == ["financas.json"]
```
:::

### Etapa 6: cortar o vínculo com ValueError {#etapa-6}

A herança de `ValueError` foi um andaime: manteve o programa de pé enquanto cada `except` era ajustado. Agora ela pode sair. Mude só a primeira linha da classe base:

```python arquivo="financas.py" pular="1"
class ErroFinanceiro(Exception):
    """Base do que o programa sabe explicar à pessoa."""
```

Se algum `except ValueError` ainda dependesse do vínculo, a conferência revelaria agora. Procure por `ValueError` no arquivo: devem sobrar três ocorrências, uma em `converter_data` e duas em `carregar`, todas para erros gerados pelo próprio Python.

```python arquivo="conferencia.py" pular="1"
assert not issubclass(ErroFinanceiro, ValueError)
for texto in ("", "0", "1,999"):
    assert recusa(lambda: para_centavos(texto), DadoInvalido), texto
```

Como as conferências anteriores continuam no arquivo, todas são repetidas com a base nova. Essa é a vantagem de acumulá-las.

## Programa completo {#solucao}

:::solucao Ver o programa refatorado
```python arquivo="financas.py" entrada="1|5/3/26|Salário|trabalho|3,500|3.500,00|5|9"
"""Controle de receitas e despesas pessoais, guardado em JSON. Os valores são em centavos."""

import csv
import json
import re
import sys
import unicodedata
from calendar import monthrange
from collections.abc import Callable, Iterable, Iterator
from contextlib import suppress
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Any, Self

VALOR = re.compile(r"(\d{1,3}(?:\.\d{3}){1,2}|\d{1,9})(?:,(\d{1,2}))?", re.ASCII)


# ---------- Erros ----------

class ErroFinanceiro(Exception):
    """Base do que o programa sabe explicar à pessoa."""


class DadoInvalido(ErroFinanceiro):
    """Algo digitado, ou lido de um arquivo, não atende às regras."""


class ArquivoIlegivel(ErroFinanceiro):
    """O arquivo existe, mas não contém uma carteira que se possa usar."""


class VersaoIncompativel(ErroFinanceiro):
    """O arquivo está em ordem, mas foi gravado por outra versão do programa."""


# ---------- Textos, dinheiro e datas ----------

def limpar(texto: str) -> str:
    """Remove espaços extras e recusa um texto vazio."""
    limpo = " ".join(texto.split())
    if not limpo:
        raise DadoInvalido("Este campo não pode ficar em branco.")
    return limpo


def simplificar(texto: str) -> str:
    """Devolve o texto sem acentos e sem diferença de maiúsculas, para comparar."""
    separado = unicodedata.normalize("NFD", " ".join(texto.casefold().split()))
    return "".join(c for c in separado if not unicodedata.combining(c))


def para_centavos(texto: str) -> int:
    """Converte '1.234,56', '1234,5' ou '12' em centavos. O valor deve ser positivo."""
    achado = VALOR.fullmatch(texto.strip())
    if not achado:
        raise DadoInvalido("Digite um valor como 1.234,56.")
    reais, centavos = achado[1].replace(".", ""), (achado[2] or "").ljust(2, "0")
    total = int(reais) * 100 + int(centavos)
    if total == 0:
        raise DadoInvalido("O valor deve ser maior que zero.")
    return total


def em_reais(centavos: int) -> str:
    """Converte -123456 em '-R$ 1.234,56'."""
    reais, resto = divmod(abs(centavos), 100)
    milhares = f"{reais:,}".replace(",", ".")
    return f"{'-' if centavos < 0 else ''}R$ {milhares},{resto:02d}"


def converter_data(texto: str, *formatos: str) -> date | None:
    """Tenta cada formato, na ordem. Devolve None se nenhum servir."""
    for formato in formatos:
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            continue
    return None


def ler_data(texto: str, hoje: date) -> date:
    """Aceita 25/12/2026, 25/12/26, 25/12 (do ano atual) e vazio (hoje)."""
    texto = texto.strip()
    if not texto:
        return hoje
    if texto.count("/") == 1:
        texto += f"/{hoje.year}"
    data = converter_data(texto, "%d/%m/%Y", "%d/%m/%y")
    if data is None:
        raise DadoInvalido("Data inválida. Digite como 25/12/2026.")
    return data


# ---------- Lançamentos e períodos ----------

@dataclass(frozen=True)
class Lancamento:
    """Uma receita, com valor positivo, ou uma despesa, com valor negativo."""

    codigo: int
    data: date
    descricao: str
    categoria: str
    centavos: int

    def __post_init__(self) -> None:
        if self.centavos == 0:
            raise DadoInvalido("O valor não pode ser zero.")
        if not self.descricao.strip() or not self.categoria.strip():
            raise DadoInvalido("Informe a descrição e a categoria.")

    def para_dict(self) -> dict[str, Any]:
        """Converte em dados que o JSON aceita."""
        return {
            "codigo": self.codigo,
            "data": self.data.isoformat(),
            "descricao": self.descricao,
            "categoria": self.categoria,
            "centavos": self.centavos,
        }

    @classmethod
    def de_dict(cls, dados: Any) -> Self:
        """É o inverso de para_dict. Gera DadoInvalido se faltar um campo ou o tipo estiver errado."""
        tipos = {"codigo": int, "data": str, "descricao": str, "categoria": str, "centavos": int}
        if not isinstance(dados, dict):
            raise DadoInvalido(f"lançamento inválido: {dados!r}")
        for campo, tipo in tipos.items():
            if type(dados.get(campo)) is not tipo:
                raise DadoInvalido(f"campo {campo!r} ausente ou inválido em {dados!r}")
        return cls(
            codigo=dados["codigo"],
            data=date.fromisoformat(dados["data"]),
            descricao=dados["descricao"],
            categoria=dados["categoria"],
            centavos=dados["centavos"],
        )


@dataclass(frozen=True)
class Periodo:
    """Intervalo de datas. O primeiro e o último dia fazem parte."""

    inicio: date
    fim: date

    def __post_init__(self) -> None:
        if self.fim < self.inicio:
            raise DadoInvalido("O fim do período não pode ser antes do início.")

    @classmethod
    def do_mes(cls, ano: int, mes: int) -> Self:
        return cls(date(ano, mes, 1), date(ano, mes, monthrange(ano, mes)[1]))

    @classmethod
    def de_texto(cls, texto: str, hoje: date) -> Self:
        """Aceita um mês como 03/2026. Vazio significa o mês atual."""
        texto = texto.strip()
        dia = converter_data(f"1/{texto}", "%d/%m/%Y") if texto else hoje
        if dia is None:
            raise DadoInvalido("Mês inválido. Digite como 03/2026.")
        return cls.do_mes(dia.year, dia.month)

    def __contains__(self, data: date) -> bool:
        return self.inicio <= data <= self.fim

    def __str__(self) -> str:
        return f"{self.inicio:%d/%m/%Y} a {self.fim:%d/%m/%Y}"


# ---------- Carteira e resumo ----------

class Carteira:
    """Reúne os lançamentos. Cada um tem um código único."""

    def __init__(self, lancamentos: Iterable[Lancamento] = ()) -> None:
        self._lancamentos: dict[int, Lancamento] = {}
        for lancamento in lancamentos:
            self._guardar(lancamento)

    def _guardar(self, lancamento: Lancamento) -> None:
        if lancamento.codigo in self._lancamentos:
            raise DadoInvalido(f"código {lancamento.codigo} repetido")
        self._lancamentos[lancamento.codigo] = lancamento

    def lancar(self, data: date, descricao: str, categoria: str, centavos: int) -> Lancamento:
        """Cria um lançamento com o próximo código livre."""
        codigo = max(self._lancamentos, default=0) + 1
        lancamento = Lancamento(codigo, data, descricao, categoria, centavos)
        self._guardar(lancamento)
        return lancamento

    def buscar(self, texto: str) -> Lancamento:
        """Encontra pelo código digitado."""
        texto = texto.strip()
        for lancamento in self:
            if str(lancamento.codigo) == texto:
                return lancamento
        raise DadoInvalido(f"Não há lançamento com o código {texto or 'vazio'}.")

    def excluir(self, lancamento: Lancamento) -> None:
        del self._lancamentos[lancamento.codigo]

    def __iter__(self) -> Iterator[Lancamento]:
        """Percorre em ordem de data e, no mesmo dia, de código."""
        return iter(sorted(self._lancamentos.values(), key=lambda item: (item.data, item.codigo)))

    def __len__(self) -> int:
        return len(self._lancamentos)

    def do_periodo(self, periodo: Periodo) -> list[Lancamento]:
        return [lancamento for lancamento in self if lancamento.data in periodo]

    def saldo_antes_de(self, data: date) -> int:
        """Soma tudo que foi lançado antes da data."""
        return sum(lancamento.centavos for lancamento in self if lancamento.data < data)

    @property
    def categorias(self) -> list[str]:
        return sorted({lancamento.categoria for lancamento in self}, key=simplificar)

    def nome_da_categoria(self, texto: str) -> str:
        """Devolve a categoria já usada que corresponde ao texto, ou uma nova, padronizada."""
        for categoria in self.categorias:
            if simplificar(categoria) == simplificar(texto):
                return categoria
        return limpar(texto).capitalize()


@dataclass(frozen=True)
class Resumo:
    """Totais de um conjunto de lançamentos."""

    receitas: int
    despesas: int
    gastos: dict[str, int]

    @classmethod
    def de(cls, lancamentos: Iterable[Lancamento]) -> Self:
        receitas = despesas = 0
        gastos: dict[str, int] = {}
        for item in lancamentos:
            if item.centavos > 0:
                receitas += item.centavos
            else:
                despesas += item.centavos
                gastos[item.categoria] = gastos.get(item.categoria, 0) + item.centavos
        return cls(receitas, despesas, dict(sorted(gastos.items(), key=lambda par: par[1])))

    @property
    def saldo(self) -> int:
        return self.receitas + self.despesas


# ---------- Arquivos ----------

class ArquivoJson:
    """Guarda e recupera uma carteira em um arquivo JSON."""

    VERSAO = 1

    def __init__(self, caminho: Path) -> None:
        self.caminho = caminho

    def carregar(self) -> Carteira:
        """Lê a carteira. Se o arquivo não existir, devolve uma vazia.

        Gera ArquivoIlegivel se o conteúdo não servir e VersaoIncompativel se ele for de outra versão.
        """
        try:
            dados = json.loads(self.caminho.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return Carteira()
        except ValueError as erro:
            raise ArquivoIlegivel("o conteúdo não é um JSON válido") from erro
        if not isinstance(dados, dict) or type(dados.get("versao")) is not int:
            raise ArquivoIlegivel("o conteúdo não é o de uma carteira")
        if dados["versao"] != self.VERSAO:
            raise VersaoIncompativel(f"o arquivo é da versão {dados['versao']}, e este programa só lê a {self.VERSAO}")
        if not isinstance(dados.get("lancamentos"), list):
            raise ArquivoIlegivel("a lista de lançamentos não foi encontrada")
        try:
            return Carteira(Lancamento.de_dict(item) for item in dados["lancamentos"])
        except (DadoInvalido, ValueError) as erro:
            raise ArquivoIlegivel("há um lançamento inválido") from erro

    def salvar(self, carteira: Carteira) -> None:
        """Substitui o arquivo de uma vez: ou o antigo permanece, ou o novo está completo."""
        dados = {"versao": self.VERSAO, "lancamentos": [item.para_dict() for item in carteira]}
        texto = json.dumps(dados, ensure_ascii=False, indent=2)
        temporario = self.caminho.with_name(self.caminho.name + ".tmp")
        try:
            temporario.write_text(texto + "\n", encoding="utf-8")
            temporario.replace(self.caminho)
        finally:
            # Depois do replace, o temporário já não existe. Só há o que apagar se algo falhou.
            with suppress(OSError):
                temporario.unlink()

    def isolar(self) -> Path:
        """Renomeia um arquivo ilegível, para que nunca seja sobrescrito."""
        numero = 1
        while True:
            copia = self.caminho.with_stem(f"{self.caminho.stem}-ilegivel-{numero}")
            if not copia.exists():
                return self.caminho.rename(copia)
            numero += 1


def exportar_csv(lancamentos: Iterable[Lancamento], caminho: Path) -> None:
    """Grava uma planilha que o Excel em português abre com dois cliques."""
    with open(caminho, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["Código", "Data", "Descrição", "Categoria", "Valor"])
        for item in lancamentos:
            valor = em_reais(item.centavos).replace("R$ ", "").replace(".", "")
            escritor.writerow([item.codigo, f"{item.data:%d/%m/%Y}", item.descricao, item.categoria, valor])


# ---------- Terminal ----------

class Terminal:
    """Opera a carteira pelo teclado. É a única classe que usa input e print."""

    def __init__(self, carteira: Carteira, arquivo: ArquivoJson, hoje: Callable[[], date] = date.today) -> None:
        self._carteira = carteira
        self._arquivo = arquivo
        self._hoje = hoje
        self._pendente = False

    @staticmethod
    def _perguntar(rotulo: str, converter: Callable[[str], Any]) -> Any:
        """Repete a pergunta até a conversão aceitar a resposta."""
        while True:
            try:
                return converter(input(rotulo))
            except DadoInvalido as erro:
                print(f"  {erro}")

    @staticmethod
    def _confirmar(pergunta: str) -> bool:
        return input(f"{pergunta} (s/n) ").strip().lower() in ("s", "sim")

    def _perguntar_mes(self) -> Periodo:
        return self._perguntar("Mês (vazio = atual): ", lambda texto: Periodo.de_texto(texto, self._hoje()))

    def _salvar(self) -> None:
        """Grava a carteira. Se falhar, avisa e deixa a gravação pendente."""
        self._pendente = True
        try:
            self._arquivo.salvar(self._carteira)
        except OSError as erro:
            print(f"ATENÇÃO: não foi possível salvar ({type(erro).__name__}). Os dados estão só na memória.")
        else:
            self._pendente = False

    def _lancar(self, sinal: int) -> None:
        data = self._perguntar("Data (vazio = hoje): ", lambda texto: ler_data(texto, self._hoje()))
        descricao = self._perguntar("Descrição: ", limpar)
        usadas = ", ".join(self._carteira.categorias)
        rotulo = f"Categoria ({usadas}): " if usadas else "Categoria: "
        categoria = self._perguntar(rotulo, self._carteira.nome_da_categoria)
        centavos = self._perguntar("Valor: ", para_centavos)
        novo = self._carteira.lancar(data, descricao, categoria, sinal * centavos)
        print(f"Lançamento {novo.codigo} registrado em {data:%d/%m/%Y}: {em_reais(novo.centavos)}.")
        self._salvar()

    def _mostrar_extrato(self) -> None:
        periodo = self._perguntar_mes()
        saldo = self._carteira.saldo_antes_de(periodo.inicio)
        print(f"Extrato de {periodo}")
        print(f"  {'Saldo anterior':<58}{em_reais(saldo):>15}")
        for item in self._carteira.do_periodo(periodo):
            saldo += item.centavos
            print(
                f"  {item.data:%d/%m} {item.codigo:>4}  {item.descricao[:18]:<18} {item.categoria[:12]:<12}"
                f"{em_reais(item.centavos):>15}{em_reais(saldo):>15}"
            )

    def _resumir(self) -> None:
        periodo = self._perguntar_mes()
        resumo = Resumo.de(self._carteira.do_periodo(periodo))
        print(f"Resumo de {periodo}")
        for titulo, valor in (("Receitas", resumo.receitas), ("Despesas", resumo.despesas), ("Saldo", resumo.saldo)):
            print(f"  {titulo:<16}{em_reais(valor):>15}")
        for categoria, valor in resumo.gastos.items():
            print(f"    {categoria[:14]:<14}{em_reais(valor):>15} {valor / resumo.despesas:>5.0%}")

    def _excluir(self) -> None:
        item = self._carteira.buscar(input("Código do lançamento: "))
        if self._confirmar(f"Excluir {item.descricao}, de {item.data:%d/%m/%Y}, {em_reais(item.centavos)}?"):
            self._carteira.excluir(item)
            print("Excluído.")
            self._salvar()

    def _exportar(self) -> None:
        periodo = self._perguntar_mes()
        lancamentos = self._carteira.do_periodo(periodo)
        if not lancamentos:
            raise DadoInvalido("Não há lançamentos nesse mês.")
        caminho = self._arquivo.caminho.with_name(f"financas-{periodo.inicio:%Y-%m}.csv")
        exportar_csv(lancamentos, caminho)
        print(f"{len(lancamentos)} lançamento(s) em {caminho.name}.")

    def _pode_sair(self) -> bool:
        """Tenta gravar o que estiver pendente antes de sair."""
        if self._pendente:
            self._salvar()
        return not self._pendente or self._confirmar("Sair e perder o que não foi salvo?")

    def executar(self) -> None:
        """Repete o menu até a pessoa sair. Ctrl+C também encerra, mas antes grava o que estiver pendente."""
        try:
            self._repetir_menu()
        except (KeyboardInterrupt, EOFError):
            print("\nInterrompido.")
            if self._pendente:
                self._salvar()

    def _repetir_menu(self) -> None:
        opcoes: dict[str, tuple[str, Callable[[], None]]] = {
            "1": ("Receita", lambda: self._lancar(1)),
            "2": ("Despesa", lambda: self._lancar(-1)),
            "3": ("Extrato", self._mostrar_extrato),
            "4": ("Resumo", self._resumir),
            "5": ("Excluir", self._excluir),
            "6": ("Exportar", self._exportar),
        }
        menu = "  ".join(f"{tecla} {titulo}" for tecla, (titulo, _) in opcoes.items())
        print("=== GERENCIAMENTO FINANCEIRO ===")
        print(f"{len(self._carteira)} lançamento(s) carregado(s).")
        while True:
            print(f"\n{menu}  0 Sair")
            opcao = input("Opção: ").strip()
            if opcao == "0":
                if self._pode_sair():
                    break
                continue
            if opcao not in opcoes:
                print("Opção inexistente.")
                continue
            _, acao = opcoes[opcao]
            try:
                acao()
            except ErroFinanceiro as erro:
                print(erro)
            except OSError as erro:
                print(f"Não foi possível gravar ({type(erro).__name__}). O arquivo está aberto em outro programa?")
        print("Até logo!")


# ---------- Programa principal ----------

def abrir(arquivo: ArquivoJson) -> Carteira:
    """Carrega os dados. Se estiverem ilegíveis, preserva o original e começa do zero.

    Deixa passar VersaoIncompativel: o arquivo está em ordem, e não deve ser renomeado.
    """
    try:
        return arquivo.carregar()
    except ArquivoIlegivel as erro:
        copia = arquivo.isolar()
        print(f"Não foi possível ler {arquivo.caminho.name}: {erro}.")
        print(f"O original foi guardado como {copia.name}.")
        return Carteira()


def main() -> int:
    arquivo = ArquivoJson(Path(__file__).resolve().parent / "financas.json")
    try:
        carteira = abrir(arquivo)
    except VersaoIncompativel as erro:
        print(f"{arquivo.caminho.name} não foi aberto: {erro}.", file=sys.stderr)
        return 1
    except OSError as erro:
        print(f"Não foi possível usar {arquivo.caminho.name} ({type(erro).__name__}).", file=sys.stderr)
        return 1
    Terminal(carteira, arquivo).executar()
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

```saida
=== GERENCIAMENTO FINANCEIRO ===
0 lançamento(s) carregado(s).

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 1
Data (vazio = hoje): 5/3/26
Descrição: Salário
Categoria: trabalho
Valor: 3,500
  Digite um valor como 1.234,56.
Valor: 3.500,00
Lançamento 1 registrado em 05/03/2026: R$ 3.500,00.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 5
Código do lançamento: 9
Não há lançamento com o código 9.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção:
Interrompido.
```
:::

A última linha é o resultado de uma interrupção no menu.

## Antes e depois {#antes-e-depois}

| | Antes | Depois |
|---|---|---|
| Mensagem de um JSON cortado | `Unterminated string starting at...` | `o conteúdo não é um JSON válido`, com a causa em `__cause__` |
| Arquivo de outra versão | Renomeado como ilegível | Intacto, e o programa avisa e encerra |
| Defeito no código | Disfarçado de mensagem | Traceback |
| <kbd>Ctrl</kbd> + <kbd>C</kbd> | Traceback, e pendências perdidas | Despedida, depois de gravar |
| Gravação interrompida | Um `.tmp` esquecido na pasta | Nenhum resto |
| Código de saída com um arquivo de outra versão | 0, como se tudo estivesse certo | 1 |
| Tamanho | 432 linhas | 484 linhas |

As linhas a mais são, quase todas, as quatro classes e o tratamento da interrupção, que não existia. O ganho principal é a **precisão**: cada `except` captura uma situação, no lugar que sabe o que fazer.

## Testes {#testes}

O `testes.py` do projeto 4 precisa de ajustes, porque ele afirmava que as recusas eram `ValueError` e que uma versão 2 era "ilegível". Não é um defeito dos testes: o comportamento mudou de propósito, e os testes registram a decisão nova.

:::solucao Ver os testes atualizados
```python arquivo="testes.py" pular="1"
import json
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from financas import (
    ArquivoIlegivel, ArquivoJson, Carteira, DadoInvalido, Periodo, Resumo, VersaoIncompativel,
    abrir, em_reais, exportar_csv, ler_data, para_centavos,
)


def recusa(acao, tipo: type[Exception] = DadoInvalido) -> bool:
    """Executa a ação e informa se ela foi recusada com o tipo esperado."""
    try:
        acao()
    except tipo:
        return True
    return False


hoje = date(2026, 3, 10)

# Dinheiro: ida e volta
for centavos in (1, 99, 100, 123_456, 100_000_000, 99_999_999_999):
    assert para_centavos(em_reais(centavos).removeprefix("R$ ")) == centavos, centavos
for texto in ("", "0", "0,00", ",50", "1e3", "12.50", "1.23,4", "1,999", "-5", "٣", "9" * 10):
    assert recusa(lambda: para_centavos(texto)), texto

# Datas
assert ler_data(" 29/2/2024 ", hoje) == date(2024, 2, 29)
for texto in ("29/2", "31/04/2026", "5-3-2026", "ontem", "1/2/3/4"):
    assert recusa(lambda: ler_data(texto, hoje)), texto
assert Periodo.de_texto("12/2026", hoje).fim == date(2026, 12, 31)
assert recusa(lambda: Periodo(date(2026, 3, 2), date(2026, 3, 1)))

# Carteira: ordem, códigos e totais
carteira = Carteira()
salario = carteira.lancar(date(2026, 3, 5), "Salário", "Trabalho", 350_000)
feira = carteira.lancar(date(2026, 2, 28), 'Feira "do bairro"; sábado', "Alimentação", -9_990)
assert list(carteira) == [feira, salario]
assert carteira.buscar(" 1 ") is salario
assert Resumo.de(carteira).saldo == 340_010

with TemporaryDirectory() as pasta:
    arquivo = ArquivoJson(Path(pasta) / "financas.json")

    # Ida e volta, sem deixar o temporário
    arquivo.salvar(carteira)
    assert list(arquivo.carregar()) == list(carteira)
    assert [item.name for item in Path(pasta).iterdir()] == ["financas.json"]
    exportar_csv(carteira, Path(pasta) / "saida.csv")
    assert '"Feira ""do bairro""; sábado"' in (Path(pasta) / "saida.csv").read_text(encoding="utf-8-sig")

    # Conteúdo ilegível: preservado com outro nome
    certo = json.loads(arquivo.caminho.read_text(encoding="utf-8"))
    item = certo["lancamentos"][0]
    ruins = [
        "", "[]", "{", '{"versao": 1}', '{"versao": null, "lancamentos": []}',
        json.dumps({**certo, "lancamentos": [item, item]}),
        json.dumps({**certo, "lancamentos": [{**item, "centavos": 1.5}]}),
        json.dumps({**certo, "lancamentos": [{**item, "data": "2026-02-30"}]}),
    ]
    for numero, conteudo in enumerate(ruins, start=1):
        arquivo.caminho.write_text(conteudo, encoding="utf-8")
        assert recusa(arquivo.carregar, ArquivoIlegivel), conteudo
        with redirect_stdout(StringIO()):  # oculta os avisos esperados
            assert len(abrir(arquivo)) == 0
        copia = Path(pasta) / f"financas-ilegivel-{numero}.json"
        assert copia.read_text(encoding="utf-8") == conteudo

    # Outra versão: recusada, e o arquivo fica onde está
    arquivo.caminho.write_text(json.dumps({**certo, "versao": 2}), encoding="utf-8")
    assert recusa(lambda: abrir(arquivo), VersaoIncompativel)
    assert json.loads(arquivo.caminho.read_text(encoding="utf-8"))["versao"] == 2

print("Todos os testes passaram.")
```

```saida
Todos os testes passaram.
```
:::

Confira à mão:

| Situação | Como testar | Resultado esperado |
|---|---|---|
| Interrupção | <kbd>Ctrl</kbd> + <kbd>C</kbd> no menu e no meio de uma pergunta | `Interrompido.`, sem traceback |
| Versão futura | Mudar `"versao"` para 2 no editor e abrir | Aviso, código de saída 1 e arquivo inalterado |
| Planilha aberta | Exportar com o CSV aberto no Excel | Mensagem, e o programa continua |

## Erros comuns nesta refatoração {#erros-comuns}

- **Mudar tudo de uma vez.** Com trinta alterações simultâneas, um teste que falha não diz qual delas é a culpada.
- **Trocar também os `except ValueError` de `converter_data` e de `carregar`.** Quem lança ali é o Python, que não conhece `DadoInvalido`.
- **Acrescentar funcionalidades no meio.** Refatorar muda a estrutura, e uma funcionalidade nova muda o comportamento. Faça uma coisa por vez, em versões separadas no Git.
- **Alterar um teste só para que passe.** Antes, responda: o comportamento antigo estava errado ou você o quebrou?

## Exercícios {#exercicios}

:::exercicio basico De quem é esta exceção?
No programa refatorado, diga que exceção surge e quem a captura: (1) valor `12,345`; (2) exportar um mês vazio; (3) `financas.json` com uma data `2026-02-30`; (4) exportar com a planilha aberta no Excel; (5) um nome de variável errado em `_resumir`.

:::solucao
1. `DadoInvalido`, capturada por `_perguntar`, que repete a pergunta.
2. `DadoInvalido`, capturada pelo menu como `ErroFinanceiro`. Não há pergunta a repetir.
3. `ValueError`, de `date.fromisoformat`, traduzida por `carregar` em `ArquivoIlegivel`, que `abrir` captura.
4. `PermissionError`, capturada pelo menu como `OSError`.
5. `NameError`, que ninguém captura. O traceback mostra a linha a corrigir.
:::
:::

:::exercicio intermediario Registrar o imprevisto
O programa agora para quando há um defeito, e isso é bom durante o desenvolvimento. Para entregá-lo a outra pessoa, falta a [última fronteira](08-boas-praticas.html#ultima-fronteira). Sem alterar `financas.py`, escreva `principal.py`, com a função `executar_com_registro(programa, registro)`: executa o programa, devolve o código dele e, se houver um `Exception`, guarda o traceback no arquivo, avisa em uma linha e devolve 1. Teste com uma função que falha.

:::solucao
```python arquivo="principal.py" pular="1"
import traceback
from collections.abc import Callable
from pathlib import Path
from tempfile import TemporaryDirectory

from financas import para_centavos


def executar_com_registro(programa: Callable[[], int], registro: Path) -> int:
    """Executa o programa. Um defeito vai para o arquivo de registro."""
    try:
        return programa()
    except Exception as erro:
        with open(registro, "a", encoding="utf-8") as arquivo:
            arquivo.writelines(traceback.format_exception(erro))
        print(f"Algo deu errado. Envie o arquivo {registro.name} para quem cuida do programa.")
        return 1


with TemporaryDirectory() as pasta:
    registro = Path(pasta) / "erros.log"
    print(executar_com_registro(lambda: 0, registro), registro.exists())
    print(executar_com_registro(lambda: para_centavos(None), registro))
    print(registro.read_text(encoding="utf-8").splitlines()[-1])
```

```saida
0 False
Algo deu errado. Envie o arquivo erros.log para quem cuida do programa.
1
AttributeError: 'NoneType' object has no attribute 'strip'
```

Para usar de verdade, substitua o bloco de teste por `sys.exit(executar_com_registro(main, Path("erros.log")))`, importando `main` de `financas`. `Ctrl+C` e `sys.exit` não são `Exception` e passam direto.
:::
:::

:::exercicio desafiador Levar a ideia ao estoque
Aplique o mesmo método ao [Controle de estoque](/modulos/05-poo/23-projeto-estoque.html): encontre os `raise ValueError`, planeje a tabela de exceções, e refatore em etapas. Inclua uma reação que hoje não existe: ao pedir mais unidades do que há, o terminal oferece retirar só o que resta.

:::solucao Travou? Uma dica
Só uma das recusas do estoque merece um tipo próprio com dados: a de quantidade insuficiente. Ela precisa levar a quantidade disponível. Todas as outras são "dado inválido", com a mesma reação.
:::

:::solucao
Duas classes e a base bastam:

```python pular="1"
class ErroDeEstoque(Exception):
    """Base do que o programa sabe explicar à pessoa."""


class DadoInvalido(ErroDeEstoque):
    """Um valor digitado não atende às regras."""


class EstoqueInsuficiente(ErroDeEstoque):
    """A saída pedida é maior que a quantidade existente."""

    def __init__(self, produto: str, disponivel: int) -> None:
        super().__init__(f"Estoque insuficiente. {produto} tem {disponivel}.")
        self.disponivel = disponivel
```

Em `Produto`, só a linha do `raise` muda:

```python pular="1"
def registrar(self, movimentacao: Movimentacao) -> None:
    """Acrescenta a movimentação. Gera EstoqueInsuficiente se não houver unidades."""
    if self.quantidade + movimentacao.efeito < 0:
        raise EstoqueInsuficiente(str(self), self.quantidade)
    self._historico.append(movimentacao)
```

E o terminal ganha a reação nova:

```python pular="1"
def _movimentar(self, tipo: type[Movimentacao]) -> None:
    produto = self._estoque.buscar(input("Código: "))
    quantidade = self._perguntar(f"Quantidade de {produto.nome}: ", para_inteiro)
    motivo = self._perguntar("Motivo: ", limpar)
    try:
        produto.registrar(tipo(quantidade, motivo))
    except EstoqueInsuficiente as erro:
        if not erro.disponivel:
            raise
        if input(f"{erro} Retirar tudo que resta? (s/n) ").strip().lower() != "s":
            return
        produto.registrar(tipo(erro.disponivel, motivo))
    print(f"{tipo.ROTULO} registrada. {produto} tem {produto.quantidade}.")
    if produto.precisa_repor:
        print(f"ATENÇÃO: abaixo do mínimo, que é {produto.minimo}.")
```

- Sem nada em estoque, não há o que oferecer: a exceção é relançada, e o menu mostra a mensagem.
- Os demais `raise ValueError` viram `DadoInvalido`. O programa só tem dois `except ValueError`: o de `_perguntar` passa a capturar `DadoInvalido`, e o do menu, `ErroDeEstoque`.
- Use o andaime da etapa 1 enquanto troca os `except`. Até a hora de retirá-lo, os testes do projeto 3 devem passar sem mudanças. Depois, a função `recusa` deles precisa esperar `ErroDeEstoque`.
:::
:::

## Lista de conclusão {#conclusao}

- As três situações da sondagem se comportam como a tabela pede.
- Nenhum `except ValueError` captura algo que o seu próprio código lançou.
- Você sabe dizer, para cada `except` do programa, por que ele está ali e não uma função acima ou abaixo.
- O histórico do Git mostra uma versão por etapa.

## Conteúdos relacionados {#relacionados}

- [Projeto 4: Gerenciamento financeiro](/modulos/06-strings-datas-arquivos/17-projeto-financeiro.html)
- [Quando capturar e quando propagar](07-capturar-ou-propagar.html)
- Próximo passo: [exercícios do módulo 7](10-exercicios.html)


=== modulos/07-excecoes/10-exercicios.html | Exercícios do módulo 7 | Dezoito problemas sobre falhas: prever, lançar, traduzir, desfazer e revisar o código de outra pessoa.
## Como aproveitar {#como-aproveitar}

- Escreva primeiro o caminho em que tudo dá certo. Só depois pergunte o que pode falhar, e acrescente o tratamento na fronteira.
- Para cada `except`, diga em voz alta: "aqui eu sei que...".
- Teste sempre com um dado absurdo, um vazio e um no limite.
- Ao terminar, provoque um erro de digitação no seu próprio código e confira se ele **aparece**.

## Básico {#basico}

:::exercicio basico 1. Preveja a saída
```python
def f(x):
    try:
        print("a", end=" ")
        y = 10 // x
    except ZeroDivisionError:
        print("b", end=" ")
        return -1
    else:
        print("c", end=" ")
    finally:
        print("d", end=" ")
    return y


print(f(5))
print(f(0))
try:
    print(f("5"))
except TypeError:
    print("e")
```

:::solucao
```texto
a c d 2
a b d -1
a d e
```

- Na segunda chamada, o `finally` executa entre o `return -1` e a entrega do valor.
- Na terceira, `10 // "5"` gera `TypeError`, que nenhum `except` da função captura. O `finally` executa mesmo assim, e a exceção segue até quem chamou. O `print` de fora não mostra nada, porque `f` não devolveu um valor.
:::
:::

:::exercicio basico 2. Uma família, uma reação
Escreva `sortear(opcoes, posicao)`, que devolve `opcoes[posicao]`. Ela deve funcionar com uma lista ou com um dicionário e devolver `"nada"` se a posição ou a chave não existir. Use um só `except`.

:::solucao
```python
def sortear(opcoes, posicao):
    try:
        return opcoes[posicao]
    except LookupError:
        return "nada"


print(sortear(["bola", "pião"], 1), sortear(["bola"], 5))
print(sortear({"azul": "bola"}, "azul"), sortear({"azul": "bola"}, "verde"))
```

```saida
pião nada
bola nada
```

`LookupError` é a superclasse de `IndexError` e `KeyError`. Um `TypeError`, como em `sortear(["bola"], "x")`, continua aparecendo: seria um engano de quem chamou.
:::
:::

:::exercicio basico 3. Temperatura do forno
Escreva `ajustar(texto)`, que converte o texto em um inteiro de 50 a 250 e o devolve. Nos dois casos de falha, lance `ValueError` com uma mensagem que inclua o valor recebido. Se o texto não for um número, mantenha o erro original como causa.

:::solucao
```python
def ajustar(texto: str) -> int:
    """Converte a temperatura do forno, de 50 a 250 graus."""
    try:
        graus = int(texto)
    except ValueError as erro:
        raise ValueError(f"a temperatura deve ser um número inteiro, e não {texto!r}") from erro
    if not 50 <= graus <= 250:
        raise ValueError(f"a temperatura deve estar entre 50 e 250, e não {graus}")
    return graus


for texto in ("180", "quente", "400"):
    try:
        print("Forno a", ajustar(texto))
    except ValueError as erro:
        print("Recusado:", erro)
```

```saida
Forno a 180
Recusado: a temperatura deve ser um número inteiro, e não 'quente'
Recusado: a temperatura deve estar entre 50 e 250, e não 400
```

A segunda verificação fica fora do `try`. Dentro dele, o próprio `except` capturaria o `ValueError` da regra e diria que 400 não é um número.
:::
:::

:::exercicio basico 4. Pilha de pratos
Crie a exceção `PilhaVazia` e a classe `Pilha`, com `colocar(item)` e `retirar()`. Retirar de uma pilha vazia lança a exceção, com a mensagem `não há pratos`.

:::solucao
```python
class PilhaVazia(Exception):
    """Não há o que retirar."""


class Pilha:
    def __init__(self) -> None:
        self._itens: list[str] = []

    def colocar(self, item: str) -> None:
        self._itens.append(item)

    def retirar(self) -> str:
        """Devolve o último item colocado. Gera PilhaVazia se não houver."""
        if not self._itens:
            raise PilhaVazia("não há pratos")
        return self._itens.pop()


pilha = Pilha()
pilha.colocar("raso")
print(pilha.retirar())
try:
    pilha.retirar()
except PilhaVazia as erro:
    print("Parei:", erro)
```

```saida
raso
Parei: não há pratos
```

Sem a verificação, o erro seria `IndexError: pop from empty list`, que revela um detalhe interno: o fato de a pilha usar uma lista.
:::
:::

:::exercicio basico 5. Juntar capítulos
Escreva `juntar(nomes)`, que lê vários arquivos de texto e devolve duas coisas: o conteúdo de todos, unido por quebras de linha, e a lista dos que não existem. Teste com `cap1.txt`, que existe, e `cap9.txt`, que não.

:::solucao
```python
from pathlib import Path


def juntar(nomes: list[str]) -> tuple[str, list[str]]:
    """Une os arquivos que existem e informa os ausentes."""
    partes, ausentes = [], []
    for nome in nomes:
        try:
            partes.append(Path(nome).read_text(encoding="utf-8"))
        except FileNotFoundError:
            ausentes.append(nome)
    return "\n".join(partes), ausentes


Path("cap1.txt").write_text("Era uma vez", encoding="utf-8")
print(juntar(["cap1.txt", "cap9.txt"]))
```

```saida
('Era uma vez', ['cap9.txt'])
```

O `try` está dentro do laço, porque um capítulo ausente não impede os outros. Um arquivo sem permissão de leitura interrompe tudo, e quem chamou decide.
:::
:::

:::exercicio basico 6. Escolha a estrutura
Para cada necessidade, escolha entre `else`, `finally`, `raise` sozinho, `raise ... from erro` e nenhum tratamento.

1. Apagar uma pasta temporária, com falha ou sem ela.
2. Anotar que o envio falhou e deixar quem chamou decidir.
3. Trocar `KeyError: 'BRL'` por uma mensagem sobre moedas, sem perder o original.
4. Mostrar "Foto publicada" só se a publicação funcionou, sem proteger essa linha.
5. Uma função auxiliar que calcula a média de uma lista que nunca está vazia.

:::solucao
1. `finally`, ou um gerenciador de contexto, se existir.
2. `raise` sozinho, no final do `except`.
3. `raise ... from erro`.
4. `else`.
5. Nenhum. Se um dia a lista vier vazia, `ZeroDivisionError` apontará o defeito. Um `assert` no começo da função deixaria a suposição escrita.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 7. O cofre
Crie a classe `Cofre(codigo)`, com o método `abrir(tentativa)`. Um código errado lança `CodigoErrado`, com o atributo `restantes`. Depois de três erros, qualquer tentativa lança `CofreBloqueado`, mesmo com o código certo. Um acerto antes disso devolve `"aberto"` e zera a contagem. As duas exceções têm a base `ErroDeCofre`.

:::solucao
```python
class ErroDeCofre(Exception):
    """Base dos motivos para o cofre não abrir."""


class CofreBloqueado(ErroDeCofre):
    """Houve erros demais."""


class CodigoErrado(ErroDeCofre):
    """O código não confere."""

    def __init__(self, restantes: int) -> None:
        super().__init__(f"código errado, restam {restantes} tentativa(s)")
        self.restantes = restantes


class Cofre:
    TENTATIVAS = 3

    def __init__(self, codigo: str) -> None:
        self._codigo = codigo
        self._erros = 0

    def abrir(self, tentativa: str) -> str:
        """Gera CodigoErrado ou CofreBloqueado."""
        if self._erros >= self.TENTATIVAS:
            raise CofreBloqueado("cofre bloqueado")
        if tentativa != self._codigo:
            self._erros += 1
            raise CodigoErrado(self.TENTATIVAS - self._erros)
        self._erros = 0
        return "aberto"


cofre = Cofre("7431")
for tentativa in ("0000", "7431", "1111", "2222", "3333", "7431"):
    try:
        print(tentativa, cofre.abrir(tentativa))
    except ErroDeCofre as erro:
        print(tentativa, erro)
```

```saida
0000 código errado, restam 2 tentativa(s)
7431 aberto
1111 código errado, restam 2 tentativa(s)
2222 código errado, restam 1 tentativa(s)
3333 código errado, restam 0 tentativa(s)
7431 cofre bloqueado
```

Aqui o objeto muda **antes** do `raise`, e isso é intencional: errar precisa ser contado. A regra "verifique antes de alterar" vale para operações que não devem deixar rastro quando falham.
:::
:::

:::exercicio intermediario 8. Conversor de medidas
Escreva `converter(valor, de, para)`, que converte entre `mm`, `cm`, `m` e `km`. Uma unidade desconhecida gera `UnidadeDesconhecida`, que informa qual das duas está errada e quais são aceitas. O `KeyError` interno não deve aparecer no traceback.

:::solucao
```python
EM_MILIMETROS = {"mm": 1, "cm": 10, "m": 1_000, "km": 1_000_000}


class UnidadeDesconhecida(Exception):
    """A unidade não está na tabela de conversão."""


def fator(unidade: str) -> int:
    try:
        return EM_MILIMETROS[unidade]
    except KeyError:
        raise UnidadeDesconhecida(f"{unidade!r} não é aceita. Use {', '.join(EM_MILIMETROS)}") from None


def converter(valor: float, de: str, para: str) -> float:
    """Converte entre unidades de comprimento. Gera UnidadeDesconhecida."""
    return valor * fator(de) / fator(para)


print(converter(2.5, "km", "m"))
for de, para in (("m", "pol"), ("M", "cm")):
    try:
        converter(1, de, para)
    except UnidadeDesconhecida as erro:
        print(erro)
```

```saida
2500.0
'pol' não é aceita. Use mm, cm, m, km
'M' não é aceita. Use mm, cm, m, km
```

Com a busca em uma função própria, a mensagem se refere sempre à unidade certa. Um `try` em volta da conta inteira não saberia qual das duas falhou.
:::
:::

:::exercicio intermediario 9. Horários de ônibus
Cada linha do arquivo tem uma linha de ônibus e um horário. Leia o arquivo e mostre, para cada ônibus, os horários em ordem. Linhas com problema aparecem no final, com o número e o motivo.

```texto arquivo="horarios.txt"
302 06:15
302 05:40
115 7h20
115 06:50
302
115 24:10
```

:::solucao
```python
from datetime import datetime, time


def ler_linha(linha: str) -> tuple[str, time]:
    """Interpreta '302 06:15'. Gera ValueError com o motivo."""
    partes = linha.split()
    if len(partes) != 2:
        raise ValueError("faltam ou sobram campos")
    onibus, horario = partes
    try:
        return onibus, datetime.strptime(horario, "%H:%M").time()
    except ValueError as erro:
        raise ValueError(f"horário inválido: {horario}") from erro


horarios: dict[str, list[time]] = {}
problemas = []
with open("horarios.txt", encoding="utf-8") as arquivo:
    for numero, linha in enumerate(arquivo, start=1):
        try:
            onibus, horario = ler_linha(linha)
        except ValueError as erro:
            problemas.append(f"linha {numero}: {erro}")
        else:
            horarios.setdefault(onibus, []).append(horario)

for onibus, lista in sorted(horarios.items()):
    print(onibus, *(f"{horario:%H:%M}" for horario in sorted(lista)))
print(*problemas, sep="\n")
```

```saida
115 06:50
302 05:40 06:15
linha 3: horário inválido: 7h20
linha 5: faltam ou sobram campos
linha 6: horário inválido: 24:10
```

O `else` mantém a gravação no dicionário fora da proteção. `strptime` recusa 24:10 sozinho, e não foi preciso escrever a regra das horas.
:::
:::

:::exercicio intermediario 10. Investigue
Sem o código, responda a partir do relatório: (1) o que a pessoa estava tentando fazer? (2) qual é a causa raiz? (3) em que linha se corrige o problema, ou o problema não está no código? (4) o autor do programa tratou bem esta falha?

```texto
Traceback (most recent call last):
  File "C:\estudos\album.py", line 12, in ler_foto
    with open(caminho, "rb") as arquivo:
         ~~~~^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'fotos\\praia.jpg'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\estudos\album.py", line 32, in <module>
    main()
    ~~~~^^
  File "C:\estudos\album.py", line 28, in main
    montar_album("verao.txt")
    ~~~~~~~~~~~~^^^^^^^^^^^^^
  File "C:\estudos\album.py", line 21, in montar_album
    paginas.append(ler_foto(Path(nome)))
                   ~~~~~~~~^^^^^^^^^^^^
  File "C:\estudos\album.py", line 15, in ler_foto
    raise FotoIndisponivel(f"foto {caminho.name} não pôde ser lida") from erro
FotoIndisponivel: foto praia.jpg não pôde ser lida
```

:::solucao
1. Montar um álbum com as fotos listadas em `verao.txt`.
2. O arquivo `fotos\praia.jpg` não existe, a partir da pasta em que o programa foi executado.
3. Provavelmente não é no código. A foto foi apagada ou renomeada, a lista cita um nome errado, ou o programa foi executado de outra pasta, já que o caminho é relativo.
4. Em parte. A tradução com `from` é boa: o nome da exceção e a mensagem são claros, e a causa foi preservada. Falta a fronteira: ninguém capturou `FotoIndisponivel`, e quem usa o programa viu um traceback. `montar_album` poderia deixar a foto de fora e avisar, ou `main` poderia explicar e encerrar.
:::
:::

:::exercicio intermediario 11. Continuar de onde parou
Escreva `processar(itens, acao, progresso)`, que aplica a ação a cada item e anota em um arquivo quantos já terminou. Se a ação falhar, a exceção segue, e a próxima chamada recomeça **do item que falhou**. Ao terminar tudo, o arquivo de progresso é apagado. Simule uma falha na primeira execução. Quantos `except` são necessários?

:::solucao
```python
from collections.abc import Callable
from pathlib import Path


def processar(itens: list[str], acao: Callable[[str], None], progresso: Path) -> None:
    """Aplica a ação a cada item. Depois de uma falha, recomeça do item que falhou."""
    try:
        feitos = int(progresso.read_text(encoding="utf-8"))
    except FileNotFoundError:
        feitos = 0
    for item in itens[feitos:]:
        acao(item)
        feitos += 1
        progresso.write_text(str(feitos), encoding="utf-8")
    progresso.unlink(missing_ok=True)


com_internet = False


def enviar(foto: str) -> None:
    if foto == "3.jpg" and not com_internet:
        raise ConnectionError("sem internet")
    print("Enviada:", foto)


fotos = ["1.jpg", "2.jpg", "3.jpg", "4.jpg"]
progresso = Path("progresso.txt")
try:
    processar(fotos, enviar, progresso)
except ConnectionError as erro:
    print("Parou:", erro)

com_internet = True
processar(fotos, enviar, progresso)
print("Restou o arquivo?", progresso.exists())
```

```saida
Enviada: 1.jpg
Enviada: 2.jpg
Parou: sem internet
Enviada: 3.jpg
Enviada: 4.jpg
Restou o arquivo? False
```

Dentro de `processar`, basta um, e ele não tem relação com a ação: trata a ausência do arquivo de progresso. A falha da ação não precisa de `except`, porque o progresso já foi gravado **antes** dela. Uma boa ordem das operações dispensa tratamento.
:::
:::

:::exercicio intermediario 12. Duplas para a aula
Escreva `formar_duplas(nomes)`, que embaralha uma cópia da lista e devolve pares. Com quantidade ímpar ou nomes repetidos, lance `ValueError`. Use `assert` para conferir, no final, que ninguém ficou de fora. Explique por que um caso pede `raise`, e o outro, `assert`.

:::solucao
```python
import random


def formar_duplas(nomes: list[str]) -> list[tuple[str, str]]:
    """Forma pares ao acaso. Gera ValueError se não for possível formar todos."""
    if len(nomes) % 2:
        raise ValueError(f"são {len(nomes)} nomes, e é preciso uma quantidade par")
    if len(set(nomes)) != len(nomes):
        raise ValueError("há nomes repetidos")
    ordem = random.sample(nomes, len(nomes))
    duplas = list(zip(ordem[::2], ordem[1::2], strict=True))
    assert {nome for dupla in duplas for nome in dupla} == set(nomes)
    return duplas


print(len(formar_duplas(["Ana", "Bia", "Caio", "Davi"])), "duplas")
for nomes in (["Ana", "Bia", "Caio"], ["Ana", "Ana"]):
    try:
        formar_duplas(nomes)
    except ValueError as erro:
        print("Não deu:", erro)
```

```saida
2 duplas
Não deu: são 3 nomes, e é preciso uma quantidade par
Não deu: há nomes repetidos
```

A lista vem de fora e pode estar errada sem que haja defeito no programa: `raise`. Depois das verificações, todos **precisam** estar em uma dupla. Se não estiverem, o erro é da função, e o `assert` o denuncia durante o desenvolvimento.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 13. Apontar o erro na expressão
Escreva uma calculadora que aceita `+`, `-`, `*`, `/` e parênteses, respeitando a precedência, sem usar `eval`. Ao encontrar um problema, lance `ErroDeExpressao`, com a posição, e mostre um `^` embaixo do ponto exato, como faz o Python:

```texto
2 + * 3
    ^ esperava um número
```

:::solucao Travou? Um caminho
1. Separe o texto em símbolos com uma expressão regular, guardando a posição de cada um.
2. Escreva três métodos, um para cada nível: `_soma` chama `_produto`, que chama `_termo`. Um termo é um número ou uma soma entre parênteses.
3. Cada método consome os símbolos que lhe pertencem e devolve um valor. A precedência surge da ordem das chamadas.
4. Acrescente um símbolo vazio no fim da lista. Ele evita verificar, a cada passo, se a lista acabou.
:::

:::solucao
```python
import re


class ErroDeExpressao(Exception):
    """A expressão não pode ser calculada. Informa a posição do problema."""

    def __init__(self, motivo: str, posicao: int) -> None:
        super().__init__(motivo)
        self.posicao = posicao


class Calculo:
    """Calcula uma expressão com números, + - * / e parênteses."""

    SIMBOLO = re.compile(r"\d+(?:\.\d+)?|[-+*/()]")

    def __init__(self, texto: str) -> None:
        self._simbolos: list[tuple[str, int]] = []
        self._atual = 0
        posicao = 0
        while posicao < len(texto):
            if texto[posicao].isspace():
                posicao += 1
                continue
            achado = self.SIMBOLO.match(texto, posicao)
            if achado is None:
                raise ErroDeExpressao("símbolo desconhecido", posicao)
            self._simbolos.append((achado[0], posicao))
            posicao = achado.end()
        self._simbolos.append(("", len(texto)))

    def resultado(self) -> float:
        """Gera ErroDeExpressao se a expressão estiver malformada."""
        valor = self._soma()
        simbolo, posicao = self._simbolos[self._atual]
        if simbolo:
            raise ErroDeExpressao(f"{simbolo} fora de lugar", posicao)
        return valor

    def _avancar(self) -> tuple[str, int]:
        self._atual += 1
        return self._simbolos[self._atual - 1]

    def _proximo_e(self, *opcoes: str) -> bool:
        return self._simbolos[self._atual][0] in opcoes

    def _soma(self) -> float:
        valor = self._produto()
        while self._proximo_e("+", "-"):
            operador, _ = self._avancar()
            outro = self._produto()
            valor = valor + outro if operador == "+" else valor - outro
        return valor

    def _produto(self) -> float:
        valor = self._termo()
        while self._proximo_e("*", "/"):
            operador, posicao = self._avancar()
            outro = self._termo()
            if operador == "/" and outro == 0:
                raise ErroDeExpressao("divisão por zero", posicao)
            valor = valor * outro if operador == "*" else valor / outro
        return valor

    def _termo(self) -> float:
        simbolo, posicao = self._avancar()
        if simbolo == "(":
            valor = self._soma()
            if not self._proximo_e(")"):
                raise ErroDeExpressao("este parêntese não foi fechado", posicao)
            self._avancar()
            return valor
        try:
            return float(simbolo)
        except ValueError:
            raise ErroDeExpressao("esperava um número", posicao) from None


for texto in ("2 + 3 * 4", "(2 + 3) * 4", "2 + * 3", "8 / (5 - 5)", "(1 + 2", "7 $ 2", "1 2", ""):
    try:
        print(f"{texto} = {Calculo(texto).resultado():g}")
    except ErroDeExpressao as erro:
        print(texto)
        print(" " * erro.posicao + "^", erro)
```

```saida
2 + 3 * 4 = 14
(2 + 3) * 4 = 20
2 + * 3
    ^ esperava um número
8 / (5 - 5)
  ^ divisão por zero
(1 + 2
^ este parêntese não foi fechado
7 $ 2
  ^ símbolo desconhecido
1 2
  ^ 2 fora de lugar

^ esperava um número
```

- A exceção atravessa quantas chamadas recursivas houver, e nenhum dos métodos precisou de tratamento. Com valores de retorno especiais, cada nível teria de conferir o resultado do anterior.
- `ZeroDivisionError` foi evitado com um `if`, porque a mensagem precisa da posição do operador.
- Um limite conhecido: centenas de parênteses aninhados geram `RecursionError`. Números negativos no começo, como `-2 + 3`, ficam como extensão.
:::
:::

:::exercicio desafiador 14. Troca de figurinhas
Ana e Rui trocam figurinhas: cada troca retira de um e entrega ao outro. Se algo falhar no meio, os dois álbuns devem voltar ao estado anterior. Crie o gerenciador de contexto `Transacao(dados)`, que restaura um dicionário se o bloco falhar. Mostre os álbuns depois de uma troca certa e de uma que falha na segunda metade.

:::solucao Travou? Uma dica
Em `__enter__`, guarde uma cópia **profunda**. Em `__exit__`, se houve exceção, esvazie o dicionário original e preencha-o com a cópia. Criar outro dicionário não serviria, porque quem está fora do bloco continua com o antigo.
:::

:::solucao
```python
from copy import deepcopy


class Transacao:
    """Devolve o dicionário ao estado anterior se o bloco falhar."""

    def __init__(self, dados: dict) -> None:
        self._dados = dados

    def __enter__(self) -> dict:
        self._copia = deepcopy(self._dados)
        return self._dados

    def __exit__(self, tipo, erro, rastro) -> None:
        if tipo is not None:
            self._dados.clear()
            self._dados.update(self._copia)


def trocar(albuns: dict[str, list[int]], a: str, dela: int, b: str, dele: int) -> None:
    """Troca uma figurinha por outra. Gera ValueError se alguém não tiver a sua."""
    with Transacao(albuns):
        albuns[a].remove(dela)
        albuns[b].append(dela)
        albuns[b].remove(dele)
        albuns[a].append(dele)


albuns = {"Ana": [3, 8], "Rui": [5]}
trocar(albuns, "Ana", 3, "Rui", 5)
print(albuns)
try:
    trocar(albuns, "Ana", 8, "Rui", 99)
except ValueError:
    print("Troca desfeita:", albuns)
```

```saida
{'Ana': [8, 5], 'Rui': [3]}
Troca desfeita: {'Ana': [8, 5], 'Rui': [3]}
```

Com uma cópia rasa, as listas internas seriam as mesmas, e a figurinha 8 teria sumido do álbum da Ana. No módulo 10, os bancos de dados oferecem transações prontas, com a mesma ideia.
:::
:::

:::exercicio desafiador 15. Todos os problemas de uma vez
Um formulário de inscrição em uma corrida tem nome, idade (de 16 a 99) e distância (5, 10 ou 21). Parar no primeiro erro obriga a pessoa a reenviar três vezes. Escreva `validar(dados)`, que devolve os valores convertidos ou lança **uma** `FormularioInvalido` com o atributo `problemas`, um dicionário de campo para mensagem. Um campo ausente também é um problema.

:::solucao Travou? Uma dica
Escreva uma função de conversão por campo, que lance `ValueError`. Reúna-as em um dicionário e percorra-o, guardando valores de um lado e mensagens do outro. O `raise` acontece uma vez só, depois do laço.
:::

:::solucao
```python
from collections.abc import Callable
from typing import Any


class FormularioInvalido(Exception):
    """Um ou mais campos foram recusados."""

    def __init__(self, problemas: dict[str, str]) -> None:
        super().__init__(f"campos com problema: {', '.join(problemas)}")
        self.problemas = problemas


def ler_nome(texto: str) -> str:
    if not texto.strip():
        raise ValueError("informe o nome")
    return " ".join(texto.split())


def ler_idade(texto: str) -> int:
    if not texto.isdecimal() or len(texto) > 2 or not 16 <= int(texto) <= 99:
        raise ValueError("a idade deve estar entre 16 e 99")
    return int(texto)


def ler_distancia(texto: str) -> int:
    if texto not in ("5", "10", "21"):
        raise ValueError("escolha 5, 10 ou 21 km")
    return int(texto)


CAMPOS: dict[str, Callable[[str], Any]] = {"nome": ler_nome, "idade": ler_idade, "distancia": ler_distancia}


def validar(dados: dict[str, str]) -> dict[str, Any]:
    """Converte todos os campos. Gera FormularioInvalido com a lista completa de problemas."""
    valores, problemas = {}, {}
    for campo, ler in CAMPOS.items():
        try:
            valores[campo] = ler(dados.get(campo, ""))
        except ValueError as erro:
            problemas[campo] = str(erro)
    if problemas:
        raise FormularioInvalido(problemas)
    return valores


print(validar({"nome": " Lia  Reis ", "idade": "31", "distancia": "10"}))
try:
    validar({"nome": "Rui", "idade": "12"})
except FormularioInvalido as erro:
    print(erro)
    for campo, motivo in erro.problemas.items():
        print(f"  {campo}: {motivo}")
```

```saida
{'nome': 'Lia Reis', 'idade': 31, 'distancia': 10}
campos com problema: idade, distancia
  idade: a idade deve estar entre 16 e 99
  distancia: escolha 5, 10 ou 21 km
```

- As funções de campo não sabem que existe um formulário, e servem também para um terminal que pergunta um campo por vez.
- Capturar `ValueError` é seguro aqui: o `try` contém só a conversão de um campo, e a reação vale para qualquer motivo.
- `len(texto) > 2` vem antes da conversão de propósito. Com milhares de dígitos, o próprio `int` geraria um `ValueError`, com uma mensagem técnica em inglês.
:::
:::

:::exercicio desafiador 16. Plano A, plano B
Um aplicativo busca a previsão do tempo em mais de um lugar. Escreva `primeira_que_funcionar(fontes)`, que recebe um dicionário de nome para função e devolve o nome e o resultado da primeira que não falhar. Se todas falharem, lance `TodasFalharam`, com uma nota para cada fonte. Só falhas de `OSError`, que inclui as de conexão, e de `ValueError` contam como "não funcionou".

:::solucao
```python
from collections.abc import Callable


class TodasFalharam(Exception):
    """Nenhuma das fontes respondeu."""


def primeira_que_funcionar(fontes: dict[str, Callable[[], str]]) -> tuple[str, str]:
    """Devolve (nome, resultado) da primeira fonte que responder. Gera TodasFalharam."""
    falhas = []
    for nome, consultar in fontes.items():
        try:
            return nome, consultar()
        except (OSError, ValueError) as erro:
            falhas.append(f"{nome}: {type(erro).__name__}, {erro}")
    final = TodasFalharam(f"nenhuma das {len(fontes)} fontes respondeu")
    for falha in falhas:
        final.add_note(falha)
    raise final


def servidor() -> str:
    raise TimeoutError("sem resposta em 5 s")


def arquivo_local() -> str:
    with open("previsao.txt", encoding="utf-8") as arquivo:
        return arquivo.read()


print(primeira_que_funcionar({"servidor": servidor, "memória": lambda: "sol, 28 °C"}))
try:
    primeira_que_funcionar({"servidor": servidor, "arquivo": arquivo_local})
except TodasFalharam as erro:
    print(erro)
    print(*erro.__notes__, sep="\n")
```

```saida
('memória', 'sol, 28 °C')
nenhuma das 2 fontes respondeu
servidor: TimeoutError, sem resposta em 5 s
arquivo: FileNotFoundError, [Errno 2] No such file or directory: 'previsao.txt'
```

Com uma causa única, `raise ... from erro` seria suficiente. Com várias, as notas contam a história completa. Um `NameError` em uma das fontes continua aparecendo, em vez de ser tratado como "fonte fora do ar".
:::
:::

:::exercicio desafiador 17. Um programa sem menu
Uma pasta tem uma receita por arquivo JSON, com `nome`, `minutos` e `ingredientes`. Escreva um programa que grave `resumo.csv`, com o nome, o tempo e a quantidade de ingredientes, em ordem de tempo. Arquivos inválidos ficam de fora e são citados na saída de erros. O código de saída é 0 se todos servirem, 1 se algum foi ignorado e 2 se não houver nenhuma receita válida, caso em que o CSV não é criado.

```json arquivo="receitas/bolo.json"
{"nome": "Bolo de fubá", "minutos": 55, "ingredientes": ["fubá", "ovos", "leite"]}
```

```json arquivo="receitas/salada.json"
{"nome": "Salada", "minutos": 10, "ingredientes": ["alface", "tomate"]}
```

```json arquivo="receitas/sopa.json"
{"nome": "Sopa", "minutos": "meia hora", "ingredientes": ["abóbora"]}
```

```texto arquivo="receitas/torta.json"
{"nome": "Torta", "minutos":
```

:::solucao Travou? Um caminho
Separe em quatro funções: uma lê **um** arquivo e lança `ReceitaInvalida`; outra percorre a pasta e separa as válidas das falhas; a terceira grava o CSV; e `main` decide o que mostrar e que código devolver.
:::

:::solucao
```python arquivo="resumo.py" erro="ignorado"
"""Resume em CSV as receitas da pasta 'receitas'."""
import csv
import json
import sys
from pathlib import Path


class ReceitaInvalida(Exception):
    """O arquivo não contém uma receita completa."""


def ler_receita(caminho: Path) -> tuple[str, int, int]:
    """Devolve nome, minutos e quantidade de ingredientes. Gera ReceitaInvalida."""
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except ValueError as erro:
        raise ReceitaInvalida("não é um JSON válido") from erro
    if not isinstance(dados, dict):
        raise ReceitaInvalida("o conteúdo não é uma receita")
    for campo, tipo in {"nome": str, "minutos": int, "ingredientes": list}.items():
        if type(dados.get(campo)) is not tipo:
            raise ReceitaInvalida(f"campo {campo!r} ausente ou inválido")
    return dados["nome"], dados["minutos"], len(dados["ingredientes"])


def ler_pasta(pasta: Path) -> tuple[list[tuple[str, int, int]], list[str]]:
    receitas, falhas = [], []
    for caminho in sorted(pasta.glob("*.json")):
        try:
            receitas.append(ler_receita(caminho))
        except (ReceitaInvalida, OSError) as erro:
            falhas.append(f"{caminho.name} ignorado: {erro}")
    return receitas, falhas


def gravar(receitas: list[tuple[str, int, int]], destino: Path) -> None:
    with open(destino, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["Receita", "Minutos", "Ingredientes"])
        escritor.writerows(sorted(receitas, key=lambda receita: receita[1]))


def main() -> int:
    receitas, falhas = ler_pasta(Path("receitas"))
    for falha in falhas:
        print(falha, file=sys.stderr)
    if not receitas:
        print("Nenhuma receita válida.", file=sys.stderr)
        return 2
    try:
        gravar(receitas, Path("resumo.csv"))
    except OSError as erro:
        print(f"Não foi possível gravar resumo.csv ({type(erro).__name__}).", file=sys.stderr)
        return 2
    print(f"{len(receitas)} receita(s) em resumo.csv.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
```

```saida
2 receita(s) em resumo.csv.
sopa.json ignorado: campo 'minutos' ausente ou inválido
torta.json ignorado: não é um JSON válido
```

```texto gerado="resumo.csv"
Receita;Minutos;Ingredientes
Salada;10;2
Bolo de fubá;55;3
```

Cada função tem um papel diante da falha: `ler_receita` traduz, `ler_pasta` separa, `gravar` deixa passar e `main` responde. Um agendador que execute o programa toda noite só precisa olhar o código de saída.
:::
:::

:::exercicio desafiador 18. Revisão de código
Um colega pediu que você revisasse o programa abaixo, que "funciona". Liste os problemas, do mais grave ao menos grave, e reescreva. O arquivo tem quatro convidados.

```json arquivo="convidados.json"
[
  {"nome": "Ana", "email": "ana@exemplo.com"},
  {"nome": "Bia", "email": "bia.exemplo.com"},
  {"nome": "Caio"},
  {"nome": "Davi", "email": "davi@exemplo.com"}
]
```

```python
import json


def enviar_convites(caminho):
    try:
        convidados = json.load(open(caminho))
        for pessoa in convidados:
            try:
                assert "@" in pessoa["email"]
                print("Enviado para", pessoa["email"])
            except:
                pass
        return True
    except Exception as e:
        print("Erro: " + str(e))
        return False
    finally:
        print("Todos os convites foram enviados!")


enviar_convites("convidados.json")
enviar_convites("convidado.json")
```

```saida
Enviado para ana@exemplo.com
Enviado para davi@exemplo.com
Todos os convites foram enviados!
Erro: [Errno 2] No such file or directory: 'convidado.json'
Todos os convites foram enviados!
```

:::solucao
**Problemas, por gravidade:**

1. **Ele mente.** A frase de sucesso está no `finally` e aparece até quando nada foi enviado.
2. **Bia e Caio ficaram sem convite, e ninguém soube.** O `except: pass` dentro do laço apaga a informação mais importante.
3. **`assert` valida um dado de fora.** Com `python -O`, o e-mail sem `@` seria usado.
4. **`except:` e `except Exception` escondem defeitos** e, no laço, até o Ctrl+C.
5. **O retorno não diz nada.** É `True` mesmo com falhas, e a chamada o ignora.
6. O `try` externo contém a função inteira.
7. O arquivo é aberto sem `with` e sem `encoding`.
8. Leitura, validação, envio e exibição estão na mesma função, e nada pode ser testado em separado.

```python
import json
from pathlib import Path


class ConviteInvalido(Exception):
    """Não é possível convidar esta pessoa."""


def email_de(pessoa: dict) -> str:
    """Devolve o e-mail. Gera ConviteInvalido se ele faltar ou estiver errado."""
    email = pessoa.get("email", "")
    if not email:
        raise ConviteInvalido("sem e-mail")
    if "@" not in email:
        raise ConviteInvalido(f"e-mail inválido: {email}")
    return email


def enviar_convites(convidados: list[dict]) -> dict[str, str]:
    """Envia a quem for possível. Devolve o motivo de cada falha, por nome."""
    falhas = {}
    for pessoa in convidados:
        try:
            email = email_de(pessoa)
        except ConviteInvalido as erro:
            falhas[pessoa.get("nome", "?")] = str(erro)
        else:
            print("Enviado para", email)
    return falhas


def main(caminho: Path) -> int:
    try:
        convidados = json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"Não encontrei {caminho.name}. Nenhum convite foi enviado.")
        return 1
    falhas = enviar_convites(convidados)
    print(f"{len(convidados) - len(falhas)} enviado(s), {len(falhas)} com problema.")
    for nome, motivo in falhas.items():
        print(f"  {nome}: {motivo}")
    return 1 if falhas else 0


print("Código:", main(Path("convidados.json")))
print("Código:", main(Path("convidado.json")))
```

```saida
Enviado para ana@exemplo.com
Enviado para davi@exemplo.com
2 enviado(s), 2 com problema.
  Bia: e-mail inválido: bia.exemplo.com
  Caio: sem e-mail
Código: 1
Não encontrei convidado.json. Nenhum convite foi enviado.
Código: 1
```

Em uma revisão de verdade, comece pelo que causa dano a alguém, explique a consequência e só depois fale de estilo. "Bia não recebeu o convite" convence mais do que "não use `except` sem tipo". Um JSON malformado ainda encerra esta versão com um traceback: trate-o em `main`, se o arquivo for editado à mão.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Lista de conferência](08-boas-praticas.html#conferencia)
- [Refatoração do Gerenciamento financeiro](09-refatoracao-financeiro.html)
- [Exercícios do módulo 6](/modulos/06-strings-datas-arquivos/16-exercicios.html)
- Documentação oficial: [erros e exceções](https://docs.python.org/pt-br/3/tutorial/errors.html)
