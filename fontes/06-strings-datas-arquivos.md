=== modulos/06-strings-datas-arquivos/01-strings-avancadas.html | Manipulação avançada de strings | O que existe por trás de um texto: códigos, acentos, bytes e codificações. E como comparar, ordenar e montar textos do mundo real.
## Antes de começar {#antes-de-comecar}

Três problemas do módulo 5, para resolver sem consultar. Se dois deles travarem, revise os capítulos indicados antes de seguir.

:::exercicio basico Aquecimento: garrafa
Crie `Garrafa(capacidade)`, em mililitros, que começa vazia. `encher(ml)` nunca passa da capacidade. Mostre o volume com uma property `volume`, somente para leitura.

:::solucao
```python
class Garrafa:
    def __init__(self, capacidade: int) -> None:
        self.capacidade = capacidade
        self._volume = 0

    @property
    def volume(self) -> int:
        return self._volume

    def encher(self, ml: int) -> None:
        self._volume = min(self._volume + ml, self.capacidade)


garrafa = Garrafa(500)
garrafa.encher(300)
print(garrafa.volume)
garrafa.encher(300)
print(garrafa.volume)
```

```saida
300
500
```

Para revisar: [encapsulamento](/modulos/05-poo/07-encapsulamento.html) e [properties](/modulos/05-poo/08-properties.html).
:::
:::

:::exercicio basico Aquecimento: receita
Crie a dataclass `Receita`, com nome, minutos de preparo e uma lista de ingredientes, que começa vazia. Crie um objeto e acrescente um ingrediente.

:::solucao
```python
from dataclasses import dataclass, field


@dataclass
class Receita:
    nome: str
    minutos: int
    ingredientes: list[str] = field(default_factory=list)


bolo = Receita("Bolo de fubá", 50)
bolo.ingredientes.append("fubá")
print(bolo)
```

```saida
Receita(nome='Bolo de fubá', minutos=50, ingredientes=['fubá'])
```

Para revisar: [dataclasses](/modulos/05-poo/18-dataclasses.html).
:::
:::

:::exercicio basico Aquecimento: avisos
Crie `Aviso(texto)`, com o método `mostrar()`, que devolve o texto. A subclasse `AvisoUrgente` devolve o texto em maiúsculas, precedido de `URGENTE: `. Percorra uma lista com um aviso de cada tipo.

:::solucao
```python
class Aviso:
    def __init__(self, texto: str) -> None:
        self.texto = texto

    def mostrar(self) -> str:
        return self.texto


class AvisoUrgente(Aviso):
    def mostrar(self) -> str:
        return "URGENTE: " + super().mostrar().upper()


for aviso in [Aviso("Reunião às 15h"), AvisoUrgente("Sistema fora do ar")]:
    print(aviso.mostrar())
```

```saida
Reunião às 15h
URGENTE: SISTEMA FORA DO AR
```

Para revisar: [sobrescrita](/modulos/05-poo/11-sobrescrita.html) e [polimorfismo](/modulos/05-poo/12-polimorfismo.html).
:::
:::

## O que é {#o-que-e}

O [capítulo sobre strings](/modulos/02-fundamentos/07-strings.html) mostrou como criar, fatiar e transformar textos. Este trata do que acontece quando o texto vem de **fora** do programa: nomes com acentos digitados de formas diferentes, arquivos que mostram `aÃ§Ã£o` no lugar de `ação`, listas que ordenam `Édson` depois de `Zélia`.

Para resolver isso sem tentativa e erro, é preciso saber o que um texto realmente é.

## Por que existe: caracteres são números {#por-que-existe}

Um computador só guarda números. Para guardar texto, é preciso uma tabela que associe cada caractere a um número. Essa tabela é o **Unicode**, com mais de 150 mil caracteres de quase todas as escritas do mundo. O número de cada caractere é o seu **ponto de código** (*code point*).

```python
print(ord("A"), ord("a"), ord("ç"), ord("€"), ord("🙂"))
print(chr(65), chr(231), chr(8364))
print("\u00e7", "\N{EURO SIGN}")
```

```saida
65 97 231 8364 128578
A ç €
ç €
```

`ord` devolve o número de um caractere, e `chr` faz o contrário. Dentro de um texto, `\u` seguido de quatro dígitos hexadecimais, ou `\N{...}` com o nome oficial, representa um caractere que o teclado não tem.

É por esse número que `<` compara textos. `"Z" < "a"` é verdadeiro porque 90 é menor que 97, e `"z" < "é"` também, porque 122 é menor que 233.

## De texto para bytes {#bytes}

Um arquivo ou uma conexão de rede não transporta caracteres. Transporta **bytes**, números de 0 a 255. Como 8364 não cabe em um byte, é preciso uma regra para converter pontos de código em bytes: a **codificação** (*encoding*).

<figure class="diagrama"><svg viewBox="0 0 700 215" role="img" aria-label="A palavra ação: quatro caracteres, quatro pontos de código e seis bytes em UTF-8, porque ç e ã ocupam dois bytes cada">
<text class="peq" x="10" y="42">caracteres</text><text class="peq" x="10" y="107">pontos de código</text><text class="peq" x="10" y="177">bytes em UTF-8</text>
<rect class="d-caixa" x="140" y="18" width="80" height="40" rx="6"/><text class="meio mono" x="180" y="43">a</text><rect class="d-aqui" x="250" y="18" width="130" height="40" rx="6"/><text class="meio mono" x="315" y="43">ç</text><rect class="d-aqui" x="410" y="18" width="130" height="40" rx="6"/><text class="meio mono" x="475" y="43">ã</text><rect class="d-caixa" x="570" y="18" width="80" height="40" rx="6"/><text class="meio mono" x="610" y="43">o</text>
<text class="meio mono" x="180" y="107">97</text><text class="meio mono" x="315" y="107">231</text><text class="meio mono" x="475" y="107">227</text><text class="meio mono" x="610" y="107">111</text>
<path class="d-seta" d="M180 58V86"/><path class="d-seta" d="M315 58V86"/><path class="d-seta" d="M475 58V86"/><path class="d-seta" d="M610 58V86"/>
<path class="d-seta" d="M180 116V149"/><path class="d-seta" d="M305 116L285 149"/><path class="d-seta" d="M325 116L345 149"/><path class="d-seta" d="M465 116L445 149"/><path class="d-seta" d="M485 116L505 149"/><path class="d-seta" d="M610 116V149"/>
<rect class="d-caixa" x="150" y="152" width="60" height="38" rx="6"/><text class="meio mono" x="180" y="176">61</text><rect class="d-aqui" x="250" y="152" width="60" height="38" rx="6"/><text class="meio mono" x="280" y="176">c3</text><rect class="d-aqui" x="320" y="152" width="60" height="38" rx="6"/><text class="meio mono" x="350" y="176">a7</text><rect class="d-aqui" x="410" y="152" width="60" height="38" rx="6"/><text class="meio mono" x="440" y="176">c3</text><rect class="d-aqui" x="480" y="152" width="60" height="38" rx="6"/><text class="meio mono" x="510" y="176">a3</text><rect class="d-caixa" x="580" y="152" width="60" height="38" rx="6"/><text class="meio mono" x="610" y="176">6f</text>
</svg><figcaption>Em UTF-8, letras sem acento ocupam um byte, e as acentuadas, dois. Os bytes são mostrados em hexadecimal.</figcaption></figure>

```python
texto = "ação"
dados = texto.encode("utf-8")
print(dados, len(texto), len(dados))
print(dados.decode("utf-8"))
print(dados.decode("latin-1"))
```

```saida
b'a\xc3\xa7\xc3\xa3o' 4 6
ação
aÃ§Ã£o
```

- `encode` transforma `str` em `bytes`, e `decode` faz o contrário. O `b` antes das aspas indica o tipo `bytes`.
- A última linha mostra o defeito clássico: os bytes foram gravados com uma codificação e lidos com **outra**. Cada `ç` virou dois caracteres, `Ã§`.

| Codificação | O que é | Quando aparece |
|---|---|---|
| UTF-8 | Representa todo o Unicode, com 1 a 4 bytes | O padrão atual. Use sempre |
| Latin-1 (ISO 8859-1) | Um byte por caractere, só línguas ocidentais | Sistemas antigos |
| cp1252 | Variação da Latin-1 usada pelo Windows | Arquivos gerados por programas antigos no Windows |
| ASCII | 128 caracteres, sem acentos | Base de todas as outras |

Ao ver `Ã§`, `Ã£` ou `Ã©`, você já sabe o diagnóstico: um texto em UTF-8 foi lido como Latin-1 ou cp1252.

## Dois textos iguais que são diferentes {#normalizacao}

O `é` pode ser escrito de duas formas em Unicode: como um caractere único ou como `e` seguido de um acento separado. Na tela, são idênticos:

```python
import unicodedata

a = "café"
b = "cafe\u0301"
print(a, b, a == b, len(a), len(b))
b = unicodedata.normalize("NFC", b)
print(a == b, len(b))
```

```saida
café café False 4 5
True 4
```

A função `normalize` converte para uma forma única. `"NFC"` **junta** letra e acento. `"NFD"` **separa**. Nomes de arquivos vindos de um Mac e textos copiados de PDFs podem chegar separados. Se duas palavras "iguais" não são encontradas, compare `len` das duas.

## Comparar sem diferenciar acentos e maiúsculas {#comparar}

Juntando as peças, é possível simplificar um texto para comparação:

```python arquivo="textos.py"
import unicodedata


def simplificar(texto: str) -> str:
    """Devolve o texto sem acentos, sem diferença de maiúsculas e sem espaços extras."""
    separado = unicodedata.normalize("NFD", texto.casefold())
    sem_acento = "".join(c for c in separado if not unicodedata.combining(c))
    return " ".join(sem_acento.split())


print(simplificar("  São   PAULO "))
print(simplificar("Ação") == simplificar("ACAO"))

nomes = ["Zélia", "Édson", "ana", "Ênio", "Carlos", "Álvaro"]
print(sorted(nomes))
print(sorted(nomes, key=simplificar))
```

```saida
sao paulo
True
['Carlos', 'Zélia', 'ana', 'Álvaro', 'Édson', 'Ênio']
['Álvaro', 'ana', 'Carlos', 'Édson', 'Ênio', 'Zélia']
```

- `casefold` é uma versão mais rigorosa de `lower`, feita para comparar. O `ß` alemão, por exemplo, vira `ss`.
- `combining` devolve um número diferente de zero para acentos separados, que são descartados.
- A função serve como `key`: a ordem usa a versão simplificada, e a lista mantém os nomes originais.

:::atencao Simplifique para comparar, nunca para guardar
O nome da pessoa é `Álvaro`. Gravar `alvaro` destrói uma informação que não pode ser recuperada.
:::

## Montar textos longos {#montar}

### Junte com join {#join}

Strings são imutáveis. Em um laço, `texto += parte` cria uma string nova a cada volta. Para muitos pedaços, acumule em uma lista e una no final:

```python
linhas = []
for numero in range(1, 4):
    linhas.append(f"{numero} x 7 = {numero * 7}")
print("\n".join(linhas))
```

```saida
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
```

Com `join`, o separador aparece só **entre** os itens, e não sobra um no fim.

### Textos de várias linhas {#textwrap}

Aspas triplas preservam tudo, inclusive o recuo do código. O módulo `textwrap` resolve isso e também quebra parágrafos em uma largura:

```python
import textwrap


def aviso(nome: str) -> str:
    texto = f"""\
        Olá, {nome}.
        Sua assinatura termina em breve.
    """
    return textwrap.dedent(texto)


print(aviso("Lia"))
longo = "Python lê o arquivo inteiro para a memória, o que pode ser um problema com arquivos grandes."
print(textwrap.fill(longo, width=40))
print(textwrap.shorten(longo, width=40, placeholder="..."))
```

```saida
Olá, Lia.
Sua assinatura termina em breve.

Python lê o arquivo inteiro para a
memória, o que pode ser um problema com
arquivos grandes.
Python lê o arquivo inteiro para a...
```

- `dedent` remove o recuo comum a todas as linhas. A barra no fim de `"""\` evita uma linha vazia no começo.
- `fill` quebra entre palavras, sem ultrapassar a largura.
- `shorten` corta em uma palavra inteira e acrescenta o sinal de corte.

### Números no formato brasileiro {#formato-brasileiro}

A f-string separa milhares com vírgula e decimais com ponto, como nos Estados Unidos. Para o formato brasileiro, troque os dois sinais com a ajuda de um terceiro:

```python
def em_reais(valor: float) -> str:
    """Formata 1234.5 como 'R$ 1.234,50'."""
    americano = f"{valor:,.2f}"
    return "R$ " + americano.replace(",", "_").replace(".", ",").replace("_", ".")


print(em_reais(1234.5), em_reais(0.9), em_reais(1_000_000))
```

```saida
R$ 1.234,50 R$ 0,90 R$ 1.000.000,00
```

Sem o passo intermediário, a segunda troca desfaria a primeira: todas as vírgulas virariam pontos, e todos os pontos, vírgulas.

## Exemplo prático: recuperar nomes corrompidos {#exemplo-pratico}

Um sistema antigo exportou uma lista de clientes. Alguns nomes foram gravados em UTF-8 e relidos com outra codificação: Latin-1 ou `cp1252`, a variação dele usada pelo Windows. Outros estão corretos. O programa precisa consertar só os primeiros:

```python arquivo="consertar.py"
SINAIS = ("Ã", "Â")


def consertar(texto: str) -> str:
    """Desfaz a leitura de UTF-8 como cp1252 ou Latin-1, se for esse o caso."""
    if not any(sinal in texto for sinal in SINAIS):
        return texto
    for codificacao in ("cp1252", "latin-1"):
        try:
            return texto.encode(codificacao).decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            continue
    return texto


for nome in ["JosÃ© da ConceiÃ§Ã£o", "Ana Lima", "JOÃO ÂNGELO", "Ã‰DSON", "SÃ£o Paulo"]:
    print(f"{nome:<22} -> {consertar(nome)}")
```

```saida
JosÃ© da ConceiÃ§Ã£o   -> José da Conceição
Ana Lima               -> Ana Lima
JOÃO ÂNGELO            -> JOÃO ÂNGELO
Ã‰DSON                 -> ÉDSON
SÃ£o Paulo             -> São Paulo
```

**Análise.**

- O conserto percorre o caminho inverso do defeito: volta aos bytes com a codificação errada e os lê com a correta.
- `JOÃO ÂNGELO` contém os sinais suspeitos, mas está correto. Ao tentar convertê-lo, os bytes não formam um UTF-8 válido, e o texto original é mantido.
- As duas codificações só diferem em alguns símbolos. Em `Ã‰DSON`, o `‰` existe em `cp1252` e não existe em Latin-1. Por isso, as duas são tentadas.
- Há um limite: se algum byte foi descartado na leitura errada, não há como recuperá-lo. Em `cp1252`, isso pode ocorrer com `Á` e `Í`.
- `UnicodeEncodeError` e `UnicodeDecodeError` são tipos de `ValueError`. O módulo 7 trata da [relação entre os tipos de erro](/modulos/07-excecoes/02-hierarquia.html).
- O melhor conserto é não precisar dele: abrir o arquivo com a codificação certa, assunto do [capítulo 6](06-leitura-de-arquivos.html).

## Erros comuns {#erros-comuns}

**Misturar `str` e `bytes`.** `"total: " + b"10"` gera `TypeError`. Converta com `decode` assim que os bytes chegarem.

**Ignorar erros de decodificação.** `dados.decode("utf-8", errors="ignore")` faz o erro sumir e **apaga** os acentos, sem aviso. Descubra a codificação correta.

**Contar com `len` para medir o que se vê.** Alguns emojis são formados por vários caracteres: `len("👨‍👩‍👧")` é 5.

**Usar `title()` em nomes.** `"maria da silva"` vira `"Maria Da Silva"`.

## Boas práticas {#boas-praticas}

- Converta bytes em texto na entrada, trabalhe só com `str` e converta de volta na saída.
- Escolha UTF-8 em tudo que você criar.
- Mantenha o texto original e calcule a versão simplificada quando precisar comparar.

## Exercícios {#exercicios}

:::exercicio basico Cifra de César
Você já resolveu este problema [no módulo 2](/modulos/02-fundamentos/25-exercicios.html#desafiador), com 3 posições e uma busca no alfabeto. Refaça com `ord` e `chr`, e com qualquer passo. Escreva `cifrar(texto, passo)`, que troca cada letra minúscula de `a` a `z` pela que está `passo` posições adiante, voltando ao início depois do `z`. Os demais caracteres não mudam. Como decifrar com a mesma função?

:::solucao
```python
def cifrar(texto: str, passo: int) -> str:
    """Desloca as letras de a a z, circularmente."""
    resultado = []
    for c in texto:
        if "a" <= c <= "z":
            posicao = (ord(c) - ord("a") + passo) % 26
            c = chr(ord("a") + posicao)
        resultado.append(c)
    return "".join(resultado)


secreto = cifrar("python, xyz!", 3)
print(secreto)
print(cifrar(secreto, -3))
```

```saida
sbwkrq, abc!
python, xyz!
```

Um passo negativo decifra, porque em Python o resto de uma divisão por 26 nunca é negativo. A cifra é um exercício histórico e não protege nada.
:::
:::

:::exercicio intermediario Nome próprio à brasileira
Escreva `nome_proprio(texto)`, que padroniza espaços e maiúsculas, mantendo `da`, `de`, `do`, `das`, `dos` e `e` em minúsculas, exceto no início.

:::solucao
```python
PARTICULAS = {"da", "de", "do", "das", "dos", "e"}


def nome_proprio(texto: str) -> str:
    palavras = texto.lower().split()
    prontas = [
        palavra if i > 0 and palavra in PARTICULAS else palavra.capitalize()
        for i, palavra in enumerate(palavras)
    ]
    return " ".join(prontas)


for nome in ["  MARIA   DA silva", "joão dos santos e souza", "DE PAULA"]:
    print(nome_proprio(nome))
```

```saida
Maria da Silva
João dos Santos e Souza
De Paula
```

Nenhuma regra automática acerta todos os nomes: `McDonald` e `D'Ávila` sairiam errados. Em um cadastro, ofereça a correção e deixe a pessoa decidir.
:::
:::

:::exercicio desafiador Endereço de página
Escreva `slug(titulo)`, que transforma um título em um trecho de endereço: `"Programação: o que é, afinal?"` vira `programacao-o-que-e-afinal`. Só podem restar letras de `a` a `z`, números e hifens, sem hifens repetidos nem nas pontas.

:::solucao
```python
import unicodedata


def slug(titulo: str) -> str:
    """Converte um título em texto seguro para endereços e nomes de arquivos."""
    separado = unicodedata.normalize("NFD", titulo.casefold())
    permitido = []
    for c in separado:
        if unicodedata.combining(c):
            continue
        permitido.append(c if c.isascii() and c.isalnum() else " ")
    return "-".join("".join(permitido).split())


for titulo in ["Programação: o que é, afinal?", "  10 dicas -- de Python!  ", "¿Qué?"]:
    print(slug(titulo))
```

```saida
programacao-o-que-e-afinal
10-dicas-de-python
que
```

O truque é trocar tudo que não é permitido por **espaço**. Depois, `split()` sem argumentos elimina os repetidos e os das pontas, e `join` coloca os hifens. Os acentos são removidos sem virar espaço, para não partir as palavras.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Strings (str)](/modulos/02-fundamentos/07-strings.html)
- [Métodos de strings](02-metodos-de-strings.html)
- Documentação oficial: [Unicode HOWTO](https://docs.python.org/pt-br/3/howto/unicode.html), [`unicodedata`](https://docs.python.org/pt-br/3/library/unicodedata.html) e [`textwrap`](https://docs.python.org/pt-br/3/library/textwrap.html)

=== modulos/06-strings-datas-arquivos/02-metodos-de-strings.html | Métodos de strings | Os métodos organizados pela tarefa que resolvem, com as armadilhas de cada um.
## O que é {#o-que-e}

O tipo `str` tem mais de 40 métodos. Não é preciso decorá-los. Este capítulo os agrupa pela **tarefa**, para você saber que existem e consultar quando precisar. Todos devolvem um resultado novo e deixam o texto original intacto.

| Tarefa | Métodos |
|---|---|
| Limpar as pontas | `strip`, `lstrip`, `rstrip`, `removeprefix`, `removesuffix` |
| Procurar | `in`, `startswith`, `endswith`, `find`, `rfind`, `index`, `count` |
| Dividir | `split`, `rsplit`, `splitlines`, `partition`, `rpartition` |
| Unir | `join` |
| Trocar | `replace`, `translate` |
| Verificar | `isdecimal`, `isalpha`, `isalnum`, `isspace`, `isascii`, `isidentifier` |
| Mudar maiúsculas | `lower`, `upper`, `capitalize`, `title`, `casefold` |
| Alinhar | `ljust`, `rjust`, `center`, `zfill` |

## Limpar as pontas {#limpar}

```python
linha = "  preço: 10 \n"
print(repr(linha.strip()), repr(linha.rstrip()), repr(linha.rstrip("\n")))
print("relatorio.csv".removesuffix(".csv"), "#1F6FEB".removeprefix("#"))
print("***aviso***".strip("*"))
```

```saida
'preço: 10' '  preço: 10' '  preço: 10 '
relatorio 1F6FEB
aviso
```

O argumento de `strip` é um **conjunto de caracteres**, e não um texto a remover. Esse detalhe causa um defeito difícil de perceber:

```python
print("www.winter.com".strip("w."))
print("www.winter.com".removeprefix("www."))
print("extrato.txt".rstrip(".txt"))
```

```saida
inter.com
winter.com
extrato
```

A primeira linha retirou todos os `w` e pontos da esquerda, inclusive o `w` de `winter`. A terceira acertou por coincidência: com `"texto.txt"`, o resultado seria `texto`, mas com `"cat.txt"` seria `ca`. Para tirar um começo ou um fim exato, use `removeprefix` e `removesuffix`.

## Procurar {#procurar}

| Método | Se encontrar | Se não encontrar |
|---|---|---|
| `texto.find(x)` | Posição da primeira ocorrência | `-1` |
| `texto.index(x)` | Posição da primeira ocorrência | `ValueError` |
| `texto.rfind(x)` | Posição da **última** ocorrência | `-1` |
| `texto.count(x)` | Quantidade, sem sobreposição | `0` |

`startswith` e `endswith` aceitam uma **tupla** de opções:

```python
arquivos = ["foto.JPG", "nota.txt", "mapa.png", "planilha.xlsx"]
imagens = [nome for nome in arquivos if nome.lower().endswith((".jpg", ".png"))]
print(imagens)
```

```saida
['foto.JPG', 'mapa.png']
```

:::atencao O -1 é uma posição válida em fatias
Se `find` devolver `-1`, `texto[:-1]` corta o último caractere, sem gerar erro. Sempre teste o resultado, ou use `partition`, que não tem esse problema.
:::

## Dividir {#dividir}

```python
print("a, b,,c".split(","))
print("  a   b ".split(), "  a   b ".split(" "))
print("chave=valor=com=iguais".split("=", 1))
print("/fotos/2026/praia.jpg".rsplit("/", 1))
print("linha 1\nlinha 2\n".splitlines(), "linha 1\nlinha 2\n".split("\n"))
```

```saida
['a', ' b', '', 'c']
['a', 'b'] ['', '', 'a', '', '', 'b', '']
['chave', 'valor=com=iguais']
['/fotos/2026', 'praia.jpg']
['linha 1', 'linha 2'] ['linha 1', 'linha 2', '']
```

- Com um separador, `split` preserva os vazios. Sem argumentos, divide por qualquer sequência de espaços e quebras e **descarta** os vazios.
- O segundo argumento limita o número de divisões. `rsplit` começa pela direita.
- `splitlines` é a forma correta de separar linhas: não cria uma vazia no fim e reconhece `\r\n`, a quebra usada pelo Windows.

### partition: dividir em três, sempre {#partition}

`partition` divide na primeira ocorrência e devolve **sempre** três partes: antes, o separador e depois.

```python
for linha in ("nome: Ana", "sem separador"):
    chave, separador, valor = linha.partition(":")
    print([chave, separador, valor.strip()], "ok" if separador else "sem valor")
```

```saida
['nome', ':', 'Ana'] ok
['sem separador', '', ''] sem valor
```

Com `split(":")`, a segunda linha teria um só item, e desempacotar em duas variáveis geraria erro. Com `partition`, basta testar se o separador está vazio. `rpartition` faz o mesmo a partir da direita.

## Trocar {#trocar}

`replace` troca um trecho por outro, em todas as ocorrências ou até um limite. Para trocar **vários caracteres** de uma vez, `translate` é mais simples e mais rápido:

```python
telefone = "(41) 98765-4321"
tabela = str.maketrans("", "", "()- ")
print(telefone.translate(tabela))

pontuacao = str.maketrans({",": ".", ".": None})
print("1.234,56".translate(pontuacao))
print("um dois um dois".replace("um", "1", 1))
```

```saida
41987654321
1234.56
1 dois um dois
```

- `str.maketrans(de, para, remover)` cria a tabela. Aqui, só há caracteres a remover.
- Com um dicionário, cada caractere é associado ao seu substituto, e `None` remove. As trocas acontecem **ao mesmo tempo**, e por isso não há o risco de uma desfazer a outra.

## Verificar {#verificar}

Três métodos parecem iguais e não são:

| Texto | `isdecimal()` | `isdigit()` | `isnumeric()` | `int(texto)` |
|---|---|---|---|---|
| `"42"` | Sim | Sim | Sim | 42 |
| `"²"` | Não | Sim | Sim | `ValueError` |
| `"½"` | Não | Não | Sim | `ValueError` |
| `"-5"` | Não | Não | Não | -5 |
| `""` | Não | Não | Não | `ValueError` |

Para saber se `int` aceitará um número sem sinal, o correto é `isdecimal`. Para números com sinal, tente converter e trate o `ValueError`.

Todos devolvem `False` para o texto vazio. `isalpha` aceita acentos: `"ação".isalpha()` é verdadeiro. Para exigir só letras de `a` a `z`, combine com `isascii`.

## Alinhar {#alinhar}

```python
print("7".zfill(3), "-7".zfill(4), "Total".ljust(10, "."), "|" + "ok".center(6) + "|")
```

```saida
007 -007 Total..... |  ok  |
```

Na maioria dos casos, a [f-string](/modulos/02-fundamentos/15-f-strings.html) faz o mesmo: `f"{7:03}"`, `f"{'Total':.<10}"`. `zfill` é prático quando o número já é um texto.

## Exemplo prático: ler uma configuração {#exemplo-pratico}

Um arquivo de configuração comum tem linhas `chave = valor`, comentários com `#` e linhas vazias:

```python arquivo="configuracao.py"
TEXTO = """\
# Servidor
endereco = exemplo.com
porta=8080
senha = a=b#c

modo   =  teste   # troque em produção
linha sem sentido
"""


def ler_configuracao(texto: str) -> tuple[dict[str, str], list[str]]:
    """Devolve as opções encontradas e a lista de problemas."""
    opcoes: dict[str, str] = {}
    problemas: list[str] = []
    for numero, linha in enumerate(texto.splitlines(), start=1):
        conteudo, _, _ = linha.partition(" #")
        conteudo = conteudo.strip()
        if not conteudo or conteudo.startswith("#"):
            continue
        chave, igual, valor = conteudo.partition("=")
        if not igual or not chave.strip():
            problemas.append(f"linha {numero}: {conteudo!r}")
            continue
        opcoes[chave.strip().lower()] = valor.strip()
    return opcoes, problemas


opcoes, problemas = ler_configuracao(TEXTO)
for chave, valor in opcoes.items():
    print(f"{chave:<9} {valor!r}")
print("Ignoradas:", problemas)
```

```saida
endereco  'exemplo.com'
porta     '8080'
senha     'a=b#c'
modo      'teste'
Ignoradas: ["linha 7: 'linha sem sentido'"]
```

**Análise.**

- `partition("=")` divide só no primeiro sinal, e a senha `a=b#c` chega inteira.
- Um comentário no fim da linha precisa de um **espaço** antes do `#`. É uma decisão do formato, que permite `#` dentro de um valor.
- Linhas inválidas não interrompem a leitura nem somem em silêncio: são devolvidas com o número, para que a pessoa possa corrigir.
- `porta` continua sendo texto. Converter é tarefa de quem conhece o significado de cada opção.
- Para configurações reais, prefira formatos prontos, como JSON ou TOML. A biblioteca padrão lê TOML com o módulo `tomllib`.

## Erros comuns {#erros-comuns}

**Chamar `join` na lista.** `["a", "b"].join(",")` gera `AttributeError`. O método é do **separador**: `",".join(["a", "b"])`.

**Unir números com `join`.** `",".join([1, 2])` gera `TypeError`. Converta antes: `",".join(map(str, numeros))`.

**Usar `split(" ")` em texto digitado.** Dois espaços seguidos criam itens vazios. Use `split()`.

**Validar com `isdigit`.** `"²".isdigit()` é verdadeiro, e a conversão falha em seguida.

## Boas práticas {#boas-praticas}

- Prefira métodos de string a [expressões regulares](03-expressoes-regulares.html) quando resolverem. São mais rápidos e mais legíveis.
- Use `partition` para pares de chave e valor.
- Encadeie no máximo dois ou três métodos por linha.

## Exercícios {#exercicios}

:::exercicio basico Qual método?
Escolha o método mais adequado: (1) tirar `https://` do começo; (2) separar a extensão de `backup.tar.gz`; (3) saber se um nome termina em `.csv` ou `.txt`; (4) contar as linhas de um texto; (5) tirar todos os pontos e hifens de um CPF.

:::solucao
1. `removeprefix("https://")`
2. `rpartition(".")`, que resulta em `("backup.tar", ".", "gz")`
3. `endswith((".csv", ".txt"))`
4. `len(texto.splitlines())`
5. `translate(str.maketrans("", "", ".-"))`, ou dois `replace`
:::
:::

:::exercicio intermediario Mascarar dados
Escreva `mascarar_email(email)`, que transforma `mariana@site.com` em `m*****a@site.com`. A quantidade de asteriscos não deve revelar o tamanho do nome: use sempre cinco. Nomes de até 2 letras ficam `*****@site.com`. Um texto sem `@` deve ser recusado.

:::solucao
```python
def mascarar_email(email: str) -> str:
    usuario, arroba, dominio = email.strip().partition("@")
    if not (usuario and arroba and dominio):
        raise ValueError(f"E-mail inválido: {email!r}")
    if len(usuario) <= 2:
        return f"*****@{dominio}"
    return f"{usuario[0]}*****{usuario[-1]}@{dominio}"


for email in ("mariana@site.com", "jo@site.com", "sem-arroba"):
    try:
        print(mascarar_email(email))
    except ValueError as erro:
        print(erro)
```

```saida
m*****a@site.com
*****@site.com
E-mail inválido: 'sem-arroba'
```

Mascarar dados pessoais em telas e registros é uma exigência comum em sistemas reais.
:::
:::

:::exercicio desafiador Consulta de endereço web
Um endereço pode ter parâmetros: `https://loja.com/busca?q=caneca+azul&pagina=2`. Escreva `parametros(endereco)`, que devolve `{"q": "caneca azul", "pagina": "2"}`. Um `+` representa um espaço. Um parâmetro sem `=` tem valor vazio. Sem `?`, o resultado é `{}`.

:::solucao
```python
def parametros(endereco: str) -> dict[str, str]:
    """Extrai os parâmetros de um endereço web."""
    _, _, consulta = endereco.partition("?")
    consulta, _, _ = consulta.partition("#")
    resultado = {}
    for par in consulta.split("&"):
        chave, _, valor = par.partition("=")
        if chave:
            resultado[chave] = valor.replace("+", " ")
    return resultado


print(parametros("https://loja.com/busca?q=caneca+azul&pagina=2#topo"))
print(parametros("https://loja.com/?novo&ordem=preco"))
print(parametros("https://loja.com/"))
```

```saida
{'q': 'caneca azul', 'pagina': '2'}
{'novo': '', 'ordem': 'preco'}
{}
```

`partition` dispensa qualquer `if` para o caso sem `?`. Em um programa real, use `urllib.parse`, da biblioteca padrão, que também trata acentos codificados, como `%C3%A7`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Manipulação avançada de strings](01-strings-avancadas.html)
- [Expressões regulares](03-expressoes-regulares.html)
- Documentação oficial: [métodos de string](https://docs.python.org/pt-br/3/library/stdtypes.html#string-methods)

=== modulos/06-strings-datas-arquivos/03-expressoes-regulares.html | Expressões regulares e o módulo re | Descrever o formato de um texto em uma linha e encontrar, conferir, extrair ou trocar tudo que se encaixa nele.
## O que é {#o-que-e}

Uma **expressão regular** (*regex*) é um texto que descreve um **padrão**: "dois dígitos, uma barra, dois dígitos, uma barra, quatro dígitos". O módulo `re` procura trechos que se encaixem nele.

```python
import re

texto = "Pedido feito em 05/03/2026, com entrega em 12/03/2026."
print(re.findall(r"\d{2}/\d{2}/\d{4}", texto))
```

```saida
['05/03/2026', '12/03/2026']
```

## Por que existe {#por-que-existe}

Os métodos de string procuram um texto **exato**. Quando o que se conhece é só o **formato** (uma data, um CEP, um código como `AB-1234`), seria preciso escrever um laço que conferisse caractere por caractere. A expressão regular é uma linguagem pequena, criada para isso e presente em quase todas as linguagens e editores de código.

Há um custo: ela é densa e difícil de ler. Por isso, a primeira pergunta deve ser sempre: um método de string resolve?

| Tarefa | Use |
|---|---|
| Trocar um texto fixo, dividir por vírgula, conferir o final | Métodos de string |
| Encontrar ou conferir um **formato** | `re` |
| Ler CSV, JSON ou HTML | O módulo próprio do formato |

## A linguagem dos padrões {#linguagem}

### Que caractere {#caracteres}

| Padrão | Combina com |
|---|---|
| `a` | A própria letra |
| `.` | Qualquer caractere, exceto quebra de linha |
| `\d` | Um dígito |
| `\w` | Letra, dígito ou `_`. Inclui letras acentuadas |
| `\s` | Espaço, tabulação ou quebra de linha |
| `\D`, `\W`, `\S` | O contrário de cada um |
| `[abc]` | Um dos caracteres listados |
| `[a-z0-9]` | Um caractere dentro dos intervalos |
| `[^0-9]` | Um caractere que **não** esteja na lista |
| `\.` | Um ponto de verdade. A barra tira o significado especial |

`re.findall(padrão, texto)` devolve todos os trechos que combinam. É a melhor função para experimentar:

```python
import re

texto = "Sala 7B, dia 3, das 9h às 12h"
print(re.findall(r"\d", texto))
print(re.findall(r"[A-Z]", texto))
print(re.findall(r"\dh", texto))
```

```saida
['7', '3', '9', '1', '2']
['S', 'B']
['9h', '2h']
```

Cada símbolo da tabela vale por **um** caractere. Por isso `12` saiu separado, e de `12h` só se encontrou `2h`.

### Quantas vezes {#quantidade}

| Padrão | Repetições do item anterior |
|---|---|
| `?` | Zero ou uma |
| `*` | Zero ou mais |
| `+` | Uma ou mais |
| `{3}` | Exatamente três |
| `{2,4}` | De duas a quatro |

```python
import re

texto = "Sala 7B, dia 3, das 9h às 12h"
print(re.findall(r"\d+h", texto))
print(re.findall(r"carros?", "um carro, dois carros"))
print(re.findall(r"\d{2}", "9, 12 e 2026"))
```

```saida
['9h', '12h']
['carro', 'carros']
['12', '20', '26']
```

A quantidade vale só para o item **imediatamente** anterior: em `carros?`, o opcional é o `s`. No último caso, `2026` forneceu dois pares, porque nada no padrão exige que o número termine ali.

### Onde, e em que grupos {#grupos-e-posicoes}

| Padrão | Significado |
|---|---|
| `^` e `$` | Início e fim do texto |
| `\b` | Fronteira de palavra |
| `( )` | Grupo: captura o trecho para uso posterior |
| `(?: )` | Agrupa sem capturar |
| `a\|b` | Um ou outro |
| `(?<!\w)` | Aqui, desde que o caractere anterior **não** seja de palavra |

```python
import re

print(re.findall(r"sol", "sol, girassol"))
print(re.findall(r"\bsol\b", "sol, girassol"))
print(re.findall(r"(\d+)h", "das 9h às 12h"))
print(re.findall(r"gato|gata", "gato, gata e gatil"))
print(re.findall(r"(?<!\w)@\w+", "Fale com @lia ou ana@site.com"))
```

```saida
['sol', 'sol']
['sol']
['9', '12']
['gato', 'gata']
['@lia']
```

- `\b` e `(?<!\w)` não consomem nenhum caractere. Só impõem uma condição à posição.
- Quando o padrão tem um grupo, `findall` devolve o **grupo**, e não o trecho inteiro. Por isso o `h` não aparece.
- No último caso, o `@` de `ana@site.com` vem depois de uma letra e é ignorado.

A figura mostra os grupos em ação:

<figure class="diagrama"><svg viewBox="0 0 700 200" role="img" aria-label="O padrão (\d{2})/(\d{2})/(\d{4}) alinhado com o texto 05/03/2026: grupo 1 captura 05, grupo 2 captura 03, grupo 3 captura 2026">
<text class="peq" x="10" y="42">padrão</text><text class="peq" x="10" y="122">texto</text>
<rect class="d-azul" x="110" y="18" width="130" height="40" rx="6"/><text class="meio mono" x="175" y="43">(\d{2})</text><text class="meio mono" x="260" y="43">/</text><rect class="d-azul" x="280" y="18" width="130" height="40" rx="6"/><text class="meio mono" x="345" y="43">(\d{2})</text><text class="meio mono" x="430" y="43">/</text><rect class="d-azul" x="450" y="18" width="190" height="40" rx="6"/><text class="meio mono" x="545" y="43">(\d{4})</text>
<path class="d-seta" d="M175 58V95"/><path class="d-seta" d="M260 52V100"/><path class="d-seta" d="M345 58V95"/><path class="d-seta" d="M430 52V100"/><path class="d-seta" d="M545 58V95"/>
<rect class="d-aqui" x="110" y="98" width="130" height="40" rx="6"/><text class="meio mono" x="175" y="123">05</text><text class="meio mono" x="260" y="123">/</text><rect class="d-aqui" x="280" y="98" width="130" height="40" rx="6"/><text class="meio mono" x="345" y="123">03</text><text class="meio mono" x="430" y="123">/</text><rect class="d-aqui" x="450" y="98" width="190" height="40" rx="6"/><text class="meio mono" x="545" y="123">2026</text>
<text class="meio peq" x="175" y="162">grupo 1</text><text class="meio peq" x="345" y="162">grupo 2</text><text class="meio peq" x="545" y="162">grupo 3</text><text class="meio peq" x="375" y="188">grupo 0 é tudo que combinou: 05/03/2026</text>
</svg><figcaption>Os parênteses não fazem parte do texto procurado. Eles marcam o que você quer recuperar.</figcaption></figure>

:::importante Use sempre strings brutas
Escreva os padrões com `r` antes das aspas: `r"\d+"`. Sem ele, o Python interpreta a barra antes de o módulo `re` a receber. `"\b"`, por exemplo, seria o caractere de retrocesso, e não uma fronteira de palavra.
:::

## As funções do módulo {#funcoes}

| Função | O que faz | Devolve |
|---|---|---|
| `re.search(p, t)` | Procura a primeira ocorrência em qualquer posição | Um objeto de correspondência, ou `None` |
| `re.fullmatch(p, t)` | Exige que o texto **inteiro** combine | Idem |
| `re.match(p, t)` | Exige que o **começo** combine | Idem |
| `re.findall(p, t)` | Todas as ocorrências | Lista de textos, ou de tuplas se houver grupos |
| `re.finditer(p, t)` | Todas, uma a uma | Objetos de correspondência |
| `re.sub(p, novo, t)` | Troca todas | O novo texto |
| `re.split(p, t)` | Divide onde o padrão aparece | Lista de textos |

### Conferir um formato {#conferir}

Para validar, use `fullmatch`. Com `search`, um texto com lixo antes ou depois seria aceito:

```python
import re

CEP = r"\d{5}-?\d{3}"
for texto in ("80010-000", "80010000", "8001-000", "CEP 80010-000!"):
    print(f"{texto:<16}", bool(re.fullmatch(CEP, texto)), bool(re.search(CEP, texto)))
```

```saida
80010-000        True True
80010000         True True
8001-000         False False
CEP 80010-000!   False True
```

### Extrair partes {#extrair}

`search` devolve um objeto com os grupos capturados, ou `None`. É preciso testar antes de usar. Grupos com nome, na forma `(?P<nome>...)`, tornam o código legível:

```python
import re

padrao = r"(?P<dia>\d{2})/(?P<mes>\d{2})/(?P<ano>\d{4})"
achado = re.search(padrao, "Vence em 12/03/2026.")
if achado:
    print(achado.group(), achado.start(), achado.end())
    print(achado["ano"], achado.groupdict())
print(re.search(padrao, "Sem data"))
```

```saida
12/03/2026 9 19
2026 {'dia': '12', 'mes': '03', 'ano': '2026'}
None
```

Procurar e testar é tão comum que existe uma forma curta, o [operador morsa](https://docs.python.org/pt-br/3/whatsnew/3.8.html#assignment-expressions) `:=`. Ele guarda o resultado em uma variável **e** o usa na condição, na mesma linha:

```python
import re

for linha in ["Vence em 12/03/2026.", "Sem data"]:
    if achado := re.search(r"\d{2}/\d{2}/\d{4}", linha):
        print("Encontrada:", achado.group())
    else:
        print("Nenhuma data em:", linha)
```

```saida
Encontrada: 12/03/2026
Nenhuma data em: Sem data
```

Equivale a escrever `achado = re.search(...)` em uma linha e `if achado:` na seguinte. Use a forma que achar mais clara.

### Trocar {#trocar}

No texto novo, `\1` ou `\g<nome>` se refere ao grupo capturado. Também é possível enviar uma **função**, chamada para cada ocorrência:

```python
import re

texto = "De 05/03/2026 a 12/03/2026."
print(re.sub(r"(\d{2})/(\d{2})/(\d{4})", r"\3-\2-\1", texto))

precos = "Café 12, chá 8 e pão 1"
print(re.sub(r"\d+", lambda achado: str(int(achado.group()) * 2), precos))
print(re.sub(r"\s+", " ", "espaços    demais\n\n aqui"))
print(re.split(r"\s*[,;]\s*", "a, b;c ;  d"))
```

```saida
De 2026-03-05 a 2026-03-12.
Café 24, chá 16 e pão 2
espaços demais aqui
['a', 'b', 'c', 'd']
```

## Guloso ou preguiçoso {#guloso}

`*`, `+` e `{}` são **gulosos**: tentam combinar com o máximo possível. Com `?` depois, tornam-se **preguiçosos** e param assim que puderem:

```python
import re

texto = "<b>um</b> e <b>dois</b>"
print(re.findall(r"<b>.*</b>", texto))
print(re.findall(r"<b>.*?</b>", texto))
print(re.findall(r"<b>([^<]*)</b>", texto))
```

```saida
['<b>um</b> e <b>dois</b>']
['<b>um</b>', '<b>dois</b>']
['um', 'dois']
```

A terceira forma, "qualquer coisa que não seja `<`", costuma ser a mais clara e a mais rápida. Para páginas inteiras, porém, não use expressões regulares: HTML tem estruturas aninhadas que elas não conseguem descrever. A biblioteca padrão tem um leitor próprio, no módulo `html.parser`.

## Opções e padrões legíveis {#opcoes}

| Opção | Efeito |
|---|---|
| `re.IGNORECASE` | Não diferencia maiúsculas |
| `re.MULTILINE` | `^` e `$` valem para cada linha |
| `re.DOTALL` | O ponto inclui quebras de linha |
| `re.VERBOSE` | Ignora espaços e permite comentários no padrão |

`re.compile` guarda um padrão que será usado muitas vezes. Com `re.VERBOSE`, um padrão longo pode ser explicado parte por parte:

```python
import re

PLACA = re.compile(
    r"""
    [A-Z]{3}        # três letras
    -?              # hífen opcional, do modelo antigo
    \d              # um dígito
    [A-Z\d]         # letra no padrão Mercosul, dígito no antigo
    \d{2}           # dois dígitos
    """,
    re.VERBOSE | re.IGNORECASE,
)
for placa in ("ABC1D23", "abc-1234", "AB12345"):
    print(placa, bool(PLACA.fullmatch(placa)))
```

```saida
ABC1D23 True
abc-1234 True
AB12345 False
```

## Exemplo prático: interpretar mensagens do banco {#exemplo-pratico}

```python arquivo="mensagens.py"
import re

MENSAGENS = [
    "Compra de R$ 45,90 em PADARIA CENTRAL dia 05/03 as 08:12.",
    "Compra de R$ 1.250,00 em ELETRO MAIS dia 06/03 as 19:40.",
    "Seu codigo de acesso e 482913.",
    "PIX recebido de R$ 300,00 de ANA LIMA dia 07/03.",
]

COMPRA = re.compile(r"Compra de R\$ (?P<valor>[\d.]+,\d{2}) em (?P<local>.+?) dia (?P<dia>\d{2}/\d{2})")


def para_centavos(texto: str) -> int:
    """Converte '1.250,00' em 125000."""
    return int(re.sub(r"\D", "", texto))


def extrair_compras(mensagens: list[str]) -> list[dict]:
    """Devolve só as mensagens de compra, com os dados separados."""
    compras = []
    for mensagem in mensagens:
        if achado := COMPRA.search(mensagem):
            compras.append({
                "local": achado["local"].title(),
                "dia": achado["dia"],
                "centavos": para_centavos(achado["valor"]),
            })
    return compras


compras = extrair_compras(MENSAGENS)
for compra in compras:
    print(compra)
print("Total:", sum(compra["centavos"] for compra in compras) / 100)
```

```saida
{'local': 'Padaria Central', 'dia': '05/03', 'centavos': 4590}
{'local': 'Eletro Mais', 'dia': '06/03', 'centavos': 125000}
Total: 1295.9
```

**Análise.**

- `\$` é um cifrão de verdade. Sem a barra, `$` significaria "fim do texto", e nada seria encontrado.
- `.+?` é preguiçoso e para no primeiro ` dia ` seguido de uma data.
- As partes fixas (`Compra de R$`, `em`, `dia`) fazem o código numérico e o PIX serem ignorados.
- `\D` remove tudo que não é dígito. Funciona porque o padrão já garantiu exatamente duas casas decimais.
- Se o banco mudar o texto, as compras deixarão de ser reconhecidas **em silêncio**. Um programa real contaria e mostraria as mensagens não reconhecidas.

## Erros comuns {#erros-comuns}

**Usar o resultado sem testar:**

```python erro="AttributeError"
import re

print(re.search(r"\d+", "sem números").group())
```

A mensagem é `'NoneType' object has no attribute 'group'`.

**Esquecer a barra no ponto.** `r"3.14"` combina com `3x14`. O correto é `r"3\.14"`. A função `re.escape(texto)` coloca as barras necessárias em um texto qualquer.

**Validar com `search` ou `match`.** `re.match(r"\d{3}", "123abc")` combina, porque só o começo é exigido. Use `fullmatch`.

**Querer validar tudo.** Um padrão que aceite todos os e-mails válidos e nenhum inválido tem centenas de caracteres. Confira o básico e envie uma confirmação. E `\d{2}/\d{2}/\d{4}` aceita `99/99/9999`: o **formato** está certo, e a data, não.

**Repetições dentro de repetições.** Padrões como `(a+)+b` podem levar um tempo enorme em certos textos. Evite-os, sobretudo com textos enviados por desconhecidos.

## Boas práticas {#boas-praticas}

- Teste cada padrão com exemplos que devem combinar **e** com outros que não devem.
- Dê nomes aos grupos e guarde padrões importantes em constantes.
- Acima de uma linha, use `re.VERBOSE` ou divida o problema.

:::nota Um nome novo para match
O nome `match` confunde, porque em outras linguagens significa procurar em qualquer posição. O Python 3.15 acrescentou `re.prefixmatch`, que faz exatamente o mesmo com um nome mais claro. `re.match` continua funcionando.
:::

## Exercícios {#exercicios}

:::exercicio basico Somar o que estiver no texto
Encontre todos os números inteiros de `"3 maçãs, 12 peras e 1 melão"` e mostre a soma.

:::solucao
```python
import re

numeros = re.findall(r"\d+", "3 maçãs, 12 peras e 1 melão")
print(numeros)
print(sum(int(numero) for numero in numeros))
```

```saida
['3', '12', '1']
16
```

`findall` devolve textos. Sem o `+`, `12` viraria `1` e `2`, e a soma seria 7.
:::
:::

:::exercicio basico Horário
Escreva `parece_horario(texto)`, que devolve `True` para textos no formato `14:05`. Teste também com `9:30`, `14h05` e `99:99`.

:::solucao
```python
import re


def parece_horario(texto: str) -> bool:
    return re.fullmatch(r"\d{2}:\d{2}", texto) is not None


for texto in ["14:05", "9:30", "14h05", "99:99"]:
    print(texto, parece_horario(texto))
```

```saida
14:05 True
9:30 False
14h05 False
99:99 True
```

O último resultado mostra o limite da técnica: a expressão confere o **formato**, e não o significado. Os limites de 0 a 23 e de 0 a 59 são conferidos depois, com `int` e comparações.
:::
:::

:::exercicio basico Placa de carro
As placas brasileiras atuais têm três letras, um número, uma letra e dois números, como `ABC1D23`. Escreva o padrão e encontre todas as placas em `"Entraram ABC1D23 e XYZ9K87. Saiu ABC1234."`

:::solucao
```python
import re

texto = "Entraram ABC1D23 e XYZ9K87. Saiu ABC1234."
print(re.findall(r"\b[A-Z]{3}\d[A-Z]\d{2}\b", texto))
```

```saida
['ABC1D23', 'XYZ9K87']
```

Monte o padrão da esquerda para a direita, lendo a descrição em voz alta. `ABC1234`, do modelo antigo, não combina, porque depois do primeiro número vem outro.
:::
:::

:::exercicio basico Leia o padrão
Diga, sem executar, quais textos combinam por inteiro com `r"[A-Z]{2}-\d{3,4}"`: (1) `AB-123`; (2) `ab-123`; (3) `AB-12345`; (4) `AB1234`; (5) `XY-9876`.

:::solucao
Combinam o 1 e o 5. O 2 tem letras minúsculas, o 3 tem cinco dígitos, e no 4 falta o hífen.
:::
:::

:::exercicio intermediario Hashtags e menções
Escreva `marcadores(texto)`, que devolve um dicionário com as listas de hashtags e menções, sem o símbolo, em minúsculas e sem repetição, na ordem em que aparecem. Endereços de e-mail não são menções.

:::solucao
```python
import re


def marcadores(texto: str) -> dict[str, list[str]]:
    def achar(simbolo: str) -> list[str]:
        achados = re.findall(rf"(?<!\w){simbolo}(\w+)", texto.lower())
        return list(dict.fromkeys(achados))

    return {"hashtags": achar("#"), "mencoes": achar("@")}


print(marcadores("Aula de #Python com @lia e @rui! #python #programação. Dúvidas: ana@site.com"))
```

```saida
{'hashtags': ['python', 'programação'], 'mencoes': ['lia', 'rui']}
```

É `(?<!\w)`, da [tabela de posições](#grupos-e-posicoes), que exclui `ana@site.com`. O prefixo `rf` combina string bruta e f-string.
:::
:::

:::exercicio desafiador Trocar por uma função
Um texto tem marcas como `{nome}` e `{total:moeda}`. Escreva `preencher(modelo, dados)`, que as substitui pelos valores. O formato `moeda` mostra `R$ 12,50`. Uma marca desconhecida deve permanecer no texto.

:::solucao
```python
import re

MARCA = re.compile(r"\{(?P<nome>\w+)(?::(?P<formato>\w+))?\}")


def preencher(modelo: str, dados: dict) -> str:
    """Substitui as marcas {nome} e {nome:moeda} pelos valores."""

    def trocar(achado: re.Match) -> str:
        nome = achado["nome"]
        if nome not in dados:
            return achado.group()
        valor = dados[nome]
        if achado["formato"] == "moeda":
            return f"R$ {valor:.2f}".replace(".", ",")
        return str(valor)

    return MARCA.sub(trocar, modelo)


print(preencher("Olá, {nome}. Total: {total:moeda}. Código {codigo}.", {"nome": "Ana", "total": 12.5}))
```

```saida
Olá, Ana. Total: R$ 12,50. Código {codigo}.
```

O grupo `(?::(?P<formato>\w+))?` é opcional por inteiro: os dois-pontos só são aceitos com um formato depois. Quando não participa, `achado["formato"]` é `None`. Enviar uma função a `sub` permite qualquer regra de substituição.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Métodos de strings](02-metodos-de-strings.html)
- [Sequências de escape](/modulos/02-fundamentos/07-strings.html#escapes)
- Documentação oficial: [módulo `re`](https://docs.python.org/pt-br/3/library/re.html) e [Expressões Regulares HOWTO](https://docs.python.org/pt-br/3/howto/regex.html)

=== modulos/06-strings-datas-arquivos/04-date-time-datetime.html | date, time e datetime | Datas e horários como objetos: criar, comparar, ler do que foi digitado e mostrar no formato brasileiro.
## O que é {#o-que-e}

O módulo `datetime` representa datas e horários como **objetos**, que conhecem o calendário: quantos dias tem fevereiro, que dia da semana foi 7 de setembro de 1822, qual de duas datas vem antes.

```python
from datetime import date

natal = date(2026, 12, 25)
print(natal, natal.year, natal.month, natal.day)
print(natal > date(2026, 7, 1), natal.weekday())
```

```saida
2026-12-25 2026 12 25
True 4
```

## Por que existe {#por-que-existe}

Uma data guardada como texto não pode ser calculada nem ordenada corretamente:

```python
datas = ["05/03/2026", "12/01/2026", "01/12/2025"]
print(sorted(datas))
print("31/02/2026" > "01/03/2026")
```

```saida
['01/12/2025', '05/03/2026', '12/01/2026']
True
```

A lista foi ordenada pelo **dia**, e não pela data, e o dia 31 de fevereiro foi aceito. Com objetos `date`, a ordem é a do calendário, e uma data impossível é recusada na criação:

```python erro="ValueError"
from datetime import date

date(2026, 2, 31)
```

A mensagem é clara: `day 31 must be in range 1..28 for month 2 in year 2026`.

## Os tipos {#tipos}

| Tipo | Representa | Exemplo |
|---|---|---|
| `date` | Um dia | `date(2026, 12, 25)` |
| `time` | Um horário, sem dia | `time(14, 30)` |
| `datetime` | Um dia com horário | `datetime(2026, 12, 25, 14, 30)` |
| `timedelta` | Uma **duração** | `timedelta(days=7)`, no [próximo capítulo](05-timedelta.html) |

Todos são imutáveis, comparáveis e podem ser chaves de dicionário. Escolha o mais simples que atenda: um aniversário é `date`. O registro de uma compra é `datetime`.

```python
from datetime import date, datetime, time

reuniao = datetime(2026, 3, 5, 14, 30)
print(reuniao)
print(reuniao.date(), reuniao.time(), reuniao.hour)
print(datetime.combine(date(2026, 3, 6), time(9)))
print(reuniao.replace(hour=16, minute=0))
```

```saida
2026-03-05 14:30:00
2026-03-05 14:30:00 14
2026-03-06 09:00:00
2026-03-05 16:00:00
```

`replace` devolve uma cópia com partes trocadas.

## A data de hoje {#hoje}

```python
from datetime import date, datetime

hoje = date.today()
agora = datetime.now()
print(hoje, hoje.year)
print(agora)
```

O resultado muda a cada execução, algo como:

```texto
2026-12-31 2026
2026-12-31 15:42:07.318204
```

:::pratica Receba a data de hoje como parâmetro
Uma função que chama `date.today()` por dentro dá um resultado diferente a cada dia e não pode ser testada. Escreva `def idade(nascimento, hoje)` e deixe quem chama informar a data. É a mesma ideia do relógio do [cronômetro](/modulos/05-poo/09-abstracao.html#exemplo-pratico).
:::

## De objeto para texto: formatar {#formatar}

Os códigos de formato começam com `%` e podem ser usados diretamente em uma f-string:

```python
from datetime import datetime

momento = datetime(2026, 3, 5, 9, 7)
print(f"{momento:%d/%m/%Y}")
print(f"{momento:%d/%m/%y às %H:%M}")
print(f"{momento:%H}h{momento:%M}")
print(momento.strftime("%Y-%m-%d"), momento.isoformat())
```

```saida
05/03/2026
05/03/26 às 09:07
09h07
2026-03-05 2026-03-05T09:07:00
```

| Código | Significado | Código | Significado |
|---|---|---|---|
| `%d` | Dia, com 2 dígitos | `%H` | Hora, de 00 a 23 |
| `%m` | **Mês**, com 2 dígitos | `%M` | **Minuto** |
| `%Y` | Ano, com 4 dígitos | `%S` | Segundo |
| `%y` | Ano, com 2 dígitos | `%j` | Dia do ano |

### Nomes em português {#em-portugues}

`%A` e `%B` mostram o nome do dia e do mês, mas em inglês, salvo se o programa mudar a configuração regional, o que varia de um computador para outro. Uma tupla é mais simples e sempre funciona:

```python arquivo="por_extenso.py"
from datetime import date

DIAS = ("segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo")
MESES = (
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
)


def por_extenso(data: date) -> str:
    """Devolve, por exemplo, 'quinta, 5 de março de 2026'."""
    return f"{DIAS[data.weekday()]}, {data.day} de {MESES[data.month - 1]} de {data.year}"


print(por_extenso(date(2026, 3, 5)))
print(por_extenso(date(1822, 9, 7)))
```

```saida
quinta, 5 de março de 2026
sábado, 7 de setembro de 1822
```

`weekday()` vai de 0, segunda, a 6, domingo. Os meses vão de 1 a 12, e daí vem o `- 1`.

## De texto para objeto: ler {#ler}

`strptime` recebe o texto e o formato em que ele está:

```python
from datetime import date, datetime

print(datetime.strptime("05/03/2026 14:30", "%d/%m/%Y %H:%M"))
print(datetime.strptime("05/03/2026", "%d/%m/%Y").date())
print(date.fromisoformat("2026-03-05"))
for texto in ("05-03-2026", "31/02/2026", "amanhã"):
    try:
        datetime.strptime(texto, "%d/%m/%Y")
    except ValueError as erro:
        print(erro)
```

```saida
2026-03-05 14:30:00
2026-03-05
2026-03-05
time data '05-03-2026' does not match format '%d/%m/%Y'
day 31 must be in range 1..28 for month 2 in year 2026
time data 'amanhã' does not match format '%d/%m/%Y'
```

- O formato precisa corresponder ao texto inteiro, inclusive os separadores.
- `strptime` confere o formato **e** o calendário. Por isso, substitui com vantagem uma [expressão regular](03-expressoes-regulares.html).
- `datetime.strptime` sempre devolve um `datetime`. Para obter só o dia, chame `.date()`. A partir do Python 3.14, existe também `date.strptime`.

### O formato ISO 8601 {#iso}

`2026-03-05` é o formato internacional, do maior para o menor: ano, mês, dia. Ele tem duas vantagens para **guardar** e **trocar** dados: não há dúvida entre 5 de março e 3 de maio, e a ordem alfabética coincide com a cronológica. `isoformat` e `fromisoformat` fazem a conversão.

A regra: **ISO nos arquivos, formato brasileiro na tela**.

## Fusos horários {#fusos}

`datetime.now()` é um objeto **ingênuo** (*naive*): não sabe a que fuso pertence. Para um programa usado em um só lugar, isso basta. Se os dados cruzam fusos ou vão para um servidor, use objetos **conscientes** (*aware*):

```python
from datetime import UTC, datetime, timedelta, timezone

BRASILIA = timezone(timedelta(hours=-3))
partida = datetime(2026, 3, 5, 22, 30, tzinfo=BRASILIA)
print(partida.isoformat())
print(partida.astimezone(UTC))
print(partida == datetime(2026, 3, 6, 1, 30, tzinfo=UTC))
```

```saida
2026-03-05T22:30:00-03:00
2026-03-06 01:30:00+00:00
True
```

- **UTC** é o horário de referência mundial. Sistemas costumam guardar tudo em UTC e converter só para exibir.
- `datetime.now(UTC)` devolve o instante atual com o fuso.
- Misturar os dois tipos em uma subtração ou comparação gera `TypeError`, o que evita contas erradas.
- Um deslocamento fixo não acompanha horários de verão. Para regiões reais, use `ZoneInfo("America/Sao_Paulo")`, do módulo `zoneinfo`. No Windows, ele precisa do pacote `tzdata`, instalado como mostra o [módulo 8](/modulos/08-modulos-pacotes/09-pip-pypi.html#tzdata).

## Exemplo prático: aceitar datas digitadas {#exemplo-pratico}

```python arquivo="datas.py"
from datetime import date, datetime

FORMATOS = ("%d/%m/%Y", "%d/%m/%y", "%d-%m-%Y", "%d%m%Y", "%Y-%m-%d")


def ler_data(texto: str, hoje: date) -> date:
    """Converte o que foi digitado em data. Aceita 'hoje' e '5/3', do ano atual."""
    texto = texto.strip().lower()
    if texto in ("", "hoje"):
        return hoje
    if texto.count("/") == 1:
        texto = f"{texto}/{hoje.year}"
    for formato in FORMATOS:
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            continue
    raise ValueError(f"Data inválida: {texto}. Use o formato 25/12/2026.")


hoje = date(2026, 3, 10)
for texto in ("25/12/2026", "5/3", "05032026", "1/2/26", "", "30/02/2026", "ontem"):
    try:
        print(f"{texto!r:<14} {ler_data(texto, hoje):%d/%m/%Y}")
    except ValueError as erro:
        print(f"{texto!r:<14} {erro}")
```

```saida
'25/12/2026'   25/12/2026
'5/3'          05/03/2026
'05032026'     05/03/2026
'1/2/26'       01/02/2026
''             10/03/2026
'30/02/2026'   Data inválida: 30/02/2026. Use o formato 25/12/2026.
'ontem'        Data inválida: ontem. Use o formato 25/12/2026.
```

**Análise.**

- Cada formato é tentado em ordem, e o primeiro que servir encerra a função. `continue` passa ao próximo.
- `%d` aceita `5` e `05` na leitura, embora sempre escreva dois dígitos.
- O ano é acrescentado **antes** da conversão. O Python 3.15 recusa ler um dia e um mês sem ano, porque não haveria como saber se 29 de fevereiro existe.
- Aceitar muitos formatos é confortável, mas pode esconder erros. `03/05/2026` digitado por um estrangeiro significaria 5 de março, e o programa não teria como saber.

## Erros comuns {#erros-comuns}

**Trocar `%m` e `%M`.** `%m` é mês, `%M` é minuto. O resultado parece plausível e está errado.

**Comparar `date` com `datetime`.** A ordem gera `TypeError`, e a igualdade é sempre falsa. Converta um dos lados com `.date()`.

**Usar a data de hoje como valor padrão.** Em `def registrar(dia=date.today())`, a data é calculada uma única vez, quando a função é definida. Em um programa que fica aberto por dias, ela envelhece. Use `None`, como na [armadilha das listas](/modulos/04-funcoes/05-parametros-padrao.html).

**Chamar um arquivo de `datetime.py`.** O `import` encontrará o seu arquivo, e não o da biblioteca.

## Boas práticas {#boas-praticas}

- Converta o texto em data assim que ele entrar. No interior do programa, circulem só objetos.
- Guarde em ISO 8601 e mostre no formato local.
- Use `date` quando o horário não importar.

## Exercícios {#exercicios}

:::exercicio basico Data no formato brasileiro
Crie a data de 7 de setembro de 2026 e mostre-a como `07/09/2026`. Mostre também só o ano.

:::solucao
```python
from datetime import date

feriado = date(2026, 9, 7)
print(f"{feriado:%d/%m/%Y}")
print(feriado.year)
```

```saida
07/09/2026
2026
```

Em `date`, a ordem é ano, mês, dia: do maior para o menor.
:::
:::

:::exercicio basico Dia da semana
Escreva `dia_da_semana(texto)`, que recebe `"15/11/2026"` e devolve `"domingo"`.

:::solucao
```python
from datetime import datetime

DIAS = ("segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo")


def dia_da_semana(texto: str) -> str:
    return DIAS[datetime.strptime(texto, "%d/%m/%Y").weekday()]


print(dia_da_semana("15/11/2026"), dia_da_semana("01/01/2027"))
```

```saida
domingo sexta
```
:::
:::

:::exercicio intermediario Ordenar mensagens
As mensagens chegam como `"05/03/2026 14:30 - Lia: Oi"`. Escreva uma função que devolva a lista em ordem cronológica. Linhas fora do formato devem ir para o fim, na ordem original.

:::solucao
```python
from datetime import datetime


def momento(mensagem: str) -> datetime:
    """Extrai a data. Sem uma data válida, devolve o último instante possível."""
    try:
        return datetime.strptime(mensagem.partition(" - ")[0], "%d/%m/%Y %H:%M")
    except ValueError:
        return datetime.max


mensagens = [
    "06/03/2026 08:00 - Rui: Bom dia",
    "sistema reiniciado",
    "05/03/2026 14:30 - Lia: Oi",
    "05/03/2026 09:15 - Ana: Chegou?",
]
for mensagem in sorted(mensagens, key=momento):
    print(mensagem)
```

```saida
05/03/2026 09:15 - Ana: Chegou?
05/03/2026 14:30 - Lia: Oi
06/03/2026 08:00 - Rui: Bom dia
sistema reiniciado
```

`datetime.max` é a maior data possível, no ano 9999. Ele funciona como sentinela e evita misturar tipos na comparação. Como a ordenação é estável, várias linhas inválidas manteriam a ordem entre si.
:::
:::

:::exercicio desafiador Calendário do mês
Escreva `calendario(ano, mes)`, que devolve o calendário do mês em texto, com as semanas começando na segunda-feira. `calendar.monthrange(ano, mes)` devolve o dia da semana em que o mês começa e a quantidade de dias.

:::solucao
```python
import calendar


def calendario(ano: int, mes: int) -> str:
    inicio, dias = calendar.monthrange(ano, mes)
    celulas = ["  "] * inicio + [f"{dia:>2}" for dia in range(1, dias + 1)]
    semanas = [" ".join(celulas[i : i + 7]) for i in range(0, len(celulas), 7)]
    return "\n".join(["Se Te Qu Qu Se Sá Do", *semanas])


print(calendario(2026, 3))
```

```saida
Se Te Qu Qu Se Sá Do
                   1
 2  3  4  5  6  7  8
 9 10 11 12 13 14 15
16 17 18 19 20 21 22
23 24 25 26 27 28 29
30 31
```

As células vazias do início resolvem o alinhamento sem nenhum `if`. O próprio módulo `calendar` tem essa função pronta, com nomes em inglês: `calendar.month(2026, 3)`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [timedelta e cálculos com datas](05-timedelta.html)
- [f-strings](/modulos/02-fundamentos/15-f-strings.html)
- Documentação oficial: [módulo `datetime`](https://docs.python.org/pt-br/3/library/datetime.html), [códigos de formato](https://docs.python.org/pt-br/3/library/datetime.html#strftime-and-strptime-format-codes) e [`zoneinfo`](https://docs.python.org/pt-br/3/library/zoneinfo.html)

=== modulos/06-strings-datas-arquivos/05-timedelta.html | timedelta e cálculos com datas | Somar dias, medir intervalos, calcular idades e vencimentos, sem cair nas armadilhas dos meses.
## O que é {#o-que-e}

Um `timedelta` é uma **duração**: 3 dias, 2 horas e meia, 45 segundos. Ele surge ao subtrair duas datas e pode ser somado a uma data.

```python
from datetime import date, timedelta

inicio = date(2026, 3, 5)
entrega = inicio + timedelta(days=10)
print(entrega)
print(date(2026, 12, 25) - inicio)
print((date(2026, 12, 25) - inicio).days)
```

```saida
2026-03-15
295 days, 0:00:00
295
```

<figure class="diagrama"><svg viewBox="0 0 700 165" role="img" aria-label="Linha do tempo: a data de início somada a um timedelta de 10 dias resulta na data de entrega; entrega menos início resulta no timedelta">
<path class="d-linha" d="M40 90H660"/><path class="d-linha" d="M150 82V98M550 82V98"/>
<rect class="d-azul" x="80" y="105" width="140" height="44" rx="6"/><text class="meio mono" x="150" y="124">05/03/2026</text><text class="meio peq" x="150" y="141">date</text>
<rect class="d-azul" x="480" y="105" width="140" height="44" rx="6"/><text class="meio mono" x="550" y="124">15/03/2026</text><text class="meio peq" x="550" y="141">date</text>
<path class="d-seta" d="M150 78V58H550V75"/><rect class="d-aqui" x="260" y="20" width="180" height="44" rx="6"/><text class="meio mono" x="350" y="39">10 dias</text><text class="meio peq" x="350" y="56">timedelta</text>
<text class="meio peq" x="350" y="82">data + duração = data</text><text class="meio peq" x="350" y="112">data - data = duração</text>
</svg><figcaption>Duas datas não podem ser somadas: "5 de março mais 15 de março" não tem significado.</figcaption></figure>

## Por que existe {#por-que-existe}

Somar 10 dias a 25 de fevereiro exige saber se o ano é bissexto. Medir o tempo entre 23h40 e 0h15 exige perceber a mudança de dia. O Python já conhece essas regras, e escrevê-las à mão é uma fonte clássica de defeitos.

## Como funciona {#como-funciona}

Você informa a duração em qualquer combinação de semanas, dias, horas, minutos, segundos e milissegundos. Internamente, só três valores são guardados: **dias**, **segundos** e microssegundos.

```python
from datetime import datetime, timedelta

duracao = timedelta(hours=27, minutes=30)
print(duracao, "|", duracao.days, duracao.seconds)
print(duracao.total_seconds(), duracao.total_seconds() / 3600)
print(duracao * 2, duracao > timedelta(days=1))
print(timedelta(days=10) / timedelta(hours=6))

chegada = datetime(2026, 3, 1, 0, 15)
saida = datetime(2026, 2, 28, 23, 40)
print(chegada - saida)
```

```saida
1 day, 3:30:00 | 1 12600
99000.0 27.5
2 days, 7:00:00 True
40.0
0:35:00
```

:::atencao seconds não é o total
`duracao.seconds` é só o que **sobra** depois de separar os dias: 12.600, e não 99.000. Para o total, use `total_seconds()`. Esse engano passa nos testes com durações curtas e falha quando a primeira delas ultrapassa um dia.
:::

Não existe `duracao.hours`. Calcule com `divmod`:

```python
from datetime import timedelta


def mostrar(duracao: timedelta) -> str:
    """Mostra uma duração positiva como '27h30min'."""
    minutos = int(duracao.total_seconds()) // 60
    horas, minutos = divmod(minutos, 60)
    return f"{horas}h{minutos:02d}min"


print(mostrar(timedelta(hours=27, minutes=30)), mostrar(timedelta(seconds=59)))
```

```saida
27h30min 0h00min
```

## Percorrer um período {#percorrer}

`range` só aceita inteiros, mas eles podem contar os dias:

```python
from datetime import date, timedelta

inicio, fim = date(2026, 2, 27), date(2026, 3, 2)
dias = [inicio + timedelta(days=n) for n in range((fim - inicio).days + 1)]
print([f"{dia:%d/%m}" for dia in dias])
```

```saida
['27/02', '28/02', '01/03', '02/03']
```

O `+ 1` inclui o último dia. Decida sempre se o fim faz parte do período, e escreva isso na docstring.

## Não existe timedelta de meses {#meses}

Um mês pode ter de 28 a 31 dias. Somar 30 dias **não** é somar um mês. Além disso, a própria pergunta é ambígua: que dia é um mês depois de 31 de janeiro? A solução usual é ficar no último dia do mês de destino:

:::rastreador

```python
from calendar import monthrange
from datetime import date

def somar_meses(data, meses):
    total = data.year * 12 + data.month - 1 + meses
    ano, resto = divmod(total, 12)
    mes = resto + 1
    ultimo = monthrange(ano, mes)[1]
    return date(ano, mes, min(data.day, ultimo))

vencimento = somar_meses(date(2026, 12, 31), 2)
print(vencimento)
```

```passos
monthrange informa o dia da semana em que o mês começa e quantos dias ele tem.
Importa o tipo date.
Define a função.
Chama a função com 31 de dezembro de 2026 e 2 meses.
Converte ano e mês em uma contagem única de meses e soma 2. O - 1 faz janeiro valer 0.
A divisão por 12 recupera o ano, e o resto é o mês, de 0 a 11.
Volta à contagem de 1 a 12: é fevereiro.
Fevereiro de 2027 tem 28 dias.
O menor entre 31 e 28 é 28. A função devolve 28 de fevereiro.
O vencimento caiu no último dia do mês.
```

:::

## Idade e tempo de contrato {#idade}

Dividir os dias por 365 erra perto do aniversário, por causa dos anos bissextos. O correto é comparar mês e dia:

```python
from datetime import date


def idade(nascimento: date, hoje: date) -> int:
    """Anos completos entre as duas datas."""
    ainda_nao_fez = (hoje.month, hoje.day) < (nascimento.month, nascimento.day)
    return hoje.year - nascimento.year - ainda_nao_fez


nascimento = date(2000, 3, 10)
for hoje in (date(2026, 3, 9), date(2026, 3, 10), date(2026, 12, 31)):
    print(hoje, idade(nascimento, hoje), (hoje - nascimento).days // 365)
```

```saida
2026-03-09 25 26
2026-03-10 26 26
2026-12-31 26 26
```

A última coluna mostra o método errado: no primeiro caso, ele já conta o aniversário que ainda não chegou. A comparação de tuplas resolve mês e dia de uma vez, e `True` vale 1 na subtração.

## Exemplo prático: parcelas com vencimento em dia útil {#exemplo-pratico}

Uma compra é dividida em parcelas mensais. Se o vencimento cair em um fim de semana ou feriado, passa para o próximo dia útil:

```python arquivo="parcelas.py"
from calendar import monthrange
from datetime import date, timedelta

FERIADOS = {date(2026, 5, 1), date(2026, 4, 21)}


def somar_meses(data: date, meses: int) -> date:
    """Soma meses e limita ao último dia do mês de destino."""
    ano, resto = divmod(data.year * 12 + data.month - 1 + meses, 12)
    return date(ano, resto + 1, min(data.day, monthrange(ano, resto + 1)[1]))


def proximo_dia_util(data: date, feriados: set[date]) -> date:
    """Devolve a própria data ou o primeiro dia útil depois dela."""
    while data.weekday() >= 5 or data in feriados:
        data += timedelta(days=1)
    return data


def parcelar(centavos: int, quantidade: int, compra: date) -> list[tuple[date, int]]:
    """Divide o valor em parcelas mensais. A primeira absorve os centavos que sobram."""
    valor, sobra = divmod(centavos, quantidade)
    return [
        (proximo_dia_util(somar_meses(compra, n), FERIADOS), valor + (sobra if n == 1 else 0))
        for n in range(1, quantidade + 1)
    ]


for vencimento, valor in parcelar(100_000, 3, compra=date(2026, 1, 31)):
    print(f"{vencimento:%d/%m/%Y}  R$ {valor / 100:.2f}")
print(f"{proximo_dia_util(date(2026, 5, 1), FERIADOS):%d/%m/%Y}")
```

```saida
02/03/2026  R$ 333.34
31/03/2026  R$ 333.33
30/04/2026  R$ 333.33
04/05/2026
```

**Análise.**

- Cada vencimento é calculado a partir da data da **compra**, e não do vencimento anterior. Do contrário, depois de fevereiro, todas as parcelas cairiam no dia 28.
- 28 de fevereiro de 2026 é sábado, e a primeira parcela passa para segunda, 2 de março.
- 1º de maio é feriado e cai em uma sexta. O laço avança por sábado e domingo e para na segunda.
- `divmod` distribui os centavos sem perder nenhum: a soma das parcelas é exatamente o total.
- Feriados mudam conforme o ano e a cidade. Por isso são dados recebidos, e não uma regra fixa no código.

## Erros comuns {#erros-comuns}

**Somar um número a uma data.** `hoje + 7` gera `TypeError`. Use `timedelta(days=7)`.

**Somar 30 dias para avançar um mês.** Depois de alguns meses, a diferença se acumula.

**Esquecer que a duração pode ser negativa.** `date(2026, 1, 1) - date(2026, 1, 5)` resulta em `-4 days`. Com horas, o texto confunde: menos um minuto aparece como `-1 day, 23:59:00`. Use `abs(duracao)` se só importar o tamanho.

**Somar `timedelta` a um `time`.** Não é permitido, porque o resultado poderia mudar de dia. Combine com uma data antes.

## Boas práticas {#boas-praticas}

- Teste com 29 de fevereiro, 31 de qualquer mês, virada de ano e datas iguais.
- Escreva se o último dia do período está incluído.
- Para regras de calendário mais complexas, existe a biblioteca externa `dateutil`. Veja primeiro se a padrão não resolve.

## Exercícios {#exercicios}

:::exercicio basico Prazo de devolução
Um livro foi emprestado em 20 de fevereiro de 2026, por 14 dias. Em que data deve ser devolvido?

:::solucao
```python
from datetime import date, timedelta

emprestimo = date(2026, 2, 20)
devolucao = emprestimo + timedelta(days=14)
print(f"{devolucao:%d/%m/%Y}")
```

```saida
06/03/2026
```

O cálculo atravessa o fim de fevereiro sem que você precise saber quantos dias ele tem.
:::
:::

:::exercicio basico Contagem regressiva
Escreva `faltam(evento, hoje)`, que devolve `"Faltam 10 dias"`, `"É amanhã"`, `"É hoje"` ou `"Já passou"`.

:::solucao
```python
from datetime import date


def faltam(evento: date, hoje: date) -> str:
    dias = (evento - hoje).days
    if dias < 0:
        return "Já passou"
    if dias <= 1:
        return ("É hoje", "É amanhã")[dias]
    return f"Faltam {dias} dias"


hoje = date(2026, 12, 24)
for evento in (date(2027, 1, 3), date(2026, 12, 25), hoje, date(2026, 12, 1)):
    print(faltam(evento, hoje))
```

```saida
Faltam 10 dias
É amanhã
É hoje
Já passou
```
:::
:::

:::exercicio intermediario Folha de ponto
Cada registro tem entrada e saída como texto, `("22:00", "06:30")`. Calcule o total de horas trabalhadas. Se a saída for menor que a entrada, o turno terminou no dia seguinte.

:::solucao
```python
from datetime import datetime, timedelta


def turno(entrada: str, saida: str) -> timedelta:
    """Duração do turno, que pode atravessar a meia-noite."""
    inicio = datetime.strptime(entrada, "%H:%M")
    fim = datetime.strptime(saida, "%H:%M")
    if fim < inicio:
        fim += timedelta(days=1)
    return fim - inicio


registros = [("08:00", "12:15"), ("22:00", "06:30"), ("13:00", "13:00")]
total = sum((turno(*registro) for registro in registros), start=timedelta())
horas, minutos = divmod(int(total.total_seconds()) // 60, 60)
print([str(turno(*registro)) for registro in registros])
print(f"{horas}h{minutos:02d}")
```

```saida
['4:15:00', '8:30:00', '0:00:00']
12h45
```

Sem a data, `strptime` usa 1º de janeiro de 1900, o que não atrapalha, porque só interessa a diferença. `sum` começa em 0 por padrão, e `0 + timedelta` não é permitido. Por isso, informa-se `start=timedelta()`, uma duração nula.
:::
:::

:::exercicio desafiador Períodos sobrepostos
Uma casa de praia recebe reservas com data de entrada e de saída. O dia da saída pode ser o da entrada do próximo. Dada uma lista de reservas, devolva os **períodos livres** entre duas datas.

:::solucao
```python
from datetime import date

Periodo = tuple[date, date]


def periodos_livres(reservas: list[Periodo], inicio: date, fim: date) -> list[Periodo]:
    """Devolve os intervalos sem reserva entre início e fim."""
    livres = []
    livre_desde = inicio
    for entrada, saida in sorted(reservas):
        if entrada >= fim:
            break
        if entrada > livre_desde:
            livres.append((livre_desde, entrada))
        livre_desde = max(livre_desde, saida)
    if livre_desde < fim:
        livres.append((livre_desde, fim))
    return livres


reservas = [
    (date(2026, 1, 10), date(2026, 1, 15)),
    (date(2026, 1, 3), date(2026, 1, 6)),
    (date(2026, 1, 15), date(2026, 1, 18)),
]
for de, ate in periodos_livres(reservas, date(2026, 1, 1), date(2026, 1, 31)):
    print(f"{de:%d/%m} a {ate:%d/%m}: {(ate - de).days} noites")
```

```saida
01/01 a 03/01: 2 noites
06/01 a 10/01: 4 noites
18/01 a 31/01: 13 noites
```

Ordenar primeiro torna o problema simples: basta lembrar até quando a casa está ocupada. O `max` cuida de reservas contidas em outras. Nenhum intervalo vazio aparece entre 15/01 e 15/01, porque a comparação é `>`, e não `>=`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [date, time e datetime](04-date-time-datetime.html)
- [Inteiros: divisão e resto](/modulos/02-fundamentos/05-inteiros.html)
- Documentação oficial: [objetos `timedelta`](https://docs.python.org/pt-br/3/library/datetime.html#timedelta-objects) e [módulo `calendar`](https://docs.python.org/pt-br/3/library/calendar.html)

=== modulos/06-strings-datas-arquivos/06-leitura-de-arquivos.html | Leitura de arquivos | Trazer para a memória o que está no disco: inteiro, por partes ou linha a linha.
## O que é {#o-que-e}

Um **arquivo** é uma sequência de bytes guardada no disco, com um nome. Ler um arquivo de texto é copiar esses bytes para a memória e convertê-los em `str`. Neste capítulo, os exemplos usam o arquivo `tarefas.txt`:

```texto arquivo="tarefas.txt"
comprar café
estudar Python

pagar a conta de luz
```

```python
with open("tarefas.txt", encoding="utf-8") as arquivo:
    texto = arquivo.read()

print(texto)
print(len(texto), texto.count("\n"))
```

```saida
comprar café
estudar Python

pagar a conta de luz

50 4
```

Para acompanhar, crie o arquivo no VS Code, na mesma pasta do programa, e salve.

## Por que existe {#por-que-existe}

As variáveis desaparecem quando o programa termina. O disco é o que [permanece](/modulos/01-introducao/01-o-que-e-programacao.html). Ler arquivos também permite trabalhar com dados que não foram digitados: uma planilha exportada, o registro de um servidor, um texto de mil páginas.

## Como funciona {#como-funciona}

São três momentos:

1. `open` pede o arquivo ao sistema operacional e devolve um **objeto arquivo**. Nada foi lido ainda.
2. Os métodos do objeto leem o conteúdo.
3. O arquivo é **fechado**, e o sistema o libera.

O `with` cuida do terceiro: ao sair do bloco, o arquivo é fechado, mesmo que ocorra um erro. O [capítulo 8](08-with-e-context-managers.html) explica o mecanismo. Por ora, use sempre esta forma.

### O arquivo lembra onde parou {#posicao}

O objeto arquivo mantém uma **posição de leitura**, que avança conforme se lê:

:::rastreador

```python
with open("tarefas.txt", encoding="utf-8") as arquivo:
    primeira = arquivo.readline()
    segunda = arquivo.readline()
    resto = arquivo.read()
    fim = arquivo.read()
print(repr(fim))
```

```passos
Abre o arquivo. A posição está no começo.
readline lê até o fim da primeira linha, incluindo a quebra.
A leitura continua de onde parou.
read, sem argumentos, lê tudo que falta.
Não há mais nada. read devolve um texto vazio, e não um erro.
Fim do bloco: o with fecha o arquivo.
As variáveis continuam disponíveis. Só o arquivo foi fechado.
```

:::

Ler duas vezes o mesmo arquivo aberto é uma surpresa comum: a segunda leitura vem vazia. Guarde o conteúdo em uma variável ou abra de novo.

## As formas de ler {#formas}

| Forma | Devolve | Use quando |
|---|---|---|
| `for linha in arquivo:` | Uma linha por vez | É a forma padrão. Serve para arquivos de qualquer tamanho |
| `arquivo.read()` | O texto inteiro | O arquivo é pequeno e interessa como um todo |
| `arquivo.read().splitlines()` | Lista de linhas, sem as quebras | Precisa da lista na memória |
| `arquivo.readline()` | A próxima linha | A primeira linha tem tratamento próprio |
| `Path("x.txt").read_text()` | O texto inteiro | Ler tudo em uma linha de código |

### Linha por linha {#linha-por-linha}

```python
with open("tarefas.txt", encoding="utf-8") as arquivo:
    for numero, linha in enumerate(arquivo, start=1):
        linha = linha.rstrip("\n")
        if linha:
            print(f"{numero}. {linha}")
```

```saida
1. comprar café
2. estudar Python
4. pagar a conta de luz
```

- Cada linha vem **com** o `\n` no final. Sem `rstrip("\n")`, `print` mostraria uma linha em branco a mais.
- Uma linha vazia não é `""`, e sim `"\n"`. Depois do `rstrip`, fica vazia e é falsa.
- Só uma linha fica na memória de cada vez. Um arquivo de 10 GB pode ser percorrido em um computador com 8 GB.

### Com pathlib {#pathlib}

Para arquivos pequenos, a classe `Path` abre, lê e fecha em uma chamada:

```python
from pathlib import Path

linhas = Path("tarefas.txt").read_text(encoding="utf-8").splitlines()
print(linhas)
```

```saida
['comprar café', 'estudar Python', '', 'pagar a conta de luz']
```

O [capítulo 13](13-pathlib.html) trata dos caminhos em detalhe.

## Onde o Python procura {#onde}

`open("tarefas.txt")` usa um caminho **relativo**: procura na **pasta de trabalho**, que é aquela em que o terminal está, e **não** necessariamente a do programa.

<figure class="diagrama"><svg viewBox="0 0 700 210" role="img" aria-label="O terminal está em C:\estudos e executa python projeto\programa.py. open procura tarefas.txt em C:\estudos, mas o arquivo está em C:\estudos\projeto">
<rect class="d-azul" x="10" y="15" width="330" height="180" rx="8"/><text class="mono" x="26" y="40">C:\estudos</text><text class="peq" x="324" y="40" style="text-anchor:end">pasta de trabalho</text>
<rect class="d-caixa" x="40" y="60" width="280" height="120" rx="6"/><text class="mono" x="56" y="84">projeto</text>
<rect class="d-caixa" x="70" y="98" width="230" height="30" rx="4"/><text class="mono" x="84" y="118">programa.py</text><rect class="d-caixa" x="70" y="138" width="230" height="30" rx="4"/><text class="mono" x="84" y="158">tarefas.txt</text>
<text class="peq" x="370" y="36">no terminal, em C:\estudos:</text><text class="mono" x="370" y="58">python projeto\programa.py</text>
<rect class="d-verm" x="370" y="80" width="315" height="46" rx="6"/><text class="mono peq" x="384" y="99">open("tarefas.txt")</text><text class="peq" x="384" y="116">procura em C:\estudos e não encontra</text>
<rect class="d-verde" x="370" y="140" width="315" height="46" rx="6"/><text class="mono peq" x="384" y="159">Path(__file__).parent / "tarefas.txt"</text><text class="peq" x="384" y="176">procura ao lado do programa</text>
</svg><figcaption>É a causa mais comum de "mas o arquivo está lá!".</figcaption></figure>

Para localizar um arquivo **ao lado do programa**, não importa de onde ele seja executado:

```python
from pathlib import Path

PASTA = Path(__file__).parent
print((PASTA / "tarefas.txt").exists())
```

```saida
True
```

`__file__` é uma variável criada pelo Python com o caminho do arquivo em execução.

## Informe a codificação {#codificacao}

O arquivo contém bytes, e é preciso saber [como transformá-los em texto](01-strings-avancadas.html#bytes). Escreva sempre `encoding="utf-8"`:

- Até o Python 3.14, o padrão dependia do sistema. Em um Windows em português, era cp1252, e um programa que funcionava no Linux mostrava `cafÃ©` no Windows.
- A partir do Python 3.15, o padrão é UTF-8 em todos os sistemas. Informar continua sendo recomendado, porque o seu programa pode ser executado em versões anteriores.

Se o arquivo tiver sido criado em outra codificação, a leitura pode falhar:

```python
from pathlib import Path

Path("antigo.txt").write_text("promoção\n", encoding="cp1252")
try:
    Path("antigo.txt").read_text(encoding="utf-8")
except UnicodeDecodeError as erro:
    print(erro)
print(Path("antigo.txt").read_text(encoding="cp1252").strip())
```

```saida
'utf-8' codec can't decode byte 0xe7 in position 5: invalid continuation byte
promoção
```

O erro é uma boa notícia: avisa antes que um texto corrompido entre no programa.

## Exemplo prático: estatísticas de um registro {#exemplo-pratico}

Um programa grava o que acontece em `servidor.log`, uma linha por evento:

```texto arquivo="servidor.log"
2026-03-05 08:12:01 INFO servidor iniciado
2026-03-05 08:15:44 ERRO falha ao conectar no banco
2026-03-05 08:15:49 INFO nova tentativa
2026-03-05 08:16:02 AVISO resposta lenta: 2300 ms
2026-03-05 09:40:10 ERRO pagina nao encontrada
```

```python arquivo="analisar.py"
from collections.abc import Iterable


def resumir(linhas: Iterable[str]) -> tuple[dict[str, int], list[str]]:
    """Conta os eventos por nível e separa as mensagens de erro."""
    contagem: dict[str, int] = {}
    erros: list[str] = []
    for linha in linhas:
        partes = linha.strip().split(" ", 3)
        if len(partes) < 4:
            continue
        _, hora, nivel, mensagem = partes
        contagem[nivel] = contagem.get(nivel, 0) + 1
        if nivel == "ERRO":
            erros.append(f"{hora[:5]} {mensagem}")
    return contagem, erros


with open("servidor.log", encoding="utf-8") as arquivo:
    contagem, erros = resumir(arquivo)

print(contagem)
for erro in erros:
    print("-", erro)
```

```saida
{'INFO': 2, 'ERRO': 2, 'AVISO': 1}
- 08:15 falha ao conectar no banco
- 09:40 pagina nao encontrada
```

**Análise.**

- `resumir` recebe **linhas**, e não um nome de arquivo. Aceita um arquivo aberto, e também uma lista, o que permite testá-la sem criar arquivos. É a [separação entre entrada e regras](/modulos/04-funcoes/13-organizacao.html#camadas).
- `split(" ", 3)` limita a divisão a quatro partes. A mensagem, que contém espaços, chega inteira.
- O arquivo é percorrido uma só vez, e as duas informações saem juntas.
- O `with` termina assim que a leitura acaba. O restante do programa não precisa do arquivo aberto.

## Erros comuns {#erros-comuns}

**Arquivo inexistente:**

```python erro="FileNotFoundError"
open("nao_existe.txt", encoding="utf-8")
```

A mensagem é `[Errno 2] No such file or directory: 'nao_existe.txt'`. Confira o nome, a extensão (o Windows costuma escondê-la, e o arquivo pode se chamar `tarefas.txt.txt`) e a pasta de trabalho, com `print(Path.cwd())`.

**Usar o arquivo depois do `with`.** O erro é `ValueError: I/O operation on closed file`. Leia o que precisa dentro do bloco.

**Barras invertidas no caminho.** `"C:\novo\teste.txt"` contém `\n` e `\t`. Use barras normais, que funcionam no Windows, ou uma string bruta.

**Esquecer que os números chegam como texto.** `linha + 1` falha. Converta com `int(linha)`, que ignora o `\n`.

## Boas práticas {#boas-praticas}

- Percorra com `for`. Use `read()` só quando precisar do texto inteiro.
- Mantenha no `with` apenas a leitura.
- Escreva funções que recebem linhas ou texto, e abra o arquivo fora delas.

## Exercícios {#exercicios}

:::exercicio basico Contar linhas preenchidas
Mostre quantas linhas do arquivo abaixo não estão vazias.

```texto arquivo="recado.txt"
Comprar tinta

Medir a parede
Chamar o pintor
```

:::solucao
```python
quantidade = 0
with open("recado.txt", encoding="utf-8") as arquivo:
    for linha in arquivo:
        if linha.strip():
            quantidade += 1
print(quantidade)
```

```saida
3
```

A linha "vazia" contém uma quebra de linha, e por isso é preciso usar `strip` antes de testar.
:::
:::

:::exercicio basico Maior linha
Mostre o número, o tamanho e o conteúdo da linha mais longa de `tarefas.txt`.

:::solucao
```python
with open("tarefas.txt", encoding="utf-8") as arquivo:
    linhas = arquivo.read().splitlines()

posicao = max(range(len(linhas)), key=lambda i: len(linhas[i]))
print(posicao + 1, len(linhas[posicao]), linhas[posicao])
```

```saida
4 20 pagar a conta de luz
```
:::
:::

:::exercicio intermediario Somar valores com erros
O arquivo tem um número por linha, mas algumas linhas estão vazias ou contêm texto. Calcule a soma e liste as linhas inválidas com o número.

```texto arquivo="valores.txt"
10.5
abc

20
1,5
```

:::solucao
```python
def somar(linhas) -> tuple[float, list[str]]:
    total, invalidas = 0.0, []
    for numero, linha in enumerate(linhas, start=1):
        linha = linha.strip()
        if not linha:
            continue
        try:
            total += float(linha)
        except ValueError:
            invalidas.append(f"linha {numero}: {linha}")
    return total, invalidas


with open("valores.txt", encoding="utf-8") as arquivo:
    total, invalidas = somar(arquivo)
print(total, invalidas)
```

```saida
30.5 ['linha 2: abc', 'linha 5: 1,5']
```

`1,5` é recusado porque `float` só aceita ponto. Aceitar a vírgula seria uma decisão sua, com `linha.replace(",", ".")`. O importante é não ignorar a linha sem avisar.
:::
:::

:::exercicio desafiador Últimas linhas
Escreva `ultimas(linhas, quantidade)`, que devolve as últimas linhas de um arquivo **sem** guardar o arquivo inteiro na memória.

:::solucao
```python
from collections import deque
from collections.abc import Iterable


def ultimas(linhas: Iterable[str], quantidade: int) -> list[str]:
    """Devolve as últimas linhas, sem a quebra no final."""
    return [linha.rstrip("\n") for linha in deque(linhas, maxlen=quantidade)]


with open("servidor.log", encoding="utf-8") as arquivo:
    for linha in ultimas(arquivo, 2):
        print(linha)
```

```saida
2026-03-05 08:16:02 AVISO resposta lenta: 2300 ms
2026-03-05 09:40:10 ERRO pagina nao encontrada
```

Um `deque` com `maxlen` descarta o item mais antigo quando fica cheio. O arquivo inteiro é percorrido, mas só `quantidade` linhas ficam na memória.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Escrita e modos de abertura](07-escrita-e-modos.html)
- [Erros em operações com arquivos](15-erros-com-arquivos.html)
- Documentação oficial: [`open`](https://docs.python.org/pt-br/3/library/functions.html#open) e [leitura e escrita de arquivos](https://docs.python.org/pt-br/3/tutorial/inputoutput.html#reading-and-writing-files)

=== modulos/06-strings-datas-arquivos/07-escrita-e-modos.html | Escrita e modos de abertura | Criar, acrescentar e substituir arquivos, sabendo exatamente quando o conteúdo anterior é apagado.
## O que é {#o-que-e}

Escrever em um arquivo é copiar um texto da memória para o disco. O segundo argumento de `open`, o **modo**, diz o que você pretende fazer:

```python
with open("lista.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("café\n")
    arquivo.write("pão\n")
```

```texto gerado="lista.txt"
café
pão
```

`write` grava exatamente o que recebe. Ao contrário de `print`, **não** acrescenta uma quebra de linha.

## Os modos {#modos}

| Modo | Para | Se o arquivo existir | Se não existir |
|---|---|---|---|
| `"r"` | Ler (é o padrão) | Lê do começo | `FileNotFoundError` |
| `"w"` | Escrever | **Apaga tudo** ao abrir | Cria |
| `"a"` | Acrescentar | Escreve depois do fim | Cria |
| `"x"` | Criar | `FileExistsError` | Cria |
| `"r+"` | Ler e escrever | Mantém, e escreve por cima | `FileNotFoundError` |

Acrescentar `b` ao modo, como em `"rb"`, trabalha com [bytes](#binario) em vez de texto.

:::importante O modo w apaga no momento em que abre
O conteúdo anterior some na linha do `open`, e não na do `write`. Se o programa falhar entre as duas, o arquivo fica vazio. Não há lixeira nem confirmação.
:::

<figure class="diagrama"><svg viewBox="0 0 700 200" role="img" aria-label="Arquivo com A e B. Depois de escrever C: com w resta só C; com a fica A, B e C; com x ocorre erro e A e B permanecem">
<text class="peq" x="20" y="24">antes</text><rect class="d-caixa" x="20" y="34" width="120" height="120" rx="6"/><text class="meio mono" x="80" y="66">A</text><text class="meio mono" x="80" y="92">B</text>
<text class="meio peq" x="80" y="176">arquivo existente</text>
<path class="d-seta" d="M150 94H205"/><text class="meio peq" x="178" y="84">grava C</text>
<text class="mono forte" x="230" y="24">"w"</text><rect class="d-verm" x="230" y="34" width="120" height="120" rx="6"/><text class="meio mono" x="290" y="66">C</text><text class="meio peq" x="290" y="176">A e B perdidos</text>
<text class="mono forte" x="390" y="24">"a"</text><rect class="d-verde" x="390" y="34" width="120" height="120" rx="6"/><text class="meio mono" x="450" y="66">A</text><text class="meio mono" x="450" y="92">B</text><text class="meio mono" x="450" y="118">C</text><text class="meio peq" x="450" y="176">acrescenta no fim</text>
<text class="mono forte" x="550" y="24">"x"</text><rect class="d-aqui" x="550" y="34" width="120" height="120" rx="6"/><text class="meio mono" x="610" y="66">A</text><text class="meio mono" x="610" y="92">B</text><text class="meio peq" x="610" y="176">FileExistsError</text>
</svg><figcaption>Na dúvida, use "x": se o arquivo já existir, ele não é tocado.</figcaption></figure>

## Formas de escrever {#formas}

```python
itens = ["arroz", "feijão", "sal"]

with open("compras.txt", "w", encoding="utf-8") as arquivo:
    print("Lista de compras", file=arquivo)
    print("-" * 16, file=arquivo)
    for numero, item in enumerate(itens, start=1):
        arquivo.write(f"{numero}. {item}\n")
    arquivo.writelines(["a\n", "b\n"])
```

```texto gerado="compras.txt"
Lista de compras
----------------
1. arroz
2. feijão
3. sal
a
b
```

- `print(..., file=arquivo)` escreve no arquivo com as facilidades de `print`: converte valores e quebra a linha.
- `write` só aceita `str`. Números precisam ser convertidos, e a f-string faz isso.
- `writelines`, apesar do nome, **não** acrescenta quebras de linha.

Para gravar um texto inteiro de uma vez, `Path` faz tudo em uma chamada, sempre substituindo o conteúdo:

```python
from pathlib import Path

linhas = ["um", "dois"]
Path("numeros.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print(Path("numeros.txt").read_text(encoding="utf-8").splitlines())
```

```saida
['um', 'dois']
```

Termine arquivos de texto com uma quebra de linha. É a convenção, e evita que o próximo acréscimo fique grudado na última linha.

## Acrescentar: um diário {#acrescentar}

O modo `"a"` é ideal para registros, que só crescem:

```python arquivo="diario.py"
from datetime import datetime
from pathlib import Path


def registrar(caminho: Path, mensagem: str, momento: datetime) -> None:
    """Acrescenta uma linha com data e hora ao diário."""
    with open(caminho, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{momento:%Y-%m-%d %H:%M} {mensagem}\n")


diario = Path("diario.txt")
registrar(diario, "Comecei o módulo 6", datetime(2026, 3, 5, 19, 30))
registrar(diario, "Terminei as datas", datetime(2026, 3, 6, 21, 5))
```

```texto gerado="diario.txt"
2026-03-05 19:30 Comecei o módulo 6
2026-03-06 21:05 Terminei as datas
```

Executado de novo, o programa acrescentaria mais duas linhas. Nada do que foi escrito se perde.

## Quando o texto chega de fato ao disco {#buffer}

Gravar no disco é lento. Por isso, `write` acumula o texto em uma área temporária da memória, o *buffer*, e o envia em blocos. O restante é gravado quando o arquivo é **fechado**. Duas consequências:

- Sem `with` e sem `close()`, parte do conteúdo pode se perder se o programa for interrompido.
- Outro programa que leia o arquivo enquanto ele está aberto pode não ver as últimas linhas. `arquivo.flush()` força o envio.

## Alterar um arquivo existente {#alterar}

Não existe "trocar a linha 3" em um arquivo de texto: os bytes estão em sequência, e uma linha maior invadiria a seguinte. O caminho é **ler, alterar na memória e gravar de novo**:

```texto arquivo="precos.txt"
café 12
chá 8
pão 1
```

```python
from pathlib import Path

caminho = Path("precos.txt")
linhas = caminho.read_text(encoding="utf-8").splitlines()
novas = ["chá 9" if linha.startswith("chá ") else linha for linha in linhas]
caminho.write_text("\n".join(novas) + "\n", encoding="utf-8")
```

```texto gerado="precos.txt"
café 12
chá 9
pão 1
```

### Gravar sem risco de perder {#gravacao-segura}

Se o programa for interrompido no meio do `write_text`, por um erro ou porque alguém fechou a janela, o arquivo antigo já foi apagado, e o novo está incompleto. Para dados importantes, grave em um arquivo **temporário** e só depois troque os nomes:

```python arquivo="gravacao.py"
from pathlib import Path


def gravar_com_seguranca(caminho: Path, texto: str) -> None:
    """Substitui o arquivo de uma vez: ou o antigo permanece, ou o novo está completo."""
    temporario = caminho.with_name(caminho.name + ".tmp")
    temporario.write_text(texto, encoding="utf-8")
    temporario.replace(caminho)


destino = Path("dados.txt")
gravar_com_seguranca(destino, "versão 1\n")
gravar_com_seguranca(destino, "versão 2\n")
print(destino.read_text(encoding="utf-8").strip())
print(Path("dados.txt.tmp").exists())
```

```saida
versão 2
False
```

`replace` troca o nome em uma única operação do sistema. Um programa interrompido nunca deixa um `dados.txt` pela metade. O projeto deste módulo usa essa técnica.

:::nota E se faltar energia?
O sistema operacional pode guardar os dados na memória por alguns instantes antes de levá-los ao disco. Para resistir também a uma queda de energia, seria preciso pedir a gravação imediata do temporário, com `arquivo.flush()` e [`os.fsync(arquivo.fileno())`](https://docs.python.org/pt-br/3/library/os.html#os.fsync), antes do `replace`. Os bancos de dados, no módulo 10, cuidam disso por você.
:::

## Arquivos binários {#binario}

Imagens, áudios, PDFs e planilhas não são texto. No modo `"b"`, nada é convertido, e você recebe `bytes`:

```python
with open("amostra.bin", "wb") as arquivo:
    arquivo.write(bytes([80, 75, 3, 4, 255]))

with open("amostra.bin", "rb") as arquivo:
    dados = arquivo.read()
print(dados, len(dados), dados[0])
print(dados.startswith(b"PK"))
```

```saida
b'PK\x03\x04\xff' 5 80
True
```

Os primeiros bytes costumam identificar o formato. `PK` é o começo de todo arquivo ZIP, inclusive de `.docx` e `.xlsx`. Para trabalhar com esses formatos, use bibliotecas próprias, e não bytes.

No modo texto, o Python também traduz as quebras de linha: no Windows, `\n` é gravado como `\r\n` e volta a ser `\n` na leitura. Em um arquivo binário, essa troca estragaria os dados. Por isso os modos são separados.

## Exemplo prático: dividir um arquivo por categoria {#exemplo-pratico}

```texto arquivo="contatos.txt"
trabalho;Ana;9999-0001
família;Bia;9999-0002
trabalho;Rui;9999-0003
sem categoria
```

```python arquivo="dividir.py"
from pathlib import Path


def agrupar(linhas: list[str]) -> tuple[dict[str, list[str]], int]:
    """Agrupa os contatos por categoria e conta as linhas ignoradas."""
    grupos: dict[str, list[str]] = {}
    ignoradas = 0
    for linha in linhas:
        partes = linha.strip().split(";")
        if len(partes) != 3:
            ignoradas += 1
            continue
        categoria, nome, telefone = partes
        grupos.setdefault(categoria, []).append(f"{nome}: {telefone}")
    return grupos, ignoradas


linhas = Path("contatos.txt").read_text(encoding="utf-8").splitlines()
grupos, ignoradas = agrupar(linhas)
for categoria, contatos in grupos.items():
    Path(f"{categoria}.txt").write_text("\n".join(contatos) + "\n", encoding="utf-8")
    print(f"{categoria}.txt: {len(contatos)} contato(s)")
print("Linhas ignoradas:", ignoradas)
```

```saida
trabalho.txt: 2 contato(s)
família.txt: 1 contato(s)
Linhas ignoradas: 1
```

```texto gerado="trabalho.txt"
Ana: 9999-0001
Rui: 9999-0003
```

**Análise.**

- Os dados são agrupados na memória, e cada arquivo é gravado uma vez. Abrir e fechar um arquivo a cada linha seria muito mais lento.
- O nome do arquivo vem dos **dados**. Se uma categoria contivesse `/` ou `..`, o programa poderia gravar fora da pasta. Com dados de desconhecidos, limpe o nome antes, com uma função como [`slug`](01-strings-avancadas.html#exercicios).
- O original nunca é alterado. Se o resultado estiver errado, basta executar de novo.

## Erros comuns {#erros-comuns}

**Abrir com `"w"` para acrescentar.** O conteúdo anterior se perde. Use `"a"`.

**Abrir com `"w"` o mesmo arquivo que está sendo lido.** Ele é apagado antes da leitura. Leia tudo e feche primeiro.

**Esquecer o `\n`.** Tudo fica em uma só linha.

**Gravar um número.** `write(5)` gera `TypeError: write() argument must be str, not int`.

## Boas práticas {#boas-praticas}

- Antes de usar `"w"`, pergunte: o que acontece se o arquivo já existir?
- Nunca teste um programa que grava usando a única cópia dos dados.
- Para dados que não podem ser perdidos, grave em um temporário e substitua.

## Exercícios {#exercicios}

:::exercicio basico Diário de treino
Escreva `anotar(texto)`, que acrescenta uma linha ao arquivo `treinos.txt` sem apagar as anteriores. Chame-a duas vezes.

:::solucao
```python
def anotar(texto: str) -> None:
    with open("treinos.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")


anotar("segunda: corrida, 5 km")
anotar("quarta: natação, 40 min")
```

```texto gerado="treinos.txt"
segunda: corrida, 5 km
quarta: natação, 40 min
```

O modo `"a"` cria o arquivo na primeira vez. Se você executar o programa de novo, haverá quatro linhas.
:::
:::

:::exercicio basico Escolha o modo
Que modo usar para: (1) acrescentar uma linha ao registro; (2) gerar um relatório que é refeito todo dia; (3) criar um arquivo de configuração só se ele ainda não existir; (4) copiar uma foto; (5) ler uma lista?

:::solucao
(1) `"a"`. (2) `"w"`. (3) `"x"`, tratando `FileExistsError`. (4) `"rb"` para ler e `"wb"` para gravar. (5) `"r"`, ou nenhum, porque é o padrão.
:::
:::

:::exercicio intermediario Numerar linhas
Escreva `numerar(origem, destino)`, que copia um texto com as linhas numeradas e alinhadas. Recuse se o destino já existir.

:::solucao
```python
from pathlib import Path


def numerar(origem: str, destino: str) -> int:
    """Copia com as linhas numeradas e devolve quantas foram copiadas."""
    linhas = Path(origem).read_text(encoding="utf-8").splitlines()
    largura = len(str(len(linhas)))
    with open(destino, "x", encoding="utf-8") as arquivo:
        for numero, linha in enumerate(linhas, start=1):
            arquivo.write(f"{numero:>{largura}} | {linha}\n")
    return len(linhas)


print(numerar("precos.txt", "numerado.txt"))
try:
    numerar("precos.txt", "numerado.txt")
except FileExistsError:
    print("numerado.txt já existe.")
```

```saida
3
numerado.txt já existe.
```

```texto gerado="numerado.txt"
1 | café 12
2 | chá 8
3 | pão 1
```

A origem é lida **antes** de criar o destino. Se ela não existir, nenhum arquivo vazio fica para trás.
:::
:::

:::exercicio desafiador Registro com limite
Escreva `registrar(caminho, mensagem, limite)`, que acrescenta uma linha e mantém no arquivo apenas as últimas `limite` linhas, sem risco de perder o registro se o programa for interrompido.

:::solucao
```python
from pathlib import Path


def registrar(caminho: Path, mensagem: str, limite: int) -> None:
    """Acrescenta a mensagem e descarta as linhas mais antigas."""
    linhas = caminho.read_text(encoding="utf-8").splitlines() if caminho.exists() else []
    linhas.append(mensagem.replace("\n", " "))
    temporario = caminho.with_name(caminho.name + ".tmp")
    temporario.write_text("\n".join(linhas[-limite:]) + "\n", encoding="utf-8")
    temporario.replace(caminho)


registro = Path("registro.txt")
for numero in range(1, 6):
    registrar(registro, f"evento {numero}", limite=3)
registrar(registro, "duas\nlinhas", limite=3)
```

```texto gerado="registro.txt"
evento 4
evento 5
duas linhas
```

A mensagem tem as quebras trocadas por espaços, ou uma só mensagem ocuparia várias linhas e estragaria a contagem. Para registros grandes, regravar tudo a cada linha é lento. A biblioteca padrão tem o módulo `logging`, no módulo 11, que alterna entre vários arquivos.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Leitura de arquivos](06-leitura-de-arquivos.html)
- [with e context managers](08-with-e-context-managers.html)
- Documentação oficial: [`open` e os modos](https://docs.python.org/pt-br/3/library/functions.html#open) e [`Path.replace`](https://docs.python.org/pt-br/3/library/pathlib.html#pathlib.Path.replace)

=== modulos/06-strings-datas-arquivos/08-with-e-context-managers.html | with e context managers | Garantir que o que foi aberto seja fechado, não importa como o bloco termine.
## O que é {#o-que-e}

A instrução `with` executa um bloco cercado por uma **preparação** e uma **finalização**. A finalização acontece sempre: no fim normal, em um `return` no meio ou em um erro.

```texto arquivo="notas.txt"
8
6
10
```

```python
with open("notas.txt", encoding="utf-8") as arquivo:
    notas = [int(linha) for linha in arquivo]

print(notas, arquivo.closed)
```

```saida
[8, 6, 10] True
```

O objeto que sabe se preparar e se finalizar é um **gerenciador de contexto** (*context manager*). Os arquivos são o exemplo mais comum.

## Por que existe {#por-que-existe}

Um arquivo aberto é um recurso emprestado pelo sistema operacional. É preciso devolvê-lo. Sem o `with`, o código é este:

```python
arquivo = open("notas.txt", encoding="utf-8")
total = sum(int(linha) for linha in arquivo)
arquivo.close()
print(total)
```

```saida
24
```

Se uma linha contiver `abc`, `int` gera um erro, e `close()` **nunca** é executado. Para garantir o fechamento, seria preciso um `try` com [`finally`](/modulos/07-excecoes/04-else-e-finally.html#finally), que o módulo 7 apresenta:

```python
arquivo = open("notas.txt", encoding="utf-8")
try:
    total = sum(int(linha) for linha in arquivo)
finally:
    arquivo.close()
print(total)
```

```saida
24
```

O `with` faz o mesmo em duas linhas, e não há como esquecer. Um arquivo não fechado pode perder o final do que foi escrito e, no Windows, impede que outros programas o renomeiem ou apaguem.

## Sintaxe {#sintaxe}

```texto
with expressão as nome:
    bloco
```

Vários recursos podem ser abertos juntos. Entre parênteses, cada um em uma linha:

```python
with (
    open("notas.txt", encoding="utf-8") as origem,
    open("dobro.txt", "w", encoding="utf-8") as destino,
):
    for linha in origem:
        destino.write(f"{int(linha) * 2}\n")
```

```texto gerado="dobro.txt"
16
12
20
```

São fechados na ordem inversa: o último a abrir é o primeiro a fechar.

:::nota O with não cria um escopo
`arquivo` e `notas` continuam existindo depois do bloco. O que muda é o estado do arquivo, agora fechado.
:::

## Como funciona {#como-funciona}

Um gerenciador de contexto é um objeto com dois [métodos especiais](/modulos/05-poo/16-str-e-repr.html#metodos-especiais):

| Método | Quando é chamado | O que faz |
|---|---|---|
| `__enter__(self)` | Na entrada do bloco | Prepara. O que ele devolve é guardado no nome após `as` |
| `__exit__(self, tipo, erro, rastro)` | Na saída, sempre | Finaliza. Recebe os dados do erro, ou `None` nos três se não houve |

:::rastreador

```python
class Porta:
    def __enter__(self):
        print("abre")
        return self

    def __exit__(self, tipo, erro, rastro):
        print("fecha")

with Porta() as porta:
    print("usa")
print("continua")
```

```passos
Registra a classe.
Cria o objeto Porta e chama __enter__.
A preparação acontece antes do bloco.
O valor devolvido será guardado em porta.
Agora executa o corpo do with.
O bloco terminou. O Python chama __exit__, sem que você peça.
A finalização. Como não houve erro, tipo, erro e rastro valem None.
O programa segue depois do with.
```

:::

E se houver um erro no bloco? `__exit__` é chamado do mesmo modo, e depois o erro segue seu caminho:

```python erro="ValueError"
class Porta:
    def __enter__(self):
        print("abre")
        return self

    def __exit__(self, tipo, erro, rastro):
        print("fecha por causa de:", tipo.__name__ if tipo else "fim normal")


with Porta():
    int("abc")
```

O programa mostra `abre`, depois `fecha por causa de: ValueError` e, por fim, o erro. Se `__exit__` devolvesse `True`, o erro seria **suprimido**. Isso só deve ser feito com um motivo claro.

## Gerenciadores prontos {#prontos}

| Uso | Para |
|---|---|
| `open(...)` | Fechar arquivos |
| `tempfile.TemporaryDirectory()` | Criar uma pasta temporária e apagá-la no final |
| `contextlib.redirect_stdout(destino)` | Desviar o que `print` mostra |
| `contextlib.suppress(Erro)` | Ignorar um erro específico |
| `decimal.localcontext()` | Mudar a precisão de `Decimal` só no bloco |

Pastas temporárias são perfeitas para testar código que grava arquivos, sem deixar sujeira:

```python
from contextlib import suppress
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as pasta:
    caminho = Path(pasta) / "teste.txt"
    caminho.write_text("conteúdo", encoding="utf-8")
    print(caminho.exists())
print(caminho.exists())

with suppress(FileNotFoundError):
    Path("talvez.txt").unlink()
print("seguiu em frente")
```

```saida
True
False
seguiu em frente
```

## Exemplo prático: escrita que não deixa arquivo pela metade {#exemplo-pratico}

O capítulo anterior mostrou a [gravação com arquivo temporário](07-escrita-e-modos.html#gravacao-segura), para um texto pronto. Um gerenciador de contexto leva a ideia a qualquer bloco de escrita:

```python arquivo="escrita_segura.py"
from pathlib import Path
from typing import TextIO


class EscritaSegura:
    """Abre um arquivo para escrita e só substitui o original se o bloco terminar sem erro."""

    def __init__(self, caminho: str | Path) -> None:
        self._destino = Path(caminho)
        self._temporario = self._destino.with_name(self._destino.name + ".tmp")

    def __enter__(self) -> TextIO:
        self._arquivo = open(self._temporario, "w", encoding="utf-8")
        return self._arquivo

    def __exit__(self, tipo, erro, rastro) -> None:
        self._arquivo.close()
        if tipo is None:
            self._temporario.replace(self._destino)
        else:
            self._temporario.unlink()


def gravar(valores: list[str]) -> None:
    with EscritaSegura("inteiros.txt") as arquivo:
        for valor in valores:
            arquivo.write(f"{int(valor)}\n")


gravar(["1", "2"])
try:
    gravar(["10", "vinte", "30"])
except ValueError:
    print("Falhou no meio.")
print(Path("inteiros.txt").read_text(encoding="utf-8").split())
print([caminho.name for caminho in Path().glob("*.tmp")])
```

```saida
Falhou no meio.
['1', '2']
[]
```

**Análise.**

- Na segunda chamada, o `10` chegou a ser escrito no temporário. Como houve erro, o temporário foi apagado, e o original ficou intacto.
- `__enter__` devolve o **arquivo**, e não `self`. Quem usa o `with` escreve como em qualquer outro arquivo.
- `TextIO`, do módulo `typing`, é a anotação para um arquivo de texto aberto.
- O arquivo é fechado antes de ser renomeado. No Windows, não é possível renomear um arquivo aberto.
- `__exit__` não devolve nada, o que equivale a `None`, e o erro continua. Quem chamou precisa saber que a gravação falhou.

## Erros comuns {#erros-comuns}

**Usar o recurso fora do bloco.** `ValueError: I/O operation on closed file`.

**Colocar o programa inteiro dentro do `with`.** O arquivo fica aberto à toa. Leia, feche e depois processe.

**Devolver `True` em `__exit__` sem querer.** Todos os erros do bloco desaparecem, e o programa parece funcionar.

**Esquecer o `return` em `__enter__`.** O nome após `as` recebe `None`.

## Boas práticas {#boas-praticas}

- Todo `open` deve estar em um `with`.
- Ao ver um par de ações que precisam andar juntas (abrir e fechar, iniciar e parar, travar e liberar), pense em um gerenciador de contexto.
- O módulo 9 mostra uma forma mais curta de criá-los, com uma função e um *decorator*.

## Exercícios {#exercicios}

:::exercicio basico Em que ordem?
O que é exibido?

```python
class Fase:
    def __init__(self, nome):
        self.nome = nome

    def __enter__(self):
        print("+", self.nome)

    def __exit__(self, *dados):
        print("-", self.nome)

with Fase("A"), Fase("B") as b:
    print("corpo", b)
```

:::solucao
```texto
+ A
+ B
corpo None
- B
- A
```

Entram em ordem e saem na ordem inversa. `b` é `None` porque `__enter__` não devolve nada.
:::
:::

:::exercicio intermediario Cronômetro de bloco
Crie `Medir(nome, relogio=time.perf_counter)`, que mostra quanto tempo um bloco demorou. O tempo também deve ficar disponível em um atributo, depois do bloco.

:::solucao
```python
import time
from collections.abc import Callable
from typing import Self


class Medir:
    """Mede a duração de um bloco."""

    def __init__(self, nome: str, relogio: Callable[[], float] = time.perf_counter) -> None:
        self.nome = nome
        self.segundos = 0.0
        self._relogio = relogio

    def __enter__(self) -> Self:
        self._inicio = self._relogio()
        return self

    def __exit__(self, tipo, erro, rastro) -> None:
        self.segundos = self._relogio() - self._inicio
        print(f"{self.nome}: {self.segundos:.2f} s")


instantes = [5.0, 7.5]
with Medir("cálculo", relogio=lambda: instantes.pop(0)) as medida:
    sum(range(1000))
print(medida.segundos)
```

```saida
cálculo: 2.50 s
2.5
```

O relógio fictício torna o resultado previsível. No uso real, escreva só `with Medir("cálculo"):`. Mesmo com erro no bloco, o tempo é mostrado.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Escrita e modos de abertura](07-escrita-e-modos.html)
- [Métodos especiais](/modulos/05-poo/16-str-e-repr.html)
- Documentação oficial: [a instrução `with`](https://docs.python.org/pt-br/3/reference/compound_stmts.html#the-with-statement) e [módulo `contextlib`](https://docs.python.org/pt-br/3/library/contextlib.html)

=== modulos/06-strings-datas-arquivos/09-arquivos-txt.html | Arquivos TXT | Transformar texto puro em dados, e dados em texto que outra pessoa consiga ler.
## O que é {#o-que-e}

Um arquivo **TXT** contém apenas caracteres. Não há fontes, tabelas nem qualquer regra sobre o que as linhas significam. A extensão é só uma convenção: `.txt`, `.log`, `.md`, `.csv` e `.py` são todos texto puro.

Essa liberdade tem um preço. Como o formato não diz nada, **você** precisa decidir o que cada linha representa e escrever o código que a interpreta.

## Quando usar {#quando-usar}

| Use TXT para | Prefira outro formato para |
|---|---|
| Textos, anotações, mensagens | Tabelas: [CSV](10-csv.html) |
| Registros (*logs*), uma linha por evento | Dados com níveis: [JSON](11-json.html) |
| Listas simples, um item por linha | Dados de um programa que precisam ser relidos com exatidão |
| Relatórios para pessoas | Muitos dados, com buscas: banco de dados, no módulo 10 |

## Um item por linha {#item-por-linha}

É o formato mais simples e o mais resistente. Uma função para ler e outra para gravar, que se desfazem mutuamente:

```python arquivo="lista.py"
from pathlib import Path


def carregar(caminho: Path) -> list[str]:
    """Lê um item por linha. Ignora linhas vazias e comentários."""
    if not caminho.exists():
        return []
    linhas = (linha.strip() for linha in caminho.read_text(encoding="utf-8").splitlines())
    return [linha for linha in linhas if linha and not linha.startswith("#")]


def salvar(caminho: Path, itens: list[str]) -> None:
    caminho.write_text("".join(f"{item}\n" for item in itens), encoding="utf-8")


caminho = Path("favoritos.txt")
print(carregar(caminho))
salvar(caminho, ["Dom Casmurro", "Vidas Secas"])
favoritos = carregar(caminho)
favoritos.append("Iracema")
salvar(caminho, favoritos)
print(carregar(caminho))
```

```saida
[]
['Dom Casmurro', 'Vidas Secas', 'Iracema']
```

Na primeira execução, o arquivo ainda não existe, e isso é normal: a lista está vazia. Um item que contivesse uma quebra de linha viraria dois. Quando isso puder acontecer, escolha outro formato.

## Vários campos por linha {#campos}

Com um **separador**, cada linha pode ter mais de um dado. Escolha um caractere que não apareça nos valores:

```texto arquivo="estudos.txt"
# data | minutos | assunto
2026-03-02 | 45 | strings
2026-03-03 | 90 | expressões regulares
2026-03-03 | 30 | strings
2026-03-05 | sessenta | datas
2026-03-06 | 60 | datas
```

```python arquivo="estudos.py"
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Self


@dataclass(frozen=True)
class Sessao:
    dia: date
    minutos: int
    assunto: str

    @classmethod
    def de_linha(cls, linha: str) -> Self:
        dia, minutos, assunto = (parte.strip() for parte in linha.split("|"))
        return cls(date.fromisoformat(dia), int(minutos), assunto)


def ler_sessoes(caminho: Path) -> tuple[list[Sessao], list[str]]:
    """Devolve as sessões válidas e a descrição das linhas com problema."""
    sessoes, problemas = [], []
    for numero, linha in enumerate(caminho.read_text(encoding="utf-8").splitlines(), start=1):
        if not linha.strip() or linha.startswith("#"):
            continue
        try:
            sessoes.append(Sessao.de_linha(linha))
        except ValueError as erro:
            problemas.append(f"linha {numero}: {erro}")
    return sessoes, problemas


sessoes, problemas = ler_sessoes(Path("estudos.txt"))
minutos: dict[str, int] = {}
for sessao in sessoes:
    minutos[sessao.assunto] = minutos.get(sessao.assunto, 0) + sessao.minutos
print(minutos)
print(problemas)
```

```saida
{'strings': 75, 'expressões regulares': 90, 'datas': 60}
["linha 5: invalid literal for int() with base 10: 'sessenta'"]
```

Um único `except ValueError` cobre três falhas: data inválida, número inválido e quantidade errada de campos, porque desempacotar em três variáveis também gera `ValueError`. O número da linha permite corrigir o arquivo.

## Campos de largura fixa {#largura-fixa}

Sistemas antigos, sobretudo de bancos, usam posições em vez de separadores. A leitura é feita com [fatias](/modulos/03-estruturas-de-dados/03-indexacao-e-slicing.html):

```texto arquivo="extrato.txt"
20260305SALARIO        0000350000C
20260306ALUGUEL        0000120050D
```

```python
from datetime import datetime
from pathlib import Path

CAMPOS = {"data": slice(0, 8), "descricao": slice(8, 23), "centavos": slice(23, 33), "tipo": slice(33, 34)}

for linha in Path("extrato.txt").read_text(encoding="utf-8").splitlines():
    registro = {nome: linha[posicao].strip() for nome, posicao in CAMPOS.items()}
    data = datetime.strptime(registro["data"], "%Y%m%d")
    sinal = 1 if registro["tipo"] == "C" else -1
    print(f"{data:%d/%m} {registro['descricao']:<10} {sinal * int(registro['centavos']) / 100:>9.2f}")
```

```saida
05/03 SALARIO      3500.00
06/03 ALUGUEL     -1200.50
```

`slice(0, 8)` é o objeto que representa a fatia `[0:8]`. Guardar as posições com nomes deixa o formato documentado em um só lugar.

## Gerar um relatório {#relatorio}

Para um texto que será lido por pessoas, o alinhamento faz a diferença. Construa as linhas em uma função que **devolve** o texto. Gravar ou exibir é outra decisão:

```python arquivo="relatorio.py"
from pathlib import Path


def relatorio(titulo: str, valores: dict[str, int]) -> str:
    """Monta um relatório com barras proporcionais."""
    maior = max(valores.values())
    largura = max(len(nome) for nome in valores)
    linhas = [titulo.upper(), "=" * len(titulo), ""]
    for nome, valor in sorted(valores.items(), key=lambda par: -par[1]):
        barra = "█" * round(valor / maior * 20)
        linhas.append(f"{nome:<{largura}} {valor:>4} {barra}")
    linhas += ["", f"{'total':<{largura}} {sum(valores.values()):>4}"]
    return "\n".join(linhas) + "\n"


texto = relatorio("Minutos de estudo", {"strings": 75, "datas": 60, "arquivos": 120})
Path("relatorio.txt").write_text(texto, encoding="utf-8")
```

```texto gerado="relatorio.txt"
MINUTOS DE ESTUDO
=================

arquivos  120 ████████████████████
strings    75 ████████████
datas      60 ██████████

total     255
```

## O caractere invisível no começo {#bom}

Alguns programas do Windows gravam UTF-8 com uma marca de três bytes no início do arquivo, o **BOM**. Lida como UTF-8 comum, ela vira um caractere invisível, grudado na primeira linha:

```python
from pathlib import Path

Path("com_bom.txt").write_text("nome\nAna\n", encoding="utf-8-sig")
primeira = Path("com_bom.txt").read_text(encoding="utf-8").splitlines()[0]
print(repr(primeira), primeira == "nome")
primeira = Path("com_bom.txt").read_text(encoding="utf-8-sig").splitlines()[0]
print(repr(primeira), primeira == "nome")
```

```saida
'\ufeffnome' False
'nome' True
```

Na leitura, `utf-8-sig` descarta a marca se ela existir e funciona igual se não existir. Use-o quando o arquivo vier do Bloco de Notas antigo ou do Excel.

## Erros comuns {#erros-comuns}

**Não documentar o formato.** Em seis meses, ninguém lembrará o que é o terceiro campo. Uma linha de comentário no topo resolve.

**Usar como separador um caractere que aparece nos dados.** Um assunto como `"for|while"` quebraria o exemplo acima.

**Parar na primeira linha ruim, ou ignorá-la em silêncio.** Os dois extremos são ruins. Continue e relate.

**Misturar leitura e regra.** Uma função que abre, interpreta, calcula e exibe não pode ser testada nem reaproveitada.

## Boas práticas {#boas-praticas}

- Escreva as funções de ler e de salvar juntas e teste se uma desfaz a outra: `carregar(salvar(x)) == x`.
- Guarde datas em ISO 8601 e números sem formatação.
- Se precisar de aspas, escapes ou níveis, pare: você está reinventando o CSV ou o JSON.

## Exercícios {#exercicios}

:::exercicio basico Palavras mais frequentes
Mostre as três palavras mais frequentes do arquivo, sem diferenciar maiúsculas e sem pontuação. Em caso de empate, use a ordem alfabética.

```texto arquivo="poema.txt"
No meio do caminho tinha um buraco.
Tinha um buraco no meio da rua;
no fim, o caminho tinha buraco demais.
```

:::solucao
```python
import re
from pathlib import Path

palavras = re.findall(r"\w+", Path("poema.txt").read_text(encoding="utf-8").lower())
contagem: dict[str, int] = {}
for palavra in palavras:
    contagem[palavra] = contagem.get(palavra, 0) + 1
for palavra, vezes in sorted(contagem.items(), key=lambda par: (-par[1], par[0]))[:3]:
    print(palavra, vezes)
```

```saida
buraco 3
no 3
tinha 3
```
:::
:::

:::exercicio intermediario Juntar arquivos
Escreva `juntar(origens, destino)`, que reúne vários arquivos de texto em um só, com o nome de cada um como título. Um arquivo inexistente deve ser relatado, sem interromper.

:::solucao
```python
from pathlib import Path


def juntar(origens: list[str], destino: str) -> list[str]:
    """Reúne os arquivos e devolve os nomes que não foram encontrados."""
    partes, ausentes = [], []
    for nome in origens:
        try:
            conteudo = Path(nome).read_text(encoding="utf-8")
        except FileNotFoundError:
            ausentes.append(nome)
            continue
        partes.append(f"=== {nome} ===\n{conteudo.rstrip()}\n")
    Path(destino).write_text("\n".join(partes), encoding="utf-8")
    return ausentes


Path("a.txt").write_text("primeiro\n\n\n", encoding="utf-8")
Path("b.txt").write_text("segundo", encoding="utf-8")
print(juntar(["a.txt", "x.txt", "b.txt"], "tudo.txt"))
```

```saida
['x.txt']
```

```texto gerado="tudo.txt"
=== a.txt ===
primeiro

=== b.txt ===
segundo
```

`rstrip` uniformiza o final: um arquivo tinha quebras demais, e o outro, nenhuma.
:::
:::

:::exercicio desafiador Modelo de carta
Retome a função `preencher`, do capítulo de [expressões regulares](03-expressoes-regulares.html#exercicios), agora com arquivos e com outra regra: uma marca sem valor é um **erro**, e não algo a manter no texto. O modelo contém marcas como `{{nome}}`. Gere uma carta para cada pessoa de uma lista e avise quando faltar algum dado.

```texto arquivo="modelo.txt"
Prezado(a) {{nome}},

Sua consulta é dia {{dia}}, às {{hora}}.
```

:::solucao
```python
import re
from pathlib import Path


def preencher(modelo: str, dados: dict[str, str]) -> str:
    """Troca as marcas pelos valores e recusa se faltar algum."""
    faltam = set(re.findall(r"\{\{(\w+)\}\}", modelo)) - dados.keys()
    if faltam:
        raise ValueError(f"Faltam dados: {', '.join(sorted(faltam))}")
    return re.sub(r"\{\{(\w+)\}\}", lambda marca: dados[marca[1]], modelo)


modelo = Path("modelo.txt").read_text(encoding="utf-8")
pessoas = [{"nome": "Ana", "dia": "05/03", "hora": "9h"}, {"nome": "Rui", "dia": "06/03"}]
for pessoa in pessoas:
    try:
        Path(f"carta-{pessoa['nome'].lower()}.txt").write_text(preencher(modelo, pessoa), encoding="utf-8")
        print(pessoa["nome"], "ok")
    except ValueError as erro:
        print(pessoa["nome"], erro)
```

```saida
Ana ok
Rui Faltam dados: hora
```

```texto gerado="carta-ana.txt"
Prezado(a) Ana,

Sua consulta é dia 05/03, às 9h.
```

`preencher` é chamada **antes** de `write_text`. Se falhar, nenhuma carta incompleta é criada.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Leitura de arquivos](06-leitura-de-arquivos.html)
- [Métodos de strings: dividir](02-metodos-de-strings.html#dividir)
- Documentação oficial: [`str.splitlines`](https://docs.python.org/pt-br/3/library/stdtypes.html#str.splitlines) e [codificações padrão](https://docs.python.org/pt-br/3/library/codecs.html#standard-encodings)

=== modulos/06-strings-datas-arquivos/10-csv.html | Arquivos CSV | Ler e gravar tabelas que também abrem no Excel, sem tropeçar em aspas, separadores e acentos.
## O que é {#o-que-e}

**CSV** (*comma-separated values*) é um formato de texto para tabelas: uma linha por registro, com os campos separados por um caractere. Quase todo sistema exporta e importa CSV, e por isso ele é a ponte mais comum entre programas e planilhas.

```texto arquivo="produtos.csv"
codigo,nome,preco
C1,Café torrado,18.90
C2,"Chá, caixa com 20",7.50
C3,"Caneca ""Bom dia""",32.00
```

```python
import csv

with open("produtos.csv", encoding="utf-8", newline="") as arquivo:
    for linha in csv.reader(arquivo):
        print(linha)
```

```saida
['codigo', 'nome', 'preco']
['C1', 'Café torrado', '18.90']
['C2', 'Chá, caixa com 20', '7.50']
['C3', 'Caneca "Bom dia"', '32.00']
```

## Por que não usar split {#por-que-nao-split}

Parece suficiente escrever `linha.split(",")`. Não é:

```python
linha = 'C2,"Chá, caixa com 20",7.50'
print(linha.split(","))
```

```saida
['C2', '"Chá', ' caixa com 20"', '7.50']
```

O CSV tem regras: um campo que contém o separador, aspas ou quebras de linha fica entre aspas, e uma aspa dentro dele é duplicada. O módulo `csv` conhece todas. Use-o sempre, para ler e para gravar.

## Ler com DictReader {#dictreader}

`DictReader` usa a primeira linha como nomes e devolve um dicionário por registro. O código fica legível e não depende da ordem das colunas:

```python
import csv

with open("produtos.csv", encoding="utf-8", newline="") as arquivo:
    produtos = list(csv.DictReader(arquivo))

print(produtos[0])
print(sum(float(produto["preco"]) for produto in produtos))
```

```saida
{'codigo': 'C1', 'nome': 'Café torrado', 'preco': '18.90'}
58.4
```

:::importante Tudo é texto
O CSV não tem tipos. `"18.90"`, `"2026-03-05"` e `"sim"` chegam como `str`. Converter e validar é tarefa do seu programa.
:::

## Gravar com DictWriter {#dictwriter}

```python
import csv

vendas = [
    {"dia": "2026-03-05", "produto": "Café", "total": 37.8},
    {"dia": "2026-03-06", "produto": 'Caneca "Bom dia", azul', "total": 32},
]
with open("vendas.csv", "w", encoding="utf-8", newline="") as arquivo:
    escritor = csv.DictWriter(arquivo, fieldnames=["dia", "produto", "total"])
    escritor.writeheader()
    escritor.writerows(vendas)
```

```texto gerado="vendas.csv"
dia,produto,total
2026-03-05,Café,37.8
2026-03-06,"Caneca ""Bom dia"", azul",32
```

As aspas foram colocadas só onde eram necessárias. `fieldnames` define quais colunas são gravadas e em que ordem. Uma chave que não esteja na lista gera `ValueError`, a menos que se informe `extrasaction="ignore"`.

### Por que newline="" {#newline}

O módulo `csv` controla as próprias quebras de linha. Sem `newline=""`, no Windows, cada linha gravada é seguida de uma **linha em branco**. Coloque sempre, na leitura e na escrita.

## CSV no Brasil: ponto e vírgula {#brasil}

Como a vírgula é o separador decimal em português, o Excel configurado para o Brasil separa os campos com `;`:

```texto arquivo="excel.csv"
Data;Descrição;Valor
05/03/2026;Salário;3.500,00
06/03/2026;Aluguel;-1.200,50
```

```python arquivo="importar_excel.py"
import csv
from datetime import datetime


def para_centavos(texto: str) -> int:
    """Converte '-1.200,50' em -120050."""
    return round(float(texto.replace(".", "").replace(",", ".")) * 100)


with open("excel.csv", encoding="utf-8-sig", newline="") as arquivo:
    for linha in csv.DictReader(arquivo, delimiter=";"):
        data = datetime.strptime(linha["Data"], "%d/%m/%Y").date()
        print(data, linha["Descrição"], para_centavos(linha["Valor"]))
```

```saida
2026-03-05 Salário 350000
2026-03-06 Aluguel -120050
```

Esta conversão serve para um arquivo em que você confia. O exemplo no fim do capítulo também recusa o que estiver fora do formato.

Para **gerar** um arquivo que o Excel brasileiro abra corretamente com dois cliques, são três cuidados:

| Cuidado | Motivo |
|---|---|
| `delimiter=";"` | Separa as colunas |
| `encoding="utf-8-sig"` | O Excel reconhece os acentos pela [marca inicial](09-arquivos-txt.html#bom) |
| Números com vírgula: `"12,50"` | Senão são tratados como texto ou lidos como outro número |

O formato "para Excel" serve às pessoas. Para trocar dados entre programas, prefira vírgula, ponto decimal, datas ISO e UTF-8 comum.

## Exemplo prático: importar vendas com relatório de erros {#exemplo-pratico}

```texto arquivo="loja.csv"
data,produto,quantidade,preco
2026-03-05,Café,2,18.90
2026-03-05,Chá,tres,7.50
2026-02-30,Caneca,1,32.00
2026-03-06,Café,1,18.90
2026-03-06,,1,5.00
2026-03-07,Caneca,2
2026-03-07,Chá,-2,7.50
2026-03-08,Café,1,0.00
2026-03-08,Bolo,1,inf
```

```python arquivo="importar.py"
import csv
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from typing import Self

COLUNAS = {"data", "produto", "quantidade", "preco"}


def para_centavos(texto: str) -> int:
    """Converte '18.90', '18.9' ou '18' em centavos, sem passar por float."""
    reais, _, centavos = texto.strip().partition(".")
    centavos = centavos.ljust(2, "0")
    if not (reais.isdecimal() and centavos.isdecimal()) or len(centavos) > 2:
        raise ValueError(f"preço inválido: {texto!r}")
    return int(reais) * 100 + int(centavos)


@dataclass(frozen=True)
class Venda:
    data: date
    produto: str
    quantidade: int
    centavos: int

    def __post_init__(self) -> None:
        if not self.produto:
            raise ValueError("produto vazio")
        if self.quantidade < 1:
            raise ValueError(f"quantidade inválida: {self.quantidade}")
        if self.centavos < 1:
            raise ValueError("o preço deve ser maior que zero")

    @classmethod
    def de_registro(cls, registro: dict) -> Self:
        """Converte uma linha do arquivo. Gera ValueError se algo estiver errado."""
        if None in registro or None in registro.values():
            raise ValueError("quantidade errada de campos")
        return cls(
            data=date.fromisoformat(registro["data"]),
            produto=registro["produto"].strip(),
            quantidade=int(registro["quantidade"]),
            centavos=para_centavos(registro["preco"]),
        )


def importar(linhas: Iterable[str]) -> tuple[list[Venda], list[str]]:
    """Devolve as vendas válidas e a descrição das linhas recusadas."""
    leitor = csv.DictReader(linhas)
    if faltam := COLUNAS - set(leitor.fieldnames or []):
        raise ValueError(f"Colunas ausentes: {', '.join(sorted(faltam))}")
    vendas, recusadas = [], []
    for registro in leitor:
        try:
            vendas.append(Venda.de_registro(registro))
        except ValueError as erro:
            recusadas.append(f"linha {leitor.line_num}: {erro}")
    return vendas, recusadas


with open("loja.csv", encoding="utf-8", newline="") as arquivo:
    vendas, recusadas = importar(arquivo)

print(f"{len(vendas)} vendas, R$ {sum(v.quantidade * v.centavos for v in vendas) / 100:.2f}")
for problema in recusadas:
    print("-", problema)
```

```saida
2 vendas, R$ 56.70
- linha 3: invalid literal for int() with base 10: 'tres'
- linha 4: day 30 must be in range 1..28 for month 2 in year 2026
- linha 6: produto vazio
- linha 7: quantidade errada de campos
- linha 8: quantidade inválida: -2
- linha 9: o preço deve ser maior que zero
- linha 10: preço inválido: 'inf'
```

**Análise.**

- As colunas são conferidas **antes** do laço. Um arquivo errado gera um erro claro, e não mil linhas recusadas.
- Quando faltam campos, `DictReader` preenche com `None`. Quando sobram, guarda os extras em uma lista na chave `None`. A primeira verificação cobre os dois casos.
- `leitor.line_num` informa a linha do **arquivo**, a mesma que a pessoa vê no editor.
- `importar` recebe linhas, e pode ser testada com uma lista de textos.
- `Venda` só existe se for válida, porque as regras estão no `__post_init__`. Depois da importação, nenhuma outra parte do programa precisa desconfiar dos dados.
- Um valor pode ter o tipo certo e ser absurdo: `-2` é um inteiro. Converter não basta. É preciso conferir também os limites.
- `float("inf")` é aceito pelo Python, e o arredondamento dele geraria `OverflowError`, que não é um `ValueError` e interromperia a importação inteira. `para_centavos` só aceita dígitos.

## Erros comuns {#erros-comuns}

**Esquecer `newline=""`.** Linhas em branco entre os registros, no Windows.

**Abrir, conferir no Excel e salvar.** O Excel pode transformar `00123` em `123`, e códigos como `1-2` em datas. Mantenha o original e trabalhe em uma cópia.

**Supor que a primeira coluna se chama `codigo`.** Com um BOM no início, ela se chama `\ufeffcodigo`, e `linha["codigo"]` gera `KeyError`. Leia com `utf-8-sig`.

**Exportar textos de desconhecidos direto para uma planilha.** Um campo que começa com `=`, `+`, `-` ou `@` pode ser executado como **fórmula** pelo Excel. Se os dados vierem de outras pessoas, coloque um apóstrofo antes desses valores.

## Boas práticas {#boas-praticas}

- Prefira `DictReader` e `DictWriter`.
- Converta cada linha em um objeto assim que for lida.
- Confira o resultado com um caso que tenha vírgula, aspas e acento no mesmo campo.

Para análises com milhões de linhas, existem bibliotecas externas, como a `pandas`. O módulo `csv` basta para a maior parte das tarefas do dia a dia.

## Exercícios {#exercicios}

:::exercicio basico Total de chuva
Some a coluna `mm` do arquivo abaixo.

```texto arquivo="chuva.csv"
dia,mm
segunda,12
terça,0
quarta,31
```

:::solucao
```python
import csv

total = 0
with open("chuva.csv", encoding="utf-8", newline="") as arquivo:
    for linha in csv.DictReader(arquivo):
        total += int(linha["mm"])
print(total)
```

```saida
43
```

`linha["mm"]` é um texto. Sem `int`, ocorreria `TypeError`.
:::
:::

:::exercicio basico Filtrar colunas e linhas
A partir de `produtos.csv`, gere `baratos.csv` só com nome e preço dos produtos abaixo de 20 reais.

:::solucao
```python
import csv

with open("produtos.csv", encoding="utf-8", newline="") as arquivo:
    baratos = [produto for produto in csv.DictReader(arquivo) if float(produto["preco"]) < 20]

with open("baratos.csv", "w", encoding="utf-8", newline="") as arquivo:
    escritor = csv.DictWriter(arquivo, fieldnames=["nome", "preco"], extrasaction="ignore")
    escritor.writeheader()
    escritor.writerows(baratos)
```

```texto gerado="baratos.csv"
nome,preco
Café torrado,18.90
"Chá, caixa com 20",7.50
```

`extrasaction="ignore"` descarta o código sem precisar montar outros dicionários.
:::
:::

:::exercicio intermediario Cruzar dois arquivos
`itens.csv` tem código e quantidade. Combine-o com `produtos.csv` e mostre o subtotal de cada item. Um código inexistente deve ser avisado.

```texto arquivo="itens.csv"
codigo,quantidade
C3,1
C1,2
C9,4
```

:::solucao
```python
import csv


def ler(caminho: str) -> list[dict[str, str]]:
    with open(caminho, encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


produtos = {produto["codigo"]: produto for produto in ler("produtos.csv")}
for item in ler("itens.csv"):
    produto = produtos.get(item["codigo"])
    if produto is None:
        print(item["codigo"], "não cadastrado")
        continue
    subtotal = int(item["quantidade"]) * float(produto["preco"])
    print(f"{produto['nome']:<18} {subtotal:>6.2f}")
```

```saida
Caneca "Bom dia"    32.00
Café torrado        37.80
C9 não cadastrado
```

Transformar a tabela de produtos em um dicionário pelo código evita percorrê-la a cada item. No módulo 10, o banco de dados fará esse cruzamento com uma instrução, `JOIN`.
:::
:::

:::exercicio desafiador Descobrir o separador
Escreva `ler_tabela(texto)`, que aceite arquivos separados por vírgula, ponto e vírgula ou tabulação, e devolva os registros como dicionários. Use a primeira linha para decidir. Recuse se nenhum separador for encontrado.

:::solucao
```python
import csv


def ler_tabela(texto: str) -> list[dict[str, str]]:
    """Lê um CSV cujo separador é descoberto pelo cabeçalho."""
    linhas = texto.removeprefix("\ufeff").splitlines()
    if not linhas:
        raise ValueError("Arquivo vazio.")
    separador = max(",;\t", key=linhas[0].count)
    if separador not in linhas[0]:
        raise ValueError("Nenhum separador reconhecido.")
    return list(csv.DictReader(linhas, delimiter=separador))


print(ler_tabela("nome;valor\nCafé;1,50\n"))
print(ler_tabela("nome\tvalor\nChá\t2"))
try:
    ler_tabela("só uma coluna\nx")
except ValueError as erro:
    print(erro)
```

```saida
[{'nome': 'Café', 'valor': '1,50'}]
[{'nome': 'Chá', 'valor': '2'}]
Nenhum separador reconhecido.
```

O cabeçalho é mais confiável que os dados, em que a vírgula pode ser decimal. O módulo tem `csv.Sniffer`, que tenta adivinhar o formato, mas às vezes erra. Separar com `splitlines` tem um limite: um campo que contenha uma quebra de linha seria partido. Ao ler de um arquivo, entregue o próprio arquivo ao `DictReader`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Listas de dicionários](/modulos/03-estruturas-de-dados/13-listas-de-dicionarios.html)
- [Arquivos JSON](11-json.html)
- Documentação oficial: [módulo `csv`](https://docs.python.org/pt-br/3/library/csv.html)

=== modulos/06-strings-datas-arquivos/11-json.html | Arquivos JSON | O formato que guarda listas e dicionários com todos os seus níveis, e que quase toda a internet usa para trocar dados.
## O que é {#o-que-e}

**JSON** (*JavaScript Object Notation*) é um formato de texto para dados **estruturados**: objetos dentro de objetos, listas dentro de listas. É o formato mais usado em APIs, configurações e aplicativos.

```json arquivo="livro.json"
{
  "titulo": "Vidas Secas",
  "ano": 1938,
  "preco": 39.9,
  "disponivel": true,
  "desconto": null,
  "autor": {"nome": "Graciliano Ramos"},
  "temas": ["sertão", "família"]
}
```

```python
import json

with open("livro.json", encoding="utf-8") as arquivo:
    livro = json.load(arquivo)

print(type(livro).__name__, livro["ano"] + 1, livro["disponivel"], livro["desconto"])
print(livro["autor"]["nome"], livro["temas"][0])
```

```saida
dict 1939 True None
Graciliano Ramos sertão
```

Depois de `json.load`, não há mais JSON: há dicionários, listas, textos e números comuns, com os **tipos corretos**. É a grande diferença em relação ao CSV, em que tudo chega como texto.

## Por que existe {#por-que-existe}

Um TXT ou um CSV guarda bem uma tabela. Um pedido com um cliente, vários itens e um endereço não é uma tabela: tem níveis. O JSON representa essa estrutura diretamente, é legível por pessoas e tem suporte em praticamente todas as linguagens.

## Como os tipos se correspondem {#tipos}

| Python | JSON | De volta ao Python |
|---|---|---|
| `dict` | objeto `{ }` | `dict` |
| `list` e `tuple` | lista `[ ]` | `list` |
| `str` | texto, só com aspas duplas | `str` |
| `int`, `float` | número | `int` ou `float` |
| `True`, `False` | `true`, `false` | `True`, `False` |
| `None` | `null` | `None` |
| `date`, `set`, `Decimal`, objetos seus | **não existe** | Ver o [próximo capítulo](12-serializacao.html) |

Duas perdas ocorrem em silêncio: uma tupla volta como **lista**, e as chaves de um dicionário são sempre **texto**:

```python
import json

original = {1: "um", 2: (10, 20)}
volta = json.loads(json.dumps(original))
print(volta)
print(volta.get(1), volta.get("1"))
```

```saida
{'1': 'um', '2': [10, 20]}
None um
```

## As quatro funções {#funcoes}

| | Texto na memória | Arquivo |
|---|---|---|
| Python para JSON | `json.dumps(dados)` | `json.dump(dados, arquivo)` |
| JSON para Python | `json.loads(texto)` | `json.load(arquivo)` |

O `s` no final é de *string*.

### Gravar de forma legível {#gravar}

```python
import json

dados = {"nome": "São Luís", "notas": [8, 9.5], "ativo": True}
print(json.dumps(dados))
with open("aluno.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=2)
```

```saida
{"nome": "S\u00e3o Lu\u00eds", "notas": [8, 9.5], "ativo": true}
```

```json gerado="aluno.json"
{
  "nome": "São Luís",
  "notas": [
    8,
    9.5
  ],
  "ativo": true
}
```

- `ensure_ascii=False` mantém os acentos. Sem ele, o arquivo continua válido, mas ilegível para pessoas.
- `indent=2` quebra e recua as linhas. Sem ele, tudo fica em uma só linha, o que é adequado para enviar pela rede.
- `sort_keys=True` ordena as chaves, útil para comparar duas versões de um arquivo.

## JSON não é Python {#nao-e-python}

A sintaxe é parecida, e as diferenças causam erros ao editar um arquivo à mão:

```python
import json

exemplos = {
    "aspas simples": "{'a': 1}",
    "vírgula no final": '{"a": 1,}',
    "True do Python": '{"a": True}',
    "comentário": '{"a": 1} // nota',
    "arquivo vazio": "",
}
for problema, texto in exemplos.items():
    try:
        json.loads(texto)
    except json.JSONDecodeError as erro:
        print(f"{problema}: {erro}")
```

```saida
aspas simples: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
vírgula no final: Illegal trailing comma before end of object: line 1 column 8 (char 7)
True do Python: Expecting value: line 1 column 7 (char 6)
comentário: Extra data: line 1 column 10 (char 9)
arquivo vazio: Expecting value: line 1 column 1 (char 0)
```

O erro é `json.JSONDecodeError`, um tipo de `ValueError`, e informa a linha e a coluna. `JSONDecodeError` na linha 1, coluna 1, quase sempre significa arquivo vazio ou que não é JSON.

## Percorrer dados desconhecidos {#percorrer}

O JSON de um serviço externo pode não ter todos os campos. Use `get` com um valor padrão para o que é opcional e `[]` para o que é obrigatório, em que um `KeyError` é a resposta correta:

```python
import json

texto = """
{"pedidos": [
  {"id": 1, "cliente": {"nome": "Ana"}, "itens": [{"preco": 10, "qtd": 2}, {"preco": 5}]},
  {"id": 2, "itens": []}
]}
"""
for pedido in json.loads(texto)["pedidos"]:
    cliente = pedido.get("cliente", {}).get("nome", "(sem cliente)")
    total = sum(item["preco"] * item.get("qtd", 1) for item in pedido["itens"])
    print(pedido["id"], cliente, total)
```

```saida
1 Ana 25
2 (sem cliente) 0
```

## Exemplo prático: preferências de um programa {#exemplo-pratico}

O programa tem preferências padrão. O arquivo do usuário pode não existir, conter só algumas delas ou ter valores inválidos:

```json arquivo="preferencias.json"
{"tema": "escuro", "fonte": "enorme", "antiga": true}
```

```python arquivo="preferencias.py"
import json
from pathlib import Path

PADRAO = {"tema": "claro", "fonte": 14, "salvar_ao_sair": True}


def carregar(caminho: Path) -> tuple[dict, list[str]]:
    """Combina o arquivo com os valores padrão. Devolve também os avisos."""
    if not caminho.exists():
        return dict(PADRAO), []
    lidas = json.loads(caminho.read_text(encoding="utf-8"))
    if not isinstance(lidas, dict):
        raise ValueError("O arquivo de preferências deve conter um objeto.")
    preferencias, avisos = dict(PADRAO), []
    for nome, valor in lidas.items():
        if nome not in PADRAO:
            avisos.append(f"{nome}: preferência desconhecida")
        elif type(valor) is not type(PADRAO[nome]):
            avisos.append(f"{nome}: valor inválido ({valor!r})")
        else:
            preferencias[nome] = valor
    return preferencias, avisos


def salvar(caminho: Path, preferencias: dict) -> None:
    texto = json.dumps(preferencias, ensure_ascii=False, indent=2)
    caminho.write_text(texto + "\n", encoding="utf-8")


caminho = Path("preferencias.json")
preferencias, avisos = carregar(caminho)
print(preferencias)
print(avisos)
preferencias["fonte"] = 18
salvar(caminho, preferencias)
```

```saida
{'tema': 'escuro', 'fonte': 14, 'salvar_ao_sair': True}
["fonte: valor inválido ('enorme')", 'antiga: preferência desconhecida']
```

```json gerado="preferencias.json"
{
  "tema": "escuro",
  "fonte": 18,
  "salvar_ao_sair": true
}
```

**Análise.**

- Ao acrescentar uma preferência em uma versão futura, basta incluí-la em `PADRAO`. Os arquivos antigos continuam servindo.
- `type(...) is not type(...)` é usado em vez de `isinstance` porque `True` é um `int` em Python, e `"fonte": true` seria aceito.
- Um valor inválido não derruba o programa nem é aceito: usa-se o padrão, com um aviso.
- `json.dumps` é chamado **antes** de abrir o arquivo. Se algum valor não puder ser convertido, o arquivo existente não é apagado. Com `json.dump` direto no arquivo aberto em modo `"w"`, ele ficaria pela metade.

## Erros comuns {#erros-comuns}

**Confundir `load` e `loads`.** `json.load("livro.json")` tenta ler o **texto** como se fosse um arquivo: `AttributeError: 'str' object has no attribute 'read'`.

**Montar JSON com f-strings.** Uma aspa no nome do cliente invalida tudo. Use sempre `json.dumps`.

**Acrescentar com `"a"`.** Dois objetos seguidos não formam um JSON válido. Leia, altere e grave de novo.

**Gravar um conjunto.** `TypeError: Object of type set is not JSON serializable`. Converta com `sorted(conjunto)`.

## Boas práticas {#boas-praticas}

- Use sempre `encoding="utf-8"` e, para arquivos lidos por pessoas, `ensure_ascii=False` e `indent=2`.
- Não guarde senhas nem chaves em arquivos JSON que serão compartilhados.
- Trate dados externos como não confiáveis: confira a estrutura antes de usar.

:::pratica JSON em linhas
Para registros que só crescem, existe a convenção **JSON Lines**: um objeto por linha, sem colchetes em volta. Cada linha é lida com `json.loads`, e uma nova é acrescentada com o modo `"a"`.
:::

## Exercícios {#exercicios}

:::exercicio basico Guardar preferências
Grave o dicionário `{"tema": "escuro", "fonte": 14}` em `preferencias.json`. Depois, leia o arquivo e mostre só o tema.

:::solucao
```python
import json
from pathlib import Path

caminho = Path("preferencias.json")
caminho.write_text(json.dumps({"tema": "escuro", "fonte": 14}), encoding="utf-8")

lidas = json.loads(caminho.read_text(encoding="utf-8"))
print(lidas["tema"])
```

```saida
escuro
```

`dumps` transforma em texto, e `loads` faz o caminho de volta.
:::
:::

:::exercicio basico Válido ou inválido?
(1) `{"a": 1, "b": [1, 2]}`; (2) `{a: 1}`; (3) `["x", null]`; (4) `{"a": 'x'}`; (5) `42`; (6) `{"nota": 09}`.

:::solucao
Válidos: 1, 3 e 5. Um número sozinho é um JSON válido. Em 2, falta a aspa da chave. Em 4, as aspas são simples. Em 6, números não podem começar com zero.
:::
:::

:::exercicio intermediario De CSV para JSON
Converta a tabela em uma lista de objetos, com os tipos corretos: a nota como número, e `sim` ou `não` como booleano.

```texto arquivo="alunos.csv"
nome,nota,ativo
Ana,9.5,sim
Rui,7,não
```

:::solucao
```python
import csv
import json
from pathlib import Path

with open("alunos.csv", encoding="utf-8", newline="") as arquivo:
    alunos = [
        {"nome": linha["nome"], "nota": float(linha["nota"]), "ativo": linha["ativo"] == "sim"}
        for linha in csv.DictReader(arquivo)
    ]
texto = json.dumps(alunos, ensure_ascii=False, indent=2)
Path("alunos.json").write_text(texto + "\n", encoding="utf-8")
```

```json gerado="alunos.json"
[
  {
    "nome": "Ana",
    "nota": 9.5,
    "ativo": true
  },
  {
    "nome": "Rui",
    "nota": 7.0,
    "ativo": false
  }
]
```

A conversão dos tipos é sua: o módulo `csv` não tem como saber que `sim` é um booleano.
:::
:::

:::exercicio desafiador Comparar versões
Escreva `diferencas(antes, depois)`, que compara dois objetos JSON em qualquer profundidade e devolve linhas como `cliente.cidade: 'Natal' -> 'Recife'`. Use `(ausente)` quando a chave só existir em um deles. Listas são comparadas como um valor só.

:::solucao
```python
def diferencas(antes: dict, depois: dict, caminho: str = "") -> list[str]:
    """Lista as mudanças entre dois dicionários, em qualquer profundidade."""
    mudancas = []
    for chave in sorted(antes.keys() | depois.keys()):
        nome = f"{caminho}{chave}"
        if isinstance(antes.get(chave), dict) and isinstance(depois.get(chave), dict):
            mudancas += diferencas(antes[chave], depois[chave], nome + ".")
            continue
        velho = repr(antes[chave]) if chave in antes else "(ausente)"
        novo = repr(depois[chave]) if chave in depois else "(ausente)"
        if velho != novo:
            mudancas.append(f"{nome}: {velho} -> {novo}")
    return mudancas


antes = {"id": 1, "cliente": {"nome": "Ana", "cidade": "Natal"}, "itens": [1, 2], "obs": None}
depois = {"id": 1, "cliente": {"nome": "Ana", "cidade": "Recife"}, "itens": [1, 2, 3], "pago": True}
for linha in diferencas(antes, depois):
    print(linha)
```

```saida
cliente.cidade: 'Natal' -> 'Recife'
itens: [1, 2] -> [1, 2, 3]
obs: None -> (ausente)
pago: (ausente) -> True
```

A [recursão](/modulos/04-funcoes/10-recursao.html) acompanha a estrutura dos dados. Testar com `in`, e não com `get`, distingue uma chave ausente de uma com valor `None`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Estruturas aninhadas](/modulos/03-estruturas-de-dados/12-estruturas-aninhadas.html)
- [Serialização e desserialização](12-serializacao.html)
- Documentação oficial: [módulo `json`](https://docs.python.org/pt-br/3/library/json.html)

=== modulos/06-strings-datas-arquivos/12-serializacao.html | Serialização e desserialização | Levar objetos com datas, classes e relações para o disco e trazê-los de volta exatamente iguais.
## O que é {#o-que-e}

**Serializar** é converter um objeto da memória em uma sequência que possa ser gravada ou transmitida. **Desserializar** é reconstruir o objeto a partir dela.

<figure class="diagrama"><svg viewBox="0 0 700 200" role="img" aria-label="Serializar: objeto, dicionário simples, texto JSON, arquivo. Desserializar: o caminho inverso, com validação ao criar o objeto">
<rect class="d-aqui" x="10" y="70" width="135" height="58" rx="6"/><text class="meio forte" x="77" y="94">objeto</text><text class="meio mono peq" x="77" y="114">Tarefa(...)</text>
<rect class="d-azul" x="195" y="70" width="135" height="58" rx="6"/><text class="meio forte" x="262" y="94">dados simples</text><text class="meio mono peq" x="262" y="114">dict, list, str</text>
<rect class="d-azul" x="380" y="70" width="135" height="58" rx="6"/><text class="meio forte" x="447" y="94">texto</text><text class="meio mono peq" x="447" y="114">JSON</text>
<rect class="d-caixa" x="565" y="70" width="125" height="58" rx="6"/><text class="meio forte" x="627" y="94">disco ou rede</text><text class="meio mono peq" x="627" y="114">bytes</text>
<path class="d-seta" d="M145 86H192"/><path class="d-seta" d="M330 86H377"/><path class="d-seta" d="M515 86H562"/>
<path class="d-seta" d="M565 114H518"/><path class="d-seta" d="M380 114H333"/><path class="d-seta" d="M195 114H148"/>
<text class="meio mono peq" x="170" y="50">para_dict</text><text class="meio mono peq" x="355" y="50">dumps</text><text class="meio mono peq" x="540" y="50">write</text><text class="meio forte" x="355" y="26">serializar</text>
<text class="meio mono peq" x="540" y="154">read</text><text class="meio mono peq" x="355" y="154">loads</text><text class="meio mono peq" x="170" y="154">de_dict</text><text class="meio forte" x="355" y="182">desserializar</text>
</svg><figcaption>Cada etapa tem uma volta correspondente. A que você escreve é a primeira: entre o objeto e os dados simples.</figcaption></figure>

## Por que existe {#por-que-existe}

O `json` só conhece os [tipos básicos](11-json.html#tipos). Ele não sabe o que é uma `Tarefa`, nem uma data:

```python erro="TypeError"
import json
from datetime import date

print(json.dumps({"prazo": date(2026, 3, 5)}))
```

A mensagem é `Object of type date is not JSON serializable`. Alguém precisa decidir **como** uma data vira texto e, na volta, **qual** texto deve virar data. Essa decisão pertence ao seu programa.

## Da dataclass ao dicionário {#dataclass}

Para dataclasses simples, [`asdict`](/modulos/05-poo/18-dataclasses.html#asdict) resolve a ida, e `Classe(**dados)`, a volta. Com datas ou objetos internos, escreva dois métodos que se completam:

```python arquivo="tarefas.py"
import json
from dataclasses import dataclass
from datetime import date
from typing import Self


@dataclass(frozen=True)
class Tarefa:
    titulo: str
    prazo: date | None = None
    etiquetas: frozenset[str] = frozenset()

    def para_dict(self) -> dict:
        """Converte em dados que o JSON aceita."""
        return {
            "titulo": self.titulo,
            "prazo": self.prazo.isoformat() if self.prazo else None,
            "etiquetas": sorted(self.etiquetas),
        }

    @classmethod
    def de_dict(cls, dados: dict) -> Self:
        """Reconstrói a tarefa. É o inverso de para_dict."""
        return cls(
            titulo=dados["titulo"],
            prazo=date.fromisoformat(dados["prazo"]) if dados["prazo"] else None,
            etiquetas=frozenset(dados["etiquetas"]),
        )


tarefas = [Tarefa("Estudar", date(2026, 3, 5), frozenset({"python", "curso"})), Tarefa("Descansar")]
texto = json.dumps([tarefa.para_dict() for tarefa in tarefas], ensure_ascii=False)
print(texto)
volta = [Tarefa.de_dict(dados) for dados in json.loads(texto)]
print(volta == tarefas)
```

```saida
[{"titulo": "Estudar", "prazo": "2026-03-05", "etiquetas": ["curso", "python"]}, {"titulo": "Descansar", "prazo": null, "etiquetas": []}]
True
```

- As datas vão em ISO 8601, e o conjunto, como lista ordenada. A ordem fixa evita que o arquivo mude sem que os dados tenham mudado.
- `de_dict` é um [construtor alternativo](/modulos/05-poo/13-classmethod-e-staticmethod.html#construtores).
- A última linha é o teste essencial, chamado de **ida e volta** (*round trip*): o que volta precisa ser igual ao que foi. Dataclasses facilitam, porque comparam por valor.

### O parâmetro default {#default}

Quando só a ida interessa, `json.dumps` aceita uma função que converte os tipos desconhecidos:

```python
import json
from datetime import date
from decimal import Decimal


def converter(valor: object) -> object:
    if isinstance(valor, date):
        return valor.isoformat()
    if isinstance(valor, (Decimal, set)):
        return str(valor) if isinstance(valor, Decimal) else sorted(valor)
    raise TypeError(f"Não sei converter {type(valor).__name__}")


print(json.dumps({"dia": date(2026, 3, 5), "total": Decimal("19.90"), "ids": {3, 1}}, default=converter))
```

```saida
{"dia": "2026-03-05", "total": "19.90", "ids": [1, 3]}
```

Na volta, tudo será texto e lista. Termine sempre com o `raise`: sem ele, um tipo esquecido viraria `null`, em silêncio.

## Relações entre objetos {#relacoes}

O JSON guarda **valores**, e não referências. Se dois pedidos apontam para o mesmo cliente, gravar o cliente dentro de cada um cria duas cópias, que voltam como dois objetos diferentes. O caminho é gravar cada coisa uma vez e ligar pelos códigos:

```texto
{
  "clientes": {"c1": {"nome": "Ana"}},
  "pedidos": [{"id": 1, "cliente": "c1"}, {"id": 2, "cliente": "c1"}]
}
```

Na leitura, os clientes são criados primeiro, e cada pedido recebe o objeto correspondente ao código. Os bancos de dados, no módulo 10, organizam-se exatamente assim.

## O formato vai mudar: versão {#versao}

Daqui a seis meses, a classe terá um campo novo, e os arquivos antigos não. Grave um número de **versão** junto com os dados e converta os antigos ao ler:

```python
import json


def ler_contatos(texto: str) -> list[dict]:
    """Aceita a versão 1, só com nomes, e a 2, com nome e telefone."""
    dados = json.loads(texto)
    versao = dados.get("versao", 1)
    if versao == 1:
        return [{"nome": nome, "telefone": None} for nome in dados["contatos"]]
    if versao == 2:
        return dados["contatos"]
    raise ValueError(f"Arquivo criado por uma versão mais nova do programa ({versao}).")


print(ler_contatos('{"contatos": ["Ana"]}'))
print(ler_contatos('{"versao": 2, "contatos": [{"nome": "Rui", "telefone": "9999"}]}'))
```

```saida
[{'nome': 'Ana', 'telefone': None}]
[{'nome': 'Rui', 'telefone': '9999'}]
```

O restante do programa só conhece o formato atual.

## Exemplo prático: o estoque que sobrevive {#exemplo-pratico}

O [projeto do módulo 5](/modulos/05-poo/23-projeto-estoque.html) perdia tudo ao fechar. Esta versão reduzida mostra como guardá-lo. A dificuldade é o [polimorfismo](/modulos/05-poo/12-polimorfismo.html): na volta, cada movimentação precisa ser da classe certa.

```python arquivo="estoque_json.py"
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Movimentacao:
    quantidade: int
    motivo: str

    def __post_init__(self) -> None:
        if self.quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")


class Entrada(Movimentacao):
    SINAL = 1


class Saida(Movimentacao):
    SINAL = -1


TIPOS = {"entrada": Entrada, "saida": Saida}


class Produto:
    def __init__(self, codigo: str, nome: str) -> None:
        self.codigo = codigo
        self.nome = nome
        self._historico: list[Movimentacao] = []

    @property
    def quantidade(self) -> int:
        return sum(m.SINAL * m.quantidade for m in self._historico)

    def registrar(self, movimentacao: Movimentacao) -> None:
        if self.quantidade + movimentacao.SINAL * movimentacao.quantidade < 0:
            raise ValueError(f"Estoque insuficiente de {self.nome}.")
        self._historico.append(movimentacao)

    def para_dict(self) -> dict:
        nomes = {classe: nome for nome, classe in TIPOS.items()}
        return {
            "codigo": self.codigo,
            "nome": self.nome,
            "historico": [
                {"tipo": nomes[type(m)], "quantidade": m.quantidade, "motivo": m.motivo}
                for m in self._historico
            ],
        }

    @classmethod
    def de_dict(cls, dados: dict) -> "Produto":
        produto = cls(dados["codigo"], dados["nome"])
        for item in dados["historico"]:
            classe = TIPOS[item["tipo"]]
            produto.registrar(classe(item["quantidade"], item["motivo"]))
        return produto


cafe = Produto("C1", "Café")
cafe.registrar(Entrada(20, "compra"))
cafe.registrar(Saida(3, "venda"))
caminho = Path("estoque.json")
caminho.write_text(json.dumps([cafe.para_dict()], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

lidos = [Produto.de_dict(dados) for dados in json.loads(caminho.read_text(encoding="utf-8"))]
print(lidos[0].nome, lidos[0].quantidade)

adulterado = {"codigo": "C2", "nome": "Chá", "historico": [{"tipo": "saida", "quantidade": 5, "motivo": "?"}]}
try:
    Produto.de_dict(adulterado)
except ValueError as erro:
    print("Arquivo inválido:", erro)
```

```saida
Café 17
Arquivo inválido: Estoque insuficiente de Chá.
```

```json gerado="estoque.json"
[
  {
    "codigo": "C1",
    "nome": "Café",
    "historico": [
      {
        "tipo": "entrada",
        "quantidade": 20,
        "motivo": "compra"
      },
      {
        "tipo": "saida",
        "quantidade": 3,
        "motivo": "venda"
      }
    ]
  }
]
```

**Análise.**

- O campo `tipo` guarda um nome, e o dicionário `TIPOS` diz a que classe ele corresponde. Só as classes listadas podem ser criadas.
- `de_dict` usa `registrar`, e não acrescenta direto à lista. Assim, um arquivo alterado à mão passa pelas **mesmas regras** que protegem o programa.
- A quantidade não é gravada. Ela é calculada a partir do histórico, e gravá-la criaria a possibilidade de divergência.

## pickle: prático e perigoso {#pickle}

O módulo `pickle` serializa quase qualquer objeto do Python, sem conversões:

```python
import pickle
from datetime import date

dados = {"prazo": date(2026, 3, 5), "ids": {1, 2}}
gravado = pickle.dumps(dados)
print(type(gravado).__name__, pickle.loads(gravado) == dados)
```

```saida
bytes True
```

:::importante Nunca abra um pickle de origem desconhecida
`pickle.loads` pode **executar código** contido nos dados. Um arquivo malicioso assume o controle do programa só por ser carregado. Use `pickle` apenas com arquivos que o próprio programa gerou e que ninguém mais pôde alterar.
:::

Além da segurança, o formato só serve ao Python, não é legível e pode deixar de abrir se a classe mudar de nome ou de lugar.

| | JSON | CSV | pickle |
|---|---|---|---|
| Legível por pessoas | Sim | Sim | Não |
| Outras linguagens | Sim | Sim | Não |
| Estruturas com níveis | Sim | Não | Sim |
| Tipos do Python | Básicos | Só texto | Quase todos |
| Seguro com dados externos | Sim | Sim | **Não** |
| Bom para | Dados do programa, APIs | Tabelas, planilhas | Cache local e temporário |

Na dúvida, JSON.

## Erros comuns {#erros-comuns}

**Gravar `vars(objeto)` ou `__dict__`.** Os atributos internos, como `_historico`, viram parte do formato, e renomeá-los quebra os arquivos antigos.

**Usar `default=str` para tudo.** Funciona na ida, inclusive para o que não deveria: um objeto vira `<Produto object at 0x...>`, impossível de recuperar.

**Confiar no arquivo.** Ele pode ter sido editado, truncado ou criado por outra versão. Valide na leitura.

**Não testar a volta.** Gravar sem erro não prova que os dados podem ser recuperados.

## Boas práticas {#boas-praticas}

- Escreva `para_dict` e `de_dict` juntos e mantenha um teste de ida e volta.
- Grave a versão do formato desde o primeiro dia.
- Mantenha a serialização longe das regras. Em programas maiores, ela fica em classes próprias, e é assim que o projeto deste módulo faz.

## Exercícios {#exercicios}

:::exercicio basico O que se perde?
O que muda quando estes valores passam por `json.loads(json.dumps(x))`? (1) `(1, 2)`; (2) `{"a": None}`; (3) `{10: "x"}`; (4) `"ação"`; (5) `3.0`; (6) `{1, 2}`.

:::solucao
(1) Vira a lista `[1, 2]`. (2) Nada. (3) A chave vira `"10"`. (4) Nada: o texto gravado tem `\u00e7`, mas volta igual. (5) Nada. (6) Gera `TypeError` na ida.
:::
:::

:::exercicio intermediario Ida e volta
Crie `Evento(nome, inicio: datetime, duracao: timedelta)` com `para_dict` e `de_dict`, e prove que a volta é igual.

:::solucao
```python
import json
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Self


@dataclass(frozen=True)
class Evento:
    nome: str
    inicio: datetime
    duracao: timedelta

    def para_dict(self) -> dict:
        return {
            "nome": self.nome,
            "inicio": self.inicio.isoformat(),
            "duracao_segundos": self.duracao.total_seconds(),
        }

    @classmethod
    def de_dict(cls, dados: dict) -> Self:
        return cls(
            dados["nome"],
            datetime.fromisoformat(dados["inicio"]),
            timedelta(seconds=dados["duracao_segundos"]),
        )


aula = Evento("Aula", datetime(2026, 3, 5, 19, 30), timedelta(hours=1, minutes=45))
texto = json.dumps(aula.para_dict())
print(texto)
print(Evento.de_dict(json.loads(texto)) == aula)
```

```saida
{"nome": "Aula", "inicio": "2026-03-05T19:30:00", "duracao_segundos": 6300.0}
True
```

O nome `duracao_segundos` inclui a unidade. Quem ler o arquivo daqui a um ano não precisará adivinhar se são minutos.
:::
:::

:::exercicio desafiador Árvore de pastas
Uma `Pasta` tem nome e filhos, que são outras pastas. Escreva a ida e a volta para qualquer profundidade e um método `total()`, que conta as pastas.

:::solucao
```python
from dataclasses import dataclass, field
from typing import Self


@dataclass
class Pasta:
    nome: str
    filhos: list["Pasta"] = field(default_factory=list)

    def total(self) -> int:
        return 1 + sum(filho.total() for filho in self.filhos)

    def para_dict(self) -> dict:
        return {"nome": self.nome, "filhos": [filho.para_dict() for filho in self.filhos]}

    @classmethod
    def de_dict(cls, dados: dict) -> Self:
        return cls(dados["nome"], [cls.de_dict(filho) for filho in dados["filhos"]])


raiz = Pasta("casa", [Pasta("fotos", [Pasta("2025"), Pasta("2026")]), Pasta("notas")])
volta = Pasta.de_dict(raiz.para_dict())
print(volta == raiz, volta.total())
print(volta.filhos[0].filhos[1])
```

```saida
True 5
Pasta(nome='2026', filhos=[])
```

Cada objeto cuida da própria conversão e pede o mesmo aos filhos. `asdict` faria a ida sozinho, mas a volta, `Pasta(**dados)`, deixaria os filhos como dicionários.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Arquivos JSON](11-json.html)
- [Dataclasses](/modulos/05-poo/18-dataclasses.html)
- Documentação oficial: [módulo `pickle`](https://docs.python.org/pt-br/3/library/pickle.html) e [persistência de dados](https://docs.python.org/pt-br/3/library/persistence.html)

=== modulos/06-strings-datas-arquivos/13-pathlib.html | Caminhos com pathlib | Montar, decompor e consultar caminhos como objetos, em vez de colar textos com barras.
## O que é {#o-que-e}

Um **caminho** indica onde um arquivo ou pasta está. O módulo `pathlib` o representa com a classe `Path`, que conhece suas partes e sabe consultar o disco.

```python
from pathlib import Path

caminho = Path("dados") / "2026" / "vendas.csv"
print(caminho.name, caminho.suffix, caminho.parent.name)
print(caminho.exists())
```

```saida
vendas.csv .csv 2026
False
```

O operador `/` une partes de um caminho. É um [método especial](/modulos/05-poo/17-len-eq-lt.html#outros), `__truediv__`, redefinido com um significado evidente.

## Por que existe {#por-que-existe}

Montar caminhos como texto causa três problemas: barras duplicadas ou ausentes, diferenças entre sistemas (o Windows usa `\`, os demais, `/`) e fatias confusas para descobrir a extensão. `Path` resolve os três. O mesmo código funciona em qualquer sistema:

| Com textos | Com `pathlib` |
|---|---|
| `pasta + "/" + nome` | `pasta / nome` |
| `caminho.split("/")[-1]` | `caminho.name` |
| `caminho[:-4] + ".json"` | `caminho.with_suffix(".json")` |
| `os.path.exists(caminho)` | `caminho.exists()` |

O módulo mais antigo, `os.path`, faz parte das mesmas tarefas com funções sobre textos. Você o encontrará em código existente. Para código novo, use `pathlib`.

## Relativo e absoluto {#relativo-e-absoluto}

- Um caminho **absoluto** começa na raiz: `C:\estudos\notas.txt` ou `/home/ana/notas.txt`. Vale de qualquer lugar.
- Um caminho **relativo** parte da [pasta de trabalho](06-leitura-de-arquivos.html#onde): `dados/notas.txt`.

```python
from pathlib import Path

print(Path("notas.txt").is_absolute(), Path.cwd().is_absolute())
print(Path("notas.txt").resolve() == Path.cwd() / "notas.txt")
print(Path("a/b/../c").as_posix())
```

```saida
False True
True
a/b/../c
```

| Expressão | Devolve |
|---|---|
| `Path.cwd()` | A pasta de trabalho |
| `Path.home()` | A pasta do usuário |
| `Path(__file__).parent` | A pasta do programa |
| `caminho.resolve()` | O caminho absoluto, com os `..` resolvidos |

Dois pontos seguidos significam "a pasta acima". `resolve` os elimina.

## As partes de um caminho {#partes}

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="Partes do caminho dados/2026/vendas.final.csv: parent é dados/2026, name é vendas.final.csv, stem é vendas.final, suffix é .csv">
<rect class="d-caixa" x="30" y="70" width="230" height="44" rx="6"/><text class="meio mono" x="145" y="97">dados/2026</text><text class="meio mono" x="275" y="97">/</text>
<rect class="d-aqui" x="290" y="70" width="260" height="44" rx="6"/><text class="meio mono" x="420" y="97">vendas.final</text><rect class="d-azul" x="550" y="70" width="110" height="44" rx="6"/><text class="meio mono" x="605" y="97">.csv</text>
<path class="d-linha" d="M290 58V48H660V58"/><text class="meio mono" x="475" y="38">name</text>
<path class="d-linha" d="M30 126V136H260V126"/><text class="meio mono" x="145" y="158">parent</text>
<path class="d-linha" d="M290 126V136H546V126"/><text class="meio mono" x="418" y="158">stem</text>
<path class="d-linha" d="M554 126V136H660V126"/><text class="meio mono" x="607" y="158">suffix</text>
</svg><figcaption>Só a última extensão faz parte de suffix. O restante fica em stem.</figcaption></figure>

```python
from pathlib import Path

caminho = Path("dados/2026/vendas.final.csv")
print(caminho.name, "|", caminho.stem, "|", caminho.suffix, "|", caminho.suffixes)
print(caminho.parts)
print(caminho.with_suffix(".json").name, caminho.with_name("total.csv").name)
print(caminho.with_stem(caminho.stem + "-copia").name)
print(caminho.parent.as_posix(), caminho.parent.parent.as_posix())
```

```saida
vendas.final.csv | vendas.final | .csv | ['.final', '.csv']
('dados', '2026', 'vendas.final.csv')
vendas.final.json total.csv
vendas.final-copia.csv
dados/2026 dados
```

Nenhuma dessas operações toca o disco. Elas calculam um caminho novo, que pode nem existir. `Path` é imutável, como as strings.

Ao exibir um `Path` no Windows, as barras aparecem como `\`. `as_posix()` mostra sempre com `/`, útil para gravar caminhos que serão lidos em outro sistema.

## Consultar o disco {#consultar}

```python
from datetime import datetime
from pathlib import Path

caminho = Path("teste.txt")
caminho.write_text("olá\n", encoding="utf-8", newline="\n")
print(caminho.exists(), caminho.is_file(), caminho.is_dir())
informacoes = caminho.stat()
print(informacoes.st_size, "bytes")
modificado = datetime.fromtimestamp(informacoes.st_mtime)
print(modificado.date() == datetime.now().date())
```

```saida
True True False
5 bytes
True
```

`st_size` conta bytes: o `á` ocupa dois. `st_mtime` é o instante da última modificação, em segundos desde 1970, e `fromtimestamp` o converte em data.

## Ler e gravar {#ler-e-gravar}

| Método | Equivale a |
|---|---|
| `caminho.read_text(encoding="utf-8")` | Abrir, ler tudo e fechar |
| `caminho.write_text(texto, encoding="utf-8")` | Abrir em `"w"`, gravar e fechar |
| `caminho.read_bytes()`, `caminho.write_bytes(dados)` | O mesmo, em modo binário |
| `caminho.open("a", encoding="utf-8")` | `open(caminho, "a", ...)` |

`open` também aceita um `Path` diretamente.

## Exemplo prático: o lugar certo para cada arquivo {#exemplo-pratico}

```python arquivo="organizacao.py"
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
DADOS = RAIZ / "dados"


def caminho_do_relatorio(nome: str, dia: date, extensao: str = "txt") -> Path:
    """Devolve dados/2026/03/2026-03-05-nome.txt, criando as pastas."""
    pasta = DADOS / f"{dia:%Y}" / f"{dia:%m}"
    pasta.mkdir(parents=True, exist_ok=True)
    return pasta / f"{dia.isoformat()}-{nome}.{extensao}"


def sem_conflito(caminho: Path) -> Path:
    """Se o arquivo existir, acrescenta (2), (3)... ao nome."""
    candidato, numero = caminho, 2
    while candidato.exists():
        candidato = caminho.with_stem(f"{caminho.stem} ({numero})")
        numero += 1
    return candidato


for _ in range(3):
    destino = sem_conflito(caminho_do_relatorio("vendas", date(2026, 3, 5)))
    destino.write_text("...\n", encoding="utf-8")
    print(destino.relative_to(RAIZ).as_posix())
```

```saida
dados/2026/03/2026-03-05-vendas.txt
dados/2026/03/2026-03-05-vendas (2).txt
dados/2026/03/2026-03-05-vendas (3).txt
```

**Análise.**

- `RAIZ` é definida uma vez, a partir de `__file__`. O programa funciona de qualquer pasta de trabalho.
- `relative_to` calcula a parte do caminho a partir de outra pasta. É ideal para mensagens, porque omite o que não interessa.
- Datas ISO no nome fazem a ordem alfabética coincidir com a cronológica.
- `with_stem` recebe sempre o nome **original**. Se usasse o `candidato`, o resultado seria `vendas (2) (3)`.

## Erros comuns {#erros-comuns}

**Somar texto.** `Path("dados") + "x"` gera `TypeError`. Use `/`.

**Começar a segunda parte com barra.** `Path("dados") / "/vendas.csv"` resulta em `/vendas.csv`: um caminho absoluto substitui o que veio antes.

**Aceitar um nome digitado sem conferir.** Com `PASTA / nome`, o texto `../../senhas.txt` sai da pasta. Confira o resultado:

```python
from pathlib import Path


def dentro_de(pasta: Path, nome: str) -> Path:
    """Devolve o caminho, ou recusa se ele escapar da pasta."""
    destino = (pasta / nome).resolve()
    if not destino.is_relative_to(pasta.resolve()):
        raise ValueError(f"Nome não permitido: {nome}")
    return destino


print(dentro_de(Path("notas"), "aula.txt").name)
try:
    dentro_de(Path("notas"), "../segredo.txt")
except ValueError as erro:
    print(erro)
```

```saida
aula.txt
Nome não permitido: ../segredo.txt
```

## Boas práticas {#boas-praticas}

- Receba e devolva `Path` nas suas funções. Converta textos na entrada.
- Nunca escreva caminhos da sua máquina, como `C:\Users\ana\...`, no código.
- Nomes de arquivos sem acentos e sem espaços dão menos trabalho no terminal e em outros sistemas.

## Exercícios {#exercicios}

:::exercicio basico Montar um caminho
Com `/`, monte o caminho `fotos/2026/praia.jpg`. Mostre o nome do arquivo, a extensão e como ficaria o nome em `.png`.

:::solucao
```python
from pathlib import Path

foto = Path("fotos") / "2026" / "praia.jpg"
print(foto.name)
print(foto.suffix)
print(foto.with_suffix(".png").name)
```

```saida
praia.jpg
.jpg
praia.png
```

Nada disso consulta o disco. A foto não precisa existir.
:::
:::

:::exercicio basico Partes
Para `Path("backup/2026-03.tar.gz")`, diga `name`, `stem`, `suffix`, `parent.name` e `with_suffix("").name`.

:::solucao
`2026-03.tar.gz`, `2026-03.tar`, `.gz`, `backup` e `2026-03.tar`. `with_suffix("")` remove só a última extensão.
:::
:::

:::exercicio intermediario Tamanho legível
Escreva `tamanho(caminho)`, que devolve `"512 B"`, `"1.5 KB"` ou `"3.0 MB"`.

:::solucao
```python
from pathlib import Path


def tamanho(caminho: Path) -> str:
    valor = float(caminho.stat().st_size)
    for unidade in ("B", "KB", "MB", "GB"):
        if valor < 1024 or unidade == "GB":
            break
        valor /= 1024
    return f"{valor:.0f} B" if unidade == "B" else f"{valor:.1f} {unidade}"


arquivo = Path("a.bin")
for quantidade in (512, 1536, 3 * 1024 * 1024):
    arquivo.write_bytes(bytes(quantidade))
    print(tamanho(arquivo))
```

```saida
512 B
1.5 KB
3.0 MB
```

`bytes(512)` cria 512 bytes com valor zero.
:::
:::

:::exercicio desafiador Salvar sem sobrescrever
Escreva `arquivar(caminho, dia)`, que renomeia `notas.txt` para `notas-2026-03-05.txt` na subpasta `arquivo`, criando-a se for preciso. Se já houver um arquivo com esse nome, acrescente `-2`, `-3`. Devolva o novo caminho.

:::solucao
```python
from datetime import date
from pathlib import Path


def arquivar(caminho: Path, dia: date) -> Path:
    """Move o arquivo para a subpasta 'arquivo', com a data no nome."""
    pasta = caminho.parent / "arquivo"
    pasta.mkdir(exist_ok=True)
    base = f"{caminho.stem}-{dia.isoformat()}"
    destino, numero = pasta / f"{base}{caminho.suffix}", 2
    while destino.exists():
        destino = pasta / f"{base}-{numero}{caminho.suffix}"
        numero += 1
    return caminho.rename(destino)


for texto in ("primeira", "segunda"):
    Path("notas.txt").write_text(texto, encoding="utf-8")
    print(arquivar(Path("notas.txt"), date(2026, 3, 5)).as_posix())
print(Path("notas.txt").exists())
```

```saida
arquivo/notas-2026-03-05.txt
arquivo/notas-2026-03-05-2.txt
False
```

`rename` devolve o caminho novo. No Windows, ele falha se o destino existir. No Linux e no macOS, substitui sem avisar. O laço evita depender dessa diferença.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Manipulação de diretórios](14-diretorios.html)
- [Leitura: onde o Python procura](06-leitura-de-arquivos.html#onde)
- Documentação oficial: [módulo `pathlib`](https://docs.python.org/pt-br/3/library/pathlib.html)

=== modulos/06-strings-datas-arquivos/14-diretorios.html | Manipulação de diretórios | Criar, listar, procurar, mover e apagar pastas e arquivos, com cuidado redobrado no que não tem volta.
## O que é {#o-que-e}

Um **diretório**, ou pasta, é um recipiente para arquivos e outras pastas. Com `pathlib` e `shutil`, um programa faz tudo que você faria no explorador de arquivos, para milhares de itens de uma vez. Inclusive os erros: **não há lixeira** nem botão de desfazer.

Os exemplos deste capítulo criam a própria estrutura, para que você possa executá-los sem risco, em uma pasta de testes.

## Criar {#criar}

```python
from pathlib import Path

pasta = Path("projeto/dados/2026")
pasta.mkdir(parents=True, exist_ok=True)
pasta.mkdir(parents=True, exist_ok=True)
print(pasta.is_dir())
```

```saida
True
```

| Parâmetro | Sem ele |
|---|---|
| `parents=True` | `FileNotFoundError` se `projeto` ou `dados` não existirem |
| `exist_ok=True` | `FileExistsError` se a pasta já existir |

Com os dois, a instrução significa "garanta que esta pasta exista".

## Listar {#listar}

```python
from pathlib import Path

base = Path("fotos")
for nome in ("praia.jpg", "serra.JPG", "lista.txt", "2025/natal.jpg", "2025/junho/festa.png"):
    caminho = base / nome
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.touch()

print(sorted(item.name for item in base.iterdir()))
print(sorted(item.name for item in base.iterdir() if item.is_dir()))
print(sorted(item.name for item in base.glob("*.txt")))
print(sorted(item.relative_to(base).as_posix() for item in base.rglob("*.jpg")))
```

```saida
['2025', 'lista.txt', 'praia.jpg', 'serra.JPG']
['2025']
['lista.txt']
['2025/natal.jpg', 'praia.jpg', 'serra.JPG']
```

| Método | Percorre |
|---|---|
| `iterdir()` | Só o conteúdo direto: arquivos e pastas |
| `glob("*.txt")` | O que combina com o padrão, na própria pasta |
| `rglob("*.jpg")` | O que combina, também em todas as subpastas |
| `walk()` | Pasta por pasta, com as listas de subpastas e arquivos |

- A ordem dos resultados **não é garantida**. Use `sorted` sempre que ela importar.
- No padrão, `*` significa qualquer sequência de caracteres, `?`, um caractere, e `**`, qualquer nível de pastas. Não é uma [expressão regular](03-expressoes-regulares.html).
- `serra.JPG` apareceu porque o Windows não diferencia maiúsculas em nomes de arquivos. No Linux, não apareceria. Para ter o mesmo resultado em todos, filtre com `item.suffix.lower() == ".jpg"`.

## Copiar, mover e renomear {#copiar-e-mover}

```python
import shutil
from pathlib import Path

origem = Path("relatorio.txt")
origem.write_text("dados", encoding="utf-8")
Path("backup").mkdir()

shutil.copy2(origem, "backup/relatorio.txt")
origem.rename("relatorio-final.txt")
shutil.move("relatorio-final.txt", "backup")
print(sorted(item.name for item in Path("backup").iterdir()), origem.exists())
```

```saida
['relatorio-final.txt', 'relatorio.txt'] False
```

| Operação | Com | Se o destino existir |
|---|---|---|
| Copiar um arquivo | `shutil.copy2(a, b)` | Substitui, sem avisar |
| Copiar uma pasta inteira | `shutil.copytree(a, b)` | `FileExistsError`, salvo com `dirs_exist_ok=True` |
| Renomear no mesmo disco | `a.rename(b)` | Erro no Windows, substitui nos demais |
| Renomear substituindo | `a.replace(b)` | Substitui, em todos os sistemas |
| Mover, mesmo entre discos | `shutil.move(a, b)` | Depende do sistema |

A partir do Python 3.14, `Path` também tem os métodos `copy` e `move`.

## Apagar {#apagar}

| Operação | O que apaga |
|---|---|
| `caminho.unlink()` | Um arquivo. Com `missing_ok=True`, não reclama se ele não existir |
| `pasta.rmdir()` | Uma pasta **vazia** |
| `shutil.rmtree(pasta)` | A pasta e **tudo** que houver nela |

:::importante rmtree não pergunta
Um erro no cálculo do caminho pode apagar a pasta errada, por inteiro, em segundos. Antes de usar: mostre o caminho, peça confirmação e confira se ele está dentro de uma pasta que pertence ao programa. Quando possível, **mova** para uma pasta de descarte em vez de apagar.
:::

## Primeiro simule {#simule}

Todo programa que altera muitos arquivos deve ter um **modo de simulação**, que só mostra o que seria feito. A forma mais segura de escrevê-lo é separar o **plano** da **execução**:

1. Uma função calcula a lista de ações, sem tocar em nada.
2. A pessoa confere.
3. Outra função executa exatamente aquela lista.

## Exemplo prático: organizar uma pasta de downloads {#exemplo-pratico}

```python arquivo="organizar.py"
from pathlib import Path

GRUPOS = {
    "imagens": {".jpg", ".png", ".gif"},
    "documentos": {".pdf", ".docx", ".txt"},
    "planilhas": {".xlsx", ".csv"},
}


def grupo_de(caminho: Path) -> str:
    """Devolve o nome da pasta em que o arquivo deve ficar."""
    for nome, extensoes in GRUPOS.items():
        if caminho.suffix.lower() in extensoes:
            return nome
    return "outros"


def planejar(pasta: Path) -> list[tuple[Path, Path]]:
    """Calcula as mudanças, sem alterar nada no disco."""
    plano, ocupados = [], set()
    for origem in sorted(pasta.iterdir()):
        if not origem.is_file():
            continue
        destino, numero = pasta / grupo_de(origem) / origem.name, 2
        while destino.exists() or destino in ocupados:
            destino = destino.with_name(f"{origem.stem}-{numero}{origem.suffix}")
            numero += 1
        ocupados.add(destino)
        plano.append((origem, destino))
    return plano


def executar(plano: list[tuple[Path, Path]]) -> None:
    for origem, destino in plano:
        destino.parent.mkdir(exist_ok=True)
        origem.rename(destino)


downloads = Path("downloads")
(downloads / "imagens").mkdir(parents=True)
for nome in ("foto.JPG", "contrato.pdf", "gastos.csv", "musica.mp3", "imagens/foto.JPG"):
    (downloads / nome).touch()

plano = planejar(downloads)
for origem, destino in plano:
    print(f"{origem.name:<13} -> {destino.relative_to(downloads).as_posix()}")
executar(plano)
print(sum(item.is_file() for item in downloads.rglob("*")), "arquivos,", len(planejar(downloads)), "a organizar")
```

```saida
contrato.pdf  -> documentos/contrato.pdf
foto.JPG      -> imagens/foto-2.JPG
gastos.csv    -> planilhas/gastos.csv
musica.mp3    -> outros/musica.mp3
5 arquivos, 0 a organizar
```

**Análise.**

- `planejar` pode ser executada quantas vezes se quiser, sem efeito algum. É nela que está toda a lógica, e é ela que deve ser testada.
- Já havia um `foto.JPG` na pasta de destino. O programa criou outro nome em vez de substituí-lo.
- Nenhum arquivo é apagado. A contagem final, igual à inicial, confirma.
- Só os arquivos do primeiro nível são movidos. Entrar nas subpastas desfaria a organização que a pessoa já fez.
- Executar de novo não altera nada. Um programa com essa propriedade, chamada **idempotência**, pode ser repetido sem medo depois de uma interrupção.

## Erros comuns {#erros-comuns}

**Alterar a pasta enquanto a percorre.** Renomear dentro de um `for item in pasta.iterdir()` pode pular ou repetir itens. Crie a lista antes, com `sorted(...)` ou `list(...)`.

**Testar na pasta de verdade.** Trabalhe em uma cópia, ou com `TemporaryDirectory`.

**Tratar tudo como arquivo.** `iterdir` devolve também as pastas. Confira com `is_file()`.

**Usar `rglob("*")` na raiz do disco.** São centenas de milhares de itens, muitos sem permissão de leitura.

## Boas práticas {#boas-praticas}

- Separe o plano da execução.
- Prefira mover a apagar, e numerar a substituir.
- Registre o que foi feito, para que seja possível desfazer à mão.

## Exercícios {#exercicios}

:::exercicio basico Contar por extensão
Escreva `contar_extensoes(pasta)`, que devolve quantos arquivos há de cada extensão, incluindo as subpastas.

:::solucao
```python
from pathlib import Path


def contar_extensoes(pasta: Path) -> dict[str, int]:
    contagem: dict[str, int] = {}
    for item in pasta.rglob("*"):
        if item.is_file():
            extensao = item.suffix.lower() or "(sem extensão)"
            contagem[extensao] = contagem.get(extensao, 0) + 1
    return dict(sorted(contagem.items()))


base = Path("exemplo/sub")
base.mkdir(parents=True)
for nome in ("a.txt", "b.TXT", "c.py", "LEIAME"):
    (base / nome).touch()
print(contar_extensoes(Path("exemplo")))
```

```saida
{'(sem extensão)': 1, '.py': 1, '.txt': 2}
```
:::
:::

:::exercicio intermediario Arquivos repetidos
Encontre arquivos com o mesmo **conteúdo**, não importa o nome. Compare primeiro o tamanho, que é rápido, e só leia os que empatarem.

:::solucao
```python
from pathlib import Path


def repetidos(pasta: Path) -> list[list[str]]:
    """Agrupa os nomes dos arquivos com conteúdo idêntico."""
    por_tamanho: dict[int, list[Path]] = {}
    for item in sorted(pasta.rglob("*")):
        if item.is_file():
            por_tamanho.setdefault(item.stat().st_size, []).append(item)

    grupos = []
    for candidatos in por_tamanho.values():
        if len(candidatos) < 2:
            continue
        por_conteudo: dict[bytes, list[str]] = {}
        for item in candidatos:
            por_conteudo.setdefault(item.read_bytes(), []).append(item.name)
        grupos += [nomes for nomes in por_conteudo.values() if len(nomes) > 1]
    return grupos


pasta = Path("textos")
pasta.mkdir()
for nome, conteudo in {"a.txt": "oi", "b.txt": "oi", "c.txt": "xy", "d.txt": "outro"}.items():
    (pasta / nome).write_text(conteudo, encoding="utf-8")
print(repetidos(pasta))
```

```saida
[['a.txt', 'b.txt']]
```

Arquivos de tamanhos diferentes não podem ser iguais, e não é preciso lê-los. Para arquivos muito grandes, guarde um resumo do conteúdo, calculado com `hashlib`, no lugar dos bytes.
:::
:::

:::exercicio desafiador Renomear em lote
Escreva `planejar_nomes(pasta)`, que renomeia todos os arquivos para minúsculas, sem acentos e com hifens no lugar dos espaços. Devolva o plano. Se dois arquivos resultarem no mesmo nome, recuse **todo** o plano e diga quais conflitam.

:::solucao
```python
import unicodedata
from pathlib import Path


def nome_simples(nome: str) -> str:
    separado = unicodedata.normalize("NFD", nome.lower())
    return "-".join("".join(c for c in separado if not unicodedata.combining(c)).split())


def planejar_nomes(pasta: Path) -> dict[str, str]:
    """Devolve {nome atual: nome novo}, só com os que mudam."""
    plano = {item.name: nome_simples(item.name) for item in sorted(pasta.iterdir()) if item.is_file()}
    origem_de: dict[str, str] = {}
    for atual, novo in plano.items():
        if novo in origem_de:
            raise ValueError(f"{origem_de[novo]!r} e {atual!r} teriam o mesmo nome: {novo}")
        origem_de[novo] = atual
    return {atual: novo for atual, novo in plano.items() if atual != novo}


pasta = Path("aulas")
pasta.mkdir()
for nome in ("Aula 1.txt", "Revisão Final.txt", "ok.txt"):
    (pasta / nome).touch()
print(planejar_nomes(pasta))
(pasta / "aula-1.txt").touch()
try:
    planejar_nomes(pasta)
except ValueError as erro:
    print(erro)
```

```saida
{'Aula 1.txt': 'aula-1.txt', 'Revisão Final.txt': 'revisao-final.txt'}
'Aula 1.txt' e 'aula-1.txt' teriam o mesmo nome: aula-1.txt
```

O conflito é descoberto antes de qualquer mudança. Recusar tudo é melhor que deixar a pasta renomeada pela metade.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Caminhos com pathlib](13-pathlib.html)
- [Pastas temporárias](08-with-e-context-managers.html#prontos)
- Documentação oficial: [módulo `shutil`](https://docs.python.org/pt-br/3/library/shutil.html) e [`Path.glob`](https://docs.python.org/pt-br/3/library/pathlib.html#pathlib.Path.glob)

=== modulos/06-strings-datas-arquivos/15-erros-com-arquivos.html | Erros em operações com arquivos | O que pode falhar fora do seu programa, como reagir a cada caso e como não perder dados.
## O que é {#o-que-e}

Até aqui, os erros vinham do seu código ou do que a pessoa digitava. Com arquivos, surge uma terceira origem: o **ambiente**. O arquivo pode ter sido apagado, estar aberto no Excel, pertencer a outro usuário, estar corrompido, ou o disco pode estar cheio. Nada disso é defeito do programa, e tudo isso vai acontecer.

Este capítulo usa o `try` e o `except` que você já conhece para os casos de arquivos. O [módulo 7](/modulos/07-excecoes/01-o-que-voce-ja-sabe.html) trata das exceções por completo.

## Os erros mais comuns {#erros}

| Erro | Causa | O que fazer |
|---|---|---|
| `FileNotFoundError` | O arquivo ou a pasta não existe | Criar, usar um padrão ou pedir outro nome |
| `FileExistsError` | O destino já existe, com modo `"x"` ou `mkdir` | Perguntar ou numerar |
| `PermissionError` | Sem autorização, ou arquivo em uso por outro programa | Pedir que o feche, ou escolher outro lugar |
| `IsADirectoryError` | O caminho é uma pasta | Conferir o caminho. No Windows, aparece como `PermissionError` |
| `UnicodeDecodeError` | A codificação informada está errada | Tentar a correta |
| `json.JSONDecodeError` | O conteúdo não é um JSON válido | Avisar, preservar o arquivo e oferecer um recomeço |
| `OSError` | Os demais: disco cheio, nome inválido, pendrive removido | Avisar e não perder os dados da memória |

Os quatro primeiros são tipos de `OSError`. Os dois seguintes são tipos de `ValueError`. Por isso, `except OSError` captura qualquer falha do **sistema**, e `except ValueError`, qualquer falha do **conteúdo**:

```python
import json
from pathlib import Path


def tentar(caminho: str) -> str:
    try:
        json.loads(Path(caminho).read_text(encoding="utf-8"))
        return "lido"
    except FileNotFoundError:
        return "não existe"
    except OSError as erro:
        return f"falha do sistema: {type(erro).__name__}"
    except ValueError as erro:
        return f"conteúdo inválido: {type(erro).__name__}"


Path("bom.json").write_text("[1, 2]", encoding="utf-8")
Path("ruim.json").write_text("[1, 2", encoding="utf-8")
Path("antigo.json").write_text('"não"', encoding="cp1252")
for nome in ("bom.json", "nada.json", "ruim.json", "antigo.json"):
    print(f"{nome:<12} {tentar(nome)}")
```

```saida
bom.json     lido
nada.json    não existe
ruim.json    conteúdo inválido: JSONDecodeError
antigo.json  conteúdo inválido: UnicodeDecodeError
```

Os blocos `except` são testados na ordem, e o primeiro que servir é usado. Por isso, o mais específico, `FileNotFoundError`, vem antes do mais geral, `OSError`.

## Verificar antes ou tratar depois? {#verificar-ou-tratar}

```python
from pathlib import Path

caminho = Path("dados.txt")

# Verificar antes
if caminho.exists():
    texto = caminho.read_text(encoding="utf-8")
else:
    texto = ""

# Tentar e tratar
try:
    texto = caminho.read_text(encoding="utf-8")
except FileNotFoundError:
    texto = ""
print(repr(texto))
```

```saida
''
```

A segunda forma é mais robusta. Entre o `exists()` e o `read_text()`, outro programa pode apagar o arquivo. Além disso, `exists()` nada diz sobre permissão ou codificação. Use `exists()` para decidir o que **mostrar**, e `try` para proteger a **operação**.

## Onde tratar {#onde-tratar}

A função que lê raramente sabe o que fazer com a falha. Quem sabe é quem a chamou: um programa interativo pede outro nome, um programa automático registra e encerra. A regra:

- As funções internas **deixam o erro passar**, ou o transformam em outro mais claro.
- A parte que conversa com a pessoa **trata** e explica.

<figure class="diagrama"><svg viewBox="0 0 700 180" role="img" aria-label="O erro nasce no sistema operacional, passa pela função de leitura sem tratamento e é tratado no terminal, que mostra uma mensagem">
<rect class="d-caixa" x="10" y="60" width="170" height="60" rx="6"/><text class="meio forte" x="95" y="85">sistema</text><text class="meio peq" x="95" y="105">o arquivo não existe</text>
<rect class="d-azul" x="265" y="60" width="170" height="60" rx="6"/><text class="meio mono" x="350" y="85">carregar()</text><text class="meio peq" x="350" y="105">não trata: deixa passar</text>
<rect class="d-aqui" x="520" y="60" width="170" height="60" rx="6"/><text class="meio forte" x="605" y="85">terminal</text><text class="meio peq" x="605" y="105">sabe o que dizer</text>
<path class="d-seta" d="M180 90H262"/><path class="d-seta" d="M435 90H517"/><text class="meio mono peq" x="350" y="42">FileNotFoundError</text>
<text class="meio peq" x="605" y="148">"Ainda não há dados salvos."</text><text class="meio peq" x="220" y="148">o erro sobe até alguém tratar</text>
</svg><figcaption>Tratar cedo demais obriga a função a inventar uma resposta que talvez esteja errada.</figcaption></figure>

## Nunca esconda a falha {#nao-esconda}

```texto
try:
    dados = json.loads(caminho.read_text(encoding="utf-8"))
except Exception:
    dados = []
```

Este código parece cuidadoso e é um dos mais perigosos do capítulo. Se o arquivo estiver **corrompido** ou aberto em outro programa, ele finge que não há dados. A pessoa vê uma lista vazia, acrescenta um item, e o programa grava por cima do arquivo que talvez pudesse ser recuperado.

Não existir é normal na primeira execução. Existir e não poder ser lido é um problema, e precisa de outra resposta.

## Exemplo prático: carregar sem perder nada {#exemplo-pratico}

```python arquivo="armazenamento.py"
import json
from pathlib import Path


class ArquivoDeDados:
    """Guarda uma lista em JSON. Preserva uma cópia se o conteúdo estiver ilegível."""

    def __init__(self, caminho: Path) -> None:
        self._caminho = caminho

    def carregar(self) -> list:
        """Devolve os dados, ou uma lista vazia se o arquivo ainda não existir.

        Gera ValueError se o conteúdo não puder ser interpretado.
        """
        try:
            dados = json.loads(self._caminho.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return []
        if not isinstance(dados, list):
            raise ValueError("o arquivo não contém uma lista")
        return dados

    def salvar(self, dados: list) -> None:
        """Substitui o arquivo de uma vez só."""
        texto = json.dumps(dados, ensure_ascii=False)
        temporario = self._caminho.with_name(self._caminho.name + ".tmp")
        temporario.write_text(texto, encoding="utf-8")
        temporario.replace(self._caminho)

    def isolar(self) -> Path:
        """Renomeia o arquivo ilegível, para que não seja sobrescrito."""
        numero = 1
        while (copia := self._caminho.with_name(f"{self._caminho.stem}-ilegivel-{numero}.json")).exists():
            numero += 1
        return self._caminho.rename(copia)


def iniciar(arquivo: ArquivoDeDados) -> list:
    """Carrega os dados e explica o que houve, se houver problema."""
    try:
        return arquivo.carregar()
    except ValueError:
        copia = arquivo.isolar()
        print(f"Não foi possível ler os dados. O original foi guardado em {copia.name}.")
        return []


caminho = Path("dados.json")
arquivo = ArquivoDeDados(caminho)
print(iniciar(arquivo))
arquivo.salvar(["café", "chá"])
print(iniciar(arquivo))
caminho.write_text('["café", "ch', encoding="utf-8")
print(iniciar(arquivo))
print(caminho.exists(), Path("dados-ilegivel-1.json").read_text(encoding="utf-8"))
```

```saida
[]
['café', 'chá']
Não foi possível ler os dados. O original foi guardado em dados-ilegivel-1.json.
[]
False ["café", "ch
```

**Análise.**

- Três situações, três respostas: não existe, e começa vazio. Existe e está correto, e é usado. Existe e está ilegível, e é **preservado**.
- `carregar` não exibe mensagens. Ela informa, e `iniciar` decide.
- `PermissionError` não é tratado de propósito. Se o arquivo existe mas não pode ser lido, o pior a fazer é seguir como se estivesse vazio. O programa para, com a mensagem do sistema.
- `json.dumps` e a gravação no temporário acontecem antes de tocar no original. Se qualquer uma falhar, os dados antigos continuam lá.

## Falhas ao gravar {#ao-gravar}

Uma falha na gravação é mais séria que na leitura, porque os dados só existem na memória. Avise e ofereça uma nova tentativa:

```python arquivo="tentar_gravar.py" entrada="nao_existe/notas.txt|notas.txt"
from pathlib import Path


def salvar_perguntando(texto: str) -> Path:
    """Pede um nome até conseguir gravar."""
    while True:
        caminho = Path(input("Salvar como: ").strip())
        try:
            with open(caminho, "x", encoding="utf-8") as arquivo:
                arquivo.write(texto)
            return caminho
        except FileExistsError:
            print("  Já existe. Escolha outro nome.")
        except OSError as erro:
            print(f"  Não foi possível gravar ({type(erro).__name__}). Tente outro lugar.")


print("Gravado em", salvar_perguntando("conteúdo").name)
```

```saida
Salvar como: nao_existe/notas.txt
  Não foi possível gravar (FileNotFoundError). Tente outro lugar.
Salvar como: notas.txt
Gravado em notas.txt
```

## Erros comuns {#erros-comuns}

**`except:` sem tipo.** Captura até o Ctrl+C e os erros de digitação do seu código.

**Um `try` enorme.** Se o bloco tem vinte linhas, não se sabe qual falhou. Proteja só a operação de arquivo.

**Mensagem inútil.** "Ocorreu um erro" não ajuda. Diga o que não foi possível, com qual arquivo e o que a pessoa pode fazer.

**Testar só com o arquivo certo.** Teste sem o arquivo, com ele vazio, cortado pela metade, aberto no Excel e em uma pasta sem permissão.

## Boas práticas {#boas-praticas}

- Trate o que você sabe resolver e deixe o resto aparecer.
- Nunca grave por cima de um arquivo que você não conseguiu ler.
- Mantenha mais de uma cópia do que é importante. Gravação segura protege contra interrupções, e não contra um disco que quebra.

## Exercícios {#exercicios}

:::exercicio basico Qual erro?
Que erro ocorre? (1) `open("x/y.txt", "w")`, sem a pasta `x`; (2) ler em UTF-8 um arquivo cp1252 com acentos; (3) `json.loads("")`; (4) `Path("a").mkdir()` pela segunda vez; (5) gravar em um arquivo aberto no Excel.

:::solucao
(1) `FileNotFoundError`: o modo `"w"` cria o arquivo, mas não a pasta. (2) `UnicodeDecodeError`. (3) `json.JSONDecodeError`. (4) `FileExistsError`. (5) `PermissionError`.
:::
:::

:::exercicio intermediario Contador resistente
Um programa guarda em `contador.txt` quantas vezes foi executado. Escreva `proximo(caminho)`, que lê, soma 1, grava e devolve. Sem arquivo, começa em 1. Com conteúdo inválido, gera `ValueError` com uma mensagem clara, **sem** alterar o arquivo.

:::solucao
```python
from pathlib import Path


def proximo(caminho: Path) -> int:
    try:
        texto = caminho.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        texto = "0"
    if not texto.isdecimal():
        raise ValueError(f"{caminho.name} deveria conter um número, e contém {texto!r}.")
    valor = int(texto) + 1
    caminho.write_text(f"{valor}\n", encoding="utf-8")
    return valor


contador = Path("contador.txt")
print(proximo(contador), proximo(contador), proximo(contador))
contador.write_text("três", encoding="utf-8")
try:
    proximo(contador)
except ValueError as erro:
    print(erro)
print(contador.read_text(encoding="utf-8"))
```

```saida
1 2 3
contador.txt deveria conter um número, e contém 'três'.
três
```
:::
:::

:::exercicio desafiador Ler com a codificação provável
Escreva `ler_texto(caminho)`, que tenta UTF-8 (com ou sem BOM) e, se falhar, cp1252. Devolva o texto e a codificação usada. Por que a ordem importa?

:::solucao
```python
from pathlib import Path


def ler_texto(caminho: Path) -> tuple[str, str]:
    """Lê em UTF-8 ou, se não for possível, em cp1252."""
    for codificacao in ("utf-8-sig", "cp1252"):
        try:
            return caminho.read_text(encoding=codificacao), codificacao
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Não foi possível identificar a codificação de {caminho.name}.")


for codificacao in ("utf-8", "utf-8-sig", "cp1252"):
    Path("teste.txt").write_text("atenção", encoding=codificacao)
    print(ler_texto(Path("teste.txt")))
Path("teste.txt").write_bytes(b"\x81\xff")
try:
    ler_texto(Path("teste.txt"))
except ValueError as erro:
    print(erro)
```

```saida
('atenção', 'utf-8-sig')
('atenção', 'utf-8-sig')
('atenção', 'cp1252')
Não foi possível identificar a codificação de teste.txt.
```

UTF-8 tem regras rígidas: um texto acentuado em outra codificação quase sempre as viola, e o erro avisa. Já o cp1252 aceita quase qualquer sequência de bytes. Se viesse primeiro, arquivos UTF-8 seriam lidos como `atenÃ§Ã£o`, sem nenhum erro.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Gravar sem risco de perder](07-escrita-e-modos.html#gravacao-segura)
- [Validação de entradas](/modulos/02-fundamentos/23-validacao.html)
- Documentação oficial: [exceções do sistema operacional](https://docs.python.org/pt-br/3/library/exceptions.html#os-exceptions)

=== modulos/06-strings-datas-arquivos/16-exercicios.html | Exercícios do módulo 6 | Dezoito problemas com textos, datas e arquivos, parecidos com os que aparecem em pequenas automações de trabalho.
## Como aproveitar {#como-aproveitar}

- Crie uma **pasta de testes** só para estes exercícios. Vários deles gravam, movem ou apagam arquivos.
- Copie os arquivos de dados mostrados nos enunciados para essa pasta, com o mesmo nome.
- Separe sempre três partes: ler, calcular e gravar. A parte do meio deve funcionar sem nenhum arquivo.
- Depois de resolver, estrague os dados de propósito: linhas vazias, campos a menos, acentos, arquivo ausente.

## Básico {#basico}

:::exercicio basico 1. Preveja a saída
```python
from datetime import date, timedelta

texto = "  nome=Ana=Lia  "
print(texto.split("="))
print(texto.strip().partition("="))
print("banana".strip("ab"))
print("2026-02-10" < "2026-10-02", "10/02/2026" < "02/10/2026")
print(date(2026, 3, 1) - timedelta(days=1))
```

:::solucao
```texto
['  nome', 'Ana', 'Lia  ']
('nome', '=', 'Ana=Lia')
nan
True False
2026-02-28
```

- `split` divide em todos os sinais de igual, e `partition`, só no primeiro.
- `strip("ab")` retira os caracteres `a` e `b` das pontas até encontrar outro. Restou `nan`.
- As duas comparações são entre as mesmas datas, 10 de fevereiro e 2 de outubro. Como texto, só o formato ISO dá a resposta certa.
- 2026 não é bissexto.
:::
:::

:::exercicio basico 2. Telefones
Escreva `formatar_telefone(texto)`, que aceita `41987654321`, `(41) 98765-4321`, `+55 41 98765 4321` ou `4133334444` e devolve sempre `(41) 98765-4321` ou `(41) 3333-4444`. Recuse o que não tiver 10 ou 11 dígitos, sem contar o 55 do país.

:::solucao
```python
def formatar_telefone(texto: str) -> str:
    """Padroniza um telefone brasileiro com DDD."""
    digitos = "".join(c for c in texto if c.isdecimal())
    if len(digitos) in (12, 13):
        digitos = digitos.removeprefix("55")
    if len(digitos) not in (10, 11):
        raise ValueError(f"Telefone inválido: {texto}")
    return f"({digitos[:2]}) {digitos[2:-4]}-{digitos[-4:]}"


for texto in ("41987654321", "+55 41 98765 4321", "(41) 3333-4444", "55987654321", "98765-4321"):
    try:
        print(formatar_telefone(texto))
    except ValueError as erro:
        print(erro)
```

```saida
(41) 98765-4321
(41) 98765-4321
(41) 3333-4444
(55) 98765-4321
Telefone inválido: 98765-4321
```

O quarto número mostra por que o `55` só é removido quando há 12 ou 13 dígitos: 55 também é o DDD de parte do Rio Grande do Sul.
:::
:::

:::exercicio basico 3. Sextas-feiras 13
Escreva `sextas_13(ano)`, que devolve as datas do ano em que o dia 13 cai em uma sexta-feira.

:::solucao
```python
from datetime import date


def sextas_13(ano: int) -> list[date]:
    dias = [date(ano, mes, 13) for mes in range(1, 13)]
    return [dia for dia in dias if dia.weekday() == 4]


print([f"{dia:%d/%m}" for dia in sextas_13(2026)])
print(max(range(2000, 2031), key=lambda ano: len(sextas_13(ano))))
```

```saida
['13/02', '13/03', '13/11']
2009
```

Não é preciso percorrer o ano inteiro, só os doze dias 13.
:::
:::

:::exercicio basico 4. Escolha a ferramenta
O que você usaria para: (1) conferir se um código tem o formato `ABC-1234`; (2) guardar as preferências de um programa; (3) receber uma lista de produtos de quem só usa planilhas; (4) registrar cada vez que o programa falha; (5) saber quantos dias faltam para um vencimento; (6) trocar todos os `;` por `,` em um texto simples; (7) guardar um pedido com cliente, endereço e itens?

:::solucao
1. Uma expressão regular, com `re.fullmatch`.
2. JSON.
3. CSV, com o módulo `csv`.
4. Um arquivo de texto aberto em modo `"a"`, uma linha por falha. O módulo `logging`, que você verá no módulo 11, faz isso de forma mais completa.
5. Subtração de objetos `date`.
6. `replace`. Não é caso para expressão regular. Se o texto for um CSV com aspas, porém, use o módulo `csv`.
7. JSON, porque há níveis.
:::
:::

:::exercicio basico 5. Limpar um rascunho
Copie `rascunho.txt` para `limpo.txt`, sem as linhas vazias, sem as que começam com `#` e sem espaços no fim. Mostre quantas linhas foram descartadas.

```texto arquivo="rascunho.txt"
# ideias para o fim de semana
visitar a feira

  # talvez
consertar a bicicleta
```

:::solucao
```python
from pathlib import Path


def limpar(linhas: list[str]) -> list[str]:
    """Descarta comentários e linhas vazias."""
    sem_fim = (linha.rstrip() for linha in linhas)
    return [linha for linha in sem_fim if linha and not linha.lstrip().startswith("#")]


linhas = Path("rascunho.txt").read_text(encoding="utf-8").splitlines()
limpas = limpar(linhas)
Path("limpo.txt").write_text("".join(f"{linha}\n" for linha in limpas), encoding="utf-8")
print(len(linhas) - len(limpas), "linhas descartadas")
```

```saida
3 linhas descartadas
```

```texto gerado="limpo.txt"
visitar a feira
consertar a bicicleta
```
:::
:::

:::exercicio basico 6. Lista que permanece
Guarde uma lista de compras em `compras.json`. A função `adicionar(caminho, item)` deve ignorar itens repetidos, sem diferenciar maiúsculas, e devolver `True` se o item foi incluído.

:::solucao
```python
import json
from pathlib import Path


def carregar(caminho: Path) -> list[str]:
    if not caminho.exists():
        return []
    return json.loads(caminho.read_text(encoding="utf-8"))


def adicionar(caminho: Path, item: str) -> bool:
    """Inclui o item, se ainda não estiver na lista."""
    itens = carregar(caminho)
    item = " ".join(item.split())
    if not item or item.casefold() in (existente.casefold() for existente in itens):
        return False
    itens.append(item)
    caminho.write_text(json.dumps(itens, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return True


caminho = Path("compras.json")
print([adicionar(caminho, item) for item in ("Pão", "café", " CAFÉ ", "")])
print(carregar(caminho))
```

```saida
[True, True, False, False]
['Pão', 'café']
```

`carregar` não trata um arquivo corrompido de propósito: o erro aparece, e nada é gravado por cima.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 7. Dígitos verificadores do CPF
Os dois últimos dígitos de um CPF são calculados a partir dos outros, para detectar erros de digitação. Para o primeiro: multiplique os nove dígitos por 10, 9, 8... 2, some, multiplique por 10 e pegue o resto da divisão por 11. Se der 10, use 0. Para o segundo, faça o mesmo com os dez dígitos, a partir do peso 11. Escreva `cpf_valido(texto)`, que aceita o número com ou sem pontuação.

:::solucao
```python
import re


def digito(numeros: str) -> str:
    """Calcula o próximo dígito verificador."""
    pesos = range(len(numeros) + 1, 1, -1)
    soma = sum(int(numero) * peso for numero, peso in zip(numeros, pesos))
    return str(soma * 10 % 11 % 10)


def cpf_valido(texto: str) -> bool:
    if not re.fullmatch(r"\d{3}\.?\d{3}\.?\d{3}-?\d{2}", texto.strip()):
        return False
    numeros = re.sub(r"\D", "", texto)
    if len(set(numeros)) == 1:
        return False
    base = numeros[:9]
    base += digito(base)
    base += digito(base)
    return base == numeros


for texto in ("123.456.789-09", "12345678909", "123.456.789-10", "111.111.111-11", "123"):
    print(f"{texto:<15}", cpf_valido(texto))
```

```saida
123.456.789-09  True
12345678909     True
123.456.789-10  False
111.111.111-11  False
123             False
```

Sequências repetidas passam no cálculo, mas não são CPFs válidos, e por isso há uma verificação própria. Um CPF com dígitos corretos pode não existir: só a Receita Federal confirma.
:::
:::

:::exercicio intermediario 8. Próximos aniversários
Mostre as pessoas em ordem de **próximo** aniversário, com os dias que faltam e a idade que farão. Quem nasceu em 29 de fevereiro comemora no dia 28 nos anos comuns.

```texto arquivo="pessoas.csv"
nome,nascimento
Ana,1990-03-20
Bia,2004-02-29
Caio,1985-12-31
Davi,2001-01-02
```

:::solucao
```python
import csv
from datetime import date


def aniversario_em(nascimento: date, ano: int) -> date:
    try:
        return nascimento.replace(year=ano)
    except ValueError:
        return date(ano, 2, 28)


def proximo_aniversario(nascimento: date, hoje: date) -> date:
    neste_ano = aniversario_em(nascimento, hoje.year)
    return neste_ano if neste_ano >= hoje else aniversario_em(nascimento, hoje.year + 1)


hoje = date(2026, 12, 31)
with open("pessoas.csv", encoding="utf-8", newline="") as arquivo:
    pessoas = [(linha["nome"], date.fromisoformat(linha["nascimento"])) for linha in csv.DictReader(arquivo)]

for nome, nascimento in sorted(pessoas, key=lambda pessoa: proximo_aniversario(pessoa[1], hoje)):
    dia = proximo_aniversario(nascimento, hoje)
    print(f"{dia:%d/%m/%Y} {nome:<5} {(dia - hoje).days:>3} dias, {dia.year - nascimento.year} anos")
```

```saida
31/12/2026 Caio    0 dias, 41 anos
02/01/2027 Davi    2 dias, 26 anos
28/02/2027 Bia    59 dias, 23 anos
20/03/2027 Ana    79 dias, 37 anos
```

Ordenar por mês e dia colocaria Davi em primeiro e Caio por último, mesmo em 31 de dezembro. A virada do ano é o caso que precisa ser testado.
:::
:::

:::exercicio intermediario 9. Somar durações escritas à mão
Some o tempo descrito em um texto como `"1h20 de Python, 45min de inglês, 2h de matemática e 1h05min de leitura"`.

:::solucao
```python
import re
from datetime import timedelta

DURACAO = re.compile(r"\b(?:(?P<horas>\d+)h(?:(?P<resto>\d+)(?:min)?)?|(?P<minutos>\d+)min)\b")


def somar_duracoes(texto: str) -> timedelta:
    """Soma todas as durações nos formatos 2h, 1h20, 1h20min e 45min."""
    total = timedelta()
    for achado in DURACAO.finditer(texto.lower()):
        total += timedelta(
            hours=int(achado["horas"] or 0),
            minutes=int(achado["resto"] or achado["minutos"] or 0),
        )
    return total


print(somar_duracoes("1h20 de Python, 45min de inglês, 2h de matemática e 1h05min de leitura"))
print(somar_duracoes("3 horas de sono, 10 páginas"))
```

```saida
5:10:00
0:00:00
```

Um grupo que não participou vale `None`, e `or 0` o transforma em zero. `"3 horas"` não foi reconhecido, porque o formato não prevê isso. Um programa real deveria avisar que nenhuma duração foi encontrada.
:::
:::

:::exercicio intermediario 10. Resumo por mês para planilha
A partir de `gastos.csv`, gere `resumo.csv` com uma linha por categoria e uma coluna por mês, para abrir no Excel em português.

```texto arquivo="gastos.csv"
data,categoria,valor
2026-01-05,mercado,250.40
2026-01-20,transporte,80.00
2026-02-03,mercado,199.60
2026-02-10,mercado,50.00
2026-03-01,saúde,120.00
```

:::solucao
```python
import csv


def resumir(linhas) -> tuple[list[str], dict[str, dict[str, int]]]:
    """Devolve os meses e, para cada categoria, os centavos gastos em cada mês."""
    meses: set[str] = set()
    totais: dict[str, dict[str, int]] = {}
    for linha in csv.DictReader(linhas):
        mes = linha["data"][:7]
        meses.add(mes)
        da_categoria = totais.setdefault(linha["categoria"], {})
        da_categoria[mes] = da_categoria.get(mes, 0) + round(float(linha["valor"]) * 100)
    return sorted(meses), totais


with open("gastos.csv", encoding="utf-8", newline="") as arquivo:
    meses, totais = resumir(arquivo)

with open("resumo.csv", "w", encoding="utf-8-sig", newline="") as arquivo:
    escritor = csv.writer(arquivo, delimiter=";")
    escritor.writerow(["categoria", *meses])
    for categoria, valores in sorted(totais.items()):
        numeros = [f"{valores.get(mes, 0) / 100:.2f}".replace(".", ",") for mes in meses]
        escritor.writerow([categoria, *numeros])
```

```texto gerado="resumo.csv"
categoria;2026-01;2026-02;2026-03
mercado;250,40;249,60;0,00
saúde;0,00;0,00;120,00
transporte;80,00;0,00;0,00
```

`data[:7]` extrai o ano e o mês, uma vantagem do formato ISO. Os dados são somados em centavos, e a vírgula só entra na hora de gravar.
:::
:::

:::exercicio intermediario 11. Sincronizar legendas
Uma legenda está adiantada em relação ao filme. Escreva `deslocar(texto, segundos)`, que soma (ou subtrai) um tempo de todos os horários. Nenhum pode ficar negativo.

```texto arquivo="filme.srt"
1
00:00:01,500 --> 00:00:04,000
Bom dia.

2
00:00:59,900 --> 00:01:02,000
Às 10:30, então?
```

:::solucao
```python
import re
from datetime import timedelta
from pathlib import Path

HORARIO = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})")


def deslocar(texto: str, segundos: float) -> str:
    """Soma os segundos a todos os horários da legenda."""

    def novo_horario(achado: re.Match) -> str:
        horas, minutos, segs, milesimos = (int(grupo) for grupo in achado.groups())
        momento = timedelta(hours=horas, minutes=minutos, seconds=segs, milliseconds=milesimos)
        momento = max(momento + timedelta(seconds=segundos), timedelta())
        total = momento // timedelta(milliseconds=1)
        resto, milesimos = divmod(total, 1000)
        resto, segs = divmod(resto, 60)
        horas, minutos = divmod(resto, 60)
        return f"{horas:02d}:{minutos:02d}:{segs:02d},{milesimos:03d}"

    return HORARIO.sub(novo_horario, texto)


texto = Path("filme.srt").read_text(encoding="utf-8")
Path("corrigido.srt").write_text(deslocar(texto, 2.25), encoding="utf-8")
print(deslocar("00:00:01,500 --> 00:00:04,000", -3))
```

```saida
00:00:00,000 --> 00:00:01,000
```

```texto gerado="corrigido.srt"
1
00:00:03,750 --> 00:00:06,250
Bom dia.

2
00:01:02,150 --> 00:01:04,250
Às 10:30, então?
```

O padrão exige milésimos, e por isso o `10:30` da fala não é alterado. Dividir um `timedelta` por outro com `//` resulta em um inteiro: quantos milésimos cabem na duração.
:::
:::

:::exercicio intermediario 12. Conferir um pedido recebido
Um site envia pedidos em JSON. Escreva `problemas(pedido)`, que devolve a lista de **todos** os problemas, com o lugar de cada um. Regras: `cliente` é um texto não vazio, `data` é ISO válida, `itens` é uma lista não vazia, e cada item tem `nome` e `quantidade` inteira maior que zero.

:::solucao
```python
import json
from datetime import date


def texto_preenchido(valor: object) -> bool:
    return isinstance(valor, str) and bool(valor.strip())


def problemas(pedido: dict) -> list[str]:
    """Lista tudo que há de errado no pedido. Lista vazia significa pedido válido."""
    achados = []
    if not texto_preenchido(pedido.get("cliente")):
        achados.append("cliente: deve ser um texto preenchido")
    try:
        date.fromisoformat(pedido.get("data"))
    except (TypeError, ValueError):
        achados.append("data: deve estar no formato 2026-12-31")
    itens = pedido.get("itens")
    if not isinstance(itens, list) or not itens:
        return achados + ["itens: deve ser uma lista com ao menos um item"]
    for posicao, item in enumerate(itens):
        if not isinstance(item, dict):
            achados.append(f"itens[{posicao}]: deve ser um objeto")
            continue
        if not texto_preenchido(item.get("nome")):
            achados.append(f"itens[{posicao}].nome: deve ser um texto preenchido")
        quantidade = item.get("quantidade")
        if type(quantidade) is not int or quantidade <= 0:
            achados.append(f"itens[{posicao}].quantidade: deve ser um inteiro positivo")
    return achados


bom = '{"cliente": "Ana", "data": "2026-03-05", "itens": [{"nome": "Café", "quantidade": 2}]}'
ruim = '{"cliente": " ", "data": "05/03/2026", "itens": [{"nome": "Chá", "quantidade": "2"}, 7]}'
print(problemas(json.loads(bom)))
for problema in problemas(json.loads(ruim)):
    print("-", problema)
```

```saida
[]
- cliente: deve ser um texto preenchido
- data: deve estar no formato 2026-12-31
- itens[0].quantidade: deve ser um inteiro positivo
- itens[1]: deve ser um objeto
```

Mostrar todos os problemas de uma vez poupa a quem envia várias idas e vindas. `fromisoformat(None)` gera `TypeError`, e por isso os dois tipos de erro são tratados. Nas APIs do módulo 14, bibliotecas farão esse trabalho.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 13. Datas de um curso
Escreva `aulas(descricao, inicio, quantidade, feriados)`, que interpreta `"ter e qui às 19h30"` e devolve os `datetime` das aulas, a partir da data de início, pulando os feriados. Recuse descrições sem dia ou sem horário.

:::solucao
```python
import re
from datetime import date, datetime, time, timedelta

DIAS = ("seg", "ter", "qua", "qui", "sex", "sáb", "dom")


def interpretar(descricao: str) -> tuple[set[int], time]:
    """Converte 'ter e qui às 19h30' em ({1, 3}, time(19, 30))."""
    texto = descricao.lower()
    dias = {posicao for posicao, nome in enumerate(DIAS) if re.search(rf"\b{nome}", texto)}
    horario = re.search(r"\b(\d{1,2})h(\d{2})?\b", texto)
    if not dias or not horario:
        raise ValueError(f"Não entendi {descricao!r}. Exemplo: ter e qui às 19h30")
    return dias, time(int(horario[1]), int(horario[2] or 0))


def aulas(descricao: str, inicio: date, quantidade: int, feriados: set[date]) -> list[datetime]:
    dias, horario = interpretar(descricao)
    resultado, dia = [], inicio
    while len(resultado) < quantidade:
        if dia.weekday() in dias and dia not in feriados:
            resultado.append(datetime.combine(dia, horario))
        dia += timedelta(days=1)
    return resultado


for aula in aulas("ter e qui às 19h30", date(2026, 4, 15), 4, {date(2026, 4, 21)}):
    print(f"{DIAS[aula.weekday()]} {aula:%d/%m %H:%M}")
try:
    aulas("todo dia", date(2026, 4, 15), 1, set())
except ValueError as erro:
    print(erro)
```

```saida
qui 16/04 19:30
qui 23/04 19:30
ter 28/04 19:30
qui 30/04 19:30
Não entendi 'todo dia'. Exemplo: ter e qui às 19h30
```

`\bter` encontra `ter` e `terça`, mas não o final de outra palavra. Como `interpretar` recusa descrições sem dia, o laço `while` sempre termina. Um horário como `25h` é recusado pelo próprio `time`.
:::
:::

:::exercicio desafiador 14. Cópias com rodízio
Escreva `fazer_backup(origem, destino, momento, manter=3)`, que copia uma pasta inteira para `destino/nome-20260305-193000` e apaga as cópias mais antigas, mantendo só as `manter` mais recentes. Nada além dessas cópias pode ser apagado.

:::solucao
```python
import re
import shutil
from datetime import datetime, timedelta
from pathlib import Path


def copias_de(nome: str, destino: Path) -> list[Path]:
    """Devolve as cópias da pasta, da mais antiga para a mais nova."""
    formato = re.compile(re.escape(nome) + r"-\d{8}-\d{6}")
    return sorted(pasta for pasta in destino.iterdir() if pasta.is_dir() and formato.fullmatch(pasta.name))


def fazer_backup(origem: Path, destino: Path, momento: datetime, manter: int = 3) -> Path:
    if manter < 1:
        raise ValueError("Mantenha ao menos uma cópia.")
    if destino.resolve().is_relative_to(origem.resolve()):
        raise ValueError("O destino não pode ficar dentro da origem.")
    copia = destino / f"{origem.name}-{momento:%Y%m%d-%H%M%S}"
    shutil.copytree(origem, copia)
    for antiga in copias_de(origem.name, destino)[:-manter]:
        shutil.rmtree(antiga)
    return copia


notas, copias = Path("notas"), Path("copias")
notas.mkdir()
(notas / "a.txt").write_text("conteúdo", encoding="utf-8")
(copias / "notas-importantes").mkdir(parents=True)
inicio = datetime(2026, 3, 1, 19, 30)
for dia in range(5):
    fazer_backup(notas, copias, inicio + timedelta(days=dia))
print([pasta.name for pasta in sorted(copias.iterdir())])
```

```saida
['notas-20260303-193000', 'notas-20260304-193000', 'notas-20260305-193000', 'notas-importantes']
```

- Procurar com `glob("notas-*")` incluiria `notas-importantes`, que poderia ser apagada. O padrão exato evita isso. Em código que apaga, cada condição precisa ser conferida.
- A cópia nova é feita **antes** de apagar as antigas. Se ela falhar, nada se perde.
- `manter=0` é recusado. Além de não fazer sentido, `[:-0]` resulta em uma lista vazia, e nenhuma cópia seria apagada, ao contrário do que se espera.
- Se o destino ficasse dentro da origem, cada cópia incluiria as anteriores.
:::
:::

:::exercicio desafiador 15. Busca em anotações
Crie um índice de todos os arquivos `.txt` de uma pasta: para cada palavra, em que arquivos e linhas ela aparece. A busca não deve diferenciar maiúsculas nem acentos e, com várias palavras, deve mostrar as linhas que contêm **todas**.

:::solucao
```python
import re
import unicodedata
from pathlib import Path

Lugar = tuple[str, int]


def palavras_de(texto: str) -> set[str]:
    """Extrai as palavras, em minúsculas e sem acentos."""
    separado = unicodedata.normalize("NFD", texto.casefold())
    return set(re.findall(r"\w+", "".join(c for c in separado if not unicodedata.combining(c))))


def indexar(pasta: Path) -> dict[str, set[Lugar]]:
    """Associa cada palavra aos lugares em que aparece: (arquivo, linha)."""
    indice: dict[str, set[Lugar]] = {}
    for caminho in pasta.rglob("*.txt"):
        nome = caminho.relative_to(pasta).as_posix()
        with open(caminho, encoding="utf-8") as arquivo:
            for numero, linha in enumerate(arquivo, start=1):
                for palavra in palavras_de(linha):
                    indice.setdefault(palavra, set()).add((nome, numero))
    return indice


def buscar(indice: dict[str, set[Lugar]], consulta: str) -> list[Lugar]:
    lugares = [indice.get(palavra, set()) for palavra in palavras_de(consulta)]
    return sorted(set.intersection(*lugares)) if lugares else []


pasta = Path("anotacoes")
(pasta / "curso").mkdir(parents=True)
(pasta / "lista.txt").write_text("Revisão do carro\nComprar pão\n", encoding="utf-8")
(pasta / "curso" / "aula.txt").write_text("Funções\nRevisão de funções e classes\n", encoding="utf-8")
indice = indexar(pasta)
for consulta in ("revisao", "FUNÇÕES revisão", "viagem", ""):
    print(repr(consulta), buscar(indice, consulta))
```

```saida
'revisao' [('curso/aula.txt', 2), ('lista.txt', 1)]
'FUNÇÕES revisão' [('curso/aula.txt', 2)]
'viagem' []
'' []
```

Os arquivos são lidos uma vez. Depois, cada busca consulta um dicionário e cruza conjuntos, sem tocar no disco. É o princípio dos buscadores, inclusive o deste site. A mesma função trata o texto e a consulta: se fossem diferentes, palavras iguais não se encontrariam.
:::
:::

:::exercicio desafiador 16. Desfazer
O [organizador de pastas](14-diretorios.html#exemplo-pratico) move arquivos. Acrescente um diário que permita **desfazer** tudo. O diário deve servir mesmo se o programa for interrompido no meio.

:::solucao
```python
import json
from pathlib import Path


def mover(pares: list[tuple[Path, Path]], diario: Path) -> None:
    """Move cada arquivo e registra a operação logo em seguida."""
    with open(diario, "a", encoding="utf-8") as registro:
        for origem, destino in pares:
            if destino.exists():
                raise FileExistsError(f"{destino.name} já existe")
            destino.parent.mkdir(parents=True, exist_ok=True)
            origem.rename(destino)
            registro.write(json.dumps([origem.as_posix(), destino.as_posix()]) + "\n")
            registro.flush()


def desfazer(diario: Path) -> int:
    """Desfaz as operações, da última para a primeira. Devolve quantas foram."""
    linhas = diario.read_text(encoding="utf-8").splitlines()
    for linha in reversed(linhas):
        origem, destino = json.loads(linha)
        Path(destino).rename(origem)
    diario.unlink()
    return len(linhas)


for nome in ("a.txt", "b.txt"):
    Path(nome).write_text(nome, encoding="utf-8")
diario = Path("diario.jsonl")
plano = [
    (Path("a.txt"), Path("novo/a.txt")),
    (Path("novo/a.txt"), Path("final/a.txt")),
    (Path("b.txt"), Path("final/a.txt")),
]
try:
    mover(plano, diario)
except FileExistsError as erro:
    print("Interrompido:", erro)
print(diario.read_text(encoding="utf-8").strip())
print("Desfeitas:", desfazer(diario))
print(Path("a.txt").exists(), Path("b.txt").exists(), diario.exists())
```

```saida
Interrompido: a.txt já existe
["a.txt", "novo/a.txt"]
["novo/a.txt", "final/a.txt"]
Desfeitas: 2
True True False
```

- A ordem inversa é essencial: `a.txt` foi movido duas vezes, e só voltando pela última é possível chegar à primeira.
- Um objeto JSON por linha permite acrescentar sem regravar o diário. `flush` envia cada linha assim que é escrita.
- Os caminhos são relativos à pasta de trabalho. Um programa real gravaria caminhos absolutos, com `resolve()`.
:::
:::

:::exercicio desafiador 17. Importar sem duplicar
Todo mês você baixa o extrato do banco, e os períodos se sobrepõem. Escreva `novos(salvos, extrato)`, que devolve só os lançamentos ainda não guardados. Atenção: duas compras iguais no mesmo dia são **legítimas** e não podem ser confundidas com repetição.

:::solucao
```python
def chave(lancamento: dict) -> tuple:
    return lancamento["data"], lancamento["descricao"], lancamento["centavos"]


def novos(salvos: list[dict], extrato: list[dict]) -> list[dict]:
    """Devolve os lançamentos do extrato que ainda não foram guardados."""
    guardados: dict[tuple, int] = {}
    for lancamento in salvos:
        guardados[chave(lancamento)] = guardados.get(chave(lancamento), 0) + 1

    resultado = []
    for lancamento in extrato:
        if guardados.get(chave(lancamento), 0) > 0:
            guardados[chave(lancamento)] -= 1
        else:
            resultado.append(lancamento)
    return resultado


onibus = {"data": "2026-03-05", "descricao": "Ônibus", "centavos": -500}
cafe = {"data": "2026-03-05", "descricao": "Café", "centavos": -800}
salario = {"data": "2026-03-06", "descricao": "Salário", "centavos": 300_000}

salvos = [cafe, onibus]
extrato = [cafe, onibus, onibus, salario]
achados = novos(salvos, extrato)
print([lancamento["descricao"] for lancamento in achados])
print(novos(salvos + achados, extrato))
```

```saida
['Ônibus', 'Salário']
[]
```

Um conjunto de chaves descartaria a segunda passagem de ônibus, e o saldo ficaria errado. Contar quantas vezes cada lançamento já foi guardado resolve: se o extrato tem dois e há um salvo, falta um. A segunda chamada confirma que importar de novo não altera nada.
:::
:::

:::exercicio desafiador 18. Encontre os defeitos
O código funciona no primeiro teste e está errado em cinco pontos. Encontre-os, diga quando cada um aparece e corrija.

```python
import json
from datetime import datetime

def anotar(caminho, texto, momento=datetime.now()):
    try:
        notas = json.loads(open(caminho).read())
    except:
        notas = []
    notas.append({"texto": texto, "quando": momento.strftime("%d/%M/%Y")})
    with open(caminho, "w") as arquivo:
        json.dump(notas, arquivo)
```

:::solucao
1. `datetime.now()` no parâmetro é calculado **uma vez**, na definição da função. Em um programa que fica aberto, todas as notas têm o mesmo horário.
2. `except:` trata qualquer problema como "não há notas". Com um arquivo corrompido ou em uso, a linha seguinte grava uma lista nova **por cima** de tudo.
3. `%M` é minuto. Uma nota de 5 de março às 10h42 recebe a data `05/42/2026`.
4. O arquivo é aberto sem `with` e sem `encoding`. Pode ficar aberto, e os acentos dependem da versão do Python e do sistema.
5. O modo `"w"` apaga o arquivo antes de `json.dump` terminar. Se algum valor não puder ser convertido, restará um arquivo pela metade.

```python
import json
from datetime import datetime
from pathlib import Path


def anotar(caminho: Path, texto: str, momento: datetime | None = None) -> None:
    """Acrescenta uma nota. Um arquivo ilegível gera ValueError e não é alterado."""
    momento = momento or datetime.now()
    try:
        notas = json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError:
        notas = []
    notas.append({"texto": texto, "quando": momento.isoformat(timespec="minutes")})
    conteudo = json.dumps(notas, ensure_ascii=False, indent=2)
    temporario = caminho.with_name(caminho.name + ".tmp")
    temporario.write_text(conteudo + "\n", encoding="utf-8")
    temporario.replace(caminho)


caminho = Path("notas.json")
anotar(caminho, "Revisão", datetime(2026, 3, 5, 10, 42))
caminho.write_text("[{", encoding="utf-8")
try:
    anotar(caminho, "Outra")
except ValueError as erro:
    print(type(erro).__name__, "| conteúdo preservado:", caminho.read_text(encoding="utf-8"))
```

```saida
JSONDecodeError | conteúdo preservado: [{
```
:::
:::

## O que você já deve saber {#autoavaliacao}

- Explicar o que é uma codificação e diagnosticar um `Ã§` na tela.
- Escolher entre um método de string e uma expressão regular.
- Converter datas de texto para objeto e de volta, e calcular intervalos e vencimentos.
- Ler um arquivo linha a linha e explicar por que se usa `with`.
- Dizer o que cada modo de abertura faz com o conteúdo que já existe.
- Ler e gravar CSV e JSON com os módulos próprios.
- Converter objetos seus em dados simples e reconstruí-los, com validação.
- Montar caminhos com `pathlib` e localizar arquivos ao lado do programa.
- Distinguir um arquivo ausente de um arquivo ilegível e reagir a cada caso.

Se os três últimos itens ainda parecerem confusos, releia os capítulos [12](12-serializacao.html), [13](13-pathlib.html) e [15](15-erros-com-arquivos.html) antes do projeto, que depende deles.

## Conteúdos relacionados {#relacionados}

- [Projeto 4: Gerenciamento financeiro](17-projeto-financeiro.html), o próximo passo
- [Trilha de estudos](/trilha.html#etapa-5)
- [Exercícios do módulo 5](/modulos/05-poo/22-exercicios.html), para revisar as classes

=== modulos/06-strings-datas-arquivos/17-projeto-financeiro.html | Projeto 4: Gerenciamento financeiro | Receitas e despesas que continuam lá depois que o programa fecha, com extrato, resumo por mês e exportação para planilha.
## Objetivo {#objetivo}

Construir um controle de finanças pessoais que **não perde dados**. Ele guarda tudo em um arquivo, sobrevive a interrupções no meio da gravação e, se o arquivo for danificado, avisa e preserva o original em vez de apagá-lo.

Os projetos anteriores esqueciam tudo ao fechar. Guardar os dados parece um detalhe, mas muda o programa: agora existe um estado que dura meses, que outras pessoas e programas podem alterar e que não pode ser perdido.

**Você vai praticar:** [strings](01-strings-avancadas.html), [expressões regulares](03-expressoes-regulares.html), [datas](04-date-time-datetime.html), [JSON](11-json.html), [serialização](12-serializacao.html), [CSV](10-csv.html), [pathlib](13-pathlib.html), [tratamento de erros com arquivos](15-erros-com-arquivos.html) e as [dataclasses](/modulos/05-poo/18-dataclasses.html) do módulo 5.

## Requisitos {#requisitos}

1. Cada lançamento tem data, descrição, categoria e valor, e é uma **receita** ou uma **despesa**.
2. Datas podem ser digitadas como `25/12/2026`, `25/12/26` ou `25/12`. Valores, no formato brasileiro: `1.234,56`.
3. `Saúde`, `saude` e `SAÚDE` são a mesma categoria.
4. O extrato de um mês mostra o saldo anterior e o saldo depois de cada lançamento.
5. O resumo de um mês mostra receitas, despesas, saldo e o percentual gasto em cada categoria.
6. Os dados são gravados em JSON **a cada alteração**, e carregados ao abrir.
7. Se o programa for interrompido durante a gravação, os dados já salvos continuam intactos.
8. Um arquivo ilegível nunca é sobrescrito.
9. Um mês pode ser exportado para CSV, pronto para o Excel em português.

### Exemplo de uso {#exemplo-de-uso}

```texto
=== GERENCIAMENTO FINANCEIRO ===
0 lançamento(s) carregado(s).

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 1
Data (vazio = hoje): 5/3/26
Descrição: Salário
Categoria: trabalho
Valor: 3.500,00
Lançamento 1 registrado em 05/03/2026: R$ 3.500,00.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 2
Data (vazio = hoje): 31/02/2026
  Data inválida. Digite como 25/12/2026.
Data (vazio = hoje): 06/03/2026
Descrição: Aluguel
Categoria (Trabalho): moradia
Valor: 1.200,50
Lançamento 2 registrado em 06/03/2026: -R$ 1.200,50.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 3
Mês (vazio = atual): 03/2026
Extrato de 01/03/2026 a 31/03/2026
  Saldo anterior                                                    R$ 0,00
  05/03    1  Salário            Trabalho        R$ 3.500,00    R$ 3.500,00
  06/03    2  Aluguel            Moradia        -R$ 1.200,50    R$ 2.299,50

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 0
Até logo!
```

## Planejamento {#planejamento}

### As partes e o que cada uma sabe {#partes}

| Parte | Responsabilidade | O que ela **não** sabe |
|---|---|---|
| Funções de texto, dinheiro e data | Converter entre o que se digita e o que se calcula | O que é um lançamento |
| `Lancamento` | Um fato: data, descrição, categoria e valor com sinal | Onde será guardado |
| `Periodo` | Dizer se uma data está dentro de um intervalo | O que será filtrado |
| `Carteira` | Reunir os lançamentos, com códigos únicos, e responder perguntas | Que existe um arquivo |
| `Resumo` | Calcular os totais | De que mês eles são |
| `ArquivoJson` | Ler, gravar e isolar o arquivo | O que os valores significam |
| `exportar_csv` | Gravar uma planilha | De onde vieram os lançamentos |
| `Terminal` | Conversar com a pessoa | Como se grava e como se calcula |

### O caminho dos dados {#caminho}

<figure class="diagrama"><svg viewBox="0 0 700 300" role="img" aria-label="O Terminal converte o que é digitado em objetos e os entrega à Carteira. ArquivoJson converte a Carteira em JSON e de volta. exportar_csv gera uma planilha, só de ida">
<rect class="d-caixa" x="10" y="105" width="130" height="64" rx="6"/><text class="meio forte" x="75" y="132">Terminal</text><text class="meio peq" x="75" y="152">textos digitados</text>
<rect class="d-aqui" x="250" y="85" width="180" height="104" rx="6"/><text class="meio forte" x="340" y="110">Carteira</text><text class="meio mono peq" x="340" y="134">Lancamento</text><text class="meio mono peq" x="340" y="152">Lancamento</text><text class="meio peq" x="340" y="174">objetos, na memória</text>
<path class="d-seta" d="M140 126H247"/><path class="d-seta" d="M250 150H143"/><text class="meio mono peq" x="195" y="96">ler_data</text><text class="meio mono peq" x="195" y="113">para_centavos</text><text class="meio mono peq" x="195" y="170">em_reais</text>
<rect class="d-azul" x="540" y="30" width="150" height="64" rx="6"/><text class="meio mono" x="615" y="57">financas.json</text><text class="meio peq" x="615" y="77">ISO e centavos</text>
<path class="d-seta" d="M430 104L537 54"/><path class="d-seta" d="M540 80L433 130"/><text class="peq" x="472" y="62" style="text-anchor:end">salvar</text><text class="peq" x="500" y="122">carregar</text>
<rect class="d-azul" x="540" y="190" width="150" height="64" rx="6"/><text class="meio mono" x="615" y="217">.csv</text><text class="meio peq" x="615" y="237">formato do Excel</text>
<path class="d-seta" d="M430 170L537 214"/><text class="peq" x="472" y="214" style="text-anchor:end">exportar_csv</text>
<text class="meio peq" x="340" y="250">As conversões ficam nas bordas.</text><text class="meio peq" x="340" y="268">No centro, só objetos válidos.</text><text class="meio peq" x="615" y="276">só de ida</text>
</svg><figcaption>O JSON é a fonte dos dados e precisa voltar idêntico. O CSV é uma cópia para pessoas e pode ser refeito.</figcaption></figure>

### Decisões {#decisoes}

**O valor tem sinal.** Uma despesa de R$ 50,00 é guardada como `-5000`. O saldo é uma soma simples, sem `if`, e não há como um campo "tipo" contradizer o valor. Uma hierarquia com `Receita` e `Despesa`, como a do [projeto 3](/modulos/05-poo/23-projeto-estoque.html), também funcionaria, mas aqui as duas não têm nenhum comportamento diferente além do sinal.

**Gravar a cada alteração.** A alternativa, gravar só ao sair, perde tudo se a janela for fechada. Com alguns milhares de lançamentos, regravar o arquivo inteiro leva milésimos de segundo. Com milhões, seria o caso de um banco de dados, assunto do módulo 10.

**A data de hoje é recebida.** `Terminal` recebe uma função `hoje`, e um teste pode fingir que é 10 de março de qualquer ano.

### O formato do arquivo {#formato}

Decida o formato antes de programar. Ele viverá mais que o código:

```texto
{
  "versao": 1,
  "lancamentos": [
    {
      "codigo": 1,
      "data": "2026-03-05",
      "descricao": "Salário",
      "categoria": "Trabalho",
      "centavos": 350000
    }
  ]
}
```

O nome `centavos` declara a unidade, as datas estão em ISO 8601, e a versão permitirá mudar o formato no futuro.

## Construção em etapas {#etapas}

Cada etapa acrescenta código ao fim do mesmo arquivo, `financas.py`. As conferências ficam em `conferencia.py`, na mesma pasta, como nos projetos anteriores. Ele começa assim, com a função já usada no projeto 3:

```python arquivo="conferencia.py" pular="1"
from financas import *


def recusa(acao) -> bool:
    """Executa a ação e informa se ela foi recusada com ValueError."""
    try:
        acao()
    except ValueError:
        return True
    return False
```

O `*` traz também o que `financas.py` importou. Por isso, as conferências usam `date`, `json` e `Path` sem outro `import`.

Ao terminar uma etapa, acrescente a conferência dela ao final do arquivo e execute `python conferencia.py`. Se nada aparecer, tudo passou: [grave a versão com Git](/modulos/04-funcoes/15-projeto-cadastro.html#git) e siga. Tente cada etapa antes de abrir qualquer bloco. Se travar, abra primeiro a dica.

Este é o maior projeto até aqui. Conte com várias sessões. Cada etapa é uma boa parada.

### Etapa 1: textos, dinheiro e datas {#etapa-1}

Escreva `limpar` e `simplificar`, para textos. `para_centavos` converte `1.234,56` e recusa zero, e `em_reais` faz o caminho inverso, com sinal e separador de milhares. `ler_data` aceita os três formatos e usa a data atual quando a resposta for vazia.

:::solucao Travou? Uma dica por parte
- `limpar` é a mesma do projeto 3. `simplificar` é a do projeto 2, com uma diferença: junte também os espaços repetidos.
- `para_centavos`: escreva primeiro o padrão só para `1234,56`, com um grupo para os reais e outro, opcional, para os centavos. Faça funcionar. Depois, acrescente a alternativa com pontos de milhar. Os centavos ausentes viram `"00"` com `ljust`.
- `em_reais`: trabalhe com `abs(centavos)` e `divmod` por 100. Coloque o sinal no fim. `f"{reais:,}"` separa os milhares com vírgula, e basta trocá-la por ponto.
- `ler_data`: trate os casos na ordem. Vazio devolve `hoje`. Com uma só barra, falta o ano. Depois, tente `"%d/%m/%Y"` e, se falhar, `"%d/%m/%y"`. Uma função auxiliar que devolve `None` evita um `try` dentro do outro.
:::

:::solucao Ver uma solução para a etapa 1
```python arquivo="financas.py" pular="1"
"""Controle de receitas e despesas pessoais, guardado em JSON. Os valores são em centavos."""

import csv
import json
import re
import unicodedata
from calendar import monthrange
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Any, Self

VALOR = re.compile(r"(\d{1,3}(?:\.\d{3}){1,2}|\d{1,9})(?:,(\d{1,2}))?", re.ASCII)


# ---------- Textos, dinheiro e datas ----------

def limpar(texto: str) -> str:
    """Remove espaços extras e recusa um texto vazio."""
    limpo = " ".join(texto.split())
    if not limpo:
        raise ValueError("Este campo não pode ficar em branco.")
    return limpo


def simplificar(texto: str) -> str:
    """Devolve o texto sem acentos e sem diferença de maiúsculas, para comparar."""
    separado = unicodedata.normalize("NFD", " ".join(texto.casefold().split()))
    return "".join(c for c in separado if not unicodedata.combining(c))


def para_centavos(texto: str) -> int:
    """Converte '1.234,56', '1234,5' ou '12' em centavos. O valor deve ser positivo."""
    achado = VALOR.fullmatch(texto.strip())
    if not achado:
        raise ValueError("Digite um valor como 1.234,56.")
    reais, centavos = achado[1].replace(".", ""), (achado[2] or "").ljust(2, "0")
    total = int(reais) * 100 + int(centavos)
    if total == 0:
        raise ValueError("O valor deve ser maior que zero.")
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
        raise ValueError("Data inválida. Digite como 25/12/2026.")
    return data
```
:::

```python arquivo="conferencia.py" pular="1"
assert limpar("  conta   de luz ") == "conta de luz" and recusa(lambda: limpar("   "))
assert simplificar(" SAÚDE ") == simplificar("saude") == "saude"
assert para_centavos("1.234,56") == para_centavos("1234,56") == 123456
assert para_centavos("12") == 1200 and para_centavos("0,5") == 50
for texto in ("", "abc", "-1", "0,00", "12.50", "1,234"):
    assert recusa(lambda: para_centavos(texto)), texto
assert em_reais(-123456) == "-R$ 1.234,56" and em_reais(5) == "R$ 0,05"
hoje = date(2026, 3, 10)
assert ler_data("5/3", hoje) == ler_data("05/03/26", hoje) == date(2026, 3, 5)
assert ler_data("", hoje) == hoje and recusa(lambda: ler_data("31/02/2026", hoje))
```

- A expressão regular aceita **ou** números com todos os pontos de milhar no lugar, **ou** números sem nenhum. `12.50` é recusado: em português, poderia ser 12 reais e 50 centavos ou um erro de digitação de 1.250. Na dúvida sobre dinheiro, pergunte de novo.
- `re.ASCII` restringe `\d` aos dígitos de 0 a 9. Sem essa opção, algarismos de outras escritas também seriam aceitos.
- `converter_data` devolve `None` em vez de gerar um erro. Assim, quem a chama escolhe a mensagem adequada, para uma data ou para um mês.

### Etapa 2: lançamentos e períodos {#etapa-2}

Crie a dataclass imutável `Lancamento`, que recusa valor zero e textos vazios, com `para_dict` e `de_dict`. Crie também `Periodo`, com o primeiro e o último dia, os construtores `do_mes` e `de_texto`, e `__contains__`, para permitir `data in periodo`.

:::solucao Travou? Uma dica por parte
- `Lancamento`: uma dataclass com `frozen=True` e cinco campos. As recusas vão em `__post_init__`.
- `para_dict` só precisa converter a data, com `isoformat()`. Os outros campos o JSON já aceita.
- `de_dict`: antes de criar o objeto, confira cada campo. Um dicionário que leva o nome do campo ao tipo esperado evita cinco `if` iguais.
- `Periodo.do_mes`: o último dia do mês vem de `calendar.monthrange(ano, mes)[1]`.
- `de_texto`: complete o texto com `1/` e reaproveite a conversão de datas.
- `__contains__` é uma comparação encadeada.
:::

:::solucao Ver uma solução para a etapa 2
```python arquivo="financas.py" pular="1"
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
            raise ValueError("O valor não pode ser zero.")
        if not self.descricao.strip() or not self.categoria.strip():
            raise ValueError("Informe a descrição e a categoria.")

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
        """É o inverso de para_dict. Gera ValueError se faltar um campo ou o tipo estiver errado."""
        tipos = {"codigo": int, "data": str, "descricao": str, "categoria": str, "centavos": int}
        if not isinstance(dados, dict):
            raise ValueError(f"lançamento inválido: {dados!r}")
        for campo, tipo in tipos.items():
            if type(dados.get(campo)) is not tipo:
                raise ValueError(f"campo {campo!r} ausente ou inválido em {dados!r}")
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
            raise ValueError("O fim do período não pode ser antes do início.")

    @classmethod
    def do_mes(cls, ano: int, mes: int) -> Self:
        return cls(date(ano, mes, 1), date(ano, mes, monthrange(ano, mes)[1]))

    @classmethod
    def de_texto(cls, texto: str, hoje: date) -> Self:
        """Aceita um mês como 03/2026. Vazio significa o mês atual."""
        texto = texto.strip()
        dia = converter_data(f"1/{texto}", "%d/%m/%Y") if texto else hoje
        if dia is None:
            raise ValueError("Mês inválido. Digite como 03/2026.")
        return cls.do_mes(dia.year, dia.month)

    def __contains__(self, data: date) -> bool:
        return self.inicio <= data <= self.fim

    def __str__(self) -> str:
        return f"{self.inicio:%d/%m/%Y} a {self.fim:%d/%m/%Y}"
```
:::

```python arquivo="conferencia.py" pular="1"
luz = Lancamento(1, date(2026, 3, 5), "Conta de luz", "Moradia", -18050)
assert Lancamento.de_dict(json.loads(json.dumps(luz.para_dict()))) == luz
assert recusa(lambda: Lancamento(1, hoje, "Nada", "Outros", 0))
for campo, valor in (("centavos", "500"), ("centavos", True), ("data", "05/03/2026"), ("descricao", None)):
    assert recusa(lambda: Lancamento.de_dict({**luz.para_dict(), campo: valor})), campo

fevereiro = Periodo.de_texto("2/2024", hoje)
assert str(fevereiro) == "01/02/2024 a 29/02/2024"
assert date(2024, 2, 29) in fevereiro and date(2024, 3, 1) not in fevereiro
assert Periodo.de_texto("", hoje) == Periodo.do_mes(2026, 3)
assert recusa(lambda: Periodo.de_texto("13/2026", hoje))
```

`de_dict` confere o **tipo** de cada campo, e não só a presença. Sem isso, um arquivo com `"centavos": "500"` seria carregado sem erro, e a falha apareceria muito depois, ao somar um texto com um número. `type(...) is not int` recusa também `true`, que `isinstance` aceitaria.

### Etapa 3: a carteira e o resumo {#etapa-3}

`Carteira` guarda os lançamentos, cria códigos e responde às perguntas do terminal: quais são do período, qual era o saldo antes dele, que categorias existem. `Resumo` calcula os totais de qualquer conjunto de lançamentos.

:::solucao Travou? Uma dica por parte
- Guarde os lançamentos em um dicionário, com o código como chave, e escreva `__iter__` logo no início. Quase todos os outros métodos ficam com uma linha: `for lancamento in self`.
- O próximo código é o maior mais 1. `max(..., default=0)` resolve a carteira vazia.
- `saldo_antes_de` é uma soma com filtro pela data.
- `nome_da_categoria`: procure uma categoria já usada com o mesmo texto simplificado. Se não houver, devolva o texto limpo, com a primeira letra maiúscula.
- `Resumo.de`: percorra uma vez, somando receitas e despesas separadamente. Os gastos por categoria são o acumulador com `get`.
:::

:::solucao Ver uma solução para a etapa 3
```python arquivo="financas.py" pular="1"
# ---------- Carteira e resumo ----------

class Carteira:
    """Reúne os lançamentos. Cada um tem um código único."""

    def __init__(self, lancamentos: Iterable[Lancamento] = ()) -> None:
        self._lancamentos: dict[int, Lancamento] = {}
        for lancamento in lancamentos:
            self._guardar(lancamento)

    def _guardar(self, lancamento: Lancamento) -> None:
        if lancamento.codigo in self._lancamentos:
            raise ValueError(f"código {lancamento.codigo} repetido")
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
        raise ValueError(f"Não há lançamento com o código {texto or 'vazio'}.")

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
```
:::

```python arquivo="conferencia.py" pular="1"
carteira = Carteira()
carteira.lancar(date(2026, 3, 6), "Aluguel", "Moradia", -120_050)
carteira.lancar(date(2026, 3, 5), "Salário", "Trabalho", 350_000)
carteira.lancar(date(2026, 2, 28), "Feira", carteira.nome_da_categoria(" saúde"), -10_000)
assert [item.descricao for item in carteira] == ["Feira", "Salário", "Aluguel"]
assert carteira.nome_da_categoria("SAUDE") == "Saúde" and len(carteira.categorias) == 3
assert carteira.saldo_antes_de(date(2026, 3, 1)) == -10_000

marco = Resumo.de(carteira.do_periodo(Periodo.do_mes(2026, 3)))
assert (marco.receitas, marco.despesas, marco.saldo) == (350_000, -120_050, 229_950)
assert marco.gastos == {"Moradia": -120_050}
assert recusa(lambda: Carteira([luz, luz])) and recusa(lambda: carteira.buscar("99"))
```

- `__iter__` define a ordem em um só lugar. Extrato, exportação e gravação a usam sem ordenar de novo.
- `nome_da_categoria` compara os textos simplificados, mas guarda o nome como foi escrito da primeira vez, com os acentos.
- O construtor passa por `_guardar`, e um arquivo com códigos repetidos é recusado pela mesma regra.

### Etapa 4: gravar e recuperar {#etapa-4}

É a etapa mais importante. `ArquivoJson` tem três métodos: `carregar`, que distingue um arquivo ausente de um ilegível. `salvar`, que nunca deixa um arquivo pela metade. E `isolar`, que renomeia um arquivo ilegível.

:::solucao Travou? Uma dica por parte
- `carregar`: trate **só** `FileNotFoundError`, devolvendo uma carteira vazia. `json.loads` já gera um tipo de `ValueError` para um texto inválido. Depois, confira se o conteúdo é um dicionário, a versão e a lista.
- `salvar`: é `gravar_com_seguranca`, do capítulo sobre [escrita](07-escrita-e-modos.html#gravacao-segura), com o texto produzido por `json.dumps`.
- `isolar`: tente os nomes com 1, 2, 3, até encontrar um que não exista. `with_stem` troca o nome e mantém a extensão.
:::

:::solucao Ver uma solução para a etapa 4
```python arquivo="financas.py" pular="1"
# ---------- Arquivos ----------

class ArquivoJson:
    """Guarda e recupera uma carteira em um arquivo JSON."""

    VERSAO = 1

    def __init__(self, caminho: Path) -> None:
        self.caminho = caminho

    def carregar(self) -> Carteira:
        """Lê a carteira. Se o arquivo não existir, devolve uma vazia.

        Gera ValueError se o conteúdo não puder ser interpretado por inteiro.
        """
        try:
            dados = json.loads(self.caminho.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return Carteira()
        if not isinstance(dados, dict):
            raise ValueError("o conteúdo não é o de uma carteira")
        if dados.get("versao") != self.VERSAO:
            raise ValueError(f"o arquivo é da versão {dados.get('versao')}, e este programa só lê a {self.VERSAO}")
        if not isinstance(dados.get("lancamentos"), list):
            raise ValueError("a lista de lançamentos não foi encontrada")
        return Carteira(Lancamento.de_dict(item) for item in dados["lancamentos"])

    def salvar(self, carteira: Carteira) -> None:
        """Substitui o arquivo de uma vez: ou o antigo permanece, ou o novo está completo."""
        dados = {"versao": self.VERSAO, "lancamentos": [item.para_dict() for item in carteira]}
        texto = json.dumps(dados, ensure_ascii=False, indent=2)
        temporario = self.caminho.with_name(self.caminho.name + ".tmp")
        temporario.write_text(texto + "\n", encoding="utf-8")
        temporario.replace(self.caminho)

    def isolar(self) -> Path:
        """Renomeia um arquivo ilegível, para que nunca seja sobrescrito."""
        numero = 1
        while True:
            copia = self.caminho.with_stem(f"{self.caminho.stem}-ilegivel-{numero}")
            if not copia.exists():
                return self.caminho.rename(copia)
            numero += 1
```
:::

```python arquivo="conferencia.py" pular="1"
from tempfile import TemporaryDirectory

with TemporaryDirectory() as pasta:
    arquivo = ArquivoJson(Path(pasta) / "teste.json")
    assert len(arquivo.carregar()) == 0
    arquivo.salvar(carteira)
    assert list(arquivo.carregar()) == list(carteira)
    completo = arquivo.caminho.read_bytes()

    arquivo.caminho.write_bytes(completo[:100])
    assert recusa(arquivo.carregar)
    copia = arquivo.isolar()
    assert copia.read_bytes() == completo[:100] and not arquivo.caminho.exists()

    arquivo.caminho.write_bytes(completo)
    Path(pasta, "teste.json.tmp").mkdir()
    try:
        arquivo.salvar(Carteira())
    except OSError:
        pass
    assert arquivo.caminho.read_bytes() == completo
```

- A última conferência simula uma falha: no lugar do arquivo temporário, há uma pasta com o mesmo nome, e a gravação não é possível. O arquivo original continua intacto.
- Um arquivo de outra versão não está danificado, e a mensagem diz isso. Ele também é isolado, para que nada seja gravado por cima. Em um programa distribuído a outras pessoas, seria melhor parar e pedir que atualizassem o programa.

### Etapa 5: exportar {#etapa-5}

Escreva `exportar_csv`, com os [três cuidados](10-csv.html#brasil) para o Excel em português.

:::solucao Travou? Uma dica por parte
- Os três cuidados são `delimiter=";"`, `encoding="utf-8-sig"` e números com vírgula.
- Para o valor, aproveite `em_reais` e retire o símbolo e os pontos.
:::

:::solucao Ver uma solução para a etapa 5
```python arquivo="financas.py" pular="1"
def exportar_csv(lancamentos: Iterable[Lancamento], caminho: Path) -> None:
    """Grava uma planilha que o Excel em português abre com dois cliques."""
    with open(caminho, "w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["Código", "Data", "Descrição", "Categoria", "Valor"])
        for item in lancamentos:
            valor = em_reais(item.centavos).replace("R$ ", "").replace(".", "")
            escritor.writerow([item.codigo, f"{item.data:%d/%m/%Y}", item.descricao, item.categoria, valor])
```
:::

```python arquivo="conferencia.py" pular="1"
with TemporaryDirectory() as pasta:
    planilha = Path(pasta) / "teste.csv"
    exportar_csv(carteira, planilha)
    linhas = planilha.read_text(encoding="utf-8-sig").splitlines()
    assert linhas[0] == "Código;Data;Descrição;Categoria;Valor"
    assert linhas[3] == "1;06/03/2026;Aluguel;Moradia;-1200,50"
```

O valor é obtido a partir de `em_reais`, sem o símbolo e sem os pontos de milhar. Nenhum `float` participa.

### Etapa 6: as ações do terminal {#etapa-6}

`Terminal` recebe a carteira, o arquivo e a função que informa a data de hoje. Escreva um método para cada opção do menu. Depois de cada alteração, grave. Se a gravação falhar, avise e lembre que há algo pendente.

:::solucao Travou? Uma dica por parte
- `_perguntar` é igual ao do projeto 3. Comece por ele e por `_lancar`. Teste com uma carteira vazia antes de escrever o resto.
- `_lancar` recebe o sinal, 1 ou -1, e serve para receita e despesa.
- `_salvar`: o `try` cuida só de `OSError`. Guarde em `self._pendente` se ficou algo por gravar.
- `_mostrar_extrato`: comece com o saldo anterior ao período e some cada lançamento ao percorrer.
- `_exportar`: o nome do arquivo usa o mês do período, `f"{periodo.inicio:%Y-%m}"`.
:::

:::solucao Ver uma solução para a etapa 6
```python arquivo="financas.py" pular="1"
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
            except ValueError as erro:
                print(f"  {erro}")

    @staticmethod
    def _confirmar(pergunta: str) -> bool:
        return input(f"{pergunta} (s/n) ").strip().lower() in ("s", "sim")

    def _perguntar_mes(self) -> Periodo:
        return self._perguntar("Mês (vazio = atual): ", lambda texto: Periodo.de_texto(texto, self._hoje()))

    def _salvar(self) -> None:
        """Grava a carteira. Se falhar, avisa e deixa a gravação pendente."""
        try:
            self._arquivo.salvar(self._carteira)
            self._pendente = False
        except OSError as erro:
            self._pendente = True
            print(f"ATENÇÃO: não foi possível salvar ({type(erro).__name__}). Os dados estão só na memória.")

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
            raise ValueError("Não há lançamentos nesse mês.")
        caminho = self._arquivo.caminho.with_name(f"financas-{periodo.inicio:%Y-%m}.csv")
        exportar_csv(lancamentos, caminho)
        print(f"{len(lancamentos)} lançamento(s) em {caminho.name}.")
```
:::

- `_salvar` trata `OSError`, porque sabe o que dizer: os dados ainda estão na memória. `ArquivoJson.salvar` não trata nada.
- A largura de cada coluna é fixa, e as descrições longas são cortadas só na **exibição**. O arquivo guarda o texto inteiro.
- O saldo do extrato começa pelo saldo anterior ao período. Sem isso, março pareceria começar do zero.

### Etapa 7: menu e abertura {#etapa-7}

Acrescente a `Terminal` os métodos `_pode_sair` e `executar`. Por fim, escreva `abrir`, que decide o que fazer com um arquivo ilegível, e `main`.

:::solucao Travou? Uma dica por parte
- `executar` é o do projeto 3, com um segundo `except`, para `OSError`.
- `_pode_sair` tenta gravar o que estiver pendente. Só pergunta à pessoa se isso falhar.
- `abrir` trata só `ValueError`: isola o arquivo, avisa e devolve uma carteira vazia. Qualquer outro erro deve aparecer.
- Em `main`, monte o caminho a partir de `__file__`, para que o arquivo não dependa da pasta de trabalho.
:::

:::solucao Ver uma solução para a etapa 7
```python arquivo="financas.py" pular="1"
    def _pode_sair(self) -> bool:
        """Tenta gravar o que estiver pendente antes de sair."""
        if self._pendente:
            self._salvar()
        return not self._pendente or self._confirmar("Sair e perder o que não foi salvo?")

    def executar(self) -> None:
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
            except ValueError as erro:
                print(erro)
            except OSError as erro:
                print(f"Não foi possível gravar ({type(erro).__name__}). O arquivo está aberto em outro programa?")
        print("Até logo!")


# ---------- Programa principal ----------

def abrir(arquivo: ArquivoJson) -> Carteira:
    """Carrega os dados. Se estiverem ilegíveis, preserva o original e começa do zero."""
    try:
        return arquivo.carregar()
    except ValueError as erro:
        copia = arquivo.isolar()
        print(f"Não foi possível ler {arquivo.caminho.name}: {erro}.")
        print(f"O original foi guardado como {copia.name}.")
        return Carteira()


def main() -> None:
    arquivo = ArquivoJson(Path(__file__).resolve().parent / "financas.json")
    Terminal(abrir(arquivo), arquivo).executar()


if __name__ == "__main__":
    main()
```
:::

`abrir` só trata `ValueError`, isto é, conteúdo inválido. Se o arquivo existir, mas o sistema negar a leitura, o programa para com a mensagem do sistema. Continuar com uma carteira vazia seria o primeiro passo para gravar por cima dos dados.

## Solução completa {#solucao}

:::solucao Ver o programa completo
```python arquivo="financas.py" entrada="1|5/3/26|Salário|trabalho|3.500,00|2|31/02/2026|06/03/2026|Aluguel|moradia|1200.50|1.200,50|2|28/02/2026|Farmácia|saúde|99,90|2|07/03/2026|Consulta|SAUDE|180|2|07/03/2026|Consulta|saude|180|5|5|s|3|03/2026|4|03/2026|5|9|6|03/2026|7|0"
"""Controle de receitas e despesas pessoais, guardado em JSON. Os valores são em centavos."""

import csv
import json
import re
import unicodedata
from calendar import monthrange
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Any, Self

VALOR = re.compile(r"(\d{1,3}(?:\.\d{3}){1,2}|\d{1,9})(?:,(\d{1,2}))?", re.ASCII)


# ---------- Textos, dinheiro e datas ----------

def limpar(texto: str) -> str:
    """Remove espaços extras e recusa um texto vazio."""
    limpo = " ".join(texto.split())
    if not limpo:
        raise ValueError("Este campo não pode ficar em branco.")
    return limpo


def simplificar(texto: str) -> str:
    """Devolve o texto sem acentos e sem diferença de maiúsculas, para comparar."""
    separado = unicodedata.normalize("NFD", " ".join(texto.casefold().split()))
    return "".join(c for c in separado if not unicodedata.combining(c))


def para_centavos(texto: str) -> int:
    """Converte '1.234,56', '1234,5' ou '12' em centavos. O valor deve ser positivo."""
    achado = VALOR.fullmatch(texto.strip())
    if not achado:
        raise ValueError("Digite um valor como 1.234,56.")
    reais, centavos = achado[1].replace(".", ""), (achado[2] or "").ljust(2, "0")
    total = int(reais) * 100 + int(centavos)
    if total == 0:
        raise ValueError("O valor deve ser maior que zero.")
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
        raise ValueError("Data inválida. Digite como 25/12/2026.")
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
            raise ValueError("O valor não pode ser zero.")
        if not self.descricao.strip() or not self.categoria.strip():
            raise ValueError("Informe a descrição e a categoria.")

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
        """É o inverso de para_dict. Gera ValueError se faltar um campo ou o tipo estiver errado."""
        tipos = {"codigo": int, "data": str, "descricao": str, "categoria": str, "centavos": int}
        if not isinstance(dados, dict):
            raise ValueError(f"lançamento inválido: {dados!r}")
        for campo, tipo in tipos.items():
            if type(dados.get(campo)) is not tipo:
                raise ValueError(f"campo {campo!r} ausente ou inválido em {dados!r}")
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
            raise ValueError("O fim do período não pode ser antes do início.")

    @classmethod
    def do_mes(cls, ano: int, mes: int) -> Self:
        return cls(date(ano, mes, 1), date(ano, mes, monthrange(ano, mes)[1]))

    @classmethod
    def de_texto(cls, texto: str, hoje: date) -> Self:
        """Aceita um mês como 03/2026. Vazio significa o mês atual."""
        texto = texto.strip()
        dia = converter_data(f"1/{texto}", "%d/%m/%Y") if texto else hoje
        if dia is None:
            raise ValueError("Mês inválido. Digite como 03/2026.")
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
            raise ValueError(f"código {lancamento.codigo} repetido")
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
        raise ValueError(f"Não há lançamento com o código {texto or 'vazio'}.")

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

        Gera ValueError se o conteúdo não puder ser interpretado por inteiro.
        """
        try:
            dados = json.loads(self.caminho.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return Carteira()
        if not isinstance(dados, dict):
            raise ValueError("o conteúdo não é o de uma carteira")
        if dados.get("versao") != self.VERSAO:
            raise ValueError(f"o arquivo é da versão {dados.get('versao')}, e este programa só lê a {self.VERSAO}")
        if not isinstance(dados.get("lancamentos"), list):
            raise ValueError("a lista de lançamentos não foi encontrada")
        return Carteira(Lancamento.de_dict(item) for item in dados["lancamentos"])

    def salvar(self, carteira: Carteira) -> None:
        """Substitui o arquivo de uma vez: ou o antigo permanece, ou o novo está completo."""
        dados = {"versao": self.VERSAO, "lancamentos": [item.para_dict() for item in carteira]}
        texto = json.dumps(dados, ensure_ascii=False, indent=2)
        temporario = self.caminho.with_name(self.caminho.name + ".tmp")
        temporario.write_text(texto + "\n", encoding="utf-8")
        temporario.replace(self.caminho)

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
            except ValueError as erro:
                print(f"  {erro}")

    @staticmethod
    def _confirmar(pergunta: str) -> bool:
        return input(f"{pergunta} (s/n) ").strip().lower() in ("s", "sim")

    def _perguntar_mes(self) -> Periodo:
        return self._perguntar("Mês (vazio = atual): ", lambda texto: Periodo.de_texto(texto, self._hoje()))

    def _salvar(self) -> None:
        """Grava a carteira. Se falhar, avisa e deixa a gravação pendente."""
        try:
            self._arquivo.salvar(self._carteira)
            self._pendente = False
        except OSError as erro:
            self._pendente = True
            print(f"ATENÇÃO: não foi possível salvar ({type(erro).__name__}). Os dados estão só na memória.")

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
            raise ValueError("Não há lançamentos nesse mês.")
        caminho = self._arquivo.caminho.with_name(f"financas-{periodo.inicio:%Y-%m}.csv")
        exportar_csv(lancamentos, caminho)
        print(f"{len(lancamentos)} lançamento(s) em {caminho.name}.")

    def _pode_sair(self) -> bool:
        """Tenta gravar o que estiver pendente antes de sair."""
        if self._pendente:
            self._salvar()
        return not self._pendente or self._confirmar("Sair e perder o que não foi salvo?")

    def executar(self) -> None:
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
            except ValueError as erro:
                print(erro)
            except OSError as erro:
                print(f"Não foi possível gravar ({type(erro).__name__}). O arquivo está aberto em outro programa?")
        print("Até logo!")


# ---------- Programa principal ----------

def abrir(arquivo: ArquivoJson) -> Carteira:
    """Carrega os dados. Se estiverem ilegíveis, preserva o original e começa do zero."""
    try:
        return arquivo.carregar()
    except ValueError as erro:
        copia = arquivo.isolar()
        print(f"Não foi possível ler {arquivo.caminho.name}: {erro}.")
        print(f"O original foi guardado como {copia.name}.")
        return Carteira()


def main() -> None:
    arquivo = ArquivoJson(Path(__file__).resolve().parent / "financas.json")
    Terminal(abrir(arquivo), arquivo).executar()


if __name__ == "__main__":
    main()
```

```saida
=== GERENCIAMENTO FINANCEIRO ===
0 lançamento(s) carregado(s).

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 1
Data (vazio = hoje): 5/3/26
Descrição: Salário
Categoria: trabalho
Valor: 3.500,00
Lançamento 1 registrado em 05/03/2026: R$ 3.500,00.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 2
Data (vazio = hoje): 31/02/2026
  Data inválida. Digite como 25/12/2026.
Data (vazio = hoje): 06/03/2026
Descrição: Aluguel
Categoria (Trabalho): moradia
Valor: 1200.50
  Digite um valor como 1.234,56.
Valor: 1.200,50
Lançamento 2 registrado em 06/03/2026: -R$ 1.200,50.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 2
Data (vazio = hoje): 28/02/2026
Descrição: Farmácia
Categoria (Moradia, Trabalho): saúde
Valor: 99,90
Lançamento 3 registrado em 28/02/2026: -R$ 99,90.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 2
Data (vazio = hoje): 07/03/2026
Descrição: Consulta
Categoria (Moradia, Saúde, Trabalho): SAUDE
Valor: 180
Lançamento 4 registrado em 07/03/2026: -R$ 180,00.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 2
Data (vazio = hoje): 07/03/2026
Descrição: Consulta
Categoria (Moradia, Saúde, Trabalho): saude
Valor: 180
Lançamento 5 registrado em 07/03/2026: -R$ 180,00.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 5
Código do lançamento: 5
Excluir Consulta, de 07/03/2026, -R$ 180,00? (s/n) s
Excluído.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 3
Mês (vazio = atual): 03/2026
Extrato de 01/03/2026 a 31/03/2026
  Saldo anterior                                                  -R$ 99,90
  05/03    1  Salário            Trabalho        R$ 3.500,00    R$ 3.400,10
  06/03    2  Aluguel            Moradia        -R$ 1.200,50    R$ 2.199,60
  07/03    4  Consulta           Saúde            -R$ 180,00    R$ 2.019,60

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 4
Mês (vazio = atual): 03/2026
Resumo de 01/03/2026 a 31/03/2026
  Receitas            R$ 3.500,00
  Despesas           -R$ 1.380,50
  Saldo               R$ 2.119,50
    Moradia          -R$ 1.200,50   87%
    Saúde              -R$ 180,00   13%

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 5
Código do lançamento: 9
Não há lançamento com o código 9.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 6
Mês (vazio = atual): 03/2026
3 lançamento(s) em financas-2026-03.csv.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 7
Opção inexistente.

1 Receita  2 Despesa  3 Extrato  4 Resumo  5 Excluir  6 Exportar  0 Sair
Opção: 0
Até logo!
```

Ao final dessa sessão, a pasta contém os dois arquivos:

```json gerado="financas.json"
{
  "versao": 1,
  "lancamentos": [
    {
      "codigo": 3,
      "data": "2026-02-28",
      "descricao": "Farmácia",
      "categoria": "Saúde",
      "centavos": -9990
    },
    {
      "codigo": 1,
      "data": "2026-03-05",
      "descricao": "Salário",
      "categoria": "Trabalho",
      "centavos": 350000
    },
    {
      "codigo": 2,
      "data": "2026-03-06",
      "descricao": "Aluguel",
      "categoria": "Moradia",
      "centavos": -120050
    },
    {
      "codigo": 4,
      "data": "2026-03-07",
      "descricao": "Consulta",
      "categoria": "Saúde",
      "centavos": -18000
    }
  ]
}
```

```texto gerado="financas-2026-03.csv"
Código;Data;Descrição;Categoria;Valor
1;05/03/2026;Salário;Trabalho;3500,00
2;06/03/2026;Aluguel;Moradia;-1200,50
4;07/03/2026;Consulta;Saúde;-180,00
```
:::

## Análise da solução {#analise}

- **As conversões ficam nas bordas.** Textos viram objetos ao entrar e voltam a ser textos ao sair. No centro, `Carteira` e `Resumo` nunca encontram uma data em formato de texto.
- **Há três formatos para a mesma data**, cada um com seu público: `05/03/2026` para a pessoa, `2026-03-05` para o arquivo e o objeto `date` para o programa.
- **A carteira não sabe que existe um arquivo.** Para trocar o JSON por um banco de dados, basta escrever outra classe com `carregar` e `salvar`. O módulo 10 fará isso.
- **O arquivo passa pelas mesmas regras.** `carregar` cria cada `Lancamento` pelo construtor. Uma alteração manual que viole uma regra é percebida ao abrir, e não meses depois.
- **Os erros são tratados onde há o que dizer.** `ValueError` é algo que a pessoa pode corrigir digitando de novo. `OSError` é um problema do computador, e a mensagem é outra.
- **Um código pode ser reaproveitado** se o último lançamento for excluído. Aqui isso não causa problema, porque nada mais se refere a ele. Se houvesse, por exemplo, anexos ligados pelo código, seria preciso guardar também o próximo número.

## Testes {#testes}

Salve na mesma pasta e execute `python testes.py`. Os testes usam uma pasta temporária e não tocam nos seus dados:

```python arquivo="testes.py" pular="1"
import json
from contextlib import redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from financas import (
    ArquivoJson, Carteira, Lancamento, Periodo, Resumo, abrir, em_reais, exportar_csv, ler_data, para_centavos,
)


def recusa(acao) -> bool:
    """Executa a ação e informa se ela foi recusada com ValueError."""
    try:
        acao()
    except ValueError:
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
resumo = Resumo.de(carteira)
assert resumo.saldo == 340_010 and resumo.gastos == {"Alimentação": -9_990}
assert Resumo.de([]).saldo == 0

with TemporaryDirectory() as pasta:
    arquivo = ArquivoJson(Path(pasta) / "financas.json")

    # Ida e volta, inclusive com aspas, acentos e ponto e vírgula
    arquivo.salvar(carteira)
    assert list(arquivo.carregar()) == list(carteira)
    exportar_csv(carteira, Path(pasta) / "saida.csv")
    texto = (Path(pasta) / "saida.csv").read_text(encoding="utf-8-sig")
    assert '"Feira ""do bairro""; sábado"' in texto and "-99,90" in texto

    # Conteúdo inválido: nunca é usado nem sobrescrito
    certo = json.loads(arquivo.caminho.read_text(encoding="utf-8"))
    item = certo["lancamentos"][0]
    ruins = [
        "", "[]", "{", '{"versao": 2, "lancamentos": []}', '{"versao": 1}',
        json.dumps({**certo, "lancamentos": [item, item]}),
        json.dumps({**certo, "lancamentos": [{**item, "centavos": 1.5}]}),
        json.dumps({**certo, "lancamentos": [{**item, "data": "2026-02-30"}]}),
    ]
    for numero, conteudo in enumerate(ruins, start=1):
        arquivo.caminho.write_text(conteudo, encoding="utf-8")
        assert recusa(arquivo.carregar), conteudo
        with redirect_stdout(StringIO()):  # oculta os avisos esperados
            assert len(abrir(arquivo)) == 0
        copia = Path(pasta) / f"financas-ilegivel-{numero}.json"
        assert copia.read_text(encoding="utf-8") == conteudo

print("Todos os testes passaram.")
```

Confira à mão o que depende do terminal:

| Situação | Como testar | Resultado esperado |
|---|---|---|
| Os dados permanecem | Lançar, sair e abrir de novo | A quantidade carregada é a mesma |
| Janela fechada | Lançar e fechar a janela, sem usar a opção 0 | O lançamento está lá ao reabrir |
| Arquivo danificado | Apagar o final de `financas.json` no editor | Aviso, e o original em `financas-ilegivel-1.json` |
| Outra pasta de trabalho | Executar a partir de outra pasta | Os mesmos dados aparecem |
| Planilha aberta | Exportar, abrir no Excel e exportar de novo | Mensagem, e o programa continua |
| Categoria com e sem acento | Lançar em `Saúde` e em `saude` | Uma só categoria no resumo |
| Mês sem lançamentos | Extrato de um mês futuro | Só o saldo anterior |

## Erros comuns neste projeto {#erros-comuns}

- **Tratar qualquer falha de leitura como carteira vazia.** É o defeito mais grave possível aqui: o próximo lançamento apaga todos os outros.
- **Gravar direto no arquivo definitivo.** Uma interrupção no momento errado deixa um JSON pela metade.
- **Usar `open("financas.json")`.** O arquivo muda conforme a pasta de trabalho, e os dados parecem ter sumido.
- **Guardar `"R$ 1.234,56"` no arquivo.** A formatação pertence à tela. No arquivo, guarde o número.
- **Comparar datas como texto no formato brasileiro.** O extrato sai na ordem errada.
- **Deixar a data de hoje fixa dentro das funções.** Os testes passam em março e falham em abril.

## Desafios extras {#desafios}

:::exercicio basico Busca
Escreva `procurar(carteira, texto)`, que devolve os lançamentos cuja descrição ou categoria contém o texto, sem diferenciar acentos nem maiúsculas.

:::solucao
```python arquivo="busca.py" pular="1"
from datetime import date

from financas import Carteira, Lancamento, em_reais, simplificar


def procurar(carteira: Carteira, texto: str) -> list[Lancamento]:
    """Procura na descrição e na categoria, sem diferenciar acentos."""
    procurado = simplificar(texto)
    return [
        item for item in carteira
        if procurado in simplificar(item.descricao) or procurado in simplificar(item.categoria)
    ]


carteira = Carteira()
carteira.lancar(date(2026, 3, 5), "Farmácia", "Saúde", -4_590)
carteira.lancar(date(2026, 3, 6), "Mercado", "Alimentação", -25_000)
carteira.lancar(date(2026, 3, 8), "Plano de saúde", "Contas", -31_000)
for item in procurar(carteira, "SAUDE"):
    print(f"{item.data:%d/%m} {item.descricao}: {em_reais(item.centavos)}")
print(procurar(carteira, "cinema"))
```

```saida
05/03 Farmácia: -R$ 45,90
08/03 Plano de saúde: -R$ 310,00
[]
```

A função `simplificar`, escrita para comparar categorias, resolve também a busca. Ela é aplicada aos dois lados da comparação.
:::
:::

:::exercicio intermediario Compra parcelada
Escreva `parcelar(carteira, compra, descricao, categoria, centavos, parcelas)`, que cria uma despesa por mês, a partir do mês seguinte ao da compra. A soma das parcelas deve ser exata, e uma compra no dia 31 vence no último dia dos meses mais curtos.

:::solucao
```python arquivo="parcelas.py" pular="1"
from calendar import monthrange
from datetime import date

from financas import Carteira, Lancamento, em_reais


def somar_meses(data: date, meses: int) -> date:
    """Soma meses e limita ao último dia do mês de destino."""
    ano, resto = divmod(data.year * 12 + data.month - 1 + meses, 12)
    return date(ano, resto + 1, min(data.day, monthrange(ano, resto + 1)[1]))


def parcelar(
    carteira: Carteira, compra: date, descricao: str, categoria: str, centavos: int, parcelas: int
) -> list[Lancamento]:
    """Cria uma despesa por mês. A primeira parcela absorve os centavos que sobram."""
    if not 1 <= parcelas <= centavos:
        raise ValueError("Quantidade de parcelas inválida.")
    valor, sobra = divmod(centavos, parcelas)
    return [
        carteira.lancar(
            somar_meses(compra, numero),
            f"{descricao} ({numero}/{parcelas})",
            categoria,
            -(valor + sobra if numero == 1 else valor),
        )
        for numero in range(1, parcelas + 1)
    ]


carteira = Carteira()
for item in parcelar(carteira, date(2026, 12, 31), "Geladeira", "Casa", 250_000, 3):
    print(f"{item.data:%d/%m/%Y} {item.descricao}: {em_reais(item.centavos)}")
print(sum(item.centavos for item in carteira))
```

```saida
31/01/2027 Geladeira (1/3): -R$ 833,34
28/02/2027 Geladeira (2/3): -R$ 833,33
31/03/2027 Geladeira (3/3): -R$ 833,33
-250000
```

Cada data é calculada a partir da compra, e não da parcela anterior, como explica o [capítulo 5](05-timedelta.html#exemplo-pratico). O centavo que sobra da divisão fica na primeira parcela.
:::
:::

:::exercicio desafiador Importar uma planilha
Escreva `importar_csv(carteira, caminho)`, que lê um arquivo no mesmo formato da exportação, com ou sem a coluna `Código`, e acrescenta os lançamentos à carteira. Linhas inválidas são relatadas com o número, e as válidas entram. Importar o mesmo arquivo duas vezes não pode duplicar nada, mas duas compras iguais no mesmo dia são legítimas.

:::solucao
```python arquivo="importar.py" pular="1"
import csv
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from financas import Carteira, exportar_csv, ler_data, limpar, para_centavos


def importar_csv(carteira: Carteira, caminho: Path) -> tuple[int, list[str]]:
    """Acrescenta os lançamentos que ainda não existem. Devolve quantos e os problemas."""
    existentes: dict[tuple, int] = {}
    for item in carteira:
        chave = (item.data, item.descricao, item.centavos)
        existentes[chave] = existentes.get(chave, 0) + 1

    incluidos, problemas = 0, []
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")
        if not {"Data", "Descrição", "Categoria", "Valor"} <= set(leitor.fieldnames or []):
            raise ValueError("O arquivo não tem as colunas esperadas.")
        for linha in leitor:
            try:
                if None in linha.values():
                    raise ValueError("faltam campos")
                if not linha["Data"].strip():
                    raise ValueError("data vazia")
                data = ler_data(linha["Data"], date.today())
                descricao = limpar(linha["Descrição"])
                categoria = carteira.nome_da_categoria(linha["Categoria"])
                valor = linha["Valor"].strip()
                centavos = para_centavos(valor.removeprefix("-"))
            except ValueError as erro:
                problemas.append(f"linha {leitor.line_num}: {erro}")
                continue
            centavos = -centavos if valor.startswith("-") else centavos
            chave = (data, descricao, centavos)
            if existentes.get(chave, 0) > 0:
                existentes[chave] -= 1
                continue
            carteira.lancar(data, descricao, categoria, centavos)
            incluidos += 1
    return incluidos, problemas


EXTRATO = """\
Data;Descrição;Categoria;Valor
05/03/2026;Ônibus;Transporte;-5,00
05/03/2026;Ônibus;transporte;-5,00
06/03/2026;Salário;Trabalho;3.500,00
31/02/2026;Erro;Outros;-1,00
07/03/2026;Lanche;Alimentação;doze
"""

carteira = Carteira()
with TemporaryDirectory() as pasta:
    caminho = Path(pasta) / "extrato.csv"
    caminho.write_text(EXTRATO, encoding="utf-8")
    incluidos, problemas = importar_csv(carteira, caminho)
    print(incluidos, carteira.categorias)
    print("\n".join(problemas))
    print(importar_csv(carteira, caminho)[0])

    exportar_csv(carteira, caminho)
    print(importar_csv(carteira, caminho), importar_csv(Carteira(), caminho))
```

```saida
3 ['Trabalho', 'Transporte']
linha 5: Data inválida. Digite como 25/12/2026.
linha 6: Digite um valor como 1.234,56.
0
(0, []) (3, [])
```

- A contagem de `existentes` é feita antes do laço e diminui a cada coincidência, como no [exercício 17](16-exercicios.html#desafiador). Assim, a segunda passagem de ônibus é importada.
- As conversões da etapa 1 foram reaproveitadas. `para_centavos` não aceita sinal, e por isso ele é separado antes.
- A função devolve os problemas em vez de exibi-los. O terminal decide como mostrar.
- Quem chama deve salvar a carteira depois. Importar e gravar são decisões diferentes.
:::
:::

## Lista de conclusão {#conclusao}

- Todos os requisitos foram atendidos, e os testes passam.
- Você estragou o arquivo de propósito, e nenhum dado foi perdido.
- `input` e `print` aparecem só em `Terminal` e em `abrir`.
- Nenhuma classe além de `ArquivoJson` sabe que os dados ficam em JSON.
- Você sabe explicar por que a gravação usa um arquivo temporário.
- O programa funciona quando executado a partir de outra pasta.

Concluído o projeto, avance na [trilha de estudos](/trilha.html#etapa-5). O módulo 7 trata das exceções por completo e volta a este programa, em uma [refatoração guiada](/modulos/07-excecoes/09-refatoracao-financeiro.html).

## Conteúdos relacionados {#relacionados}

- [Serialização e desserialização](12-serializacao.html)
- [Todos os projetos](/projetos.html)
- [Projeto 3: Controle de estoque](/modulos/05-poo/23-projeto-estoque.html), que agora você sabe como guardar em arquivo
- Documentação oficial: [`json`](https://docs.python.org/pt-br/3/library/json.html), [`datetime`](https://docs.python.org/pt-br/3/library/datetime.html) e [`pathlib`](https://docs.python.org/pt-br/3/library/pathlib.html)

