=== modulos/03-estruturas-de-dados/01-visao-geral.html | Visão geral das estruturas de dados | Uma variável guarda um valor. Uma estrutura de dados guarda muitos, e a forma de organizá-los decide o que fica fácil e o que fica difícil.
## Antes de começar {#antes-de-comecar}

Três problemas do módulo 2, para resolver sem consultar. Se dois deles travarem, revise os capítulos indicados antes de seguir.

:::exercicio basico Aquecimento: saudação
Leia a hora, de 0 a 23, e mostre `Bom dia` antes das 12, `Boa tarde` antes das 18 e `Boa noite` a partir daí.

:::solucao
```python entrada="18"
hora = int(input("Hora: "))

if hora < 12:
    print("Bom dia")
elif hora < 18:
    print("Boa tarde")
else:
    print("Boa noite")
```

```saida
Hora: 18
Boa noite
```

Para revisar: [condicionais](/modulos/02-fundamentos/16-condicionais.html).
:::
:::

:::exercicio basico Aquecimento: múltiplos de 7
Quantos números de 1 a 100 são múltiplos de 7?

:::solucao
```python
quantidade = 0
for n in range(1, 101):
    if n % 7 == 0:
        quantidade += 1
print(quantidade)
```

```saida
14
```

Para revisar: [for e range](/modulos/02-fundamentos/19-for-e-range.html) e [contadores](/modulos/02-fundamentos/22-contadores-e-acumuladores.html).
:::
:::

:::exercicio basico Aquecimento: avaliação de 1 a 5
Peça uma nota de 1 a 5 até receber um valor válido. Texto e números fora do intervalo devem ser recusados.

:::solucao
```python entrada="ótimo|9|4"
while True:
    try:
        nota = int(input("Nota de 1 a 5: "))
    except ValueError:
        print("Digite um número inteiro.")
        continue
    if 1 <= nota <= 5:
        break
    print("A nota vai de 1 a 5.")

print("Obrigado! Nota", nota)
```

```saida
Nota de 1 a 5: ótimo
Digite um número inteiro.
Nota de 1 a 5: 9
A nota vai de 1 a 5.
Nota de 1 a 5: 4
Obrigado! Nota 4
```

Para revisar: [validação de entradas](/modulos/02-fundamentos/23-validacao.html#padrao-completo).
:::
:::

## O que é {#o-que-e}

Uma **estrutura de dados** é uma forma de organizar vários valores sob um único nome. Python oferece quatro de uso diário, prontas na linguagem: **lista**, **tupla**, **conjunto** e **dicionário**. Juntas, são chamadas de **coleções**.

## Por que existe {#por-que-existe}

Sem uma estrutura, guardar as notas de uma turma exigiria uma variável por aluno:

```python
nota1 = 7.5
nota2 = 8.0
nota3 = 5.5
media = (nota1 + nota2 + nota3) / 3
print(media)
```

```saida
7.0
```

O código só funciona para três alunos. Com trinta, seriam trinta variáveis e uma soma enorme. Se entrasse mais um, o programa precisaria ser reescrito. Com uma lista, que você já usou para alimentar o `for`, nada muda:

```python
notas = [7.5, 8.0, 5.5]
print(sum(notas) / len(notas))

notas.append(9.0)
print(sum(notas) / len(notas))
```

```saida
7.0
7.5
```

A quantidade de valores deixou de estar escrita no código e passou a fazer parte dos **dados**.

## As quatro estruturas {#as-quatro}

<figure class="diagrama"><svg viewBox="0 0 700 330" role="img" aria-label="Lista e tupla com posições numeradas, conjunto sem posições e dicionário com chaves ligadas a valores">
<text class="forte" x="10" y="22">Lista: em ordem, pode mudar</text>
<rect class="d-azul" x="10" y="50" width="80" height="44"/><rect class="d-azul" x="90" y="50" width="80" height="44"/><rect class="d-azul" x="170" y="50" width="80" height="44"/><text class="meio mono" x="50" y="77">7.5</text><text class="meio mono" x="130" y="77">8.0</text><text class="meio mono" x="210" y="77">5.5</text><text class="meio mono" x="50" y="112">0</text><text class="meio mono" x="130" y="112">1</text><text class="meio mono" x="210" y="112">2</text><path class="d-guia" stroke-dasharray="5 4" fill="none" d="M250 50H320V94H250"/><text class="meio peq" x="285" y="76">cabe mais</text>
<text class="forte" x="380" y="22">Tupla: em ordem, não muda</text>
<rect class="d-caixa" x="380" y="50" width="100" height="44"/><rect class="d-caixa" x="480" y="50" width="100" height="44"/><text class="meio mono" x="430" y="77">-12.97</text><text class="meio mono" x="530" y="77">-38.50</text><text class="meio mono" x="430" y="112">0</text><text class="meio mono" x="530" y="112">1</text>
<path class="d-guia" d="M10 140H690"/><path class="d-guia" d="M350 10V320"/>
<text class="forte" x="10" y="172">Conjunto: sem repetição, sem posição</text>
<ellipse class="d-verde" cx="165" cy="250" rx="150" ry="58"/><text class="meio mono" x="95" y="240">"café"</text><text class="meio mono" x="190" y="225">"arroz"</text><text class="meio mono" x="180" y="280">"feijão"</text>
<text class="forte" x="380" y="172">Dicionário: cada chave leva a um valor</text>
<rect class="d-azul" x="380" y="195" width="110" height="36" rx="6"/><rect class="d-azul" x="380" y="239" width="110" height="36" rx="6"/><rect class="d-azul" x="380" y="283" width="110" height="36" rx="6"/><text class="meio mono" x="435" y="218">"nome"</text><text class="meio mono" x="435" y="262">"idade"</text><text class="meio mono" x="435" y="306">"ativo"</text>
<path class="d-seta" d="M490 213H557"/><path class="d-seta" d="M490 257H557"/><path class="d-seta" d="M490 301H557"/><rect class="d-caixa" x="560" y="195" width="110" height="36" rx="6"/><rect class="d-caixa" x="560" y="239" width="110" height="36" rx="6"/><rect class="d-caixa" x="560" y="283" width="110" height="36" rx="6"/><text class="meio mono" x="615" y="218">"Lia"</text><text class="meio mono" x="615" y="262">31</text><text class="meio mono" x="615" y="306">True</text>
</svg><figcaption>Listas e tuplas são acessadas pela posição. Dicionários são acessados pela chave. Conjuntos respondem a uma pergunta: este item está aqui?</figcaption></figure>

| | Lista | Tupla | Conjunto | Dicionário |
|---|---|---|---|---|
| Escreve-se | `[1, 2]` | `(1, 2)` | `{1, 2}` | `{"a": 1}` |
| Vazia | `[]` | `()` | `set()` | `{}` |
| Nome do tipo | `list` | `tuple` | `set` | `dict` |
| Mantém a ordem | Sim | Sim | Não | Sim, a de inserção |
| Pode ser alterada | Sim | Não | Sim | Sim |
| Aceita repetição | Sim | Sim | Não | Chaves não, valores sim |
| Acesso | Por posição | Por posição | Não há | Por chave |

:::analogia Comparação: quatro objetos conhecidos
A **lista** é uma lista de tarefas: tem ordem, e itens entram e saem. A **tupla** é uma data impressa em um documento: dia, mês e ano, sempre nessa ordem, sem alteração. O **conjunto** é a lista de presença conferida na porta: importa quem veio, e ninguém é contado duas vezes. O **dicionário** é uma agenda telefônica: você procura pelo nome e encontra o número.
:::

## O que todas têm em comum {#em-comum}

Quatro operações funcionam do mesmo jeito em qualquer coleção:

```python
lista = ["café", "arroz", "café"]
tupla = ("café", "arroz", "café")
conjunto = {"café", "arroz", "café"}
dicionario = {"café": 18.90, "arroz": 27.50}

for colecao in (lista, tupla, conjunto, dicionario):
    print(type(colecao).__name__, len(colecao), "café" in colecao, sorted(colecao))
```

```saida
list 3 True ['arroz', 'café', 'café']
tuple 3 True ['arroz', 'café', 'café']
set 2 True ['arroz', 'café']
dict 2 True ['arroz', 'café']
```

- `len` devolve a quantidade de itens. O conjunto tem 2, porque a repetição foi descartada.
- `in` verifica se um item está presente. No dicionário, a busca é feita nas **chaves**.
- `sorted` devolve uma **lista** nova em ordem, qualquer que seja a coleção de origem.
- `for` percorre os itens um a um.

## Converter entre elas {#converter}

Os nomes dos tipos servem para converter. Cada conversão adota as regras do destino:

```python
senhas_chamadas = [12, 15, 12, 18, 15]

print(tuple(senhas_chamadas))
print(sorted(set(senhas_chamadas)))
print(len(senhas_chamadas) - len(set(senhas_chamadas)), "chamadas repetidas")
print(dict([("Ana", 9), ("Rui", 7)]))
print(list("Oi!"))
```

```saida
(12, 15, 12, 18, 15)
[12, 15, 18]
2 chamadas repetidas
{'Ana': 9, 'Rui': 7}
['O', 'i', '!']
```

Converter para conjunto elimina repetições, mas também **perde a ordem**. Por isso o `sorted` na segunda linha.

## Exemplo prático: inscrições em um curso {#exemplo-pratico}

As quatro estruturas costumam aparecer no mesmo programa, cada uma no papel em que é melhor:

```python arquivo="inscricoes.py"
curso = ("Python do zero", 40)                       # tupla: dados que andam juntos
chegada = ["Lia", "Rui", "Ana", "Rui", "Davi"]       # lista: ordem de chegada
bolsistas = {"Ana", "Davi"}                          # conjunto: pertence ou não?
cidades = {"Lia": "Natal", "Rui": "Belém", "Ana": "Natal", "Davi": "Goiânia"}

nome_do_curso, horas = curso
print(f"{nome_do_curso} ({horas} h)")

confirmados = []
for pessoa in chegada:
    if pessoa in confirmados:
        print(f"  {pessoa}: inscrição repetida")
        continue
    confirmados.append(pessoa)
    tipo = "bolsista" if pessoa in bolsistas else "pagante"
    print(f"  {pessoa}, de {cidades[pessoa]}: {tipo}")

print("Total:", len(confirmados))
```

```saida
Python do zero (40 h)
  Lia, de Natal: pagante
  Rui, de Belém: pagante
  Ana, de Natal: bolsista
  Rui: inscrição repetida
  Davi, de Goiânia: bolsista
Total: 4
```

**Análise.**

- A ordem de chegada importa, então `chegada` e `confirmados` são listas.
- A pergunta sobre bolsistas é sempre "está ou não está?". É o papel do conjunto.
- A cidade é encontrada **a partir do nome**. É o papel do dicionário.
- Nome e carga horária formam um par fixo, desmontado em duas variáveis na mesma linha. A técnica se chama [desempacotamento](05-tuplas.html#desempacotamento).

Escolher a estrutura é decidir quais perguntas o programa fará aos dados. O capítulo [Qual estrutura utilizar](17-qual-estrutura.html) transforma essa ideia em um roteiro.

## Erros comuns {#erros-comuns}

**Usar `{}` para criar um conjunto vazio.** `{}` é um dicionário vazio. O conjunto vazio é `set()`.

**Esperar ordem de um conjunto.** A ordem exibida pode mudar de uma execução para outra. Se ela importa, use lista ou `sorted`.

**Chamar uma variável de `list`, `dict` ou `set`.** O nome do tipo deixa de funcionar no restante do programa:

```python erro="TypeError"
list = [3, 1, 2]
letras = list("abc")
```

A mensagem é `'list' object is not callable`: `list` agora é a sua lista, e não o tipo. Prefira um nome que diga o que há dentro, como `notas`.

## Boas práticas {#boas-praticas}

- Use nomes no plural para coleções (`alunos`) e no singular para cada item (`aluno`).
- Guarde em uma lista itens **do mesmo tipo de coisa**. Misturar nome, idade e preço na mesma lista é sinal de que falta um dicionário.
- Na dúvida, comece com uma lista e troque quando perceber que faz sempre a mesma pergunta difícil a ela.

## Exercícios {#exercicios}

:::exercicio basico Qual estrutura?
Para cada situação, escolha entre lista, tupla, conjunto e dicionário: (1) as músicas de uma playlist; (2) o preço de cada produto, consultado pelo código de barras; (3) os e-mails que já receberam uma mensagem; (4) a largura e a altura de uma imagem.

:::solucao
1. **Lista**: a ordem importa, a mesma música pode se repetir e a playlist muda.
2. **Dicionário**: procura-se um valor a partir de uma chave.
3. **Conjunto**: a pergunta é "já recebeu?", e repetições não interessam.
4. **Tupla**: dois valores que formam um dado só e têm posição fixa.
:::
:::

:::exercicio intermediario Quantas visitas únicas?
A lista `["10.0.0.5", "10.0.0.9", "10.0.0.5", "10.0.0.7", "10.0.0.9", "10.0.0.5"]` traz os endereços que acessaram um site. Mostre o total de acessos, a quantidade de endereços diferentes e a média de acessos por endereço.

:::solucao
```python
acessos = ["10.0.0.5", "10.0.0.9", "10.0.0.5", "10.0.0.7", "10.0.0.9", "10.0.0.5"]

unicos = set(acessos)
print("Acessos:", len(acessos))
print("Endereços:", len(unicos))
print(f"Média: {len(acessos) / len(unicos):.1f}")
```

```saida
Acessos: 6
Endereços: 3
Média: 2.0
```

Uma linha com `set` substitui um laço que verificaria se cada endereço já apareceu.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Tipos de dados: visão geral](/modulos/02-fundamentos/04-tipos-de-dados.html)
- [Listas](02-listas.html) e [Dicionários](07-dicionarios.html)
- [Qual estrutura utilizar](17-qual-estrutura.html)
- Documentação oficial: [estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html), no tutorial

=== modulos/03-estruturas-de-dados/02-listas.html | Listas | A coleção mais usada em Python: uma sequência em ordem, de qualquer tamanho, que pode ser alterada a qualquer momento.
## O que é {#o-que-e}

Uma **lista** é uma sequência ordenada e alterável de valores. É escrita entre colchetes, com os itens separados por vírgula.

```python
compras = ["arroz", "café", "leite"]
print(compras)
print(len(compras))
```

```saida
['arroz', 'café', 'leite']
3
```

## Por que existe {#por-que-existe}

Boa parte dos dados reais é uma sequência cujo tamanho não se conhece ao escrever o programa: as mensagens de uma conversa, os itens de um carrinho, as linhas de um arquivo. A lista cresce e diminui conforme a necessidade, e guarda os itens na ordem em que foram colocados.

## Criar listas {#criar}

```python
vazia = []
notas = [8.5, 7.0, 9.2]
mista = ["Lia", 31, True]
dias = list(range(1, 6))
letras = list("abc")
palavras = "ana,bia,caio".split(",")
zeros = [0] * 4

for exemplo in (vazia, notas, mista, dias, letras, palavras, zeros):
    print(exemplo)
```

```saida
[]
[8.5, 7.0, 9.2]
['Lia', 31, True]
[1, 2, 3, 4, 5]
['a', 'b', 'c']
['ana', 'bia', 'caio']
[0, 0, 0, 0]
```

- `list(...)` monta uma lista com os itens de qualquer sequência.
- `split` divide um texto e devolve uma lista de textos. É a forma mais comum de obter listas a partir de dados digitados ou lidos de arquivos.
- `[0] * 4` repete o conteúdo. Serve bem para números e textos. Com listas dentro de listas, há uma [armadilha importante](12-estruturas-aninhadas.html#armadilha).

Listas longas podem ocupar várias linhas. A vírgula depois do último item é permitida e recomendada, porque facilita acrescentar outro:

```python
estados = [
    "Acre",
    "Bahia",
    "Ceará",
]
print(len(estados))
```

```saida
3
```

## Acessar e alterar itens {#acessar}

Cada item tem uma posição, o **índice**, que começa em zero. Índices negativos contam a partir do fim. São as mesmas regras das [strings](/modulos/02-fundamentos/07-strings.html#como-funciona), mas, na lista, é possível **trocar** um item:

:::rastreador

```python
fila = ["Ana", "Bia", "Caio"]
primeiro = fila[0]
ultimo = fila[-1]
fila[1] = "Beatriz"
fila.append("Davi")
print(primeiro, ultimo, len(fila))
```

```passos
A lista é criada com três itens, nas posições 0, 1 e 2.
fila[0] é o primeiro item. A lista não muda.
fila[-1] é o último item, seja qual for o tamanho da lista.
O item da posição 1 é substituído. Os outros continuam onde estavam.
append acrescenta um item no fim. A lista cresce sozinha.
ultimo ainda é "Caio". Ele foi obtido antes do append e não acompanha a lista.
```

:::

O próximo capítulo, [Indexação e slicing](03-indexacao-e-slicing.html), aprofunda o acesso por posição e mostra como obter vários itens de uma vez.

## Consultar {#consultar}

```repl
>>> temperaturas = [22.5, 31.0, 28.4, 31.0]
>>> len(temperaturas)
4
>>> max(temperaturas), min(temperaturas)
(31.0, 22.5)
>>> sum(temperaturas) / len(temperaturas)
28.225
>>> 31.0 in temperaturas
True
>>> 40 not in temperaturas
True
>>> temperaturas.count(31.0)
2
>>> temperaturas.index(31.0)
1
```

`count` conta as ocorrências. `index` devolve a posição da **primeira** ocorrência e gera `ValueError` se o item não existir. Por isso, verifique com `in` antes.

Em uma lista vazia, `max` e `min` geram `ValueError`, e a média gera `ZeroDivisionError`. Uma lista vazia é [falsa em um `if`](/modulos/02-fundamentos/08-booleanos.html), o que deixa a proteção curta:

```python
vendas = []

if vendas:
    print("Maior venda:", max(vendas))
else:
    print("Nenhuma venda hoje")
```

```saida
Nenhuma venda hoje
```

## Juntar, repetir e comparar {#operadores}

```repl
>>> manha = ["Ana", "Bia"]
>>> tarde = ["Caio"]
>>> manha + tarde
['Ana', 'Bia', 'Caio']
>>> manha
['Ana', 'Bia']
>>> [1, 2, 3] == [1, 2, 3]
True
>>> [1, 2, 3] == [3, 2, 1]
False
>>> [2, 5] < [2, 9]
True
```

- `+` cria uma lista **nova**. As originais não mudam.
- `==` compara item por item, na ordem.
- `<` compara os primeiros itens. Se empatarem, compara os segundos, e assim por diante. É a mesma lógica da ordem alfabética.

## Exemplo prático: consumo de energia {#exemplo-pratico}

Um programa que recebe os consumos mensais em uma só linha e aponta os meses acima da média:

```python arquivo="energia.py" entrada="180 210 165 240 198 207"
MESES = ["jan", "fev", "mar", "abr", "mai", "jun"]

texto = input("Consumo de janeiro a junho, em kWh: ")
consumos = []
for parte in texto.split():
    consumos.append(int(parte))

if len(consumos) != len(MESES):
    print(f"Informe {len(MESES)} valores. Foram recebidos {len(consumos)}.")
else:
    media = sum(consumos) / len(consumos)
    print(f"Média: {media:.1f} kWh")

    acima = []
    for posicao in range(len(MESES)):
        if consumos[posicao] > media:
            acima.append(MESES[posicao])
    print("Acima da média:", ", ".join(acima))

    pico = consumos.index(max(consumos))
    print(f"Maior consumo: {MESES[pico]}, com {consumos[pico]} kWh")
```

```saida
Consumo de janeiro a junho, em kWh: 180 210 165 240 198 207
Média: 200.0 kWh
Acima da média: fev, abr, jun
Maior consumo: abr, com 240 kWh
```

**Análise.**

- **O padrão de construção:** cria-se uma lista vazia, percorre-se a origem e acrescenta-se com `append` o que interessa. Ele aparece duas vezes, em `consumos` e em `acima`. No capítulo de [list comprehension](10-list-comprehension.html) você verá a forma compacta.
- `split()` sem argumento separa por qualquer quantidade de espaços e devolve textos. A conversão para `int` é feita item a item.
- `MESES` e `consumos` são **listas paralelas**: a posição 3 de uma corresponde à posição 3 da outra. Funciona, mas depende de as duas ficarem sempre alinhadas. [`zip`](09-percorrer-estruturas.html#zip) e [dicionários](07-dicionarios.html) resolvem melhor.
- `", ".join(lista)` faz o caminho inverso do `split`: une textos com um separador.

## Erros comuns {#erros-comuns}

**Acessar uma posição que não existe:**

```python erro="IndexError"
itens = ["a", "b", "c"]
print(itens[3])
```

Uma lista de três itens tem as posições 0, 1 e 2. A mensagem é `list index out of range`.

**Tentar criar um item por atribuição.** `itens[3] = "d"` também gera `IndexError`. A atribuição só troca o que já existe. Para acrescentar, use `append`.

**Somar lista com item.** `itens + "d"` gera `TypeError: can only concatenate list (not "str") to list`. O correto é `itens + ["d"]` ou `itens.append("d")`.

**Usar `join` com números.** `", ".join([1, 2])` gera `TypeError: sequence item 0: expected str instance, int found`. Converta cada item para texto antes.

**Copiar com `=`.** `outra = itens` não cria uma segunda lista. As duas variáveis passam a se referir à mesma. O assunto tem um [capítulo próprio](15-referencias.html).

## Boas práticas {#boas-praticas}

- Mantenha na lista itens do mesmo tipo de coisa. Isso permite tratar todos com o mesmo laço.
- Verifique a lista vazia antes de calcular média, máximo ou mínimo.
- Evite listas paralelas em programas novos.
- Prefira `for item in lista` a `for i in range(len(lista))`, a não ser que precise da posição.

## Exercícios {#exercicios}

:::exercicio basico Arrumar a mochila
Crie a lista `["caderno", "estojo"]`. Acrescente `"garrafa"`, troque `"estojo"` por `"lápis"` usando a posição e mostre a lista e o tamanho.

:::solucao
```python
mochila = ["caderno", "estojo"]
mochila.append("garrafa")
mochila[1] = "lápis"

print(mochila)
print(len(mochila))
```

```saida
['caderno', 'lápis', 'garrafa']
3
```

`append` aumenta a lista. A atribuição por posição troca um item e não muda o tamanho.
:::
:::

:::exercicio basico As pontas da fila
Com `fila = ["Ana", "Bia", "Caio", "Davi"]`, mostre a primeira pessoa, a última e a penúltima, sem escrever os números 2 e 3.

:::solucao
```python
fila = ["Ana", "Bia", "Caio", "Davi"]
print(fila[0])
print(fila[-1])
print(fila[-2])
```

```saida
Ana
Davi
Caio
```

Índices negativos contam do fim e continuam corretos se a fila crescer.
:::
:::

:::exercicio basico Palavras longas
Com `palavras = ["sol", "montanha", "rio", "floresta"]`, monte outra lista só com as que têm mais de 4 letras.

:::solucao
```python
palavras = ["sol", "montanha", "rio", "floresta"]

longas = []
for palavra in palavras:
    if len(palavra) > 4:
        longas.append(palavra)

print(longas)
```

```saida
['montanha', 'floresta']
```

Começar com uma lista vazia e acrescentar dentro do laço é o acumulador das listas. Você o usará o tempo todo.
:::
:::

:::exercicio basico Primeiro, último e tamanho
Leia uma frase, separe as palavras em uma lista e mostre a primeira, a última e a quantidade.

:::solucao
```python entrada="a prática leva à fluência"
palavras = input("Frase: ").split()

if palavras:
    print("Primeira:", palavras[0])
    print("Última:", palavras[-1])
    print("Quantidade:", len(palavras))
else:
    print("Nenhuma palavra digitada")
```

```saida
Frase: a prática leva à fluência
Primeira: a
Última: fluência
Quantidade: 5
```

Sem o `if`, uma frase vazia causaria `IndexError` em `palavras[0]`.
:::
:::

:::exercicio intermediario Somente os válidos
A partir de `["12", "abc", "7", "", "-3", "40"]`, crie uma lista de inteiros com os textos que podem ser convertidos. Guarde os recusados em outra lista e mostre as duas.

:::solucao
```python
textos = ["12", "abc", "7", "", "-3", "40"]

numeros = []
recusados = []
for texto in textos:
    try:
        numeros.append(int(texto))
    except ValueError:
        recusados.append(texto)

print("Números:", numeros)
print("Recusados:", recusados)
```

```saida
Números: [12, 7, -3, 40]
Recusados: ['abc', '']
```

Se `int` falhar, o `append` da mesma linha não chega a ser executado, e nada inválido entra na lista. Guardar os recusados permite informar o problema a quem enviou os dados.
:::
:::

:::exercicio desafiador Intercalar duas filas
Duas filas de atendimento serão unidas alternando uma pessoa de cada: `["A1", "A2", "A3", "A4"]` e `["B1", "B2"]`. Quando uma acabar, siga com o que restar da outra.

:::solucao
```python
fila_a = ["A1", "A2", "A3", "A4"]
fila_b = ["B1", "B2"]

unida = []
for i in range(max(len(fila_a), len(fila_b))):
    if i < len(fila_a):
        unida.append(fila_a[i])
    if i < len(fila_b):
        unida.append(fila_b[i])

print(unida)
```

```saida
['A1', 'B1', 'A2', 'B2', 'A3', 'A4']
```

O laço vai até o tamanho da **maior** fila, e cada acesso é protegido por um `if`. São duas verificações independentes, e não `elif`, porque na mesma volta as duas filas podem contribuir.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Indexação e slicing](03-indexacao-e-slicing.html)
- [Métodos de listas](04-metodos-de-listas.html)
- [Contadores e acumuladores](/modulos/02-fundamentos/22-contadores-e-acumuladores.html)
- Documentação oficial: [o tipo `list`](https://docs.python.org/pt-br/3/library/stdtypes.html#lists) e [listas no tutorial](https://docs.python.org/pt-br/3/tutorial/introduction.html#lists)

=== modulos/03-estruturas-de-dados/03-indexacao-e-slicing.html | Indexação e slicing | Obter um item, um trecho, um item a cada tantos ou a sequência invertida, com uma única notação.
## O que é {#o-que-e}

**Indexação** é obter **um** item pela posição: `dias[2]`. **Slicing**, ou fatiamento, é obter **um trecho**: `dias[1:4]`. As duas funcionam em qualquer sequência: listas, tuplas, strings e `range`.

## Por que existe {#por-que-existe}

Pegar os três primeiros colocados, ignorar o cabeçalho de um arquivo, dividir resultados em páginas: são tarefas diárias que exigiriam um laço com contador. O slicing descreve o trecho desejado em vez de descrever como percorrê-lo.

## Indexação {#indexacao}

```repl
>>> dias = ["seg", "ter", "qua", "qui", "sex", "sáb"]
>>> dias[0]
'seg'
>>> dias[-1]
'sáb'
>>> dias[-2]
'sex'
>>> dias[len(dias) - 1]
'sáb'
>>> dias[6]
Traceback (most recent call last):
  ...
IndexError: list index out of range
```

As posições válidas vão de `0` a `len(dias) - 1`, ou de `-len(dias)` a `-1`. O índice pode ser qualquer expressão que resulte em um inteiro. Um `float` não serve: `dias[4 / 2]` gera `TypeError`, e `dias[4 // 2]` funciona.

## Slicing: os números são cortes {#slicing}

A notação é `sequencia[inicio:fim]`. O item da posição `inicio` entra, e o da posição `fim` **não**. A regra parece arbitrária até que se imaginem os números **entre** os itens, como marcas de corte:

<figure class="diagrama"><svg viewBox="0 0 700 200" role="img" aria-label="Fatia de 1 a 4: os cortes ficam entre os itens, e a fatia contém ter, qua e qui">
<rect class="d-caixa" x="50" y="60" width="100" height="54"/><rect class="d-aqui" x="150" y="60" width="100" height="54"/><rect class="d-aqui" x="250" y="60" width="100" height="54"/><rect class="d-aqui" x="350" y="60" width="100" height="54"/><rect class="d-caixa" x="450" y="60" width="100" height="54"/><rect class="d-caixa" x="550" y="60" width="100" height="54"/>
<text class="meio mono" x="100" y="92">"seg"</text><text class="meio mono" x="200" y="92">"ter"</text><text class="meio mono" x="300" y="92">"qua"</text><text class="meio mono" x="400" y="92">"qui"</text><text class="meio mono" x="500" y="92">"sex"</text><text class="meio mono" x="600" y="92">"sáb"</text>
<path class="d-linha" d="M150 46V126M450 46V126"/>
<text class="meio mono" x="50" y="38">0</text><text class="meio mono forte" x="150" y="38">1</text><text class="meio mono" x="250" y="38">2</text><text class="meio mono" x="350" y="38">3</text><text class="meio mono forte" x="450" y="38">4</text><text class="meio mono" x="550" y="38">5</text><text class="meio mono" x="650" y="38">6</text>
<text class="meio mono" x="50" y="146">-6</text><text class="meio mono" x="150" y="146">-5</text><text class="meio mono" x="250" y="146">-4</text><text class="meio mono" x="350" y="146">-3</text><text class="meio mono" x="450" y="146">-2</text><text class="meio mono" x="550" y="146">-1</text>
<text class="meio mono" x="350" y="184">dias[1:4]  ou  dias[-5:-2]</text>
</svg><figcaption>Corte na marca 1 e na marca 4: sobram três itens. A quantidade é sempre fim menos início.</figcaption></figure>

```repl
>>> dias = ["seg", "ter", "qua", "qui", "sex", "sáb"]
>>> dias[1:4]
['ter', 'qua', 'qui']
>>> dias[:3]
['seg', 'ter', 'qua']
>>> dias[3:]
['qui', 'sex', 'sáb']
>>> dias[-2:]
['sex', 'sáb']
>>> dias[:-1]
['seg', 'ter', 'qua', 'qui', 'sex']
```

| Quero | Escrevo |
|---|---|
| Os `n` primeiros | `itens[:n]` |
| Os `n` últimos | `itens[-n:]` |
| Tudo menos o primeiro | `itens[1:]` |
| Tudo menos o último | `itens[:-1]` |
| Uma cópia de tudo | `itens[:]` |

Omitir o início equivale ao começo da sequência, e omitir o fim, ao final. `itens[:n]` e `itens[n:]` dividem a sequência em duas partes, sem repetir nem perder nenhum item.

:::atencao Os n últimos quando n é zero
`itens[-n:]` com `n = 0` vira `itens[0:]`, ou seja, **tudo**, e não uma lista vazia. Se `n` vier de um cálculo, trate o zero à parte ou use `itens[len(itens) - n:]`.
:::

### Fatias não geram IndexError {#sem-erro}

Um índice fora do limite é erro. Uma fatia que ultrapassa o limite devolve o que houver:

```repl
>>> top = ["Ana", "Bia"]
>>> top[:10]
['Ana', 'Bia']
>>> top[5:]
[]
```

Isso evita verificações: `top[:3]` serve para dois ou para mil itens. Também esconde enganos: um trecho vazio inesperado não avisa que algo está errado.

## O passo {#passo}

O terceiro número define de quantos em quantos itens avançar: `sequencia[inicio:fim:passo]`.

```repl
>>> numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
>>> numeros[::2]
[0, 2, 4, 6, 8]
>>> numeros[1::3]
[1, 4, 7]
>>> numeros[::-1]
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
>>> numeros[7:2:-1]
[7, 6, 5, 4, 3]
```

Com passo negativo, a leitura vai do fim para o começo, e o início precisa ser **maior** que o fim. `[::-1]` inverte a sequência. É conhecido em Python, mas, para apenas percorrer ao contrário, `reversed(numeros)` é mais claro.

## Fatia é uma lista nova {#copia}

```python
original = [10, 20, 30, 40]
trecho = original[:2]
trecho[0] = 999

print("Original:", original)
print("Trecho:  ", trecho)
```

```saida
Original: [10, 20, 30, 40]
Trecho:   [999, 20]
```

Alterar o trecho não afetou a original. A cópia é [rasa](16-copias.html), detalhe que só importa quando os itens também são listas ou dicionários.

## Alterar por fatias {#alterar}

Em listas, uma fatia também pode ficar do **lado esquerdo** da atribuição ou ser removida com `del`:

```python
etapas = ["ler", "calcular", "mostrar", "sair"]

etapas[1:3] = ["validar", "processar", "exibir"]
print(etapas)

del etapas[-1]
print(etapas)

del etapas[:2]
print(etapas)
```

```saida
['ler', 'validar', 'processar', 'exibir', 'sair']
['ler', 'validar', 'processar', 'exibir']
['processar', 'exibir']
```

O trecho novo pode ter tamanho diferente do antigo. Strings e tuplas não aceitam essas operações, porque são [imutáveis](14-mutabilidade.html).

## Exemplo prático: paginação {#exemplo-pratico}

Lojas e buscadores mostram os resultados em páginas. Cada página é uma fatia:

```python arquivo="paginacao.py"
produtos = ["caderno", "caneta", "lápis", "borracha", "régua", "cola", "tesoura"]
POR_PAGINA = 3

total_paginas = (len(produtos) + POR_PAGINA - 1) // POR_PAGINA

for pagina in range(1, total_paginas + 1):
    inicio = (pagina - 1) * POR_PAGINA
    itens = produtos[inicio:inicio + POR_PAGINA]
    print(f"Página {pagina} de {total_paginas}: {', '.join(itens)}")
```

```saida
Página 1 de 3: caderno, caneta, lápis
Página 2 de 3: borracha, régua, cola
Página 3 de 3: tesoura
```

**Análise.**

- A página 1 começa no índice 0, a 2 no 3 e a 3 no 6. A fórmula é `(pagina - 1) * POR_PAGINA`.
- A última página tem um item só. A fatia `[6:9]` ultrapassa o fim e simplesmente devolve o que existe.
- `total_paginas` é uma **divisão arredondada para cima**. Somar `POR_PAGINA - 1` antes de usar `//` faz qualquer sobra ocupar mais uma página: (7 + 2) // 3 = 3. Com 6 produtos, (6 + 2) // 3 = 2.
- Bancos de dados fazem o mesmo com `LIMIT` e `OFFSET`, no módulo 10.

## Alternativas {#alternativas}

| Necessidade | Fatia | Alternativa |
|---|---|---|
| Separar o primeiro do resto | `primeiro, resto = v[0], v[1:]` | `primeiro, *resto = v` ([tuplas](05-tuplas.html#desempacotamento)) |
| Percorrer ao contrário | `for x in v[::-1]` | `for x in reversed(v)`: não cria outra lista |
| Verificar o começo de um texto | `nome[:2] == "Dr"` | `nome.startswith("Dr")`: mais claro |
| Dividir em grupos | `v[i:i + n]` em um laço | [`itertools.batched`](/modulos/08-modulos-pacotes/07-itertools-functools.html#percorrer) |

## Erros comuns {#erros-comuns}

**Errar por um no fim.** `dias[0:5]` não inclui a posição 5. Pense em cortes, ou confira que fim menos início é a quantidade desejada.

**Trocar `[2]` por `[2:3]`.** O primeiro devolve o **item**, e o segundo, uma **lista** com um item. Em strings a diferença não aparece, porque um caractere também é uma string.

**Usar vírgula no lugar de dois-pontos.** `dias[1,4]` gera `TypeError: list indices must be integers or slices, not tuple`.

**Esperar que a fatia altere a original.** `dias[:3]` sozinho não faz nada. É preciso guardar o resultado ou usar `del`.

## Boas práticas {#boas-praticas}

- Omita o que é padrão: `itens[:3]`, e não `itens[0:3:1]`.
- Dê nomes aos limites quando eles tiverem significado: `itens[inicio:inicio + tamanho]`.
- Evite combinar início, fim e passo na mesma fatia. Duas linhas simples são mais fáceis de conferir.

## Exercícios {#exercicios}

:::exercicio basico Preveja as fatias
Sendo `v = [10, 20, 30, 40, 50]`, o que resulta de cada expressão? (1) `v[1:3]`; (2) `v[-3:]`; (3) `v[:-3]`; (4) `v[3:1]`; (5) `v[::2]`; (6) `v[2:100]`.

:::solucao
```repl
>>> v = [10, 20, 30, 40, 50]
>>> v[1:3]
[20, 30]
>>> v[-3:]
[30, 40, 50]
>>> v[:-3]
[10, 20]
>>> v[3:1]
[]
>>> v[::2]
[10, 30, 50]
>>> v[2:100]
[30, 40, 50]
```

A quarta é vazia porque, com passo positivo, não há caminho de 3 até 1.
:::
:::

:::exercicio basico Palíndromo
Você resolveu este problema [no módulo 2](/modulos/02-fundamentos/07-strings.html#exercicios), para uma frase. Refaça de memória, agora para todas as frases de uma lista: "A base do teto desaba" e "Python". Ignore espaços e maiúsculas.

:::solucao
```python
for frase in ["A base do teto desaba", "Python"]:
    limpa = frase.lower().replace(" ", "")
    print(frase, "->", limpa == limpa[::-1])
```

```saida
A base do teto desaba -> True
Python -> False
```
:::
:::

:::exercicio intermediario Média móvel
Para suavizar oscilações, calcula-se a média de cada grupo de 3 valores consecutivos. Para `[10, 12, 17, 13, 15, 20]`, o primeiro resultado é a média de 10, 12 e 17. Mostre todas, com uma casa decimal.

:::solucao
```python
valores = [10, 12, 17, 13, 15, 20]
JANELA = 3

for i in range(len(valores) - JANELA + 1):
    trecho = valores[i:i + JANELA]
    print(trecho, f"{sum(trecho) / JANELA:.1f}")
```

```saida
[10, 12, 17] 13.0
[12, 17, 13] 14.0
[17, 13, 15] 15.0
[13, 15, 20] 16.0
```

O limite do laço é o ponto delicado. Com 6 valores e janela 3, há 4 posições iniciais possíveis: 6 - 3 + 1. Sem o ajuste, as últimas fatias viriam incompletas, sem nenhum aviso, e a média sairia errada.
:::
:::

:::exercicio desafiador Rotação de escala
Em uma escala de plantão, a cada semana a lista gira uma posição: quem era o primeiro vai para o fim. Dada `["Ana", "Bia", "Caio", "Davi"]`, mostre a escala da semana 1 (original) até a 4 e, depois, diga quem é o primeiro na semana 100, sem laço.

:::solucao
```python
equipe = ["Ana", "Bia", "Caio", "Davi"]

for semana in range(1, 5):
    giro = (semana - 1) % len(equipe)
    escala = equipe[giro:] + equipe[:giro]
    print(f"Semana {semana}: {escala}")

print("Semana 100:", equipe[(100 - 1) % len(equipe)])
```

```saida
Semana 1: ['Ana', 'Bia', 'Caio', 'Davi']
Semana 2: ['Bia', 'Caio', 'Davi', 'Ana']
Semana 3: ['Caio', 'Davi', 'Ana', 'Bia']
Semana 4: ['Davi', 'Ana', 'Bia', 'Caio']
Semana 100: Davi
```

Cortar em um ponto e trocar as duas metades de lugar gira a lista. O resto da divisão mantém o giro dentro do tamanho da equipe, por mais semanas que passem.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Strings (str)](/modulos/02-fundamentos/07-strings.html)
- [Repetição com for e range()](/modulos/02-fundamentos/19-for-e-range.html#range): a mesma regra do fim excluído
- [Cópias rasas e profundas](16-copias.html)
- Documentação oficial: [operações comuns de sequências](https://docs.python.org/pt-br/3/library/stdtypes.html#common-sequence-operations)

=== modulos/03-estruturas-de-dados/04-metodos-de-listas.html | Métodos de listas: adicionar, remover e modificar | As operações que mudam uma lista, o que cada uma devolve e quanto cada uma custa.
## Visão geral {#visao-geral}

Um **método** é uma função que pertence a um valor e é chamada com ponto: `lista.append(x)`. Estes são todos os métodos de `list`:

| Método | O que faz | Devolve |
|---|---|---|
| `append(x)` | Acrescenta `x` no fim | `None` |
| `extend(itens)` | Acrescenta **cada um** dos itens no fim | `None` |
| `insert(i, x)` | Insere `x` antes da posição `i` | `None` |
| `remove(x)` | Remove a primeira ocorrência de `x` | `None` |
| `pop()` ou `pop(i)` | Remove o último item, ou o da posição `i` | **O item removido** |
| `clear()` | Remove tudo | `None` |
| `sort()` | Coloca em ordem | `None` |
| `reverse()` | Inverte a ordem | `None` |
| `index(x)` | Procura `x` | A posição |
| `count(x)` | Conta quantas vezes `x` aparece | A quantidade |
| `copy()` | Faz uma [cópia rasa](16-copias.html) | A lista nova |

:::importante Métodos que alteram a lista devolvem None
A lista é modificada **no lugar**, e não há resultado a guardar. Escrever `lista = lista.sort()` ordena a lista e, em seguida, a substitui por `None`. É um dos enganos mais frequentes de quem começa.
:::

## Adicionar {#adicionar}

```python
tarefas = ["estudar"]

tarefas.append("treinar")
print(tarefas)

tarefas.extend(["cozinhar", "ler"])
print(tarefas)

tarefas.insert(0, "acordar")
print(tarefas)
```

```saida
['estudar', 'treinar']
['estudar', 'treinar', 'cozinhar', 'ler']
['acordar', 'estudar', 'treinar', 'cozinhar', 'ler']
```

### append ou extend? {#append-ou-extend}

`append` acrescenta **um item**, mesmo que ele seja uma lista. `extend` percorre o que recebeu e acrescenta item por item:

```python
a = [1, 2]
a.append([3, 4])
print(a, len(a))

b = [1, 2]
b.extend([3, 4])
print(b, len(b))

c = ["x"]
c.extend("yz")
print(c)
```

```saida
[1, 2, [3, 4]] 3
[1, 2, 3, 4] 4
['x', 'y', 'z']
```

A última linha surpreende: um texto é uma sequência de caracteres, então `extend` separou as letras. O operador `+=` se comporta como `extend`.

## Remover {#remover}

| Você sabe | Use |
|---|---|
| O **valor** a remover | `remove(valor)` |
| A **posição**, e quer usar o item | `item = lista.pop(posicao)` |
| A **posição**, e quer descartar o item | `del lista[posicao]` |
| Um **trecho** | `del lista[inicio:fim]` |
| Uma **condição** | Crie uma lista nova com o que fica |

```python
fila = ["Ana", "Bia", "Caio", "Davi", "Bia"]

atendida = fila.pop(0)
print("Atendida:", atendida)

fila.remove("Bia")
print(fila)

ultima = fila.pop()
print("Saiu do fim:", ultima, fila)
```

```saida
Atendida: Ana
['Caio', 'Davi', 'Bia']
Saiu do fim: Bia ['Caio', 'Davi']
```

`remove` tirou só a **primeira** "Bia". Se o valor não existir, ele gera `ValueError: list.remove(x): x not in list`. `pop` em lista vazia gera `IndexError: pop from empty list`.

### Nunca remova itens da lista que está percorrendo {#remover-no-laco}

A intenção abaixo é eliminar todos os zeros. Acompanhe o que acontece:

:::rastreador

```python
leituras = [5, 0, 0, 8]
for valor in leituras:
    if valor == 0:
        leituras.remove(valor)
print(leituras)
```

```passos
A lista tem dois zeros seguidos, nas posições 1 e 2.
O for lê a posição 0: valor é 5.
5 não é zero. Nada a remover.
O for lê a posição 1: valor é 0.
A condição é verdadeira.
O zero é removido, e os itens seguintes andam uma casa. O segundo zero agora está na posição 1.
O for avança para a posição 2, que passou a ser o 8. O segundo zero foi pulado.
8 não é zero.
A lista ficou menor, e não há mais posições a ler.
Sobrou um zero, sem nenhuma mensagem de erro.
```

:::

A solução é montar outra lista com o que deve ficar:

```python
leituras = [5, 0, 0, 8]
validas = []
for valor in leituras:
    if valor != 0:
        validas.append(valor)
print(validas)
```

```saida
[5, 8]
```

Uma [list comprehension](10-list-comprehension.html) faz isso em uma linha.

## Ordenar {#ordenar}

Há duas formas. A diferença é o que acontece com a original:

| | `lista.sort()` | `sorted(colecao)` |
|---|---|---|
| Altera a original | Sim | Não |
| Devolve | `None` | Uma lista nova |
| Funciona com | Só listas | Qualquer coleção |
| Use quando | A ordem antiga não interessa mais | Precisa manter os dados como estão |

```python
precos = [18.9, 5.5, 32.0, 12.0]

print(sorted(precos))
print(precos)

precos.sort(reverse=True)
print(precos)
```

```saida
[5.5, 12.0, 18.9, 32.0]
[18.9, 5.5, 32.0, 12.0]
[32.0, 18.9, 12.0, 5.5]
```

### Definir o critério com key {#key}

`key` recebe uma função, aplicada a cada item para obter o valor de comparação. Os itens em si não são alterados:

```python
nomes = ["bruno", "Ana", "carla", "Zeca", "Édson"]

print(sorted(nomes))
print(sorted(nomes, key=str.lower))
print(sorted(nomes, key=len))
```

```saida
['Ana', 'Zeca', 'bruno', 'carla', 'Édson']
['Ana', 'bruno', 'carla', 'Zeca', 'Édson']
['Ana', 'Zeca', 'bruno', 'carla', 'Édson']
```

- Sem `key`, as maiúsculas vêm antes das minúsculas, porque a comparação usa o [código de cada caractere](/modulos/02-fundamentos/11-operadores-relacionais-e-logicos.html).
- `str.lower` resolve isso, mas `Édson` continua no fim: letras acentuadas têm códigos maiores que todas as sem acento. O tratamento completo de textos fica para o [módulo 6](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html).
- `key=len` ordena pelo tamanho. Entre itens empatados, a ordem original é preservada. Essa garantia se chama **ordenação estável**.

Repare que a função é passada **sem parênteses**: `key=len`, e não `key=len()`. Você está entregando a função para que `sorted` a chame. O [módulo 4](/modulos/04-funcoes/08-primeira-classe.html) explica essa ideia.

Itens de tipos que não se comparam geram erro: `sorted([3, "a"])` resulta em `TypeError: '<' not supported between instances of 'str' and 'int'`.

## Quanto custa cada operação {#custo}

Uma lista guarda os itens em posições vizinhas. Mexer no fim é barato. Mexer no começo obriga todos os outros a mudar de lugar:

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="insert na posição 0 desloca todos os itens uma casa para a direita">
<text class="peq" x="10" y="46">antes</text><rect class="d-caixa" x="180" y="20" width="90" height="42"/><rect class="d-caixa" x="270" y="20" width="90" height="42"/><rect class="d-caixa" x="360" y="20" width="90" height="42"/><rect class="d-caixa" x="450" y="20" width="90" height="42"/><text class="meio mono" x="225" y="46">"A"</text><text class="meio mono" x="315" y="46">"B"</text><text class="meio mono" x="405" y="46">"C"</text><text class="meio mono" x="495" y="46">"D"</text>
<path class="d-seta" d="M225 62L310 125"/><path class="d-seta" d="M315 62L400 125"/><path class="d-seta" d="M405 62L490 125"/><path class="d-seta" d="M495 62L580 125"/>
<text class="peq" x="10" y="154">insert(0, "X")</text><rect class="d-aqui" x="180" y="128" width="90" height="42"/><rect class="d-caixa" x="270" y="128" width="90" height="42"/><rect class="d-caixa" x="360" y="128" width="90" height="42"/><rect class="d-caixa" x="450" y="128" width="90" height="42"/><rect class="d-caixa" x="540" y="128" width="90" height="42"/><text class="meio mono" x="225" y="154">"X"</text><text class="meio mono" x="315" y="154">"A"</text><text class="meio mono" x="405" y="154">"B"</text><text class="meio mono" x="495" y="154">"C"</text><text class="meio mono" x="585" y="154">"D"</text>
</svg><figcaption>Quatro itens, quatro deslocamentos. Com um milhão de itens, um milhão de deslocamentos para cada inserção no começo.</figcaption></figure>

| Operação | Custo | Motivo |
|---|---|---|
| `lista[i]`, `len(lista)` | Constante | O endereço é calculado diretamente |
| `append`, `pop()` | Constante, em média | Só o fim é afetado |
| `insert(0, x)`, `pop(0)` | Cresce com o tamanho | Todos os itens são deslocados |
| `x in lista`, `index`, `remove` | Cresce com o tamanho | É preciso procurar item por item |
| `sort` | Um pouco mais que proporcional ao tamanho | Muitas comparações |

Com dezenas de itens, nada disso se percebe. Com centenas de milhares, a escolha errada transforma segundos em minutos. Para filas grandes, em que se tira sempre do começo, existe [`collections.deque`](/modulos/08-modulos-pacotes/06-collections-heapq.html#deque), vista no módulo 8.

## Exemplo prático: histórico com desfazer {#exemplo-pratico}

Editores de texto guardam as ações em uma **pilha**: a última a entrar é a primeira a sair. Uma lista com `append` e `pop` é uma pilha pronta:

```python arquivo="editor.py" entrada="escrever título|escrever introdução|desfazer|refazer|desfazer|apagar imagem|refazer|fim"
feitas = []
desfeitas = []

while True:
    comando = input("> ").strip()
    if comando == "fim":
        break
    if comando == "desfazer":
        if feitas:
            acao = feitas.pop()
            desfeitas.append(acao)
            print("Desfeito:", acao)
        else:
            print("Nada a desfazer")
    elif comando == "refazer":
        if desfeitas:
            acao = desfeitas.pop()
            feitas.append(acao)
            print("Refeito:", acao)
        else:
            print("Nada a refazer")
    elif comando:
        feitas.append(comando)
        desfeitas.clear()

print("Resultado:", feitas)
```

```saida
> escrever título
> escrever introdução
> desfazer
Desfeito: escrever introdução
> refazer
Refeito: escrever introdução
> desfazer
Desfeito: escrever introdução
> apagar imagem
> refazer
Nada a refazer
> fim
Resultado: ['escrever título', 'apagar imagem']
```

**Análise.**

- Duas pilhas bastam. Desfazer tira de uma e coloca na outra. Refazer faz o contrário.
- `if feitas:` protege o `pop`, que falharia com a lista vazia.
- Uma ação nova esvazia a lista de desfeitas. É a regra que os editores reais seguem: depois de mudar de rumo, o caminho abandonado não pode ser refeito.
- Como `append` e `pop` trabalham no fim, o programa é igualmente rápido com dez ou com cem mil ações.

## Erros comuns {#erros-comuns}

**Guardar o resultado de um método que altera:**

```python
notas = [7, 9, 5]
notas = notas.sort()
print(notas)
```

```saida
None
```

**Encadear chamadas.** `notas.append(3).append(4)` falha com `AttributeError`, pois o primeiro `append` devolve `None`.

**Confundir `remove` com `del`.** `lista.remove(2)` procura o **valor** 2. `del lista[2]` apaga o item da **posição** 2. Com listas de números, o engano passa sem erro.

## Boas práticas {#boas-praticas}

- Use `sorted` por padrão e `sort` quando tiver certeza de que a ordem original pode ser perdida.
- Para filtrar, construa uma lista nova.
- Prefira `append` a `lista = lista + [x]`, que copia a lista inteira a cada acréscimo.

## Exercícios {#exercicios}

:::exercicio basico Acompanhe as mudanças
Sem executar, diga o conteúdo final de `v`:

```python
v = [3, 1, 2]
v.append(5)
v.insert(1, 9)
v.remove(1)
x = v.pop()
v.sort()
```

:::solucao
`[2, 3, 9]`, e `x` vale 5. Os passos: `[3, 1, 2, 5]`, `[3, 9, 1, 2, 5]`, `[3, 9, 2, 5]`, `[3, 9, 2]` e, em ordem, `[2, 3, 9]`.
:::
:::

:::exercicio intermediario Pódio
Dados os tempos de uma corrida, em segundos, `[62.1, 58.7, 60.3, 59.9, 65.0]`, mostre os três melhores e a diferença de cada um para o primeiro, sem alterar a lista.

:::solucao
```python
tempos = [62.1, 58.7, 60.3, 59.9, 65.0]

podio = sorted(tempos)[:3]
for lugar, tempo in enumerate(podio, start=1):
    print(f"{lugar}º lugar: {tempo:.1f} s (+{tempo - podio[0]:.1f})")
print(tempos)
```

```saida
1º lugar: 58.7 s (+0.0)
2º lugar: 59.9 s (+1.2)
3º lugar: 60.3 s (+1.6)
[62.1, 58.7, 60.3, 59.9, 65.0]
```

Ordenar e fatiar é a combinação clássica para "os n melhores". Em uma corrida, o melhor é o menor tempo. Para pontos, acrescente `reverse=True`.
:::
:::

:::exercicio intermediario Remover repetidos mantendo a ordem
De `["sp", "rj", "sp", "ba", "rj", "ce"]`, produza `["sp", "rj", "ba", "ce"]`. Por que `list(set(...))` não resolve?

:::solucao
```python
siglas = ["sp", "rj", "sp", "ba", "rj", "ce"]

unicas = []
for sigla in siglas:
    if sigla not in unicas:
        unicas.append(sigla)
print(unicas)
```

```saida
['sp', 'rj', 'ba', 'ce']
```

`set` eliminaria as repetições, mas não garante a ordem. Para listas grandes, `not in unicas` fica lento, e o capítulo de [conjuntos](06-conjuntos.html#exemplo-pratico) mostra a versão rápida.
:::
:::

:::exercicio desafiador Ordenar sem sort
Implemente a **ordenação por seleção**: procure o menor item do trecho ainda não ordenado, troque-o de lugar com o primeiro desse trecho e avance. Mostre a lista a cada troca, para `[29, 10, 14, 37, 13]`.

:::solucao
```python
v = [29, 10, 14, 37, 13]

for inicio in range(len(v) - 1):
    menor = inicio
    for i in range(inicio + 1, len(v)):
        if v[i] < v[menor]:
            menor = i
    v[inicio], v[menor] = v[menor], v[inicio]
    print(v)
```

```saida
[10, 29, 14, 37, 13]
[10, 13, 14, 37, 29]
[10, 13, 14, 37, 29]
[10, 13, 14, 29, 37]
```

A variável guarda a **posição** do menor, e não o valor, porque é preciso saber de onde trocar. O exercício serve para treinar índices. Em programas reais use `sort`, muito mais rápido: com 10.000 itens, a seleção faz cerca de 50 milhões de comparações, e o `sort`, pouco mais de 100 mil.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Listas](02-listas.html)
- [List comprehension](10-list-comprehension.html)
- [Mutabilidade e imutabilidade](14-mutabilidade.html)
- Documentação oficial: [mais sobre listas](https://docs.python.org/pt-br/3/tutorial/datastructures.html#more-on-lists) e [técnicas de ordenação](https://docs.python.org/pt-br/3/howto/sorting.html)

=== modulos/03-estruturas-de-dados/05-tuplas.html | Tuplas | Sequências que não mudam depois de criadas: a forma natural de agrupar valores que formam um dado só.
## O que é {#o-que-e}

Uma **tupla** é uma sequência ordenada e **imutável**. Depois de criada, não é possível acrescentar, remover nem trocar itens.

```python
endereco = ("Rua das Acácias", 120, "Recife")
print(endereco[0])
print(len(endereco))
```

```saida
Rua das Acácias
3
```

## Por que existe {#por-que-existe}

Se a lista faz tudo que a tupla faz e ainda pode ser alterada, para que serve a tupla? Para três coisas:

1. **Comunicar intenção.** Uma lista diz "vários itens, quantidade variável". Uma tupla diz "estes valores formam uma unidade, cada posição tem um significado". Em `(-8.05, -34.9)`, o primeiro é a latitude, e o segundo, a longitude. Não faria sentido "acrescentar mais uma".
2. **Proteger.** Ninguém altera os dados por engano, em nenhum ponto do programa.
3. **Servir de chave.** Por serem imutáveis, tuplas podem ser [chaves de dicionário](07-dicionarios.html#chaves) e itens de conjunto. Listas não podem.

| | Lista | Tupla |
|---|---|---|
| Conteúdo típico | Vários itens do mesmo tipo | Partes diferentes de um dado |
| Tamanho | Varia | Fixo |
| Exemplo | Notas de uma turma | Dia, mês e ano |

## Criar tuplas {#criar}

Quem cria a tupla é a **vírgula**, e não os parênteses:

```python
ponto = (3, 7)
cor = 255, 128, 0
uma = ("único",)
nao_e = ("único")
vazia = ()

print(type(ponto).__name__, type(cor).__name__)
print(type(uma).__name__, type(nao_e).__name__)
print(len(vazia), tuple([1, 2]), tuple("abc"))
```

```saida
tuple tuple
tuple str
0 (1, 2) ('a', 'b', 'c')
```

Uma tupla de **um** item exige a vírgula final. Sem ela, os parênteses só agrupam, como em uma conta.

## Usar {#usar}

Tudo que consulta uma sequência sem alterá-la funciona: índice, [fatia](03-indexacao-e-slicing.html), `in`, `len`, `for`, `+` e `==`. Só há dois métodos, `count` e `index`.

```repl
>>> medidas = (1.80, 0.90, 0.75, 0.90)
>>> medidas[1:3]
(0.9, 0.75)
>>> medidas.count(0.90)
2
>>> medidas + (2,)
(1.8, 0.9, 0.75, 0.9, 2)
>>> medidas[0] = 2.0
Traceback (most recent call last):
  ...
TypeError: 'tuple' object does not support item assignment
```

`+` não altera nada: cria uma tupla nova.

## Desempacotamento {#desempacotamento}

**Desempacotar** é distribuir os itens de uma sequência em várias variáveis, em uma só atribuição. É o recurso que torna as tuplas agradáveis de usar:

:::rastreador

```python
pedido = ("Lia", "teclado", 2, 149.9)
cliente, produto, quantidade, preco = pedido
total = quantidade * preco
a, b = 1, 2
a, b = b, a
print(cliente, total, a, b)
```

```passos
Quatro valores formam um pedido.
Cada variável recebe o item da posição correspondente. A tupla não muda.
Os nomes tornam a conta legível. A alternativa seria pedido[2] * pedido[3].
Também serve para várias atribuições em uma linha.
Troca de valores: o lado direito monta a tupla (2, 1) antes de qualquer atribuição.
Os valores foram trocados sem variável auxiliar.
```

:::

A quantidade de nomes precisa ser igual à de itens:

```python erro="ValueError"
dia, mes = (25, 12, 2026)
```

A mensagem informa o problema: `too many values to unpack (expected 2, got 3)`.

### Quantidade variável com asterisco {#asterisco}

Um nome precedido por `*` recebe **todos os itens restantes**, sempre em uma lista:

```python
notas = (9.5, 8.0, 7.5, 6.0, 4.0)

melhor, *meio, pior = notas
print(melhor, meio, pior)

primeira, *_ = notas
print(primeira)

inicio, *resto = (10,)
print(inicio, resto)
```

```saida
9.5 [8.0, 7.5, 6.0] 4.0
9.5
10 []
```

O nome `_` é a convenção para "não vou usar isto".

### Onde você já usou {#onde-ja-usou}

- `for numero, tarefa in enumerate(tarefas)`: `enumerate` produz tuplas, desempacotadas pelo `for`.
- `quociente, resto = divmod(17, 5)`: a função devolve uma tupla com dois resultados.
- `(ano % 4 == 0)` não é tupla: sem vírgula, são só parênteses.

## Comparar e ordenar {#comparar}

Tuplas são comparadas item a item, da esquerda para a direita. O segundo só é consultado quando o primeiro empata. Isso permite ordenar por mais de um critério:

```python
chegadas = [(2, "Rui"), (1, "Zoe"), (2, "Ana"), (1, "Bia")]
print(sorted(chegadas))

alunos = [("Rui", 7.0), ("Ana", 9.0), ("Bia", 7.0)]
por_nota = []
for nome, nota in alunos:
    por_nota.append((-nota, nome))
for negativo, nome in sorted(por_nota):
    print(nome, -negativo)
```

```saida
[(1, 'Bia'), (1, 'Zoe'), (2, 'Ana'), (2, 'Rui')]
Ana 9.0
Bia 7.0
Rui 7.0
```

Na segunda parte, a nota foi negada para que a maior viesse primeiro, com desempate em ordem alfabética. No módulo 4, [`key` com `lambda`](/modulos/04-funcoes/09-lambda.html#ordenacao) fará o mesmo sem precisar montar tuplas à parte.

## Imutável até que ponto? {#ate-que-ponto}

A tupla não pode trocar seus itens. Mas, se um item for uma lista, **a lista** continua podendo mudar:

```python
aluno = ("Lia", [8, 9])
aluno[1].append(10)
print(aluno)
```

```saida
('Lia', [8, 9, 10])
```

A tupla continua contendo os mesmos dois objetos. Um deles mudou por dentro. O capítulo [Mutabilidade e imutabilidade](14-mutabilidade.html) explica o porquê. Se precisar de proteção completa, use somente itens imutáveis.

## Exemplo prático: a parada mais próxima {#exemplo-pratico}

Cada parada de ônibus é uma tupla com nome e coordenadas em um mapa, em quilômetros:

```python arquivo="paradas.py"
import math

paradas = [
    ("Praça Central", 2.0, 3.0),
    ("Mercado", 5.5, 1.0),
    ("Hospital", 0.5, 7.0),
    ("Escola", 4.0, 4.5),
]
minha_posicao = (4.5, 3.0)

mais_proxima = None
menor_distancia = math.inf
for nome, x, y in paradas:
    distancia = math.dist(minha_posicao, (x, y))
    print(f"{nome:<15}{distancia:>5.2f} km")
    if distancia < menor_distancia:
        menor_distancia = distancia
        mais_proxima = nome

print(f"Vá até: {mais_proxima}")
```

```saida
Praça Central   2.50 km
Mercado         2.24 km
Hospital        5.66 km
Escola          1.58 km
Vá até: Escola
```

**Análise.**

- **Lista de tuplas**: a quantidade de paradas varia, e a estrutura de cada uma é fixa. É uma combinação muito comum.
- O desempacotamento no `for` dá nome a cada parte. `parada[1]` e `parada[2]` seriam difíceis de ler.
- `math.dist` recebe dois pontos e calcula a distância em linha reta.
- `math.inf` é maior que qualquer número, e por isso a primeira parada sempre substitui o valor inicial.

## Alternativas {#alternativas}

Quando a tupla passa de três ou quatro posições, lembrar o que é cada uma fica difícil. Há opções com nomes:

| Opção | Acesso | Onde ver |
|---|---|---|
| Dicionário | `parada["nome"]` | [Capítulo 7](07-dicionarios.html) |
| `namedtuple` | `parada.nome` | [Módulo 8](/modulos/08-modulos-pacotes/06-collections-heapq.html#namedtuple) |
| `dataclass` | `parada.nome`, com tipos e métodos | [Módulo 5](/modulos/05-poo/18-dataclasses.html) |

## Erros comuns {#erros-comuns}

**Esquecer a vírgula na tupla de um item.** `for nome in ("Ana"):` percorre as **letras** A, n, a. Escreva `("Ana",)`.

**Vírgula acidental no fim da linha.** `preco = 19.90,` cria uma tupla sem querer. O erro só aparece depois: `preco + 5` gera `TypeError: can only concatenate tuple (not "int") to tuple`. Pior, `preco * 2` não gera erro nenhum e resulta em `(19.9, 19.9)`.

**Tentar alterar.** `ponto.append(5)` gera `AttributeError: 'tuple' object has no attribute 'append'`, e o Python 3.15 ainda sugere usar uma lista. Se precisa alterar, a escolha certa era uma lista. Converter com `list(...)` resolve casos isolados.

## Boas práticas {#boas-praticas}

- Use tuplas para registros pequenos, de dois ou três campos com ordem óbvia.
- Desempacote em vez de usar índices: os nomes documentam o conteúdo.
- Escreva os parênteses, mesmo quando opcionais. Eles deixam a intenção visível.

## Exercícios {#exercicios}

:::exercicio basico Tupla ou não?
Qual é o tipo de cada valor? (1) `(5)`; (2) `(5,)`; (3) `5,`; (4) `()`; (5) `("a" + "b")`.

:::solucao
1. `int`: parênteses sem vírgula não criam tupla.
2. `tuple`, com um item.
3. `tuple`, com um item. A vírgula basta.
4. `tuple`, vazia. É o único caso em que os parênteses sozinhos criam uma.
5. `str`: `"ab"`.
:::
:::

:::exercicio intermediario Separar extremos
Dada `(18, 25, 31, 22, 27)`, com as temperaturas de uma semana útil, mostre a mínima, a máxima e a lista das intermediárias em ordem, usando desempacotamento com asterisco.

:::solucao
```python
temperaturas = (18, 25, 31, 22, 27)

minima, *intermediarias, maxima = sorted(temperaturas)
print("Mínima:", minima)
print("Máxima:", maxima)
print("Intermediárias:", intermediarias)
```

```saida
Mínima: 18
Máxima: 31
Intermediárias: [22, 25, 27]
```

`sorted` aceita a tupla e devolve uma lista. O desempacotamento funciona com qualquer sequência.
:::
:::

:::exercicio desafiador Agenda sem conflitos
Reuniões são tuplas `(início, fim, assunto)`, com horas inteiras. Para `[(14, 16, "Orçamento"), (9, 10, "Equipe"), (15, 17, "Cliente"), (10, 12, "Projeto")]`, mostre a agenda em ordem e avise quando uma reunião começar antes de a anterior terminar.

:::solucao
```python
reunioes = [
    (14, 16, "Orçamento"),
    (9, 10, "Equipe"),
    (15, 17, "Cliente"),
    (10, 12, "Projeto"),
]

fim_anterior = 0
assunto_anterior = ""
for inicio, fim, assunto in sorted(reunioes):
    print(f"{inicio:02d}h às {fim:02d}h  {assunto}")
    if inicio < fim_anterior:
        print(f"  conflito com {assunto_anterior}")
    if fim > fim_anterior:
        fim_anterior = fim
        assunto_anterior = assunto
```

```saida
09h às 10h  Equipe
10h às 12h  Projeto
14h às 16h  Orçamento
15h às 17h  Cliente
  conflito com Orçamento
```

Como a hora de início é o primeiro item, `sorted` já organiza a agenda. "Projeto" começa às 10h, exatamente quando "Equipe" termina, e não há conflito: a comparação é `<`, e não `<=`. Guardar sempre o **maior** fim cobre o caso de uma reunião longa que se estende sobre várias outras.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Listas](02-listas.html)
- [Mutabilidade e imutabilidade](14-mutabilidade.html)
- [Percorrer estruturas com loops](09-percorrer-estruturas.html)
- Documentação oficial: [tuplas e sequências](https://docs.python.org/pt-br/3/tutorial/datastructures.html#tuples-and-sequences) e [o tipo `tuple`](https://docs.python.org/pt-br/3/library/stdtypes.html#tuples)

=== modulos/03-estruturas-de-dados/06-conjuntos.html | Conjuntos (sets) | Coleções sem repetição, feitas para responder rapidamente se algo está presente e para comparar grupos.
## O que é {#o-que-e}

Um **conjunto** (`set`) é uma coleção de itens **únicos** e **sem ordem definida**. É a mesma ideia dos conjuntos da matemática.

```python
sorteados = {7, 21, 7, 40, 21}
print(len(sorteados))
print(7 in sorteados)
```

```saida
3
True
```

Os repetidos foram descartados na criação, sem aviso.

## Por que existe {#por-que-existe}

Listas também guardam itens e também respondem a `in`. O conjunto existe por três motivos:

1. **Unicidade garantida.** Não é preciso verificar antes de adicionar.
2. **Busca rápida.** `x in conjunto` leva praticamente o mesmo tempo com dez ou com dez milhões de itens. Em uma lista, o tempo cresce com o tamanho.
3. **Operações entre grupos.** "Quem está nos dois?", "quem está só neste?" são respondidas com um operador.

## Criar {#criar}

```python
frutas = {"uva", "pera", "uva"}
letras = set("banana")
de_lista = set([3, 1, 3])
vazio = set()

print(sorted(frutas))
print(sorted(letras))
print(sorted(de_lista))
print(vazio, type({}).__name__)
```

```saida
['pera', 'uva']
['a', 'b', 'n']
[1, 3]
set() dict
```

Lembre-se: `{}` cria um **dicionário** vazio, e o conjunto vazio é `set()`.

:::importante A ordem não é confiável
Ao exibir um conjunto de textos, a ordem pode mudar de uma execução para outra. Por isso os exemplos desta documentação usam `sorted` antes de mostrar. Pelo mesmo motivo, conjuntos não têm índice: `frutas[0]` gera `TypeError: 'set' object is not subscriptable`.
:::

## Adicionar e remover {#alterar}

| Operação | Efeito | Se o item não existir |
|---|---|---|
| `s.add(x)` | Adiciona um item. Não faz nada se já existir | |
| `s.update(itens)` | Adiciona vários | |
| `s.discard(x)` | Remove | Não faz nada |
| `s.remove(x)` | Remove | Gera `KeyError` |
| `s.pop()` | Remove e devolve um item **qualquer** | `KeyError` se o conjunto estiver vazio |
| `s.clear()` | Remove tudo | |

```python
convidados = {"Ana", "Rui"}
convidados.add("Lia")
convidados.add("Ana")
convidados.update(["Davi", "Rui"])
convidados.discard("Zeca")
print(len(convidados), sorted(convidados))
```

```saida
4 ['Ana', 'Davi', 'Lia', 'Rui']
```

Use `remove` quando a ausência for um defeito que você quer descobrir. Use `discard` quando não fizer diferença.

## Operações entre conjuntos {#operacoes}

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="Diagramas de união, interseção, diferença e diferença simétrica entre dois conjuntos A e B">
<g transform="translate(0 0)"><text class="meio forte" x="87" y="20">união</text><path class="d-aqui" d="M85 51.3A42 42 0 1 0 85 118.7A42 42 0 1 0 85 51.3Z"/><circle class="d-linha" cx="60" cy="85" r="42"/><circle class="d-linha" cx="110" cy="85" r="42"/><text class="meio" x="42" y="90">A</text><text class="meio" x="128" y="90">B</text><text class="meio mono" x="85" y="155">A | B</text><text class="meio peq" x="85" y="178">em A ou em B</text></g>
<g transform="translate(175 0)"><text class="meio forte" x="87" y="20">interseção</text><path class="d-aqui" d="M85 51.3A42 42 0 0 1 85 118.7A42 42 0 0 1 85 51.3Z"/><circle class="d-linha" cx="60" cy="85" r="42"/><circle class="d-linha" cx="110" cy="85" r="42"/><text class="meio" x="42" y="90">A</text><text class="meio" x="128" y="90">B</text><text class="meio mono" x="85" y="155">A &amp; B</text><text class="meio peq" x="85" y="178">nos dois</text></g>
<g transform="translate(350 0)"><text class="meio forte" x="87" y="20">diferença</text><path class="d-aqui" d="M85 51.3A42 42 0 1 0 85 118.7A42 42 0 0 1 85 51.3Z"/><circle class="d-linha" cx="60" cy="85" r="42"/><circle class="d-linha" cx="110" cy="85" r="42"/><text class="meio" x="42" y="90">A</text><text class="meio" x="128" y="90">B</text><text class="meio mono" x="85" y="155">A - B</text><text class="meio peq" x="85" y="178">em A, mas não em B</text></g>
<g transform="translate(525 0)"><text class="meio forte" x="87" y="20">diferença simétrica</text><path class="d-aqui" d="M85 51.3A42 42 0 1 0 85 118.7A42 42 0 0 1 85 51.3Z"/><path class="d-aqui" d="M85 51.3A42 42 0 1 1 85 118.7A42 42 0 0 0 85 51.3Z"/><circle class="d-linha" cx="60" cy="85" r="42"/><circle class="d-linha" cx="110" cy="85" r="42"/><text class="meio" x="42" y="90">A</text><text class="meio" x="128" y="90">B</text><text class="meio mono" x="85" y="155">A ^ B</text><text class="meio peq" x="85" y="178">em um só dos dois</text></g>
</svg><figcaption>A área destacada é o resultado. Só a diferença depende da ordem: A - B não é igual a B - A.</figcaption></figure>

```repl
>>> manha = {1, 2, 3, 4}
>>> tarde = {3, 4, 5}
>>> manha | tarde
{1, 2, 3, 4, 5}
>>> manha & tarde
{3, 4}
>>> manha - tarde
{1, 2}
>>> tarde - manha
{5}
>>> manha ^ tarde
{1, 2, 5}
```

Cada operador tem um método equivalente: `union`, `intersection`, `difference` e `symmetric_difference`. A diferença prática é que o operador exige conjuntos dos dois lados, e o método aceita qualquer coleção: `manha.union([8, 9])` funciona, e `manha | [8, 9]` gera `TypeError`.

### Perguntas sobre grupos {#perguntas}

```repl
>>> exigidos = {"RG", "CPF"}
>>> entregues = {"RG", "CPF", "foto"}
>>> exigidos <= entregues
True
>>> exigidos.isdisjoint({"foto", "diploma"})
True
>>> {1, 2} == {2, 1}
True
```

- `<=` (ou `issubset`) verifica se todos os itens de um estão no outro.
- `>=` (ou `issuperset`) é o contrário.
- `isdisjoint` informa se **não** há nenhum item em comum.
- Na igualdade, a ordem não conta.

## O que pode entrar em um conjunto {#hashable}

Só itens **hashable**, termo que, por enquanto, pode ser lido como "imutáveis": números, textos, booleanos e tuplas de itens imutáveis.

```python erro="TypeError"
pontos = {(0, 0), (1, 2)}
pontos.add([3, 4])
```

O motivo está em como o conjunto encontra os itens tão depressa. Ele calcula um número a partir do conteúdo, o **hash**, e usa esse número para decidir onde guardar. Se o conteúdo mudasse depois, o item estaria no lugar errado e nunca mais seria encontrado. Os dicionários usam o mesmo mecanismo, [explicado em detalhes](07-dicionarios.html#como-funciona) no próximo capítulo.

Quando for preciso um conjunto dentro de outro, existe `frozenset`, a versão imutável do `set`.

:::nota 1, 1.0 e True são o mesmo item
`{1, 1.0, True}` tem um só item, porque os três são iguais entre si (`1 == 1.0 == True`). Raramente atrapalha, mas explica resultados estranhos ao misturar números e booleanos.
:::

## Quanto a busca é mais rápida? {#velocidade}

O programa abaixo mede o tempo para procurar um número ausente em cem mil itens. Os tempos variam conforme o computador:

```python arquivo="medir.py" pular="1"
import time

em_lista = list(range(100_000))
em_conjunto = set(em_lista)

inicio = time.perf_counter()          # um cronômetro, em segundos
for _ in range(100):
    -1 in em_lista
lista = (time.perf_counter() - inicio) / 100

inicio = time.perf_counter()
for _ in range(100_000):
    -1 in em_conjunto
conjunto = (time.perf_counter() - inicio) / 100_000

print(f"Lista:    {lista * 1_000_000:10.2f} microssegundos")
print(f"Conjunto: {conjunto * 1_000_000:10.2f} microssegundos")
```

No computador em que esta página foi preparada, a lista levou cerca de 950 microssegundos, e o conjunto, cerca de 0,04: mais de vinte mil vezes menos. Para uma única busca não faz diferença. Dentro de um laço com cem mil voltas, separa um minuto e meio de uma fração de segundo.

## Exemplo prático: limpar uma lista de e-mails {#exemplo-pratico}

Uma loja vai enviar uma campanha. É preciso eliminar repetidos **mantendo a ordem**, retirar quem cancelou o recebimento e descobrir quem ainda não é cliente:

```python arquivo="campanha.py"
lista_bruta = [
    "ana@exemplo.com", "RUI@exemplo.com", "lia@exemplo.com",
    " ana@exemplo.com", "rui@exemplo.com", "davi@exemplo.com",
]
cancelados = {"lia@exemplo.com", "bia@exemplo.com"}
clientes = {"ana@exemplo.com", "bia@exemplo.com"}

vistos = set()
destinatarios = []
for email in lista_bruta:
    email = email.strip().lower()
    if email in vistos or email in cancelados:
        continue
    vistos.add(email)
    destinatarios.append(email)

print("Enviar para:", destinatarios)
print("Ainda não são clientes:", sorted(vistos - clientes))
print("Clientes fora da campanha:", sorted(clientes - vistos))
```

```saida
Enviar para: ['ana@exemplo.com', 'rui@exemplo.com', 'davi@exemplo.com']
Ainda não são clientes: ['davi@exemplo.com', 'rui@exemplo.com']
Clientes fora da campanha: ['bia@exemplo.com']
```

**Análise.**

- **Um conjunto ao lado de uma lista.** `vistos` responde rápido à pergunta "já apareceu?", e `destinatarios` preserva a ordem. É o padrão recomendado para eliminar repetidos com ordem.
- A normalização com `strip` e `lower` acontece **antes** da comparação. Sem ela, `"RUI@..."` e `"rui@..."` seriam pessoas diferentes.
- As duas últimas linhas substituem laços com `if`. A ordem dos operandos muda a pergunta.

Uma alternativa curta para eliminar repetidos com ordem é `list(dict.fromkeys(itens))`. Ela cria um dicionário com os itens como chaves. Como os [dicionários](07-dicionarios.html), assunto do próximo capítulo, não repetem chaves e mantêm a ordem, sobra um de cada.

## Erros comuns {#erros-comuns}

**Usar `+` para unir.** Gera `TypeError: unsupported operand type(s) for +: 'set' and 'set'`. O operador é `|`.

**Contar repetições depois de converter.** O conjunto já as descartou. Conte na lista.

**`set("texto")` esperando um item.** O texto é percorrido letra por letra. Para um conjunto com um texto, escreva `{"texto"}`.

**Supor que `pop` remove o último.** Não existe último. Ele remove um item qualquer.

## Boas práticas {#boas-praticas}

- Se um laço verifica `in` muitas vezes na mesma lista, converta-a em conjunto **antes** do laço, uma vez só.
- Prefira os operadores quando os dois lados já são conjuntos: `a & b` é direto e conhecido.
- Use `sorted` ao exibir ou gravar, para que o resultado seja sempre o mesmo.

## Exercícios {#exercicios}

:::exercicio basico Letras em comum
Leia duas palavras e mostre, em ordem alfabética, as letras que aparecem nas duas e as que aparecem só na primeira.

:::solucao
```python entrada="Python|Typo"
a = set(input("Primeira: ").lower())
b = set(input("Segunda: ").lower())

print("Em comum:", sorted(a & b))
print("Só na primeira:", sorted(a - b))
```

```saida
Primeira: Python
Segunda: Typo
Em comum: ['o', 'p', 't', 'y']
Só na primeira: ['h', 'n']
```
:::
:::

:::exercicio intermediario Pré-requisitos
Uma vaga exige `{"python", "sql", "git"}` e deseja `{"docker", "testes"}`. Para cada candidato abaixo, diga se atende às exigências, o que falta e quantos desejáveis possui: Ana `{"python", "git", "sql", "testes"}` e Rui `{"python", "docker"}`.

:::solucao
```python
exigidos = {"python", "sql", "git"}
desejaveis = {"docker", "testes"}
candidatos = [
    ("Ana", {"python", "git", "sql", "testes"}),
    ("Rui", {"python", "docker"}),
]

for nome, habilidades in candidatos:
    faltam = exigidos - habilidades
    extras = len(desejaveis & habilidades)
    if faltam:
        print(f"{nome}: falta {', '.join(sorted(faltam))} (desejáveis: {extras})")
    else:
        print(f"{nome}: atende (desejáveis: {extras})")
```

```saida
Ana: atende (desejáveis: 1)
Rui: falta git, sql (desejáveis: 1)
```

`faltam` responde a duas perguntas ao mesmo tempo: se está vazio, a pessoa atende; se não está, já contém a explicação.
:::
:::

:::exercicio desafiador Validador de Sudoku
Uma linha de Sudoku é válida se tiver os números de 1 a 9, sem repetição. Verifique as três linhas abaixo e, para as inválidas, informe quais números faltam e quais se repetem.

```python
linhas = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 6],
    [1, 9, 8, 3, 4, 2, 5, 0, 7],
]
```

:::solucao
```python
linhas = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 6],
    [1, 9, 8, 3, 4, 2, 5, 0, 7],
]
COMPLETO = set(range(1, 10))

for numero, linha in enumerate(linhas, start=1):
    presentes = set(linha)
    if len(linha) == 9 and presentes == COMPLETO:
        print(f"Linha {numero}: válida")
        continue

    vistos = set()
    repetidos = set()
    for n in linha:
        if n in vistos:
            repetidos.add(n)
        vistos.add(n)
    print(
        f"Linha {numero}: inválida. Faltam {sorted(COMPLETO - presentes)}, "
        f"repetidos {sorted(repetidos)}, estranhos {sorted(presentes - COMPLETO)}"
    )
```

```saida
Linha 1: válida
Linha 2: inválida. Faltam [8], repetidos [6], estranhos []
Linha 3: inválida. Faltam [6], repetidos [], estranhos [0]
```

A terceira linha não tem repetições, e mesmo assim é inválida, porque contém um 0. Quem verificasse só `len(set(linha)) == 9` a aprovaria. Comparar com o conjunto completo cobre os dois problemas.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Dicionários](07-dicionarios.html), que usam o mesmo mecanismo interno
- [Dictionary e set comprehension](11-dict-e-set-comprehension.html)
- [Qual estrutura utilizar](17-qual-estrutura.html)
- Documentação oficial: [conjuntos no tutorial](https://docs.python.org/pt-br/3/tutorial/datastructures.html#sets) e [`set` e `frozenset`](https://docs.python.org/pt-br/3/library/stdtypes.html#set-types-set-frozenset)

=== modulos/03-estruturas-de-dados/07-dicionarios.html | Dicionários | Encontrar um valor a partir de uma chave, em vez de uma posição. É a estrutura por trás de cadastros, configurações e dados da internet.
## O que é {#o-que-e}

Um **dicionário** (`dict`) guarda pares de **chave** e **valor**. Você informa a chave e recebe o valor associado.

```python
produto = {"nome": "Teclado", "preco": 149.90, "estoque": 12}
print(produto["nome"])
print(produto["preco"])
```

```saida
Teclado
149.9
```

## Por que existe {#por-que-existe}

Em uma lista, a posição é o único endereço. Para saber o preço do café, seria preciso percorrer tudo até achá-lo, ou decorar que ele está na posição 7. Com um dicionário, a pergunta é direta: `precos["café"]`.

Dicionários também dão **significado** aos dados. Compare `cliente[2]` com `cliente["telefone"]`: no segundo, o código explica a si mesmo.

:::analogia Comparação: o guarda-volumes
Você entrega a mochila e recebe uma ficha com um número. Na saída, mostra a ficha, e a mochila vem direto, sem que ninguém precise olhar as outras. A ficha é a chave, e a mochila é o valor. Cada ficha serve para uma mochila só, mas duas mochilas podem ser iguais.
:::

## Criar {#criar}

```python
vazio = {}
precos = {"café": 18.90, "arroz": 27.50}
por_nome = dict(nome="Lia", idade=31)
de_pares = dict([("a", 1), ("b", 2)])
de_listas = dict(zip(["SP", "RJ"], ["São Paulo", "Rio de Janeiro"]))

print(vazio, len(precos))
print(por_nome)
print(de_pares)
print(de_listas)
```

```saida
{} 2
{'nome': 'Lia', 'idade': 31}
{'a': 1, 'b': 2}
{'SP': 'São Paulo', 'RJ': 'Rio de Janeiro'}
```

A última forma une duas listas paralelas: a primeira traz as chaves, e a segunda, os valores.

## Consultar, incluir, alterar e remover {#operacoes}

:::rastreador

```python
estoque = {"caneta": 40, "lápis": 25}
estoque["caderno"] = 10
estoque["lápis"] = 30
estoque["caneta"] -= 5
del estoque["caderno"]
print(estoque)
```

```passos
O dicionário começa com dois pares.
A chave "caderno" não existia. O par é incluído.
A chave "lápis" já existia. O valor é substituído.
Lê o valor atual (40), subtrai 5 e guarda 35 na mesma chave.
Remove o par inteiro, chave e valor.
Sobram dois pares, na ordem em que foram incluídos.
```

:::

A mesma notação inclui e altera. O Python não avisa que uma chave já existia, e por isso um erro de digitação cria um par novo: `estoque["canteta"] = 0` não corrige a caneta.

### Chaves ausentes {#ausentes}

Consultar uma chave que não existe interrompe o programa:

```python erro="KeyError"
precos = {"café": 18.90, "arroz": 27.50}
print(precos["feijão"])
```

Há três formas de lidar com isso:

```python
precos = {"café": 18.90, "arroz": 27.50}

# 1. Verificar antes
if "feijão" in precos:
    print(precos["feijão"])
else:
    print("Produto não cadastrado")

# 2. Pedir com um valor padrão
print(precos.get("feijão", 0))
print(precos.get("feijão"))

# 3. Tratar a exceção
try:
    print(precos["feijão"])
except KeyError:
    print("Produto não cadastrado")
```

```saida
Produto não cadastrado
0
None
Produto não cadastrado
```

| Situação | Use |
|---|---|
| A chave **deve** existir, e a ausência é um defeito | `d[chave]`, para que o erro apareça |
| A ausência é normal, e há um valor padrão razoável | `d.get(chave, padrao)` |
| A ausência exige outra ação | `if chave in d` |

Usar `get` em tudo parece mais seguro, mas esconde defeitos: um preço ausente que vira 0 gera uma venda de graça.

## O que pode ser chave {#chaves}

Chaves precisam ser **únicas** e **hashable**, o que, na prática, significa imutáveis: textos, números, booleanos e tuplas. Os valores podem ser qualquer coisa, inclusive listas e outros dicionários.

```python
tabuleiro = {(0, 0): "torre", (0, 1): "cavalo", (7, 4): "rei"}
print(tabuleiro[(0, 1)])
print(tabuleiro.get((3, 3), "casa vazia"))

repetida = {"a": 1, "a": 2}
print(repetida)
```

```saida
cavalo
casa vazia
{'a': 2}
```

Com a tupla `(linha, coluna)` como chave, só as casas ocupadas precisam ser guardadas. Uma lista como chave geraria `TypeError: cannot use 'list' as a dict key (unhashable type: 'list')`.

Maiúsculas, espaços e tipos contam: `"Café"`, `"café"`, `"café "` são três chaves diferentes, assim como `1` e `"1"`. Normalize os textos antes de usá-los como chave.

## Como funciona: por que é tão rápido {#como-funciona}

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="A chave passa pela função hash, que indica diretamente a gaveta onde o valor está">
<text class="meio forte" x="75" y="22">chave</text><text class="meio forte" x="255" y="22">função hash</text><text class="meio forte" x="540" y="22">posições na memória</text>
<rect class="d-azul" x="15" y="88" width="120" height="44" rx="6"/><text class="meio mono" x="75" y="115">"arroz"</text><path class="d-seta" d="M135 110H187"/>
<rect class="d-caixa" x="190" y="80" width="130" height="60" rx="6"/><text class="meio peq" x="255" y="106">transforma a chave</text><text class="meio peq" x="255" y="124">em um número</text><path class="d-seta" d="M320 110H417"/><text class="meio peq" x="367" y="101">posição 2</text>
<rect class="d-caixa" x="420" y="38" width="240" height="36"/><rect class="d-caixa" x="420" y="74" width="240" height="18"/><rect class="d-aqui" x="420" y="92" width="240" height="36"/><rect class="d-caixa" x="420" y="128" width="240" height="18"/><rect class="d-caixa" x="420" y="146" width="240" height="36"/>
<text class="meio mono" x="540" y="61">"café": 18.90</text><text class="meio mono" x="540" y="115">"arroz": 27.50</text><text class="meio mono" x="540" y="169">"leite": 6.20</text>
<text class="meio peq" x="350" y="218">As outras posições não são examinadas.</text>
</svg><figcaption>A partir da chave, calcula-se onde o par está. O tempo não depende de quantos pares existem.</figcaption></figure>

1. O Python calcula o **hash** da chave, um número inteiro obtido do seu conteúdo.
2. Esse número indica a posição em que o par deve estar.
3. O Python vai direto até lá e confere se a chave é mesmo aquela. Duas chaves diferentes podem apontar para o mesmo lugar, e nesse caso ele tenta a posição seguinte de uma sequência definida.

É por isso que a chave precisa ser imutável. Se o conteúdo mudasse, o hash mudaria, e o par ficaria perdido em uma posição que ninguém mais consultaria. O preço da velocidade é a memória: há posições vazias de reserva.

## A ordem {#ordem}

Dicionários mantêm a **ordem de inserção**, garantia da linguagem desde o Python 3.7. Alterar um valor não muda a posição. Remover e incluir de novo leva o par para o fim.

Na comparação, porém, a ordem não conta: `{"a": 1, "b": 2} == {"b": 2, "a": 1}` é `True`.

## Exemplo prático: contar palavras {#exemplo-pratico}

Contar ocorrências é o uso mais clássico de um dicionário. A chave é o que se conta, e o valor é o contador:

:::rastreador

```python
texto = "sol lua sol"
contagem = {}
for palavra in texto.split():
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1
print(contagem)
```

```passos
O texto a analisar.
O dicionário começa vazio. Ninguém precisa saber de antemão quais palavras existem.
Primeira palavra: "sol".
"sol" ainda não é uma chave. A condição é falsa.
A chave é criada, com contador 1.
Segunda palavra: "lua".
Também é nova.
Criada com 1.
Terceira palavra: "sol" outra vez.
Agora a chave existe.
O contador de "sol" passa de 1 para 2.
As palavras acabaram.
Um contador para cada palavra diferente.
```

:::

Com `get`, as quatro linhas da decisão viram uma. Eis uma versão completa, aplicada a uma pesquisa:

```python arquivo="pesquisa.py"
respostas = "ônibus, carro, Ônibus, bicicleta, a pé, carro,ônibus, bicicleta, ônibus"

contagem = {}
for resposta in respostas.split(","):
    resposta = resposta.strip().lower()
    contagem[resposta] = contagem.get(resposta, 0) + 1

total = sum(contagem.values())
for transporte in sorted(contagem):
    quantidade = contagem[transporte]
    print(f"{transporte:<10}{quantidade:>3}{quantidade / total:>7.0%} {'#' * quantidade}")
```

```saida
a pé        1    11% #
bicicleta   2    22% ##
carro       2    22% ##
ônibus      4    44% ####
```

**Análise.**

- `contagem.get(resposta, 0) + 1` significa "o que havia até agora, ou zero, mais um".
- A limpeza com `strip` e `lower` une `Ônibus`, `ônibus` e ` ônibus` na mesma chave.
- `sum(contagem.values())` soma os contadores.
- `sorted(contagem)` percorre as chaves em ordem alfabética. Ordenar pela quantidade é assunto do [próximo capítulo](08-metodos-de-dicionarios.html#ordenar).

A biblioteca padrão tem uma classe pronta para isso, [`collections.Counter`](/modulos/08-modulos-pacotes/06-collections-heapq.html#counter), vista no módulo 8. Saber fazer à mão ensina o padrão, que serve também para somar e agrupar.

## Erros comuns {#erros-comuns}

**Usar a posição.** `produto[0]` procura a **chave** 0 e gera `KeyError: 0`.

**Esquecer as aspas na chave.** `produto[nome]` procura pelo valor da variável `nome`. Se ela não existir, o erro é `NameError`.

**Esperar que `in` procure nos valores.** `18.90 in precos` é `False`. Para procurar nos valores, use `18.90 in precos.values()`.

**Aspas iguais dentro de f-strings.** `f"{produto["nome"]}"` funciona desde o Python 3.12. Em versões anteriores, use aspas simples por dentro.

## Boas práticas {#boas-praticas}

- Use textos curtos, em minúsculas e sem acento como chaves de registros: `"preco"`, `"data_nascimento"`.
- Todos os registros do mesmo tipo devem ter as mesmas chaves.
- Se as chaves são 0, 1, 2, 3..., uma lista é mais simples.

## Exercícios {#exercicios}

:::exercicio basico Ficha de um filme
Crie um dicionário com `titulo` "Central do Brasil" e `ano` 1997. Corrija o ano para 1998, acrescente a chave `duracao` com 110 e mostre o dicionário.

:::solucao
```python
filme = {"titulo": "Central do Brasil", "ano": 1997}
filme["ano"] = 1998
filme["duracao"] = 110
print(filme)
```

```saida
{'titulo': 'Central do Brasil', 'ano': 1998, 'duracao': 110}
```

A mesma sintaxe altera e inclui. A diferença é só a chave já existir ou não.
:::
:::

:::exercicio basico Ramais
Com `ramais = {"Ana": 201, "Rui": 305}`, leia um nome. Se ele existir, mostre o ramal. Se não, mostre `Sem ramal`. Use `in`.

:::solucao
```python entrada="Lia"
ramais = {"Ana": 201, "Rui": 305}

nome = input("Nome: ")
if nome in ramais:
    print("Ramal:", ramais[nome])
else:
    print("Sem ramal")
```

```saida
Nome: Lia
Sem ramal
```

`in` procura nas chaves. Sem o teste, `ramais["Lia"]` geraria `KeyError`.
:::
:::

:::exercicio basico Contar votos
Com `votos = ["praia", "serra", "praia", "praia", "serra"]`, conte quantos votos cada destino recebeu.

:::solucao
```python
votos = ["praia", "serra", "praia", "praia", "serra"]

contagem = {}
for voto in votos:
    contagem[voto] = contagem.get(voto, 0) + 1

print(contagem)
```

```saida
{'praia': 3, 'serra': 2}
```

Escreva a linha do `get` algumas vezes, até sair sem consulta. É o padrão mais usado com dicionários.
:::
:::

:::exercicio basico Pontuação mínima
Com `pontos = {"Ana": 12, "Davi": 7, "Lia": 15}`, mostre o nome de quem tem 10 pontos ou mais.

:::solucao
```python
pontos = {"Ana": 12, "Davi": 7, "Lia": 15}

for nome in pontos:
    if pontos[nome] >= 10:
        print(nome)
```

```saida
Ana
Lia
```

Percorrer um dicionário com `for` entrega as chaves. O valor vem de `pontos[nome]`.
:::
:::

:::exercicio basico Tradutor
Com `{"casa": "house", "livro": "book", "água": "water"}`, leia uma palavra e mostre a tradução ou "não encontrada". Aceite maiúsculas e espaços extras.

:::solucao
```python entrada=" Livro "
traducoes = {"casa": "house", "livro": "book", "água": "water"}

palavra = input("Palavra: ").strip().lower()
print(traducoes.get(palavra, "não encontrada"))
```

```saida
Palavra:  Livro 
book
```
:::
:::

:::exercicio intermediario Carrinho
Os preços estão em um dicionário. O carrinho é uma lista de tuplas `(produto, quantidade)`. Calcule o total e avise sobre produtos que não existem, sem interromper o cálculo.

```python
precos = {"café": 18.90, "leite": 6.20, "pão": 9.50}
carrinho = [("leite", 4), ("manteiga", 1), ("café", 2)]
```

:::solucao
```python
precos = {"café": 18.90, "leite": 6.20, "pão": 9.50}
carrinho = [("leite", 4), ("manteiga", 1), ("café", 2)]

total = 0
for produto, quantidade in carrinho:
    if produto not in precos:
        print(f"Aviso: {produto} não está cadastrado")
        continue
    subtotal = precos[produto] * quantidade
    total += subtotal
    print(f"{quantidade} x {produto}: R$ {subtotal:.2f}")
print(f"Total: R$ {total:.2f}")
```

```saida
4 x leite: R$ 24.80
Aviso: manteiga não está cadastrado
2 x café: R$ 37.80
Total: R$ 62.60
```

`precos.get(produto, 0)` deixaria o código menor e venderia manteiga de graça, sem que ninguém percebesse.
:::
:::

:::exercicio desafiador Primeiro caractere único
Dada uma palavra, encontre a primeira letra que aparece uma única vez. Para "abacate", é "b". Se não houver, informe. Resolva percorrendo a palavra no máximo duas vezes.

:::solucao
```python
for palavra in ["abacate", "arara", "ovo"]:
    contagem = {}
    for letra in palavra:
        contagem[letra] = contagem.get(letra, 0) + 1

    for letra in palavra:
        if contagem[letra] == 1:
            print(palavra, "->", letra)
            break
    else:
        print(palavra, "-> nenhuma")
```

```saida
abacate -> b
arara -> nenhuma
ovo -> v
```

A primeira passagem conta, e a segunda procura na **ordem da palavra**. Usar `palavra.count(letra)` dentro do laço também acerta, mas percorre a palavra inteira de novo para cada letra. Com um texto de um milhão de caracteres, a diferença é enorme.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Métodos de dicionários](08-metodos-de-dicionarios.html)
- [Listas de dicionários e dicionários com listas](13-listas-de-dicionarios.html)
- [Conjuntos](06-conjuntos.html)
- Documentação oficial: [dicionários no tutorial](https://docs.python.org/pt-br/3/tutorial/datastructures.html#dictionaries), [o tipo `dict`](https://docs.python.org/pt-br/3/library/stdtypes.html#typesmapping) e [o termo *hashable*](https://docs.python.org/pt-br/3/glossary.html#term-hashable)

=== modulos/03-estruturas-de-dados/08-metodos-de-dicionarios.html | Métodos de dicionários | Percorrer pares, combinar dicionários, agrupar e ordenar por valor: o repertório que resolve a maioria das tarefas com dados.
## Visão geral {#visao-geral}

| Método ou operação | O que faz | Devolve |
|---|---|---|
| `d.keys()` | As chaves | Uma visão |
| `d.values()` | Os valores | Uma visão |
| `d.items()` | Os pares `(chave, valor)` | Uma visão |
| `d.get(k, padrao)` | Consulta sem gerar erro | O valor ou o padrão |
| `d.setdefault(k, padrao)` | Consulta e, se faltar, **inclui** o padrão | O valor |
| `d.pop(k)` ou `d.pop(k, padrao)` | Remove a chave | O valor removido |
| `d.popitem()` | Remove o **último** par incluído | A tupla `(chave, valor)` |
| `d.update(outro)` | Inclui e substitui pares | `None` |
| `d1 \| d2` | Une os dois | Um dicionário novo |
| `d.clear()` | Remove tudo | `None` |
| `d.copy()` | [Cópia rasa](16-copias.html) | Um dicionário novo |
| `dict.fromkeys(chaves, valor)` | Cria com o mesmo valor para todas as chaves | Um dicionário novo |

## keys, values e items {#visoes}

```python
notas = {"Ana": 9.0, "Rui": 6.5, "Lia": 8.0}

for nome in notas:
    print(nome, end=" ")
print()

for nome, nota in notas.items():
    print(f"{nome}: {nota}")

print("Média:", round(sum(notas.values()) / len(notas), 2))
print("Alguém tirou 10?", 10 in notas.values())
```

```saida
Ana Rui Lia 
Ana: 9.0
Rui: 6.5
Lia: 8.0
Média: 7.83
Alguém tirou 10? False
```

Percorrer o dicionário diretamente equivale a percorrer as chaves. Sempre que precisar da chave **e** do valor, use `items()`: evita consultar `notas[nome]` a cada volta e deixa a intenção clara.

### O que é uma visão {#o-que-e-visao}

Esses métodos não devolvem listas. Devolvem **visões**, que acompanham o dicionário em tempo real:

```repl
>>> notas = {"Ana": 9.0}
>>> nomes = notas.keys()
>>> notas["Rui"] = 6.5
>>> nomes
dict_keys(['Ana', 'Rui'])
>>> nomes[0]
Traceback (most recent call last):
  ...
TypeError: 'dict_keys' object is not subscriptable
>>> list(nomes)
['Ana', 'Rui']
```

Para acessar por posição ou guardar um retrato do momento, converta com `list`.

## Remover {#remover}

```python
sessao = {"usuario": "lia", "token": "a1b2", "tema": "escuro"}

token = sessao.pop("token")
print("Removido:", token)
print(sessao.pop("idioma", "não havia"))
print(sessao.popitem())
print(sessao)
```

```saida
Removido: a1b2
não havia
('tema', 'escuro')
{'usuario': 'lia'}
```

`pop` sem o segundo argumento gera `KeyError` quando a chave não existe, assim como `del`.

## Combinar dicionários {#combinar}

O uso típico são configurações: há valores padrão, e o usuário altera alguns.

```python
padrao = {"tema": "claro", "idioma": "pt-BR", "fonte": 14}
usuario = {"tema": "escuro", "fonte": 18}

configuracao = padrao | usuario
print(configuracao)
print(padrao)

padrao.update(usuario)
print(padrao)
```

```saida
{'tema': 'escuro', 'idioma': 'pt-BR', 'fonte': 18}
{'tema': 'claro', 'idioma': 'pt-BR', 'fonte': 14}
{'tema': 'escuro', 'idioma': 'pt-BR', 'fonte': 18}
```

- Quando a chave existe nos dois, **vence o da direita**.
- `|` cria outro dicionário. `update` e `|=` alteram o da esquerda.
- Em código mais antigo você encontrará `{**padrao, **usuario}`, que faz o mesmo que `|`.

## Quatro padrões essenciais {#padroes}

### Contar {#contar}

```python
votos = ["azul", "verde", "azul", "azul"]
contagem = {}
for voto in votos:
    contagem[voto] = contagem.get(voto, 0) + 1
print(contagem)
```

```saida
{'azul': 3, 'verde': 1}
```

### Somar por categoria {#somar}

```python
gastos = [("mercado", 230.0), ("transporte", 45.5), ("mercado", 118.0)]
totais = {}
for categoria, valor in gastos:
    totais[categoria] = totais.get(categoria, 0) + valor
print(totais)
```

```saida
{'mercado': 348.0, 'transporte': 45.5}
```

### Agrupar {#agrupar}

O valor é uma lista, que recebe todos os itens daquela categoria:

```python
alunos = [("Ana", "A"), ("Rui", "B"), ("Lia", "A"), ("Davi", "B")]
turmas = {}
for nome, turma in alunos:
    turmas.setdefault(turma, []).append(nome)
print(turmas)
```

```saida
{'A': ['Ana', 'Lia'], 'B': ['Rui', 'Davi']}
```

`setdefault(turma, [])` devolve a lista da turma. Se a turma ainda não existe, cria a lista vazia, guarda e a devolve. O `append` age sobre ela em qualquer caso. A forma longa equivalente:

```python
alunos = [("Ana", "A"), ("Rui", "B"), ("Lia", "A")]
turmas = {}
for nome, turma in alunos:
    if turma not in turmas:
        turmas[turma] = []
    turmas[turma].append(nome)
print(turmas)
```

```saida
{'A': ['Ana', 'Lia'], 'B': ['Rui']}
```

As duas são boas. `get` **não** serve aqui: ele devolveria uma lista nova sem guardá-la no dicionário. No módulo 8, [`collections.defaultdict`](/modulos/08-modulos-pacotes/06-collections-heapq.html#defaultdict) simplifica os três padrões.

### Inverter {#inverter}

```python
codigos = {"BR": "Brasil", "PT": "Portugal", "AO": "Angola"}
por_pais = {}
for sigla, pais in codigos.items():
    por_pais[pais] = sigla
print(por_pais["Angola"])
```

```saida
AO
```

Só funciona sem perda se os valores forem únicos. Dois iguais disputariam a mesma chave, e o último venceria.

## Ordenar por valor {#ordenar}

`sorted(d)` ordena as chaves. Para ordenar pelo valor, há duas formas com o que você já conhece:

```python
pontos = {"Ana": 870, "Rui": 1210, "Lia": 990}

# 1. A key é a consulta ao próprio dicionário
for nome in sorted(pontos, key=pontos.get, reverse=True):
    print(nome, pontos[nome])

# 2. Tuplas com o valor na frente
print(sorted((valor, nome) for nome, valor in pontos.items()))

print("Líder:", max(pontos, key=pontos.get))
```

```saida
Rui 1210
Lia 990
Ana 870
[(870, 'Ana'), (990, 'Lia'), (1210, 'Rui')]
Líder: Rui
```

`key=pontos.get` diz ao `sorted`: "para cada nome, compare o resultado de `pontos.get(nome)`". A mesma ideia vale para `max` e `min`.

## Exemplo prático: fechamento de vendas {#exemplo-pratico}

```python arquivo="fechamento.py"
vendas = [
    ("Ana", "Norte", 1200.0),
    ("Rui", "Sul", 850.0),
    ("Ana", "Sul", 430.0),
    ("Lia", "Norte", 2100.0),
    ("Rui", "Sul", 1500.0),
]
METAS = {"Ana": 1500.0, "Rui": 2500.0, "Lia": 2000.0, "Davi": 1000.0}

por_vendedor = {}
regioes = {}
for vendedor, regiao, valor in vendas:
    por_vendedor[vendedor] = por_vendedor.get(vendedor, 0) + valor
    regioes.setdefault(regiao, set()).add(vendedor)

print(f"{'Vendedor':<10}{'Vendido':>10}{'Meta':>10}  Situação")
for vendedor, meta in METAS.items():
    vendido = por_vendedor.get(vendedor, 0)
    situacao = "atingida" if vendido >= meta else f"faltam {meta - vendido:.2f}"
    print(f"{vendedor:<10}{vendido:>10.2f}{meta:>10.2f}  {situacao}")

for regiao, pessoas in sorted(regioes.items()):
    print(f"{regiao}: {', '.join(sorted(pessoas))}")
```

```saida
Vendedor     Vendido      Meta  Situação
Ana          1630.00   1500.00  atingida
Rui          2350.00   2500.00  faltam 150.00
Lia          2100.00   2000.00  atingida
Davi            0.00   1000.00  faltam 1000.00
Norte: Ana, Lia
Sul: Ana, Rui
```

**Análise.**

- Uma única passagem pelas vendas alimenta dois resultados: a soma por vendedor e os vendedores de cada região.
- O relatório percorre `METAS`, e não `por_vendedor`. Assim aparece também quem **não vendeu nada**, como Davi. Percorrer o dicionário errado omitiria a pessoa, sem erro algum.
- Aqui `get(vendedor, 0)` é correto: não ter vendas significa mesmo zero.
- `setdefault(regiao, set())` usa um conjunto porque Rui vendeu duas vezes no Sul e deve aparecer uma vez.

## Erros comuns {#erros-comuns}

**Usar `fromkeys` com uma lista.** Todas as chaves recebem a **mesma** lista:

```python
grupos = dict.fromkeys(["A", "B"], [])
grupos["A"].append("Ana")
print(grupos)
```

```saida
{'A': ['Ana'], 'B': ['Ana']}
```

Com números e textos não há problema. O motivo está em [Referências de objetos](15-referencias.html).

**Alterar o tamanho durante o laço.** Incluir ou remover chaves enquanto se percorre gera `RuntimeError: dictionary changed size during iteration`. Percorra uma cópia das chaves: `for chave in list(d):`. Alterar o **valor** de uma chave existente é permitido.

**Esquecer `.items()`.** `for nome, nota in notas:` tenta desmontar cada chave em duas partes e gera `ValueError`, ou, pior, funciona por acaso quando as chaves têm duas letras.

## Boas práticas {#boas-praticas}

- `items()` quando precisar dos dois, `values()` quando só dos valores, e o próprio dicionário para as chaves.
- Nomeie pelo que relaciona: `preco_por_produto`, `alunos_por_turma`.
- Prefira `|` quando a versão original ainda for necessária.

## Exercícios {#exercicios}

:::exercicio basico Mais caro e mais barato
Em `{"mouse": 79.9, "teclado": 149.9, "cabo": 19.9}`, mostre o produto mais caro, o mais barato e a soma dos preços.

:::solucao
```python
precos = {"mouse": 79.9, "teclado": 149.9, "cabo": 19.9}

print("Mais caro:", max(precos, key=precos.get))
print("Mais barato:", min(precos, key=precos.get))
print(f"Soma: {sum(precos.values()):.2f}")
```

```saida
Mais caro: teclado
Mais barato: cabo
Soma: 249.70
```

Sem `key`, `max(precos)` compararia os nomes em ordem alfabética. O resultado seria "teclado" também, por coincidência: um teste que passa pelo motivo errado.
:::
:::

:::exercicio intermediario Agrupar por inicial
Agrupe `["uva", "abacaxi", "maçã", "amora", "manga", "acerola"]` pela primeira letra e mostre os grupos em ordem alfabética, com os itens também em ordem.

:::solucao
```python
frutas = ["uva", "abacaxi", "maçã", "amora", "manga", "acerola"]

grupos = {}
for fruta in frutas:
    grupos.setdefault(fruta[0], []).append(fruta)

for inicial in sorted(grupos):
    print(inicial.upper(), sorted(grupos[inicial]))
```

```saida
A ['abacaxi', 'acerola', 'amora']
M ['manga', 'maçã']
U ['uva']
```

"manga" vem antes de "maçã" porque `n` tem código menor que `ç`. É a mesma questão dos acentos vista em [Métodos de listas](04-metodos-de-listas.html#key).
:::
:::

:::exercicio desafiador O que mudou no estoque?
Compare dois retratos do estoque e liste os produtos novos, os retirados e os que mudaram de quantidade.

```python
ontem = {"caneta": 40, "lápis": 25, "régua": 8}
hoje = {"caneta": 35, "lápis": 25, "cola": 12}
```

:::solucao
```python
ontem = {"caneta": 40, "lápis": 25, "régua": 8}
hoje = {"caneta": 35, "lápis": 25, "cola": 12}

for produto in sorted(hoje.keys() - ontem.keys()):
    print(f"Novo: {produto} ({hoje[produto]})")
for produto in sorted(ontem.keys() - hoje.keys()):
    print(f"Retirado: {produto}")
for produto in sorted(ontem.keys() & hoje.keys()):
    diferenca = hoje[produto] - ontem[produto]
    if diferenca != 0:
        print(f"Alterado: {produto} ({diferenca:+d})")
```

```saida
Novo: cola (12)
Retirado: régua
Alterado: caneta (-5)
```

As visões de `keys()` aceitam os operadores de [conjuntos](06-conjuntos.html#operacoes). O formato `:+d` mostra o sinal também nos números positivos. Ferramentas que sincronizam arquivos e bancos de dados fazem exatamente essa comparação.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Dicionários](07-dicionarios.html)
- [Dictionary e set comprehension](11-dict-e-set-comprehension.html)
- [Percorrer estruturas com loops](09-percorrer-estruturas.html)
- Documentação oficial: [objetos de visão de dicionário](https://docs.python.org/pt-br/3/library/stdtypes.html#dictionary-view-objects)

=== modulos/03-estruturas-de-dados/09-percorrer-estruturas.html | Percorrer estruturas com loops | Um laço para cada necessidade: itens, posições, pares, duas coleções ao mesmo tempo, em ordem ou de trás para a frente.
## O que é {#o-que-e}

**Percorrer** (ou *iterar*) é visitar os itens de uma coleção, um a um. O `for` funciona com todas as estruturas, e algumas funções auxiliares preparam a visita de acordo com o que você precisa.

## Por que existe {#por-que-existe}

Em muitas linguagens, percorrer significa controlar um índice: começar em zero, comparar com o tamanho, somar um, acessar a posição. Cada passo é uma chance de errar. Em Python, o laço diz **o que** visitar, e o índice só aparece quando é útil.

## Um guia rápido {#guia}

| Preciso de | Escrevo |
|---|---|
| Cada item | `for item in itens` |
| Posição e item | `for i, item in enumerate(itens)` |
| Chaves de um dicionário | `for chave in d` |
| Chaves e valores | `for chave, valor in d.items()` |
| Duas coleções em paralelo | `for a, b in zip(xs, ys)` |
| Em ordem | `for item in sorted(itens)` |
| De trás para a frente | `for item in reversed(itens)` |
| Sem repetição, em ordem | `for item in sorted(set(itens))` |
| Só os que atendem a um critério | `for item in itens` com `if` e `continue` |

Todas podem ser combinadas: `for i, (a, b) in enumerate(zip(xs, ys), start=1)`.

## Cada estrutura no for {#cada-estrutura}

```python
for item in ["b", "a"]:
    print("lista:", item)

for x, y in [(1, 2), (3, 4)]:
    print("tuplas:", x, y)

for chave, valor in {"tema": "claro", "fonte": 14}.items():
    print("dicionário:", chave, "=", valor)

for item in sorted({30, 10, 20}):
    print("conjunto:", item)
```

```saida
lista: b
lista: a
tuplas: 1 2
tuplas: 3 4
dicionário: tema = claro
dicionário: fonte = 14
conjunto: 10
conjunto: 20
conjunto: 30
```

## enumerate: quando a posição importa {#enumerate}

```python
linhas = ["nome;idade", "Ana;30", "Rui", "Lia;27"]

for numero, linha in enumerate(linhas, start=1):
    if ";" not in linha:
        print(f"Linha {numero}: falta o separador em {linha!r}")
```

```saida
Linha 3: falta o separador em 'Rui'
```

Dizer **onde** está o problema é o uso mais frequente de `enumerate`. O `!r` mostra o valor com aspas, o que torna visíveis os espaços e os textos vazios.

## zip: duas coleções lado a lado {#zip}

`zip` funciona como o zíper de um casaco: une o primeiro com o primeiro, o segundo com o segundo.

:::rastreador

```python
nomes = ["Ana", "Rui", "Lia"]
notas = [9.0, 6.5]
for nome, nota in zip(nomes, notas):
    print(nome, nota)
```

```passos
Uma lista com três nomes.
Outra com duas notas. Falta a de Lia.
Primeiro par: "Ana" e 9.0.
Mostra o par.
Segundo par: "Rui" e 6.5.
Mostra o par.
As notas acabaram. O zip para na menor, e Lia é ignorada sem aviso.
```

:::

Parar em silêncio na coleção mais curta esconde dados incompletos. Quando os tamanhos **devem** ser iguais, exija isso com `strict=True`:

```python erro="ValueError"
nomes = ["Ana", "Rui", "Lia"]
notas = [9.0, 6.5]
for nome, nota in zip(nomes, notas, strict=True):
    print(nome, nota)
```

O programa mostra os dois primeiros pares e então falha com `zip() argument 2 is shorter than argument 1`. Um erro claro é melhor do que um relatório sem a Lia.

`zip` também serve para comparar cada item com o próximo, unindo a lista com ela mesma deslocada:

```python
precos = [10.0, 10.5, 9.8, 11.2]
for anterior, atual in zip(precos, precos[1:]):
    print(f"{anterior:.2f} -> {atual:.2f} ({atual - anterior:+.2f})")
```

```saida
10.00 -> 10.50 (+0.50)
10.50 -> 9.80 (-0.70)
9.80 -> 11.20 (+1.40)
```

## Alterar enquanto percorre {#alterar}

### Trocar itens de uma lista {#trocar}

Atribuir à variável do laço **não** altera a lista. É preciso usar a posição:

```python
precos = [100.0, 250.0, 80.0]

for preco in precos:
    preco = preco * 1.1
print("Sem efeito:", precos)

for i, preco in enumerate(precos):
    precos[i] = round(preco * 1.1, 2)
print("Com efeito:", precos)
```

```saida
Sem efeito: [100.0, 250.0, 80.0]
Com efeito: [110.0, 275.0, 88.0]
```

No primeiro laço, `preco` é um nome que se refere ao item. A atribuição faz o nome apontar para outro número, e a lista continua com o antigo. O capítulo de [referências](15-referencias.html) detalha o mecanismo.

### Remover ou incluir {#remover-ou-incluir}

| Estrutura | O que acontece ao mudar o tamanho durante o laço |
|---|---|
| Lista | Itens são [pulados](04-metodos-de-listas.html#remover-no-laco) ou o laço nunca termina, sem aviso |
| Dicionário e conjunto | `RuntimeError`, com a mensagem `changed size during iteration` |

A solução é a mesma: percorra uma **cópia**, ou construa uma coleção nova:

```python
sessoes = {"ana": 5, "rui": 42, "lia": 61}

for usuario in list(sessoes):
    if sessoes[usuario] > 30:
        del sessoes[usuario]
print(sessoes)
```

```saida
{'ana': 5}
```

`list(sessoes)` tira um retrato das chaves antes de o laço começar.

## Consumir até esvaziar {#consumir}

Quando o trabalho gera mais trabalho, `while` com `pop` é mais adequado que `for`:

```python
pendentes = ["relatório"]
subtarefas = {"relatório": ["gráfico", "texto"], "gráfico": ["dados"]}

while pendentes:
    tarefa = pendentes.pop()
    print("Fazendo:", tarefa)
    pendentes.extend(subtarefas.get(tarefa, []))
```

```saida
Fazendo: relatório
Fazendo: texto
Fazendo: gráfico
Fazendo: dados
```

A condição `while pendentes` significa "enquanto a lista não estiver vazia". Itens podem ser acrescentados com segurança, porque o laço não depende de posições.

## Exemplo prático: previsto e realizado {#exemplo-pratico}

```python arquivo="orcamento.py"
meses = ["jan", "fev", "mar", "abr"]
previsto = [5000.0, 5200.0, 5100.0, 5300.0]
realizado = [4800.0, 5650.0, 5100.0, 5900.0]

acumulado = 0
estouros = []
print(f"{'Mês':<5}{'Previsto':>10}{'Realizado':>11}{'Diferença':>11}{'Acumulado':>11}")
for mes, meta, gasto in zip(meses, previsto, realizado, strict=True):
    diferenca = gasto - meta
    acumulado += diferenca
    if diferenca > 0:
        estouros.append((diferenca, mes))
    print(f"{mes:<5}{meta:>10.2f}{gasto:>11.2f}{diferenca:>+11.2f}{acumulado:>+11.2f}")

print()
for posicao, (valor, mes) in enumerate(sorted(estouros, reverse=True), start=1):
    print(f"{posicao}. {mes}: R$ {valor:.2f} acima do previsto")
```

```saida
Mês    Previsto  Realizado  Diferença  Acumulado
jan     5000.00    4800.00    -200.00    -200.00
fev     5200.00    5650.00    +450.00    +250.00
mar     5100.00    5100.00      +0.00    +250.00
abr     5300.00    5900.00    +600.00    +850.00

1. abr: R$ 600.00 acima do previsto
2. fev: R$ 450.00 acima do previsto
```

**Análise.**

- `zip` aceita três ou mais coleções. `strict=True` garante que ninguém esqueceu um mês.
- Os estouros são guardados como `(valor, mês)`, com o valor na frente, para que `sorted` ordene por ele.
- `enumerate` sobre tuplas exige parênteses no desempacotamento: `posicao, (valor, mes)`.

## Erros comuns {#erros-comuns}

**`for i in len(itens)`.** Gera `TypeError: 'int' object is not iterable`. Falta o `range`, e provavelmente nem ele é necessário.

**Percorrer um `zip` duas vezes.** `zip`, `enumerate` e `reversed` só podem ser percorridos uma vez. A segunda não produz nada. Guarde com `list(...)` se precisar repetir.

**Usar a variável do laço depois dele.** Ela continua com o último item, o que mascara erros de recuo. Se a coleção estiver vazia, nem chega a existir.

## Boas práticas {#boas-praticas}

- Percorra o que interessa, e não índices.
- Dê nomes às partes: `for cidade, populacao in dados` em vez de `for d in dados` com `d[0]` e `d[1]`.
- Use `strict=True` sempre que tamanhos diferentes signifiquem erro nos dados.

## Exercícios {#exercicios}

:::exercicio basico Pódio
Com `chegada = ["Lia", "Rui", "Ana"]`, mostre `1º lugar: Lia` e assim por diante.

:::solucao
```python
chegada = ["Lia", "Rui", "Ana"]

for posicao, nome in enumerate(chegada, start=1):
    print(f"{posicao}º lugar: {nome}")
```

```saida
1º lugar: Lia
2º lugar: Rui
3º lugar: Ana
```

Sem `start=1`, o pódio começaria no lugar 0.
:::
:::

:::exercicio basico Previsão do tempo
Com `maximas = {"seg": 31, "ter": 28, "qua": 33}`, mostre uma linha por dia, como `seg: 31 graus`. Use `items`.

:::solucao
```python
maximas = {"seg": 31, "ter": 28, "qua": 33}

for dia, graus in maximas.items():
    print(f"{dia}: {graus} graus")
```

```saida
seg: 31 graus
ter: 28 graus
qua: 33 graus
```

`items` entrega a chave e o valor juntos, e cada um recebe um nome.
:::
:::

:::exercicio basico Perguntas e respostas
Com `perguntas = ["Capital do Acre?", "7 x 8?"]` e `respostas = ["Rio Branco", "56"]`, mostre cada pergunta seguida da resposta. Use `zip`.

:::solucao
```python
perguntas = ["Capital do Acre?", "7 x 8?"]
respostas = ["Rio Branco", "56"]

for pergunta, resposta in zip(perguntas, respostas, strict=True):
    print(pergunta, resposta)
```

```saida
Capital do Acre? Rio Branco
7 x 8? 56
```

`strict=True` avisa se faltar uma resposta.
:::
:::

:::exercicio basico Numerar o cardápio
A partir de dois dados paralelos, `["Suco", "Café", "Chá"]` e `[8.0, 5.5, 4.0]`, mostre um cardápio numerado: `1. Suco (R$ 8.00)`.

:::solucao
```python
bebidas = ["Suco", "Café", "Chá"]
precos = [8.0, 5.5, 4.0]

for numero, (bebida, preco) in enumerate(zip(bebidas, precos, strict=True), start=1):
    print(f"{numero}. {bebida} (R$ {preco:.2f})")
```

```saida
1. Suco (R$ 8.00)
2. Café (R$ 5.50)
3. Chá (R$ 4.00)
```
:::
:::

:::exercicio intermediario Corrigir prova
Compare o gabarito `"ABCDEABCDE"` com as respostas de cada aluno. Mostre os acertos e o número das questões erradas. Respostas: Ana `"ABCDEABCDA"`, Rui `"ABCDDABCAA"`.

:::solucao
```python
gabarito = "ABCDEABCDE"
provas = {"Ana": "ABCDEABCDA", "Rui": "ABCDDABCAA"}

for aluno, respostas in provas.items():
    erradas = []
    for numero, (certa, marcada) in enumerate(zip(gabarito, respostas, strict=True), start=1):
        if certa != marcada:
            erradas.append(numero)
    print(f"{aluno}: {len(gabarito) - len(erradas)} acertos, errou {erradas}")
```

```saida
Ana: 9 acertos, errou [10]
Rui: 7 acertos, errou [5, 9, 10]
```

Strings também são sequências, e `zip` as percorre letra por letra. O `strict=True` denuncia uma prova com questão sem resposta.
:::
:::

:::exercicio desafiador Agrupar números consecutivos
Transforme `[1, 2, 3, 7, 8, 12]` em intervalos: `1-3, 7-8, 12`. É assim que programas de impressão mostram as páginas escolhidas.

:::solucao
```python
paginas = [1, 2, 3, 7, 8, 12]

intervalos = []
for pagina in sorted(paginas):
    if intervalos and pagina == intervalos[-1][1] + 1:
        intervalos[-1][1] = pagina
    else:
        intervalos.append([pagina, pagina])

textos = []
for inicio, fim in intervalos:
    textos.append(str(inicio) if inicio == fim else f"{inicio}-{fim}")
print(", ".join(textos))
```

```saida
1-3, 7-8, 12
```

Cada intervalo é uma lista `[início, fim]`. Se a página atual continua o último intervalo, basta estender o fim. Senão, começa outro. O teste `if intervalos and ...` evita acessar `intervalos[-1]` quando ainda não há nenhum. Aqui são listas, e não tuplas, porque o fim precisa ser alterado.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Repetição com for e range()](/modulos/02-fundamentos/19-for-e-range.html)
- [List comprehension](10-list-comprehension.html)
- [Métodos de dicionários](08-metodos-de-dicionarios.html)
- Documentação oficial: [técnicas de laço](https://docs.python.org/pt-br/3/tutorial/datastructures.html#looping-techniques) e [`zip`](https://docs.python.org/pt-br/3/library/functions.html#zip)

=== modulos/03-estruturas-de-dados/10-list-comprehension.html | List comprehension | Construir uma lista descrevendo o que ela contém, em uma única expressão.
## O que é {#o-que-e}

Uma **list comprehension**, ou compreensão de lista, é uma expressão que cria uma lista a partir de outra sequência, transformando e filtrando os itens.

```python
precos = [50, 120, 300]
com_desconto = [preco * 0.9 for preco in precos]
print(com_desconto)
```

```saida
[45.0, 108.0, 270.0]
```

Lê-se: "preço vezes 0,9, para cada preço em preços".

## Por que existe {#por-que-existe}

O padrão "criar lista vazia, percorrer, acrescentar" aparece o tempo todo. As três linhas dizem **como** construir. A comprehension diz **o que** se quer, e o leitor reconhece a intenção de imediato: esta linha produz uma lista, e nada mais.

## Sintaxe {#sintaxe}

<figure class="diagrama"><svg viewBox="0 0 700 270" role="img" aria-label="Correspondência entre as partes de um laço for com append e as partes da list comprehension">
<text class="peq" x="10" y="24">com laço</text>
<text class="mono" x="110" y="24">resultado = []</text>
<rect class="d-azul" x="104" y="36" width="150" height="26" rx="4"/><text class="mono" x="110" y="54">for p in precos:</text>
<rect class="d-verde" x="142" y="68" width="106" height="26" rx="4"/><text class="mono" x="148" y="86">if p &gt; 100:</text>
<text class="mono" x="186" y="118">resultado.append(</text><rect class="d-aqui" x="322" y="100" width="76" height="26" rx="4"/><text class="mono" x="329" y="118">p * 0.9</text><text class="mono" x="400" y="118">)</text>
<path class="d-guia" d="M10 146H690"/>
<text class="peq" x="10" y="190">compreensão</text>
<text class="mono" x="110" y="190">resultado = [</text><rect class="d-aqui" x="216" y="172" width="76" height="26" rx="4"/><text class="mono" x="223" y="190">p * 0.9</text><rect class="d-azul" x="300" y="172" width="136" height="26" rx="4"/><text class="mono" x="307" y="190">for p in precos</text><rect class="d-verde" x="444" y="172" width="98" height="26" rx="4"/><text class="mono" x="451" y="190">if p &gt; 100</text><text class="mono" x="546" y="190">]</text>
<text class="meio peq" x="254" y="222">o que guardar</text><text class="meio peq" x="368" y="222">de onde vem</text><text class="meio peq" x="493" y="222">quais entram</text><text class="meio peq" x="493" y="240">(opcional)</text>
</svg><figcaption>São as mesmas partes. O que estava dentro do append vem para o começo.</figcaption></figure>

```texto
[expressão for item in sequência if condição]
```

A execução segue a ordem do laço: pega um item, testa a condição e, se for verdadeira, calcula a expressão.

## Transformar {#transformar}

```python
nomes = ["  ana ", "RUI", "lia"]
limpos = [nome.strip().capitalize() for nome in nomes]
tamanhos = [len(nome) for nome in limpos]
numeros = [int(texto) for texto in "3 14 15".split()]
quadrados = [n ** 2 for n in range(6)]

print(limpos)
print(tamanhos)
print(numeros)
print(quadrados)
```

```saida
['Ana', 'Rui', 'Lia']
[3, 3, 3]
[3, 14, 15]
[0, 1, 4, 9, 16, 25]
```

A terceira linha é uma das mais úteis do dia a dia: converte uma linha digitada em uma lista de números.

## Filtrar {#filtrar}

```python
leituras = [21.5, -999, 22.0, -999, 23.1]
validas = [t for t in leituras if t != -999]
print(validas)

arquivos = ["foto.png", "notas.txt", "capa.PNG"]
imagens = [a for a in arquivos if a.lower().endswith(".png")]
print(imagens)
```

```saida
[21.5, 22.0, 23.1]
['foto.png', 'capa.PNG']
```

É a forma recomendada de "remover" itens por condição, sem o problema de [alterar a lista durante o laço](04-metodos-de-listas.html#remover-no-laco).

## Filtrar ou escolher? {#if-else}

O `if` pode aparecer em dois lugares, com significados diferentes:

| Posição | Efeito | Quantidade de itens |
|---|---|---|
| **No fim**: `[x for x in v if c]` | Decide **se** o item entra | Pode diminuir |
| **No começo**: `[a if c else b for x in v]` | Decide **qual valor** entra | A mesma da origem |

```python
notas = [8, 4, 6, 9]
print([n for n in notas if n >= 6])
print(["ok" if n >= 6 else "recuperar" for n in notas])
```

```saida
[8, 6, 9]
['ok', 'recuperar', 'ok', 'ok']
```

A segunda usa o [operador ternário](/modulos/02-fundamentos/17-operador-ternario.html), que exige o `else`. Trocar as posições gera `SyntaxError`.

## Mais de um for {#mais-de-um-for}

Os `for` são lidos da esquerda para a direita, como se estivessem um dentro do outro:

```python
tamanhos = ["P", "M"]
cores = ["azul", "preto", "branco"]
combinacoes = [f"{cor} {tamanho}" for tamanho in tamanhos for cor in cores]
print(combinacoes)

turmas = [["Ana", "Rui"], ["Lia"], []]
todos = [nome for turma in turmas for nome in turma]
print(todos)
```

```saida
['azul P', 'preto P', 'branco P', 'azul M', 'preto M', 'branco M']
['Ana', 'Rui', 'Lia']
```

A segunda **achata** uma lista de listas. A partir do Python 3.15, também se pode escrever `[*turma for turma in turmas]`, com o mesmo resultado. Se tiver dúvida sobre a ordem, escreva os laços por extenso e copie os cabeçalhos na mesma sequência.

Já uma comprehension **dentro** da expressão cria uma lista de listas: `[[0] * 3 for _ in range(2)]`. Você a encontrará em [Estruturas aninhadas](12-estruturas-aninhadas.html).

## Sem colchetes: expressão geradora {#geradora}

Quando a lista serve só para alimentar uma função, os colchetes são dispensáveis:

```python
notas = [8, 4, 6, 9]
print(sum(n for n in notas if n >= 6))
print(any(n < 5 for n in notas))
print(all(n > 0 for n in notas))
```

```saida
23
True
True
```

`any` responde "existe algum?", e `all`, "são todos?". Sem colchetes, os valores são produzidos um a um, sem montar uma lista na memória. O recurso se chama **expressão geradora** e será estudado no módulo 9.

## Exemplo prático: importar dados de uma planilha {#exemplo-pratico}

```python arquivo="importar.py"
linhas = [
    "produto;preco;quantidade",
    "Caneta;2,50;100",
    "",
    "Caderno;18,90;abc",
    "Mochila;159,00;8",
]

dados = [linha.split(";") for linha in linhas[1:] if linha.strip()]
validos = [campos for campos in dados if campos[2].isdecimal()]
rejeitados = [campos[0] for campos in dados if not campos[2].isdecimal()]

itens = [
    (nome, float(preco.replace(",", ".")), int(quantidade))
    for nome, preco, quantidade in validos
]
total = sum(preco * quantidade for _, preco, quantidade in itens)

print(itens)
print("Rejeitados:", rejeitados)
print(f"Valor em estoque: R$ {total:.2f}")
```

```saida
[('Caneta', 2.5, 100), ('Mochila', 159.0, 8)]
Rejeitados: ['Caderno']
Valor em estoque: R$ 1522.00
```

**Análise.**

- Cada comprehension faz **uma** etapa: separar, filtrar, converter. Uma só com tudo junto seria mais curta e muito pior de entender e de testar.
- `linhas[1:]` pula o cabeçalho, e `if linha.strip()` descarta linhas em branco.
- Desempacotar no `for` dá nome aos campos.
- Comprehensions podem ocupar várias linhas. Entre colchetes, a quebra é livre.
- O separador `;` é simples de tratar aqui. Para arquivos CSV reais, que têm aspas e casos especiais, use o módulo `csv`, no [módulo 6](/modulos/06-strings-datas-arquivos/10-csv.html).

## Quando não usar {#quando-nao-usar}

Prefira o `for` tradicional quando:

- há mais de uma condição ou transformação complicada;
- é preciso tratar exceções com `try`;
- o objetivo é **executar uma ação**, e não montar uma lista. `[print(x) for x in v]` funciona, mas cria uma lista inútil de `None` e confunde quem lê;
- é preciso atualizar contadores ou outras variáveis no caminho.

Um bom teste: se você não consegue ler a linha em voz alta de uma vez, ela está complexa demais.

## Erros comuns {#erros-comuns}

**Usar a variável fora.** Ela só existe dentro da comprehension. Usá-la depois gera `NameError`.

**Filtrar com `else` no fim.** `[x for x in v if x > 0 else 0]` é inválido. Com `else`, a condição vai para o começo.

**Usar parênteses esperando uma tupla.** `(x for x in v)` cria um gerador. Para uma tupla, escreva `tuple(x for x in v)`.

**Copiar sem necessidade.** `[x for x in v]` é o mesmo que `list(v)`, só que menos claro.

## Boas práticas {#boas-praticas}

- Uma transformação e um filtro por comprehension.
- Use nomes com significado, mesmo em linhas curtas: `[aluno for aluno in alunos if ...]`.
- Se vai percorrer o resultado uma única vez, considere a expressão geradora.

## Exercícios {#exercicios}

:::exercicio basico De metros para centímetros
Com `alturas = [1.62, 1.80, 1.75]`, crie uma lista com as alturas em centímetros, como inteiros. Use `round`.

:::solucao
```python
alturas = [1.62, 1.80, 1.75]
centimetros = [round(altura * 100) for altura in alturas]
print(centimetros)
```

```saida
[162, 180, 175]
```

A estrutura é: o que fazer com cada item, depois `for item in lista`.
:::
:::

:::exercicio basico Só os que passaram
Com `tempos = [58, 73, 61, 49]`, em segundos, crie uma lista com os tempos abaixo de 60.

:::solucao
```python
tempos = [58, 73, 61, 49]
classificados = [tempo for tempo in tempos if tempo < 60]
print(classificados)
```

```saida
[58, 49]
```

Para apenas filtrar, a expressão é o próprio item: `tempo for tempo in`.
:::
:::

:::exercicio basico Iniciais
Com `nomes = ["Ana", "Davi", "Lia"]`, crie uma lista com a primeira letra de cada nome.

:::solucao
```python
nomes = ["Ana", "Davi", "Lia"]
print([nome[0] for nome in nomes])
```

```saida
['A', 'D', 'L']
```
:::
:::

:::exercicio basico Reescreva
Transforme cada trecho em uma list comprehension:

```python
a = []
for n in range(1, 21):
    if n % 3 == 0:
        a.append(n)

b = []
for palavra in ["sol", "mar", "céu"]:
    b.append(palavra.upper() + "!")
```

:::solucao
```python
a = [n for n in range(1, 21) if n % 3 == 0]
b = [palavra.upper() + "!" for palavra in ["sol", "mar", "céu"]]
print(a)
print(b)
```

```saida
[3, 6, 9, 12, 15, 18]
['SOL!', 'MAR!', 'CÉU!']
```

Para `a`, `list(range(3, 21, 3))` seria ainda mais direto.
:::
:::

:::exercicio intermediario Siglas e máscaras
(1) A partir de `"Agência Nacional de Águas"`, forme a sigla com as iniciais maiúsculas. (2) Mascare o cartão `"5555444433331111"`, mostrando só os 4 últimos dígitos e trocando os outros por `*`.

:::solucao
```python
nome = "Agência Nacional de Águas"
sigla = "".join([palavra[0] for palavra in nome.split() if palavra[0].isupper()])
print(sigla)

cartao = "5555444433331111"
mascarado = "".join(["*" if i < len(cartao) - 4 else d for i, d in enumerate(cartao)])
print(mascarado)
print("*" * (len(cartao) - 4) + cartao[-4:])
```

```saida
ANÁ
************1111
************1111
```

A segunda solução do item 2 é melhor: slicing e repetição resolvem sem laço. A comprehension é útil, mas nem sempre é a ferramenta mais simples.
:::
:::

:::exercicio desafiador Números primos em uma expressão
Liste os primos até 50 com uma comprehension que use `all`: um número é primo se nenhum divisor de 2 até a raiz dele o divide exatamente.

:::solucao
```python
import math

primos = [
    n
    for n in range(2, 51)
    if all(n % d != 0 for d in range(2, math.isqrt(n) + 1))
]
print(primos)
```

```saida
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
```

`all` para no primeiro divisor encontrado, como um `break`. Para 2 e 3, o `range` interno é vazio, e `all` de nada é verdadeiro, o que dá a resposta certa. Compare com a versão em laços do [módulo 2](/modulos/02-fundamentos/19-for-e-range.html#exercicios).
:::
:::

## Conteúdos relacionados {#relacionados}

- [Percorrer estruturas com loops](09-percorrer-estruturas.html)
- [Dictionary e set comprehension](11-dict-e-set-comprehension.html)
- Documentação oficial: [compreensões de lista](https://docs.python.org/pt-br/3/tutorial/datastructures.html#list-comprehensions), [`any`](https://docs.python.org/pt-br/3/library/functions.html#any) e [`all`](https://docs.python.org/pt-br/3/library/functions.html#all)

=== modulos/03-estruturas-de-dados/11-dict-e-set-comprehension.html | Dictionary e set comprehension | A mesma ideia das listas, agora para montar dicionários e conjuntos.
## O que é {#o-que-e}

Trocando os colchetes por chaves, a compreensão produz outra estrutura:

| Forma | Resultado |
|---|---|
| `[expressão for x in v]` | Lista |
| `{chave: valor for x in v}` | Dicionário |
| `{expressão for x in v}` | Conjunto |

O que distingue as duas últimas é o `:` entre chave e valor.

```python
palavras = ["sol", "lua", "estrela"]
print({palavra: len(palavra) for palavra in palavras})
print(sorted({len(palavra) for palavra in palavras}))
```

```saida
{'sol': 3, 'lua': 3, 'estrela': 7}
[3, 7]
```

## Por que existe {#por-que-existe}

Montar um dicionário a partir de outros dados é tão comum quanto montar uma lista. As comprehensions tornam explícito o que é a chave, o que é o valor e quais itens entram.

## Dictionary comprehension {#dict}

### A partir de uma sequência {#de-sequencia}

```python
codigos = ["P1", "P2", "P3"]
estoque_inicial = {codigo: 0 for codigo in codigos}
print(estoque_inicial)

numeros = {n: n ** 2 for n in range(1, 5)}
print(numeros)
```

```saida
{'P1': 0, 'P2': 0, 'P3': 0}
{1: 1, 2: 4, 3: 9, 4: 16}
```

Se o valor for uma lista vazia, `{codigo: [] for codigo in codigos}` cria uma lista **diferente** para cada chave. É a forma correta do que `dict.fromkeys(codigos, [])` [faz errado](08-metodos-de-dicionarios.html#erros-comuns).

### A partir de outro dicionário {#de-dicionario}

```python
precos = {"café": 18.90, "leite": 6.20, "azeite": 42.00}

reajustados = {nome: round(preco * 1.05, 2) for nome, preco in precos.items()}
baratos = {nome: preco for nome, preco in precos.items() if preco < 20}
invertido = {preco: nome for nome, preco in precos.items()}

print(reajustados)
print(baratos)
print(invertido)
```

```saida
{'café': 19.84, 'leite': 6.51, 'azeite': 44.1}
{'café': 18.9, 'leite': 6.2}
{18.9: 'café', 6.2: 'leite', 42.0: 'azeite'}
```

Transformar, filtrar e inverter são os três usos mais frequentes. O arredondamento mostra um detalhe do [`float`](/modulos/02-fundamentos/06-decimais.html): 18,90 × 1,05 é exatamente 19,845, mas o `float` guarda um valor um pouco menor, e o resultado foi 19.84. Para dinheiro de verdade, use `Decimal` **e** escolha a regra de arredondamento: `quantize` com `ROUND_HALF_UP` dá 19.85, como no [módulo 2](/modulos/02-fundamentos/06-decimais.html). Só trocar o tipo não basta, porque `round` com `Decimal` arredonda o empate para o algarismo par e também dá 19.84.

### Indexar uma lista {#indexar}

Transformar uma lista de registros em um dicionário permite encontrá-los pelo identificador, sem percorrer tudo:

```python
clientes = [
    {"id": 101, "nome": "Ana"},
    {"id": 102, "nome": "Rui"},
]
por_id = {cliente["id"]: cliente for cliente in clientes}
print(por_id[102]["nome"])
```

```saida
Rui
```

## Set comprehension {#set}

Use quando interessa saber **quais** valores existem, sem repetição:

```python
emails = ["ana@site.com", "rui@loja.com", "LIA@Site.com"]
dominios = {email.split("@")[1].lower() for email in emails}
print(sorted(dominios))
```

```saida
['loja.com', 'site.com']
```

## Chaves repetidas {#repetidas}

Em um dicionário, se duas voltas produzirem a mesma chave, **a última vence**, em silêncio:

```python
vendas = [("Ana", 100), ("Rui", 80), ("Ana", 50)]
print({nome: valor for nome, valor in vendas})
```

```saida
{'Ana': 50, 'Rui': 80}
```

A venda de 100 desapareceu. Uma comprehension **não serve para somar ou agrupar**, porque cada volta não enxerga o resultado das anteriores. Para isso, use um laço com [`get` ou `setdefault`](08-metodos-de-dicionarios.html#padroes).

## Exemplo prático: comparar cotações {#exemplo-pratico}

Três fornecedores enviaram preços. Quer-se o melhor preço de cada produto e quem o oferece:

```python arquivo="cotacao.py"
cotacoes = {
    "Atacado Sul": {"papel": 24.0, "toner": 310.0, "pasta": 3.2},
    "Papelaria Um": {"papel": 26.5, "toner": 289.0},
    "Distribuidora": {"papel": 23.4, "pasta": 3.9, "clipe": 5.0},
}

produtos = {produto for tabela in cotacoes.values() for produto in tabela}

ofertas = {
    produto: {
        fornecedor: tabela[produto]
        for fornecedor, tabela in cotacoes.items()
        if produto in tabela
    }
    for produto in sorted(produtos)
}

for produto, precos in ofertas.items():
    melhor = min(precos, key=precos.get)
    print(f"{produto:<7}{precos[melhor]:>8.2f}  {melhor} ({len(precos)} cotações)")
```

```saida
clipe      5.00  Distribuidora (1 cotações)
papel     23.40  Distribuidora (3 cotações)
pasta      3.20  Atacado Sul (2 cotações)
toner    289.00  Papelaria Um (2 cotações)
```

**Análise.**

- `produtos` é um conjunto obtido com dois `for`: cada tabela e cada produto dela. O mesmo produto em três tabelas aparece uma vez.
- `ofertas` **reorganiza** os dados: de "fornecedor → produto" para "produto → fornecedor". Boa parte do trabalho com dados é trocar a chave principal conforme a pergunta.
- O `if produto in tabela` evita `KeyError`, pois nem todos cotaram tudo.
- Uma comprehension dentro da outra está no limite do razoável. Se a equipe tiver dificuldade em lê-la, dois laços são melhores.

## Erros comuns {#erros-comuns}

**Esquecer o valor.** `{nome for nome in nomes}` é um conjunto, não um dicionário.

**Percorrer um dicionário sem `items()`.** `{k: v for k, v in d}` tenta desmontar cada chave e, em geral, gera `ValueError`.

**Usar uma lista como chave.** Continua valendo a regra: chaves e itens de conjuntos precisam ser [hashable](06-conjuntos.html#hashable).

## Boas práticas {#boas-praticas}

- Verifique se a chave é mesmo única antes de montar um dicionário assim.
- Prefira `dict(zip(chaves, valores))` a `{k: v for k, v in zip(chaves, valores)}` quando não houver transformação.
- Quebre em várias linhas quando passar de uma: chave e valor, `for` e `if`, cada parte em uma.

## Exercícios {#exercicios}

:::exercicio basico Tabela de temperaturas
Crie um dicionário que leve de cada temperatura em Celsius de `[0, 10, 20, 30]` para a equivalente em Fahrenheit.

:::solucao
```python
tabela = {c: c * 9 / 5 + 32 for c in [0, 10, 20, 30]}
print(tabela)
```

```saida
{0: 32.0, 10: 50.0, 20: 68.0, 30: 86.0}
```
:::
:::

:::exercicio intermediario Limpar um formulário
Um formulário chegou como `{" Nome ": "Lia", "E-mail": "  lia@site.com ", "telefone": "", "Cidade": "Natal"}`. Produza outro dicionário com chaves em minúsculas, sem espaços nas pontas de chaves e valores e sem os campos vazios.

:::solucao
```python
formulario = {" Nome ": "Lia", "E-mail": "  lia@site.com ", "telefone": "", "Cidade": "Natal"}

limpo = {
    campo.strip().lower(): valor.strip()
    for campo, valor in formulario.items()
    if valor.strip()
}
print(limpo)
```

```saida
{'nome': 'Lia', 'e-mail': 'lia@site.com', 'cidade': 'Natal'}
```

O filtro usa `valor.strip()`, e não só `valor`, para eliminar também os campos preenchidos apenas com espaços.
:::
:::

:::exercicio desafiador Índice invertido
Buscadores guardam, para cada palavra, os documentos em que ela aparece. Construa esse índice, com as palavras em minúsculas, e use-o para encontrar os documentos que contêm **todas** as palavras de `"python dados"`.

```python
documentos = {
    1: "Python para análise de dados",
    2: "Estruturas de dados",
    3: "Introdução ao Python",
    4: "Dados e gráficos em Python",
}
```

:::solucao
```python
documentos = {
    1: "Python para análise de dados",
    2: "Estruturas de dados",
    3: "Introdução ao Python",
    4: "Dados e gráficos em Python",
}

palavras_por_doc = {n: set(texto.lower().split()) for n, texto in documentos.items()}
vocabulario = {palavra for palavras in palavras_por_doc.values() for palavra in palavras}
indice = {
    palavra: {n for n, palavras in palavras_por_doc.items() if palavra in palavras}
    for palavra in vocabulario
}

encontrados = set(documentos)
for termo in "python dados".split():
    encontrados &= indice.get(termo, set())
print(sorted(encontrados))
```

```saida
[1, 4]
```

`encontrados` começa com todos os documentos e é reduzido a cada termo pela interseção. Um termo desconhecido resulta em conjunto vazio, e a busca não encontra nada, como deve ser. A pesquisa desta documentação trabalha com uma ideia parecida.
:::
:::

## Conteúdos relacionados {#relacionados}

- [List comprehension](10-list-comprehension.html)
- [Dicionários](07-dicionarios.html) e [Conjuntos](06-conjuntos.html)
- Documentação oficial: [exibições de dicionário](https://docs.python.org/pt-br/3/reference/expressions.html#dictionary-displays) e [exibições de conjunto](https://docs.python.org/pt-br/3/reference/expressions.html#set-displays)

=== modulos/03-estruturas-de-dados/12-estruturas-aninhadas.html | Estruturas aninhadas | Coleções dentro de coleções: tabelas, tabuleiros e dados com vários níveis.
## O que é {#o-que-e}

Uma estrutura é **aninhada** quando seus itens também são coleções. Como listas e dicionários aceitam qualquer valor, é possível combiná-los em quantos níveis for preciso.

```python
vendas = [
    [12, 15, 9, 20],
    [8, 11, 14, 10],
    [17, 13, 16, 19],
]
print(vendas[1])
print(vendas[1][2])
```

```saida
[8, 11, 14, 10]
14
```

## Por que existe {#por-que-existe}

Muitos dados têm mais de uma dimensão. Uma planilha tem linhas e colunas. Um cliente tem vários endereços, e cada endereço tem vários campos. Representá-los em uma lista simples exigiria decorar regras como "os itens de 4 a 7 são da segunda loja".

## Listas de listas: tabelas {#matrizes}

Uma lista de listas representa uma **matriz**. Aqui, cada linha é uma loja, e cada coluna, uma semana:

<figure class="diagrama"><svg viewBox="0 0 700 240" role="img" aria-label="Matriz de três linhas e quatro colunas, com a linha 1 e a célula da coluna 2 destacadas">
<text class="meio mono" x="190" y="24">[0]</text><text class="meio mono" x="280" y="24">[1]</text><text class="meio mono" x="370" y="24">[2]</text><text class="meio mono" x="460" y="24">[3]</text>
<text class="meio mono" x="110" y="66">[0]</text><text class="meio mono" x="110" y="118">[1]</text><text class="meio mono" x="110" y="170">[2]</text>
<rect class="d-caixa" x="145" y="36" width="90" height="48"/><rect class="d-caixa" x="235" y="36" width="90" height="48"/><rect class="d-caixa" x="325" y="36" width="90" height="48"/><rect class="d-caixa" x="415" y="36" width="90" height="48"/>
<rect class="d-azul" x="145" y="88" width="90" height="48"/><rect class="d-azul" x="235" y="88" width="90" height="48"/><rect class="d-aqui" x="325" y="88" width="90" height="48"/><rect class="d-azul" x="415" y="88" width="90" height="48"/>
<rect class="d-caixa" x="145" y="140" width="90" height="48"/><rect class="d-caixa" x="235" y="140" width="90" height="48"/><rect class="d-caixa" x="325" y="140" width="90" height="48"/><rect class="d-caixa" x="415" y="140" width="90" height="48"/>
<text class="meio mono" x="190" y="65">12</text><text class="meio mono" x="280" y="65">15</text><text class="meio mono" x="370" y="65">9</text><text class="meio mono" x="460" y="65">20</text><text class="meio mono" x="190" y="117">8</text><text class="meio mono" x="280" y="117">11</text><text class="meio mono" x="370" y="117">14</text><text class="meio mono" x="460" y="117">10</text><text class="meio mono" x="190" y="169">17</text><text class="meio mono" x="280" y="169">13</text><text class="meio mono" x="370" y="169">16</text><text class="meio mono" x="460" y="169">19</text>
<text class="peq" x="525" y="117">vendas[1] é a linha toda</text><text class="meio mono" x="325" y="222">vendas[1][2]  →  14</text>
</svg><figcaption>O primeiro índice escolhe a linha, que é uma lista. O segundo escolhe o item dentro dela.</figcaption></figure>

Não há uma notação especial: `vendas[1][2]` são duas indexações seguidas. `vendas[1]` devolve uma lista, e `[2]` age sobre ela.

### Percorrer {#percorrer}

```python
vendas = [[12, 15, 9, 20], [8, 11, 14, 10], [17, 13, 16, 19]]

for loja, semanas in enumerate(vendas, start=1):
    print(f"Loja {loja}: total {sum(semanas)}")

for coluna in range(4):
    total = sum(linha[coluna] for linha in vendas)
    print(f"Semana {coluna + 1}: total {total}")

print("Geral:", sum(sum(linha) for linha in vendas))
```

```saida
Loja 1: total 56
Loja 2: total 43
Loja 3: total 65
Semana 1: total 37
Semana 2: total 39
Semana 3: total 39
Semana 4: total 49
Geral: 164
```

Linhas são fáceis: cada uma já é uma lista. Colunas não existem como objeto. É preciso visitar cada linha e pegar a mesma posição.

### Trocar linhas por colunas {#transpor}

```python
vendas = [[12, 15, 9], [8, 11, 14]]
colunas = [list(coluna) for coluna in zip(*vendas)]
print(colunas)
```

```saida
[[12, 8], [15, 11], [9, 14]]
```

O `*` entrega cada linha a `zip` como um argumento separado, como em `zip(vendas[0], vendas[1])`. O `zip` então une os primeiros itens, os segundos e assim por diante. O módulo 4 explica o [asterisco em chamadas de função](/modulos/04-funcoes/06-args-e-kwargs.html#espalhar).

## A armadilha da multiplicação {#armadilha}

Para criar um tabuleiro vazio, a multiplicação parece a solução óbvia:

:::rastreador

```python
linha = ["-"] * 3
errado = [linha] * 2
errado[0][0] = "X"
certo = []
for _ in range(2):
    certo.append(["-"] * 3)
certo[0][0] = "X"
print(errado)
print(certo)
```

```passos
Uma linha com três traços. Até aqui, nenhum problema.
Parece criar duas linhas, mas repete a mesma lista duas vezes.
A alteração aparece nas duas linhas de errado, porque só existe uma lista. A variável linha também mudou.
Agora, uma linha por vez, a partir de uma lista vazia.
Primeira volta.
["-"] * 3 é executado e cria uma lista.
Segunda volta.
["-"] * 3 é executado de novo e cria outra lista, independente da primeira.
O laço termina.
Só a primeira linha é alterada.
O tabuleiro errado tem X nas duas linhas.
O certo tem X em uma só.
```

:::

O laço cabe em uma comprehension, e esta é a forma a memorizar: `[[valor] * colunas for _ in range(linhas)]`. A explicação completa está em [Referências de objetos](15-referencias.html).

## Dicionários dentro de dicionários {#dicts}

Quando cada item tem um nome, e não uma posição, dicionários aninhados são mais claros:

```python
servidores = {
    "web": {"ip": "10.0.0.5", "portas": [80, 443]},
    "banco": {"ip": "10.0.0.9", "portas": [5432]},
}

print(servidores["web"]["portas"][1])
servidores["banco"]["ativo"] = True
servidores["cache"] = {"ip": "10.0.0.7", "portas": []}

for nome, dados in servidores.items():
    print(f"{nome}: {dados['ip']}, {len(dados['portas'])} porta(s)")
```

```saida
443
web: 10.0.0.5, 2 porta(s)
banco: 10.0.0.9, 1 porta(s)
cache: 10.0.0.7, 0 porta(s)
```

Leia da esquerda para a direita, uma etapa por vez: `servidores["web"]` é um dicionário, `["portas"]` é uma lista, e `[1]` é o segundo item dela.

### Acesso seguro em vários níveis {#acesso-seguro}

Se qualquer nível puder faltar, encadeie `get` com um padrão do **mesmo tipo** que o nível seguinte espera:

```python
resposta = {"usuario": {"nome": "Lia"}}

cidade = resposta.get("usuario", {}).get("endereco", {}).get("cidade", "não informada")
print(cidade)
```

```saida
não informada
```

Cada `{}` permite que o próximo `get` funcione, mesmo sem dados. Ainda assim há um limite: se `"endereco"` existir com o valor `None`, o erro volta. Dados externos exigem [validação](/modulos/02-fundamentos/23-validacao.html).

## Exibir de forma legível {#exibir}

`print` mostra tudo em uma linha. Para inspecionar dados com vários níveis, use `pprint`, da biblioteca padrão:

```python
from pprint import pprint

pedido = {
    "numero": 1041,
    "cliente": {"nome": "Lia", "cidade": "Natal"},
    "itens": [("caneta", 10), ("caderno", 2)],
}
pprint(pedido, sort_dicts=False, width=50)
```

```saida
{'numero': 1041,
 'cliente': {'nome': 'Lia', 'cidade': 'Natal'},
 'itens': [('caneta', 10), ('caderno', 2)]}
```

## Exemplo prático: reserva de assentos {#exemplo-pratico}

```python arquivo="cinema.py" entrada="B3|b3|Z9|A1|fim"
FILEIRAS = "ABC"
POLTRONAS = 5
LIVRE, OCUPADO = ".", "X"

sala = {letra: [LIVRE] * POLTRONAS for letra in FILEIRAS}
sala["A"][0] = OCUPADO

while True:
    pedido = input("Assento (ex.: B3) ou fim: ").strip().upper()
    if pedido == "FIM":
        break

    fileira, numero = pedido[:1], pedido[1:]
    if fileira not in sala or not numero.isdecimal() or not 1 <= int(numero) <= POLTRONAS:
        print("Assento inexistente")
        continue

    posicao = int(numero) - 1
    if sala[fileira][posicao] == OCUPADO:
        print("Já está ocupado")
        continue
    sala[fileira][posicao] = OCUPADO
    print("Reservado")

for letra, poltronas in sala.items():
    print(letra, " ".join(poltronas))
livres = sum(poltronas.count(LIVRE) for poltronas in sala.values())
print("Livres:", livres)
```

```saida
Assento (ex.: B3) ou fim: B3
Reservado
Assento (ex.: B3) ou fim: b3
Já está ocupado
Assento (ex.: B3) ou fim: Z9
Assento inexistente
Assento (ex.: B3) ou fim: A1
Já está ocupado
Assento (ex.: B3) ou fim: fim
A X . . . .
B . . X . .
C . . . . .
Livres: 13
```

**Análise.**

- **Dicionário de listas.** A fileira é uma letra, então serve de chave. A poltrona é um número em sequência, então serve de posição.
- A comprehension cria uma lista para cada fileira. `[LIVRE] * POLTRONAS` é seguro porque contém textos, que são imutáveis.
- `pedido[:1]` não falha quando o texto está vazio, ao contrário de `pedido[0]`.
- As pessoas contam a partir de 1, e o Python, de 0. A conversão é feita em um lugar só.

## Erros comuns {#erros-comuns}

**Inverter linha e coluna.** Em uma matriz quadrada, não há erro, só resultados errados. Dê nomes: `tabela[linha][coluna]`.

**Escrever `vendas[1, 2]`.** Gera `TypeError`, porque o índice seria uma tupla. A biblioteca NumPy aceita essa notação, e as listas do Python não.

**Supor que todas as linhas têm o mesmo tamanho.** Nada garante isso. `zip(*linhas, strict=True)` denuncia a diferença.

## Boas práticas {#boas-praticas}

- Até três níveis costuma ser legível. Além disso, guarde partes em variáveis com nome: `portas = servidores["web"]["portas"]`.
- Quando a estrutura representa uma entidade do problema, com regras próprias, ela pede uma [classe](/modulos/05-poo/02-procedural-e-oo.html) (módulo 5).
- Para cálculos numéricos com matrizes grandes, use NumPy.

## Exercícios {#exercicios}

:::exercicio basico Boletim
Em `{"Ana": [8, 9, 7], "Rui": [5, 6, 4]}`, mostre a média de cada aluno e o nome de quem tem a maior nota individual.

:::solucao
```python
boletim = {"Ana": [8, 9, 7], "Rui": [5, 6, 4]}

for aluno, notas in boletim.items():
    print(f"{aluno}: {sum(notas) / len(notas):.1f}")

maiores = {aluno: max(notas) for aluno, notas in boletim.items()}
print("Maior nota:", max(maiores, key=maiores.get))
```

```saida
Ana: 8.0
Rui: 5.0
Maior nota: Ana
```
:::
:::

:::exercicio intermediario Diagonais
Em uma matriz quadrada, some a diagonal principal (do canto superior esquerdo ao inferior direito) e a secundária. Teste com `[[2, 7, 6], [9, 5, 1], [4, 3, 8]]`, um quadrado mágico, em que linhas, colunas e diagonais têm a mesma soma. Verifique essa propriedade.

:::solucao
```python
m = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
n = len(m)

principal = sum(m[i][i] for i in range(n))
secundaria = sum(m[i][n - 1 - i] for i in range(n))
linhas = [sum(linha) for linha in m]
colunas = [sum(coluna) for coluna in zip(*m)]

somas = {principal, secundaria, *linhas, *colunas}
print(principal, secundaria, linhas, colunas)
print("Quadrado mágico:", len(somas) == 1)
```

```saida
15 15 [15, 15, 15] [15, 15, 15]
Quadrado mágico: True
```

Colocar todas as somas em um conjunto reduz oito comparações a uma pergunta: sobrou só um valor?
:::
:::

:::exercicio desafiador Campo minado
Dado um mapa em que `*` é uma mina e `.` é vazio, troque cada vazio pela quantidade de minas nas até 8 casas vizinhas.

```texto
*..
..*
...
```

:::solucao
```python
mapa = ["*..", "..*", "..."]
altura, largura = len(mapa), len(mapa[0])

resultado = []
for l in range(altura):
    linha = ""
    for c in range(largura):
        if mapa[l][c] == "*":
            linha += "*"
            continue
        minas = 0
        for vl in range(max(0, l - 1), min(altura, l + 2)):
            for vc in range(max(0, c - 1), min(largura, c + 2)):
                if mapa[vl][vc] == "*":
                    minas += 1
        linha += str(minas)
    resultado.append(linha)

print("\n".join(resultado))
```

```saida
*21
12*
011
```

`max(0, ...)` e `min(altura, ...)` limitam a vizinhança às bordas. Sem o `max`, o índice -1 não daria erro: ele apontaria para o **outro lado** do mapa, um defeito difícil de notar. A própria casa é visitada, mas como não é mina, não altera a contagem.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Estruturas aninhadas de decisão e repetição](/modulos/02-fundamentos/21-aninhadas.html)
- [Listas de dicionários e dicionários com listas](13-listas-de-dicionarios.html)
- [Referências de objetos](15-referencias.html)
- Documentação oficial: [compreensões de lista aninhadas](https://docs.python.org/pt-br/3/tutorial/datastructures.html#nested-list-comprehensions) e [`pprint`](https://docs.python.org/pt-br/3/library/pprint.html)

=== modulos/03-estruturas-de-dados/13-listas-de-dicionarios.html | Listas de dicionários e dicionários com listas | As duas combinações que mais aparecem em programas reais: a tabela de registros e o agrupamento.
## O que é {#o-que-e}

- **Lista de dicionários:** vários registros do mesmo tipo. Cada dicionário é um registro, e as chaves são os campos.
- **Dicionário com listas:** vários itens reunidos sob cada chave.

```python
alunos = [
    {"nome": "Ana", "turma": "A", "nota": 8.5},
    {"nome": "Rui", "turma": "B", "nota": 6.0},
    {"nome": "Lia", "turma": "A", "nota": 9.0},
]
por_turma = {"A": ["Ana", "Lia"], "B": ["Rui"]}

print(alunos[2]["nota"])
print(por_turma["A"][0])
```

```saida
9.0
Ana
```

## Por que existe {#por-que-existe}

A lista de dicionários é a representação, em memória, de uma **tabela**. As mesmas informações acima, em uma planilha ou em um banco de dados, seriam:

| nome | turma | nota |
|---|---|---|
| Ana | A | 8.5 |
| Rui | B | 6.0 |
| Lia | A | 9.0 |

É também o formato em que a maioria dos sites e aplicativos troca informações, o **JSON**. Quem domina esta estrutura já sabe trabalhar com arquivos ([módulo 6](/modulos/06-strings-datas-arquivos/11-json.html)), bancos de dados (módulo 10) e APIs (módulo 14): muda a origem dos dados, e o tratamento é o mesmo.

## As operações de um cadastro {#operacoes}

Quase todo sistema faz quatro coisas com seus registros: criar, consultar, alterar e excluir. Em inglês, a sigla é **CRUD** (*create, read, update, delete*).

### Criar {#criar}

```python
tarefas = []
tarefas.append({"id": 1, "titulo": "Estudar", "feita": False})
tarefas.append({"id": 2, "titulo": "Treinar", "feita": False})

proximo_id = max((t["id"] for t in tarefas), default=0) + 1
tarefas.append({"id": proximo_id, "titulo": "Ler", "feita": False})
print(len(tarefas), tarefas[-1])
```

```saida
3 {'id': 3, 'titulo': 'Ler', 'feita': False}
```

`default=0` faz `max` funcionar também com a lista vazia. Usar `len(tarefas) + 1` como identificador parece equivalente, mas repete números depois de uma exclusão.

### Consultar {#consultar}

Para encontrar **um** registro, percorra e pare no primeiro:

```python
tarefas = [
    {"id": 1, "titulo": "Estudar", "feita": True},
    {"id": 2, "titulo": "Treinar", "feita": False},
    {"id": 3, "titulo": "Ler", "feita": False},
]

encontrada = None
for tarefa in tarefas:
    if tarefa["id"] == 2:
        encontrada = tarefa
        break
print(encontrada)

# Vários registros: um filtro
pendentes = [t["titulo"] for t in tarefas if not t["feita"]]
print(pendentes)
```

```saida
{'id': 2, 'titulo': 'Treinar', 'feita': False}
['Treinar', 'Ler']
```

Existe uma forma compacta para o primeiro caso, que você verá em código alheio: `next((t for t in tarefas if t["id"] == 2), None)`. Ela pega o primeiro item produzido, ou `None` se não houver nenhum.

### Alterar e excluir {#alterar}

```python
tarefas = [
    {"id": 1, "titulo": "Estudar", "feita": False},
    {"id": 2, "titulo": "Treinar", "feita": False},
]

for tarefa in tarefas:
    if tarefa["id"] == 1:
        tarefa["feita"] = True

tarefas = [t for t in tarefas if t["id"] != 2]
print(tarefas)
```

```saida
[{'id': 1, 'titulo': 'Estudar', 'feita': True}]
```

Aqui alterar dentro do laço **funciona**, ao contrário do que acontece com [números](09-percorrer-estruturas.html#trocar). `tarefa` se refere ao próprio dicionário que está na lista, e `tarefa["feita"] = True` modifica esse dicionário. O que não funciona é `tarefa = {...}`, que só troca o nome de alvo.

## Ordenar registros {#ordenar}

Dicionários não podem ser comparados com `<`, então é preciso informar o campo. A função `itemgetter`, do módulo `operator`, faz isso:

```python
from operator import itemgetter

alunos = [
    {"nome": "Rui", "turma": "B", "nota": 6.0},
    {"nome": "Lia", "turma": "A", "nota": 9.0},
    {"nome": "Ana", "turma": "A", "nota": 8.5},
]

for aluno in sorted(alunos, key=itemgetter("nota"), reverse=True):
    print(aluno["nome"], aluno["nota"])

print([a["nome"] for a in sorted(alunos, key=itemgetter("turma", "nome"))])
print("Melhor:", max(alunos, key=itemgetter("nota"))["nome"])
```

```saida
Lia 9.0
Ana 8.5
Rui 6.0
['Ana', 'Lia', 'Rui']
Melhor: Lia
```

`itemgetter("turma", "nome")` ordena por turma e desempata pelo nome. Você também verá `key=lambda a: a["nota"]`, que ordena só pela nota e é explicado no [módulo 4](/modulos/04-funcoes/09-lambda.html).

## De uma combinação para a outra {#converter}

| Pergunta que será feita | Estrutura | Como montar |
|---|---|---|
| Quais são todos os registros? | Lista de dicionários | A origem |
| Qual é o registro de código 102? | Dicionário por código | `{r["id"]: r for r in registros}` |
| Quem está na turma A? | Dicionário com listas | Laço com `setdefault` |

```python
alunos = [
    {"nome": "Ana", "turma": "A", "nota": 8.5},
    {"nome": "Rui", "turma": "B", "nota": 6.0},
    {"nome": "Lia", "turma": "A", "nota": 9.0},
]

por_turma = {}
for aluno in alunos:
    por_turma.setdefault(aluno["turma"], []).append(aluno)

for turma, membros in por_turma.items():
    media = sum(a["nota"] for a in membros) / len(membros)
    print(f"Turma {turma}: {len(membros)} aluno(s), média {media:.2f}")
```

```saida
Turma A: 2 aluno(s), média 8.75
Turma B: 1 aluno(s), média 6.00
```

Os dicionários agrupados são **os mesmos** da lista original, e não cópias. Alterar uma nota em `por_turma` altera também em `alunos`. Em geral é o que se quer, desde que se saiba disso.

## Exemplo prático: pedidos de um restaurante {#exemplo-pratico}

```python arquivo="restaurante.py"
from operator import itemgetter

pedidos = [
    {"mesa": 4, "itens": ["suco", "massa"], "total": 58.0, "pago": True},
    {"mesa": 2, "itens": ["água", "salada", "suco"], "total": 41.5, "pago": False},
    {"mesa": 4, "itens": ["café"], "total": 6.0, "pago": False},
    {"mesa": 7, "itens": ["massa", "suco"], "total": 58.0, "pago": True},
]

# 1. Quanto cada mesa ainda deve
devido = {}
for pedido in pedidos:
    if not pedido["pago"]:
        devido[pedido["mesa"]] = devido.get(pedido["mesa"], 0) + pedido["total"]
print("Em aberto:", devido)

# 2. Itens mais pedidos
contagem = {}
for pedido in pedidos:
    for item in pedido["itens"]:
        contagem[item] = contagem.get(item, 0) + 1

ranking = [{"item": i, "vezes": v} for i, v in contagem.items()]
for linha in sorted(ranking, key=itemgetter("vezes"), reverse=True)[:2]:
    print(f"{linha['item']}: {linha['vezes']}")

# 3. Fechar a mesa 4
for pedido in pedidos:
    if pedido["mesa"] == 4:
        pedido["pago"] = True

print("Todos pagos?", all(p["pago"] for p in pedidos))
print("Mesas pendentes:", sorted({p["mesa"] for p in pedidos if not p["pago"]}))
```

```saida
Em aberto: {2: 41.5, 4: 6.0}
suco: 3
massa: 2
Todos pagos? False
Mesas pendentes: [2]
```

**Análise.**

- Cada pedido contém uma lista. Contar itens exige dois laços, um para os pedidos e outro para os itens de cada um.
- O mesmo conjunto de dados responde a perguntas diferentes, cada uma com um resultado intermediário próprio: um dicionário de somas, um de contagens, uma lista ordenada, um conjunto.
- Todos os registros têm as mesmas chaves, e por isso o código não precisa de `get` para ler os campos.

## Exibir como JSON {#json}

O módulo `json` converte essas estruturas para o texto usado na internet:

```python
import json

aluno = {"nome": "João", "notas": [8.5, 9.0], "ativo": True, "apelido": None}
print(json.dumps(aluno, ensure_ascii=False))
```

```saida
{"nome": "João", "notas": [8.5, 9.0], "ativo": true, "apelido": null}
```

Quase igual ao Python: `True` vira `true`, e `None` vira `null`. O [módulo 6](/modulos/06-strings-datas-arquivos/11-json.html) trata do assunto por completo.

## Erros comuns {#erros-comuns}

**Reutilizar o mesmo dicionário em um laço.** Criá-lo fora e alterá-lo dentro faz todos os itens da lista serem o mesmo objeto:

```python
registro = {}
lista = []
for nome in ["Ana", "Rui"]:
    registro["nome"] = nome
    lista.append(registro)
print(lista)
```

```saida
[{'nome': 'Rui'}, {'nome': 'Rui'}]
```

Crie o dicionário **dentro** do laço: `lista.append({"nome": nome})`.

**Campos com nomes diferentes.** Um registro com `"preco"` e outro com `"valor"` causam `KeyError` no meio do processamento.

**Ordenar sem `key`.** Gera `TypeError: '<' not supported between instances of 'dict' and 'dict'`.

## Boas práticas {#boas-praticas}

- Todos os registros devem ter as mesmas chaves. Use `None` para o que não se aplica.
- Se o programa busca pelo mesmo campo repetidamente, crie um dicionário por esse campo uma vez, em vez de percorrer a lista a cada busca.
- Guarde os dados em uma forma só, a principal, e derive as outras quando precisar. Duas cópias do mesmo dado acabam divergindo.

## Exercícios {#exercicios}

:::exercicio basico Filmes
Na lista abaixo, mostre os títulos com nota a partir de 8 e a duração média, em minutos, de todos.

```python
filmes = [
    {"titulo": "Horizonte", "minutos": 110, "nota": 8.2},
    {"titulo": "Maré Baixa", "minutos": 95, "nota": 7.1},
    {"titulo": "O Farol Azul", "minutos": 125, "nota": 8.9},
]
```

:::solucao
```python
filmes = [
    {"titulo": "Horizonte", "minutos": 110, "nota": 8.2},
    {"titulo": "Maré Baixa", "minutos": 95, "nota": 7.1},
    {"titulo": "O Farol Azul", "minutos": 125, "nota": 8.9},
]

print([f["titulo"] for f in filmes if f["nota"] >= 8])
print("Duração média:", sum(f["minutos"] for f in filmes) / len(filmes))
```

```saida
['Horizonte', 'O Farol Azul']
Duração média: 110.0
```
:::
:::

:::exercicio intermediario Juntar duas tabelas
Há uma lista de pedidos com o código do cliente e um cadastro de clientes. Mostre cada pedido com o **nome** do cliente. Um dos códigos não existe.

```python
clientes = [{"id": 1, "nome": "Ana"}, {"id": 2, "nome": "Rui"}]
pedidos = [
    {"numero": 10, "cliente_id": 2, "total": 80.0},
    {"numero": 11, "cliente_id": 9, "total": 15.0},
    {"numero": 12, "cliente_id": 1, "total": 42.0},
]
```

:::solucao
```python
clientes = [{"id": 1, "nome": "Ana"}, {"id": 2, "nome": "Rui"}]
pedidos = [
    {"numero": 10, "cliente_id": 2, "total": 80.0},
    {"numero": 11, "cliente_id": 9, "total": 15.0},
    {"numero": 12, "cliente_id": 1, "total": 42.0},
]

nomes = {cliente["id"]: cliente["nome"] for cliente in clientes}
for pedido in pedidos:
    nome = nomes.get(pedido["cliente_id"], "cliente desconhecido")
    print(f"Pedido {pedido['numero']}: {nome}, R$ {pedido['total']:.2f}")
```

```saida
Pedido 10: Rui, R$ 80.00
Pedido 11: cliente desconhecido, R$ 15.00
Pedido 12: Ana, R$ 42.00
```

É o que um banco de dados faz com `JOIN`. Sem o dicionário `nomes`, seria preciso percorrer todos os clientes para cada pedido.
:::
:::

:::exercicio desafiador Extrato por mês
A partir dos lançamentos, monte um resumo por mês com entradas, saídas e saldo do mês, e mostre também o saldo acumulado, em ordem cronológica.

```python
lancamentos = [
    {"data": "2026-02-03", "valor": -350.0},
    {"data": "2026-01-05", "valor": 3000.0},
    {"data": "2026-01-20", "valor": -1200.0},
    {"data": "2026-02-05", "valor": 3000.0},
    {"data": "2026-02-18", "valor": -2900.0},
]
```

:::solucao
```python
lancamentos = [
    {"data": "2026-02-03", "valor": -350.0},
    {"data": "2026-01-05", "valor": 3000.0},
    {"data": "2026-01-20", "valor": -1200.0},
    {"data": "2026-02-05", "valor": 3000.0},
    {"data": "2026-02-18", "valor": -2900.0},
]

resumo = {}
for lancamento in lancamentos:
    mes = lancamento["data"][:7]
    dados = resumo.setdefault(mes, {"entradas": 0, "saidas": 0})
    if lancamento["valor"] >= 0:
        dados["entradas"] += lancamento["valor"]
    else:
        dados["saidas"] -= lancamento["valor"]

acumulado = 0
for mes in sorted(resumo):
    dados = resumo[mes]
    saldo = dados["entradas"] - dados["saidas"]
    acumulado += saldo
    print(
        f"{mes}: +{dados['entradas']:.2f} -{dados['saidas']:.2f} "
        f"= {saldo:.2f} (acumulado {acumulado:.2f})"
    )
```

```saida
2026-01: +3000.00 -1200.00 = 1800.00 (acumulado 1800.00)
2026-02: +3000.00 -3250.00 = -250.00 (acumulado 1550.00)
```

Datas no formato `ano-mês-dia` têm uma vantagem: a ordem alfabética coincide com a cronológica, e os 7 primeiros caracteres identificam o mês. Com `dia/mês/ano`, nada disso funcionaria. O acumulado precisa ser calculado depois da ordenação, porque depende da sequência.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Métodos de dicionários](08-metodos-de-dicionarios.html#padroes)
- [Estruturas aninhadas](12-estruturas-aninhadas.html)
- [Projeto 2: Cadastro de usuários](/modulos/04-funcoes/15-projeto-cadastro.html), no módulo 4
- Documentação oficial: [`operator.itemgetter`](https://docs.python.org/pt-br/3/library/operator.html#operator.itemgetter) e [`json`](https://docs.python.org/pt-br/3/library/json.html)

=== modulos/03-estruturas-de-dados/14-mutabilidade.html | Mutabilidade e imutabilidade | Alguns valores podem mudar por dentro. Outros, nunca. Saber qual é qual evita uma família inteira de defeitos.
## O que é {#o-que-e}

Um objeto é **mutável** quando seu conteúdo pode ser alterado depois de criado, e **imutável** quando não pode.

| Imutáveis | Mutáveis |
|---|---|
| `int`, `float`, `bool`, `None` | `list` |
| `str` | `dict` |
| `tuple` | `set` |
| `frozenset`, `frozendict`, `range` | A maioria dos objetos criados com [classes](/modulos/05-poo/03-classes-e-objetos.html) (módulo 5) |

```python
nomes = ["Ana", "Rui"]
nomes[0] = "Bia"
print(nomes)

texto = "Ana"
maiusculo = texto.upper()
print(texto, maiusculo)
```

```saida
['Bia', 'Rui']
Ana ANA
```

A lista mudou. A string, não: `upper` devolveu **outra** string.

## Por que existe {#por-que-existe}

Cada comportamento tem uma vantagem:

- **Imutável é previsível.** Pode ser compartilhado entre partes do programa sem que uma estrague o dado da outra. Pode ser chave de dicionário, porque seu [hash](07-dicionarios.html#como-funciona) nunca muda.
- **Mutável é econômico.** Acrescentar um item a uma lista de um milhão não exige copiar o milhão.

## Trocar o alvo ou alterar o objeto? {#trocar-ou-alterar}

Há duas operações que se parecem e são completamente diferentes:

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="À esquerda, o nome passa a apontar para outro número; à direita, a mesma lista ganha um item">
<text class="forte" x="10" y="22">Reatribuir: n = n + 1</text>
<rect class="d-azul" x="10" y="88" width="70" height="42" rx="6"/><text class="meio mono" x="45" y="114">n</text>
<rect class="d-caixa" x="210" y="50" width="80" height="42" rx="21"/><text class="meio mono" x="250" y="76">5</text><rect class="d-aqui" x="210" y="130" width="80" height="42" rx="21"/><text class="meio mono" x="250" y="156">6</text>
<path class="d-guia" fill="none" stroke-dasharray="5 4" d="M80 102L208 74"/><path class="d-seta" d="M80 116L207 148"/><text class="meio peq" x="140" y="74">antes</text><text class="meio peq" x="134" y="156">depois</text>
<text class="peq" x="10" y="212">Outro objeto. O 5 não mudou.</text>
<path class="d-guia" d="M345 10V222"/>
<text class="forte" x="380" y="22">Alterar: v.append(3)</text>
<rect class="d-azul" x="380" y="88" width="70" height="42" rx="6"/><text class="meio mono" x="415" y="114">v</text><path class="d-seta" d="M450 109H507"/>
<rect class="d-caixa" x="510" y="88" width="55" height="42"/><rect class="d-caixa" x="565" y="88" width="55" height="42"/><rect class="d-aqui" x="620" y="88" width="55" height="42"/><text class="meio mono" x="537" y="114">1</text><text class="meio mono" x="592" y="114">2</text><text class="meio mono" x="647" y="114">3</text>
<text class="peq" x="380" y="212">O mesmo objeto, com um item a mais.</text>
</svg><figcaption>Reatribuir muda para onde o nome aponta. Alterar muda o objeto, e todos que apontam para ele percebem.</figcaption></figure>

A função `id` devolve um número que identifica o objeto enquanto ele existe. Com ela, dá para comprovar a diferença:

```python
n = 5
identidade = id(n)
n = n + 1
print("Mesmo objeto?", id(n) == identidade)

v = [1, 2]
identidade = id(v)
v.append(3)
print("Mesmo objeto?", id(v) == identidade)
```

```saida
Mesmo objeto? False
Mesmo objeto? True
```

Então uma **variável** que guarda um texto pode mudar? Pode: `texto = "outro"` é sempre permitido. O que não muda é o **objeto** texto. A imutabilidade é do valor, e não do nome.

## O caso do += {#mais-igual}

O operador `+=` se comporta de duas formas, conforme o tipo:

```python
a = (1, 2)
copia_a = a
a += (3,)
print(a, copia_a)

b = [1, 2]
copia_b = b
b += [3]
print(b, copia_b)

c = [1, 2]
copia_c = c
c = c + [3]
print(c, copia_c)
```

```saida
(1, 2, 3) (1, 2)
[1, 2, 3] [1, 2, 3]
[1, 2, 3] [1, 2]
```

- Com a tupla, imutável, `+=` cria outra e reatribui o nome.
- Com a lista, `+=` **altera o objeto**, como `extend`. O outro nome vê a mudança.
- `c = c + [3]` cria uma lista nova, mesmo com listas. As duas escritas não são equivalentes.

## Imutável que contém mutável {#contem}

A imutabilidade é rasa: garante que a tupla continuará com os **mesmos objetos**, e não que esses objetos nunca mudem.

```python
configuracao = ("produção", ["log", "cache"])
configuracao[1].append("métricas")
print(configuracao)

try:
    print(hash(configuracao))
except TypeError as erro:
    print("Erro:", erro)
```

```saida
('produção', ['log', 'cache', 'métricas'])
Erro: unhashable type: 'list'
```

Uma tupla que contém uma lista não pode ser chave de dicionário, porque seu conteúdo pode variar. Para ser *hashable*, a tupla precisa ser imutável até o último nível.

## Textos e desempenho {#textos}

Como strings são imutáveis, cada `+=` em um texto cria outro texto. Para montar textos grandes a partir de muitas partes, junte as partes em uma lista e una no final:

```python
partes = []
for n in range(1, 6):
    partes.append(f"item {n}")
print(", ".join(partes))
```

```saida
item 1, item 2, item 3, item 4, item 5
```

`join` calcula o tamanho final e monta o texto uma vez só. Para meia dúzia de partes, `+=` é aceitável.

## Exemplo prático: proteger as tarifas {#exemplo-pratico}

Um programa calcula fretes e, em um ponto, precisa simular um aumento. A primeira versão estraga a tabela original:

```python arquivo="frete.py"
TARIFAS = {"sul": 12.0, "norte": 25.0}

# Versão com defeito: "simulacao" é a própria tabela
simulacao = TARIFAS
for regiao in simulacao:
    simulacao[regiao] *= 2
print("Tabela oficial:", TARIFAS)

# Versão correta: a simulação é um dicionário novo
TARIFAS = {"sul": 12.0, "norte": 25.0}
simulacao = {regiao: valor * 2 for regiao, valor in TARIFAS.items()}
print("Tabela oficial:", TARIFAS)
print("Simulação:", simulacao)
```

```saida
Tabela oficial: {'sul': 24.0, 'norte': 50.0}
Tabela oficial: {'sul': 12.0, 'norte': 25.0}
Simulação: {'sul': 24.0, 'norte': 50.0}
```

**Análise.** O nome em maiúsculas [pede](/modulos/02-fundamentos/03-constantes-e-nomes.html) para ninguém alterar, mas não impede. Com um dicionário, a convenção protege só a reatribuição, e nem isso à força. A versão correta segue uma regra simples: **para obter dados modificados, produza dados novos**. As comprehensions fazem isso naturalmente.

### Um dicionário que não muda: frozendict {#frozendict}

O Python 3.15 trouxe o `frozendict`, a versão imutável do dicionário. Com ele, a tabela fica protegida de verdade:

```python erro="TypeError"
TARIFAS = frozendict({"sul": 12.0, "norte": 25.0})
print(TARIFAS["sul"])
TARIFAS["sul"] = 24.0
```

A consulta funciona, e a tentativa de alterar gera `TypeError: 'frozendict' object does not support item assignment`. Se todos os valores também forem imutáveis, um `frozendict` pode ser chave de outro dicionário. A proteção é rasa, como a da tupla. Em versões anteriores à 3.15 ele não existe, então verifique a versão usada no projeto antes de adotá-lo.

## Qual preferir? {#qual-preferir}

| Use imutáveis quando | Use mutáveis quando |
|---|---|
| O dado não deve mudar: coordenadas, datas, configuração | A coleção cresce ou muda ao longo do programa |
| Será chave ou item de conjunto | Você constrói o resultado aos poucos |
| Será compartilhado entre várias partes | Uma única parte do programa cuida dela |

## Erros comuns {#erros-comuns}

**Ignorar o retorno em strings.** `nome.strip()` sozinho não faz nada. É preciso `nome = nome.strip()`.

**Guardar o retorno em listas.** `v = v.sort()` faz o oposto: perde a lista. A regra que resolve os dois casos: métodos de **imutáveis devolvem** o resultado, e métodos que **alteram mutáveis** devolvem `None` (`pop` é a exceção, pois devolve o item).

**Achar que a tupla protege tudo.** Só protege até o primeiro nível.

## Boas práticas {#boas-praticas}

- Prefira criar um dado novo a alterar um que veio de outro lugar.
- Constantes que são coleções ficam mais seguras em versões imutáveis: tupla no lugar de lista, `frozenset` no lugar de conjunto e, a partir do Python 3.15, `frozendict` no lugar de dicionário.
- Ao ler código, pergunte a cada linha: isto troca o alvo do nome ou altera o objeto?

## Exercícios {#exercicios}

:::exercicio basico Altera ou cria?
Diga se cada operação altera o objeto existente ou cria outro: (1) `v.append(1)`; (2) `s.replace("a", "b")`; (3) `v = v + [1]`; (4) `d["x"] = 1`; (5) `sorted(v)`; (6) `v.reverse()`; (7) `v[::-1]`.

:::solucao
Alteram: 1, 4 e 6. Criam outro: 2, 3, 5 e 7.
:::
:::

:::exercicio intermediario Preveja a saída
```python
x = [1, 2]
y = x
x = x + [3]
y.append(9)
print(x, y)
```

:::solucao
```python
x = [1, 2]
y = x
x = x + [3]
y.append(9)
print(x, y)
```

```saida
[1, 2, 3] [1, 2, 9]
```

`x + [3]` cria uma lista, e `x` passa a apontar para ela. `y` continua com a original, que recebe o 9. Com `x += [3]`, os dois mostrariam `[1, 2, 3, 9]`.
:::
:::

:::exercicio desafiador O carimbo duplo
Explique por que o código abaixo mostra um erro **e** altera a lista:

```python
registro = ("lote 7", [10])
try:
    registro[1] += [20]
except TypeError as erro:
    print("Erro:", erro)
print(registro)
```

:::solucao
```python
registro = ("lote 7", [10])
try:
    registro[1] += [20]
except TypeError as erro:
    print("Erro:", erro)
print(registro)
```

```saida
Erro: 'tuple' object does not support item assignment
('lote 7', [10, 20])
```

`registro[1] += [20]` são **duas** ações. Primeiro, a lista é alterada no lugar, o que é permitido. Depois, o resultado é atribuído a `registro[1]`, o que a tupla recusa. O erro acontece quando a alteração já foi feita. Com `registro[1].append(20)` só existe a primeira ação, e não há erro.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Referências de objetos](15-referencias.html), a continuação direta
- [Tuplas](05-tuplas.html#ate-que-ponto)
- [Variáveis](/modulos/02-fundamentos/02-variaveis.html#como-funciona)
- Documentação oficial: [objetos, valores e tipos](https://docs.python.org/pt-br/3/reference/datamodel.html#objects-values-and-types)

=== modulos/03-estruturas-de-dados/15-referencias.html | Referências de objetos | Nomes e coleções não contêm valores: apontam para eles. Dois nomes podem apontar para o mesmo objeto.
## O que é {#o-que-e}

Uma **referência** é a ligação entre um nome e um objeto na memória. No módulo 2, a comparação foi com [etiquetas](/modulos/02-fundamentos/02-variaveis.html#como-funciona): a variável não é uma caixa que contém o valor, e sim uma etiqueta presa a ele. Com objetos mutáveis, essa diferença passa a ter consequências.

```python
time_a = ["Ana", "Rui"]
time_b = time_a
time_b.append("Lia")
print(time_a)
```

```saida
['Ana', 'Rui', 'Lia']
```

Nada foi acrescentado a `time_a`, e mesmo assim ele mudou. Só existe **uma** lista, com duas etiquetas.

## Por que existe {#por-que-existe}

Se cada atribuição copiasse o valor, `b = a` com uma lista de um milhão de itens levaria tempo e dobraria a memória. Com referências, atribuir é sempre instantâneo, seja qual for o tamanho. Copiar passa a ser uma decisão explícita de quem programa.

## Como funciona {#como-funciona}

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Dois nomes apontam para a mesma lista, cujas posições apontam para outros objetos">
<text class="meio forte" x="60" y="22">nomes</text><text class="meio forte" x="320" y="22">a lista</text><text class="meio forte" x="600" y="22">os itens</text>
<rect class="d-azul" x="10" y="60" width="100" height="42" rx="6"/><text class="meio mono" x="60" y="86">time_a</text><rect class="d-azul" x="10" y="140" width="100" height="42" rx="6"/><text class="meio mono" x="60" y="166">time_b</text>
<rect class="d-aqui" x="270" y="46" width="100" height="50"/><rect class="d-aqui" x="270" y="96" width="100" height="50"/><rect class="d-aqui" x="270" y="146" width="100" height="50"/><text class="meio mono" x="320" y="76">[0]</text><text class="meio mono" x="320" y="126">[1]</text><text class="meio mono" x="320" y="176">[2]</text>
<path class="d-seta" d="M110 81L267 112"/><path class="d-seta" d="M110 161L267 130"/>
<path class="d-seta" d="M370 71H537"/><path class="d-seta" d="M370 121H537"/><path class="d-seta" d="M370 171H537"/>
<rect class="d-caixa" x="540" y="51" width="120" height="40" rx="20"/><rect class="d-caixa" x="540" y="101" width="120" height="40" rx="20"/><rect class="d-caixa" x="540" y="151" width="120" height="40" rx="20"/><text class="meio mono" x="600" y="76">"Ana"</text><text class="meio mono" x="600" y="126">"Rui"</text><text class="meio mono" x="600" y="176">"Lia"</text>
<text class="meio peq" x="350" y="224">Uma lista também não contém seus itens: cada posição é uma referência.</text>
</svg><figcaption>Alterar a lista por um nome é alterar a única lista que existe. O outro nome mostra o mesmo resultado.</figcaption></figure>

Três fatos resumem o modelo:

1. **Atribuir liga um nome a um objeto.** Nunca copia.
2. **Posições de listas, valores de dicionários e itens de tuplas também são referências.**
3. **Alterar um objeto é visível por todos os caminhos** que levam a ele.

Acompanhe a diferença entre alterar e reatribuir:

:::rastreador

```python
a = [1, 2]
b = a
b.append(3)
b = [9]
b.append(10)
print(a, b)
```

```passos
Uma lista é criada, e a aponta para ela.
b passa a apontar para a mesma lista. Nada foi copiado.
A lista ganha um item. Os dois nomes mostram a mudança.
Reatribuição: b passa a apontar para outra lista. a não é afetado.
Agora a alteração só aparece em b.
Duas listas independentes, a partir da linha 4.
```

:::

## Igualdade e identidade {#is}

Duas perguntas diferentes, dois operadores:

| Operador | Pergunta | Compara |
|---|---|---|
| `==` | Têm o mesmo valor? | O conteúdo |
| `is` | São o mesmo objeto? | A identidade |

```python
original = [1, 2, 3]
apelido = original
gemea = [1, 2, 3]

print(original == gemea, original is gemea)
print(original == apelido, original is apelido)
```

```saida
True False
True True
```

:::analogia Comparação: o livro
Dois exemplares do mesmo livro são **iguais**: têm as mesmas palavras. Mas não são **o mesmo** livro: uma anotação em um não aparece no outro. `==` compara as palavras. `is` pergunta se é o mesmo exemplar.
:::

### Quando usar is {#quando-is}

Praticamente só com `None`: `if resultado is None:`. Existe um único objeto `None` em todo o programa, e a comparação por identidade é exata.

:::atencao is com números e textos
Às vezes `a is b` é `True` para números pequenos ou textos curtos iguais, porque o Python reaproveita alguns objetos imutáveis para economizar memória. Isso é um detalhe interno, que varia entre versões e situações. Para comparar valores, use sempre `==`.
:::

## Referências dentro de coleções {#em-colecoes}

O fato 2 explica três armadilhas já vistas neste módulo. Em todas, um único objeto foi referenciado várias vezes:

| Código | Quantas listas existem | Correção |
|---|---|---|
| `[[0] * 3] * 2` | Uma linha, referenciada 2 vezes | `[[0] * 3 for _ in range(2)]` |
| `dict.fromkeys("AB", [])` | Uma, para as duas chaves | `{c: [] for c in "AB"}` |
| Mesmo dicionário em `append` dentro do laço | Um registro repetido | Criar o dicionário dentro do laço |

O teste com `is` confirma o diagnóstico:

```python
errado = [[0] * 3] * 2
certo = [[0] * 3 for _ in range(2)]
print(errado[0] is errado[1])
print(certo[0] is certo[1])
```

```saida
True
False
```

E por que `[0] * 3`, que também repete a referência, não causa problema? Porque `0` é imutável. `linha[0] = 5` não altera o zero: troca a referência daquela posição.

## Quando um objeto deixa de existir {#fim}

`del nome` remove a **etiqueta**, e não o objeto. Quando não resta nenhuma referência, o Python libera a memória automaticamente. Você não precisa se preocupar com isso no dia a dia, mas explica este resultado:

```python
a = [1, 2]
b = a
del a
print(b)
```

```saida
[1, 2]
```

## Exemplo prático: o carrinho compartilhado {#exemplo-pratico}

Um defeito real, difícil de encontrar para quem não conhece referências. Cada cliente deveria ter o próprio carrinho:

```python arquivo="carrinhos.py"
CARRINHO_VAZIO = {"itens": [], "total": 0}

carrinhos = {}
for cliente in ["Ana", "Rui"]:
    carrinhos[cliente] = CARRINHO_VAZIO

carrinhos["Ana"]["itens"].append("livro")
carrinhos["Ana"]["total"] = 45
print("Rui:", carrinhos["Rui"])
print("É o mesmo objeto?", carrinhos["Ana"] is carrinhos["Rui"])

# Correção: um dicionário novo a cada volta
carrinhos = {}
for cliente in ["Ana", "Rui"]:
    carrinhos[cliente] = {"itens": [], "total": 0}

carrinhos["Ana"]["itens"].append("livro")
print("Rui:", carrinhos["Rui"])
```

```saida
Rui: {'itens': ['livro'], 'total': 45}
É o mesmo objeto? True
Rui: {'itens': [], 'total': 0}
```

**Análise.**

- O sintoma típico é "alterei um, e o outro mudou sozinho". Ao ouvir essa frase, pense em referência compartilhada e confirme com `is`.
- Com um cliente só, o defeito não aparece. Por isso os testes devem ter sempre **pelo menos dois** registros.
- Usar `CARRINHO_VAZIO.copy()` parece resolver, mas não resolve: a lista interna continuaria compartilhada. O [próximo capítulo](16-copias.html) mostra por quê.

## Compartilhar pode ser útil {#util}

Nem toda referência compartilhada é um defeito. Um mesmo registro pode aparecer em vários índices, e uma alteração vale para todos:

```python
produto = {"nome": "Caneta", "preco": 2.5}
por_codigo = {"C1": produto}
promocoes = [produto]

produto["preco"] = 2.0
print(por_codigo["C1"]["preco"], promocoes[0]["preco"])
```

```saida
2.0 2.0
```

O problema nunca é compartilhar. É compartilhar **sem saber**.

## Erros comuns {#erros-comuns}

**Usar `=` para "guardar o valor antigo".** `antes = lista` não guarda nada. Depois das alterações, `antes` mostra a lista nova.

**Comparar com `is` em vez de `==`.** Pode funcionar nos testes e falhar com outros valores.

**Culpar a função.** Uma lista entregue a uma função é a mesma lista, e pode ser alterada lá dentro. O [módulo 4](/modulos/04-funcoes/02-def-e-parametros.html#referencias) mostra como projetar funções para evitar surpresas.

## Boas práticas {#boas-praticas}

- Crie objetos mutáveis no lugar onde serão usados, e não uma vez para todos.
- Se precisar manter o estado anterior, copie de forma explícita.
- Diante de um comportamento estranho, desenhe os nomes, os objetos e as setas no papel.

## Exercícios {#exercicios}

:::exercicio basico Quantas listas?
Quantos objetos lista existem ao final?

```python
a = []
b = a
c = []
d = [a, c, a]
```

:::solucao
Três: a de `a` (que também é `b`, `d[0]` e `d[2]`), a de `c` (que também é `d[1]`) e a própria `d`. Conte quantas vezes `[...]` foi executado, e não quantos nomes há.
:::
:::

:::exercicio intermediario Preveja e explique
```python
base = ["x"]
grade = [base, base, ["x"]]
grade[0].append("y")
grade[1] = ["z"]
print(grade, base)
```

:::solucao
```python
base = ["x"]
grade = [base, base, ["x"]]
grade[0].append("y")
grade[1] = ["z"]
print(grade, base)
```

```saida
[['x', 'y'], ['z'], ['x']] ['x', 'y']
```

A terceira linha **altera** a lista `base`, vista nas posições 0 e 1. A quarta **troca a referência** da posição 1 por outra lista e não afeta `base`. A posição 2 sempre foi outro objeto.
:::
:::

:::exercicio desafiador Histórico quebrado
O programa deveria guardar o estado do placar a cada rodada, mas mostra o mesmo placar três vezes. Encontre a causa e corrija.

```python
placar = {"azul": 0, "verde": 0}
historico = []
for vencedor in ["azul", "verde", "azul"]:
    placar[vencedor] += 1
    historico.append(placar)
print(historico)
```

:::solucao
`historico` recebe três referências ao **mesmo** dicionário, que termina com 2 a 1. É preciso guardar uma cópia do momento:

```python
placar = {"azul": 0, "verde": 0}
historico = []
for vencedor in ["azul", "verde", "azul"]:
    placar[vencedor] += 1
    historico.append(placar.copy())
print(historico)
```

```saida
[{'azul': 1, 'verde': 0}, {'azul': 1, 'verde': 1}, {'azul': 2, 'verde': 1}]
```

Os valores são números, imutáveis, então a cópia rasa é suficiente.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Mutabilidade e imutabilidade](14-mutabilidade.html)
- [Cópias rasas e profundas](16-copias.html)
- Documentação oficial: [por que alterar a lista "y" também altera a lista "x"?](https://docs.python.org/pt-br/3/faq/programming.html#why-did-changing-list-y-also-change-list-x)

=== modulos/03-estruturas-de-dados/16-copias.html | Cópias rasas e profundas | Copiar uma coleção pode duplicar tudo ou só a primeira camada. A diferença aparece quando há estruturas aninhadas.
## O que é {#o-que-e}

- **Cópia rasa** (*shallow copy*): cria uma coleção nova, preenchida com referências aos **mesmos** itens.
- **Cópia profunda** (*deep copy*): cria uma coleção nova e copia também os itens, os itens dos itens e assim por diante.

## Por que existe {#por-que-existe}

Como a atribuição nunca copia, é preciso pedir uma cópia quando se quer alterar dados sem afetar os originais. Copiar tudo sempre seria seguro, mas lento e, às vezes, errado: nem todo objeto compartilhado deve ser duplicado. Por isso há duas opções.

## As três situações {#tres-situacoes}

<figure class="diagrama"><svg viewBox="0 0 700 270" role="img" aria-label="Atribuição: uma lista externa e uma interna. Cópia rasa: duas externas e uma interna. Cópia profunda: duas de cada">
<text class="meio forte" x="112" y="20">b = a</text><text class="meio forte" x="350" y="20">b = a.copy()</text><text class="meio forte" x="588" y="20">b = deepcopy(a)</text>
<path class="d-guia" d="M231 8V255M469 8V255"/>
<rect class="d-azul" x="25" y="42" width="50" height="34" rx="6"/><text class="meio mono" x="50" y="64">a</text><rect class="d-azul" x="145" y="42" width="50" height="34" rx="6"/><text class="meio mono" x="170" y="64">b</text>
<path class="d-seta" d="M55 76L96 116"/><path class="d-seta" d="M165 76L124 116"/><rect class="d-caixa" x="60" y="119" width="100" height="38"/><text class="meio peq" x="110" y="143">externa</text><path class="d-seta" d="M110 157V192"/><rect class="d-aqui" x="60" y="195" width="100" height="38"/><text class="meio peq" x="110" y="219">interna</text>
<rect class="d-azul" x="268" y="42" width="50" height="34" rx="6"/><text class="meio mono" x="293" y="64">a</text><rect class="d-azul" x="383" y="42" width="50" height="34" rx="6"/><text class="meio mono" x="408" y="64">b</text>
<path class="d-seta" d="M293 76V116"/><path class="d-seta" d="M408 76V116"/><rect class="d-caixa" x="248" y="119" width="90" height="38"/><rect class="d-caixa" x="363" y="119" width="90" height="38"/><text class="meio peq" x="293" y="143">externa</text><text class="meio peq" x="408" y="143">externa</text>
<path class="d-seta" d="M293 157L334 192"/><path class="d-seta" d="M408 157L367 192"/><rect class="d-aqui" x="300" y="195" width="100" height="38"/><text class="meio peq" x="350" y="219">interna</text>
<rect class="d-azul" x="508" y="42" width="50" height="34" rx="6"/><text class="meio mono" x="533" y="64">a</text><rect class="d-azul" x="618" y="42" width="50" height="34" rx="6"/><text class="meio mono" x="643" y="64">b</text>
<path class="d-seta" d="M533 76V116"/><path class="d-seta" d="M643 76V116"/><rect class="d-caixa" x="488" y="119" width="90" height="38"/><rect class="d-caixa" x="598" y="119" width="90" height="38"/><text class="meio peq" x="533" y="143">externa</text><text class="meio peq" x="643" y="143">externa</text>
<path class="d-seta" d="M533 157V192"/><path class="d-seta" d="M643 157V192"/><rect class="d-aqui" x="488" y="195" width="90" height="38"/><rect class="d-aqui" x="598" y="195" width="90" height="38"/><text class="meio peq" x="533" y="219">interna</text><text class="meio peq" x="643" y="219">interna</text>
</svg><figcaption>Siga as setas até a lista interna. Só no terceiro caso alterar a interna de b não afeta a de a.</figcaption></figure>

| | Coleção externa | Itens internos | Custo |
|---|---|---|---|
| `b = a` | A mesma | Os mesmos | Nenhum |
| Cópia rasa | Nova | Os mesmos | Proporcional à quantidade de itens |
| Cópia profunda | Nova | Novos | Proporcional a **tudo** que existe dentro |

## Cópia rasa {#rasa}

Várias formas, todas com o mesmo resultado:

| Estrutura | Formas |
|---|---|
| Lista | `v.copy()`, `v[:]`, `list(v)` |
| Dicionário | `d.copy()`, `dict(d)`, `d \| {}` |
| Conjunto | `s.copy()`, `set(s)` |

Veja até onde vai a independência:

:::rastreador

```python
original = [1, [2, 3]]
rasa = original.copy()
original[0] = 99
original[1].append(4)
print(original)
print(rasa)
```

```passos
Uma lista com um número e uma lista interna.
Outra lista externa, com referências aos mesmos dois itens.
Troca a referência da posição 0 só na original. A cópia continua com 1.
A lista interna é a mesma nas duas. O 4 aparece em ambas.
A original mudou nas duas posições.
A cópia rasa protegeu a primeira camada e não protegeu a segunda.
```

:::

Se todos os itens são imutáveis (números, textos, tuplas simples), a cópia rasa basta, porque não há segunda camada que possa mudar. É a situação mais comum.

## Cópia profunda {#profunda}

A função está no módulo `copy`, da biblioteca padrão:

```python
import copy

original = {"nome": "Lia", "notas": [8, 9]}
profunda = copy.deepcopy(original)

original["notas"].append(10)
print(original)
print(profunda)
```

```saida
{'nome': 'Lia', 'notas': [8, 9, 10]}
{'nome': 'Lia', 'notas': [8, 9]}
```

`deepcopy` percorre todos os níveis. Tem custo proporcional ao volume de dados, e com estruturas grandes a diferença é perceptível.

### Uma alternativa: reconstruir {#reconstruir}

Quando a estrutura tem forma conhecida, uma comprehension copia exatamente as camadas necessárias:

```python
matriz = [[1, 2], [3, 4]]
copia = [linha.copy() for linha in matriz]
copia[0][0] = 100
print(matriz)
print(copia)
```

```saida
[[1, 2], [3, 4]]
[[100, 2], [3, 4]]
```

## Qual usar? {#qual-usar}

1. **Vai só ler?** Não copie.
2. **Vai alterar, e os itens são imutáveis?** Cópia rasa.
3. **Vai alterar os itens internos?** Cópia profunda, ou reconstrução das camadas alteradas.
4. **Vai produzir uma versão transformada?** Uma comprehension cria a coleção nova diretamente, sem copiar antes.

## Exemplo prático: simular antes de confirmar {#exemplo-pratico}

Uma loja quer testar um reajuste e só aplicá-lo se o valor médio não passar de um limite:

```python arquivo="simulacao.py"
import copy

catalogo = {
    "caneta": {"preco": 2.0, "tags": ["escola"]},
    "caderno": {"preco": 20.0, "tags": ["escola", "papel"]},
}
LIMITE_MEDIA = 12.0

for percentual in (15, 5):
    simulado = copy.deepcopy(catalogo)
    for dados in simulado.values():
        dados["preco"] = round(dados["preco"] * (1 + percentual / 100), 2)
        dados["tags"].append("reajustado")

    media = sum(d["preco"] for d in simulado.values()) / len(simulado)
    if media <= LIMITE_MEDIA:
        catalogo = simulado
        print(f"{percentual}%: aplicado, média {media:.2f}")
    else:
        print(f"{percentual}%: recusado, média {media:.2f}")

print(catalogo["caneta"])
```

```saida
15%: recusado, média 12.65
5%: aplicado, média 11.55
{'preco': 2.1, 'tags': ['escola', 'reajustado']}
```

**Análise.**

- Com `catalogo.copy()`, os dicionários internos seriam os mesmos. O reajuste recusado de 15% ficaria gravado, e o de 5% seria aplicado sobre ele. As tags teriam `"reajustado"` duas vezes.
- `catalogo = simulado` não copia nada: só passa o nome para a versão aprovada. A antiga é descartada.
- O padrão "copiar, alterar a cópia, trocar se der certo" garante que nunca exista um estado pela metade. Bancos de dados fazem algo semelhante com transações, no módulo 10.

## Erros comuns {#erros-comuns}

**Confiar em `.copy()` com dados aninhados.** É o erro mais frequente, porque os testes simples passam.

**Usar `deepcopy` por precaução em todo lugar.** Deixa o programa lento e esconde a falta de clareza sobre quem pode alterar o quê.

**Copiar dentro de um laço sem necessidade.** Copiar uma lista de mil itens mil vezes são um milhão de operações.

## Boas práticas {#boas-praticas}

- Escreva a cópia de forma visível, com `.copy()` ou `deepcopy`. `v[:]` funciona, mas comunica menos.
- Confirme com `is`: `copia["notas"] is original["notas"]` responde se a camada é compartilhada.
- Prefira produzir dados novos a copiar e alterar.

## Exercícios {#exercicios}

:::exercicio basico Rasa ou profunda?
Qual cópia é suficiente para alterar a versão nova sem afetar a original? (1) uma lista de preços, para trocar um deles; (2) uma lista de listas, para mudar um valor interno; (3) um dicionário de nomes e idades, para incluir uma pessoa; (4) uma lista de dicionários, para **ordenar**.

:::solucao
1. Rasa: números são imutáveis.
2. Profunda, ou `[linha.copy() for linha in m]`.
3. Rasa: só a camada externa muda.
4. Rasa: ordenar muda as posições, e não os dicionários. `sorted` já devolve uma lista nova.
:::
:::

:::exercicio intermediario Preveja
```python
a = {"x": 1, "y": [1]}
b = a.copy()
b["x"] = 2
b["y"].append(2)
b["y"] = [0]
print(a, b)
```

:::solucao
```python
a = {"x": 1, "y": [1]}
b = a.copy()
b["x"] = 2
b["y"].append(2)
b["y"] = [0]
print(a, b)
```

```saida
{'x': 1, 'y': [1, 2]} {'x': 2, 'y': [0]}
```

`b["x"] = 2` só afeta a cópia. O `append` age sobre a lista compartilhada e aparece em `a`. A última linha troca a referência de `b["y"]`, sem tocar na lista antiga.
:::
:::

:::exercicio desafiador Jogo com desfazer
Um tabuleiro 2×2 é uma lista de listas. Aplique as jogadas `(0, 0, "X")`, `(1, 1, "O")` e `(0, 1, "X")`, guardando o estado **antes** de cada uma. Depois, desfaça as duas últimas e mostre o tabuleiro.

:::solucao
```python
tabuleiro = [["-", "-"], ["-", "-"]]
historico = []

for linha, coluna, simbolo in [(0, 0, "X"), (1, 1, "O"), (0, 1, "X")]:
    historico.append([fileira.copy() for fileira in tabuleiro])
    tabuleiro[linha][coluna] = simbolo
print("Depois das jogadas:", tabuleiro)

for _ in range(2):
    tabuleiro = historico.pop()
print("Depois de desfazer:", tabuleiro)
```

```saida
Depois das jogadas: [['X', 'X'], ['-', 'O']]
Depois de desfazer: [['X', '-'], ['-', '-']]
```

Com `historico.append(tabuleiro.copy())`, as fileiras seriam compartilhadas, e desfazer não teria efeito. Uma alternativa mais econômica é guardar só a jogada `(linha, coluna, valor_anterior)` e restaurar aquela casa. Para tabuleiros pequenos, a cópia é mais simples.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Referências de objetos](15-referencias.html)
- [Estruturas aninhadas](12-estruturas-aninhadas.html)
- Documentação oficial: [módulo `copy`](https://docs.python.org/pt-br/3/library/copy.html)

=== modulos/03-estruturas-de-dados/17-qual-estrutura.html | Qual estrutura utilizar | Um roteiro de decisão baseado nas perguntas que o programa fará aos dados.
## O que está em jogo {#o-que-esta-em-jogo}

A mesma informação pode ser guardada de várias formas. A escolha não muda o que é possível fazer, mas muda o quanto custa: em linhas de código, em tempo de execução e em risco de erro. Com a estrutura certa, o algoritmo costuma ficar óbvio. Com a errada, cada operação vira um pequeno problema.

## O roteiro {#roteiro}

<figure class="diagrama"><svg viewBox="0 0 700 340" role="img" aria-label="Fluxo de decisão entre dicionário, conjunto, tupla e lista">
<path class="d-azul" d="M200 10L380 48L200 86L20 48Z"/><text class="meio" x="200" y="44">Vou procurar por um nome,</text><text class="meio" x="200" y="62">código ou outra chave?</text><path class="d-seta" d="M380 48H507"/><text class="peq" x="420" y="40">sim</text><rect class="d-verde" x="510" y="27" width="150" height="42" rx="6"/><text class="meio" x="585" y="53">dicionário</text>
<path class="d-seta" d="M200 86V103"/><text class="peq" x="208" y="99">não</text>
<path class="d-azul" d="M200 106L380 144L200 182L20 144Z"/><text class="meio" x="200" y="140">Só importa quais itens</text><text class="meio" x="200" y="158">existem, sem repetir?</text><path class="d-seta" d="M380 144H507"/><text class="peq" x="420" y="136">sim</text><rect class="d-verde" x="510" y="123" width="150" height="42" rx="6"/><text class="meio" x="585" y="149">conjunto</text>
<path class="d-seta" d="M200 182V199"/><text class="peq" x="208" y="195">não</text>
<path class="d-azul" d="M200 202L380 240L200 278L20 240Z"/><text class="meio" x="200" y="236">Quantidade fixa, cada</text><text class="meio" x="200" y="254">posição com um papel?</text><path class="d-seta" d="M380 240H507"/><text class="peq" x="420" y="232">sim</text><rect class="d-verde" x="510" y="219" width="150" height="42" rx="6"/><text class="meio" x="585" y="245">tupla</text>
<path class="d-seta" d="M200 278V311H507"/><text class="peq" x="208" y="297">não</text><rect class="d-verde" x="510" y="290" width="150" height="42" rx="6"/><text class="meio" x="585" y="316">lista</text>
</svg><figcaption>A lista é o caso geral. As outras se justificam por uma necessidade específica.</figcaption></figure>

## Comparação completa {#comparacao}

| | `list` | `tuple` | `set` | `dict` |
|---|---|---|---|---|
| Pergunta que responde bem | Quais são, em que ordem? | Quais são as partes? | Está presente? | Qual é o valor de...? |
| Ordem | Sim | Sim | Não | De inserção |
| Repetição | Sim | Sim | Não | Só nos valores |
| Mutável | Sim | Não | Sim | Sim |
| Pode ser chave | Não | Sim, se só tiver imutáveis | Não (`frozenset`, sim) | Não (`frozendict`, sim) |
| `x in c` | Lento se for grande | Lento se for grande | Rápido | Rápido (nas chaves) |
| Acesso por posição | Rápido | Rápido | Não há | Não há |
| Acrescentar | Rápido no fim | Não há | Rápido | Rápido |
| Memória | Menor | A menor | Maior | Maior |

"Lento" e "rápido" só fazem diferença com milhares de itens ou com muitas repetições. Para vinte itens, escolha pela clareza.

## Perguntas que ajudam {#perguntas}

1. **Como vou encontrar um item?** Pela posição, por uma chave ou por um critério?
2. **A ordem significa algo?** Ordem de chegada, etapas e classificação pedem lista.
3. **Repetição é um dado ou um erro?** Duas vendas iguais são dados. Dois cadastros com o mesmo CPF são um erro.
4. **A coleção muda depois de criada?**
5. **Quem vai ler o código entende o que cada parte significa?**

## Combinações frequentes {#combinacoes}

| Problema | Estrutura |
|---|---|
| Tabela de registros | Lista de dicionários |
| Cadastro com busca por código | Dicionário de dicionários |
| Itens por categoria | Dicionário de listas |
| Quem segue quem, quem acessa o quê | Dicionário de conjuntos |
| Tabuleiro denso, imagem, planilha | Lista de listas |
| Tabuleiro quase vazio, mapa | Dicionário com tupla `(linha, coluna)` como chave |
| Pares fixos: nome e preço | Lista de tuplas |
| Desfazer, histórico de navegação | Lista como pilha: `append` e `pop` |
| Eliminar repetidos mantendo a ordem | Lista com um conjunto auxiliar |

## Exemplo prático: a mesma agenda em três versões {#exemplo-pratico}

**Versão 1: listas paralelas.** Encontrar um telefone exige descobrir a posição em uma lista e usá-la na outra:

```python
nomes = ["Ana", "Rui", "Lia"]
telefones = ["1111", "2222", "3333"]

if "Rui" in nomes:
    print(telefones[nomes.index("Rui")])

nomes.sort()
print(nomes[1], telefones[1])
```

```saida
2222
Lia 2222
```

A última linha mostra o risco. Ordenar uma lista e esquecer a outra entregou o telefone de Rui para Lia, sem nenhum erro.

**Versão 2: lista de dicionários.** Os dados de cada pessoa ficam juntos, e ordenar é seguro. A busca ainda percorre a lista:

```python
from operator import itemgetter

agenda = [
    {"nome": "Rui", "telefone": "2222"},
    {"nome": "Ana", "telefone": "1111"},
]
agenda.sort(key=itemgetter("nome"))
for contato in agenda:
    if contato["nome"] == "Rui":
        print(contato["telefone"])
```

```saida
2222
```

**Versão 3: dicionário pela chave de busca.** Se a pergunta principal é "qual o telefone de...?", a estrutura já é a resposta:

```python
agenda = {
    "Rui": {"telefone": "2222", "cidade": "Belém"},
    "Ana": {"telefone": "1111", "cidade": "Natal"},
}
print(agenda["Rui"]["telefone"])
for nome in sorted(agenda):
    print(nome, agenda[nome]["cidade"])
```

```saida
2222
Ana Natal
Rui Belém
```

**Análise.** A versão 3 impõe uma decisão: o nome precisa ser único. Se houver duas Anas, a segunda apaga a primeira. Uma agenda real usaria um identificador ou o próprio telefone como chave. **A chave de um dicionário é uma regra do negócio**, e não um detalhe técnico.

## Sinais de que a escolha está errada {#sinais}

| Sinal no código | Provável melhoria |
|---|---|
| Duas ou mais listas percorridas com o mesmo índice | Lista de dicionários ou de tuplas |
| `registro[0]`, `registro[3]`, `registro[7]` | Dicionário |
| `if x not in lista: lista.append(x)` em um laço grande | Conjunto auxiliar |
| Um laço para achar o item de certo código, repetido em vários lugares | Dicionário por código |
| Chaves `"item1"`, `"item2"`, `"item3"` | Lista |
| `nota1`, `nota2`, `nota3` | Lista |
| Dicionário com valores todos `True` | Conjunto |

## Além das quatro {#alem}

A biblioteca padrão traz especializações, estudadas no [módulo 8](/modulos/08-modulos-pacotes/06-collections-heapq.html):

| Tipo | Para quê |
|---|---|
| `collections.Counter` | Contar ocorrências |
| `collections.defaultdict` | Agrupar e somar sem testar se a chave existe |
| `collections.deque` | Filas: retirar do começo com rapidez |
| `collections.namedtuple` | Tuplas com nomes |
| `heapq` | Obter sempre o menor item de uma coleção que muda |

No [módulo 5](/modulos/05-poo/01-o-que-e-poo.html), classes unem dados e comportamento, e passam a ser a melhor opção quando os registros têm regras próprias.

## Boas práticas {#boas-praticas}

- Escreva primeiro as perguntas que o programa fará. Depois escolha.
- Não tenha medo de manter uma estrutura principal e criar outra, temporária, para uma tarefa. Converter costuma custar uma linha.
- Troque cedo. Quanto mais código depender da estrutura errada, mais caro fica mudar.

## Exercícios {#exercicios}

:::exercicio basico Escolha e justifique
(1) Placar de um jogo com pontuação por jogador; (2) palavras proibidas em um chat; (3) etapas de uma receita; (4) resultado de uma função que devolve mínimo e máximo; (5) alunos matriculados em cada disciplina.

:::solucao
1. **Dicionário** `{jogador: pontos}`.
2. **Conjunto**: a pergunta é "esta palavra está na lista?", feita a cada mensagem.
3. **Lista**: a ordem é essencial.
4. **Tupla**: dois valores com papéis fixos.
5. **Dicionário de conjuntos**, pois ninguém se matricula duas vezes. Se a ordem de matrícula importar, dicionário de listas.
:::
:::

:::exercicio intermediario Refatore
O código funciona. Reescreva com uma estrutura melhor e a mesma saída:

```python
produtos = ["caneta", "lápis", "cola"]
precos = [2.5, 1.2, 4.0]
qtds = [10, 0, 3]
for i in range(len(produtos)):
    if qtds[i] > 0:
        print(produtos[i], precos[i] * qtds[i])
```

:::solucao
```python
estoque = [
    {"produto": "caneta", "preco": 2.5, "quantidade": 10},
    {"produto": "lápis", "preco": 1.2, "quantidade": 0},
    {"produto": "cola", "preco": 4.0, "quantidade": 3},
]
for item in estoque:
    if item["quantidade"] > 0:
        print(item["produto"], item["preco"] * item["quantidade"])
```

```saida
caneta 25.0
cola 12.0
```

Não há mais índices, e é impossível desalinhar as listas. Se os dados chegarem em listas separadas, um `zip` faz a conversão uma vez, na entrada.
:::
:::

:::exercicio desafiador Projete a estrutura
Um sistema de transporte precisa responder: (a) por quais paradas a linha 10 passa, e em que ordem? (b) quais linhas passam na parada "Praça"? (c) quais linhas servem **tanto** "Praça" quanto "Escola"? Projete as estruturas, partindo de `[("10", ["Terminal", "Praça", "Escola"]), ("22", ["Praça", "Hospital"]), ("35", ["Escola", "Praça", "Mercado"])]`.

:::solucao
```python
dados = [
    ("10", ["Terminal", "Praça", "Escola"]),
    ("22", ["Praça", "Hospital"]),
    ("35", ["Escola", "Praça", "Mercado"]),
]

paradas_por_linha = dict(dados)
linhas_por_parada = {}
for linha, paradas in dados:
    for parada in paradas:
        linhas_por_parada.setdefault(parada, set()).add(linha)

print("a)", " > ".join(paradas_por_linha["10"]))
print("b)", sorted(linhas_por_parada["Praça"]))
print("c)", sorted(linhas_por_parada["Praça"] & linhas_por_parada["Escola"]))
```

```saida
a) Terminal > Praça > Escola
b) ['10', '22', '35']
c) ['10', '35']
```

Duas estruturas para as mesmas informações, cada uma ajustada a uma pergunta. Em (a) a ordem importa, então os valores são listas. Em (b) e (c) importa quem está presente, então são conjuntos, e (c) vira uma interseção. A segunda é **derivada** da primeira por código, e por isso as duas não divergem.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Visão geral das estruturas de dados](01-visao-geral.html)
- [Listas de dicionários e dicionários com listas](13-listas-de-dicionarios.html)
- Documentação oficial: [módulo `collections`](https://docs.python.org/pt-br/3/library/collections.html) e [como listas](https://docs.python.org/pt-br/3/faq/design.html#how-are-lists-implemented-in-cpython) e [dicionários são implementados](https://docs.python.org/pt-br/3/faq/design.html#how-are-dictionaries-implemented-in-cpython)

=== modulos/03-estruturas-de-dados/18-exercicios.html | Exercícios do módulo 3 | Dezoito problemas com listas, tuplas, conjuntos e dicionários, do uso direto à combinação de várias estruturas.
## Como aproveitar {#como-aproveitar}

- Antes de programar, responda: **qual pergunta** farei aos dados, e qual estrutura a responde melhor? Use o [roteiro do capítulo 17](17-qual-estrutura.html#roteiro).
- Escreva no papel como os dados ficarão, com dois ou três registros de exemplo.
- Teste sempre com a coleção vazia, com um item e com itens repetidos.
- Muitos problemas têm uma solução com laço e outra mais curta. Faça a primeira funcionar, e só depois procure a segunda.

## Básico {#basico}

:::exercicio basico 1. Raio-X das notas
Para `[7.5, 4.0, 9.0, 6.0, 8.5]`, mostre a maior, a menor, a média e a quantidade de notas acima da média.

:::solucao
```python
notas = [7.5, 4.0, 9.0, 6.0, 8.5]

media = sum(notas) / len(notas)
acima = [nota for nota in notas if nota > media]

print(f"Maior {max(notas)}, menor {min(notas)}, média {media:.1f}")
print("Acima da média:", len(acima))
```

```saida
Maior 9.0, menor 4.0, média 7.0
Acima da média: 3
```

São necessárias duas passagens: a média só é conhecida depois de percorrer tudo.
:::
:::

:::exercicio basico 2. A segunda maior
Encontre a segunda maior nota **diferente** em `[10, 8, 10, 7]`. A resposta é 8. Trate o caso em que ela não existe, como em `[5, 5]`.

:::solucao
```python
for notas in [[10, 8, 10, 7], [5, 5], []]:
    diferentes = sorted(set(notas), reverse=True)
    if len(diferentes) >= 2:
        print(diferentes[1])
    else:
        print("não existe")
```

```saida
8
não existe
não existe
```

`sorted(notas)[-2]` daria 10, por causa da repetição. O `set` elimina o problema, e verificar o tamanho evita `IndexError`.
:::
:::

:::exercicio basico 3. Lista de presença
Compare os convidados `{"Ana", "Rui", "Lia", "Davi"}` com quem entrou, `["Rui", "Zeca", "Ana", "Rui"]`. Mostre quem veio, quem faltou e quem entrou sem convite.

:::solucao
```python
convidados = {"Ana", "Rui", "Lia", "Davi"}
entradas = set(["Rui", "Zeca", "Ana", "Rui"])

print("Vieram:", sorted(convidados & entradas))
print("Faltaram:", sorted(convidados - entradas))
print("Sem convite:", sorted(entradas - convidados))
```

```saida
Vieram: ['Ana', 'Rui']
Faltaram: ['Davi', 'Lia']
Sem convite: ['Zeca']
```

Rui passou duas vezes pela porta, e a conversão para conjunto já resolveu isso.
:::
:::

:::exercicio basico 4. Consulta de ramais
Com `{"vendas": 201, "suporte": 305, "rh": 118}`, leia setores até a pessoa pressionar Enter sem digitar nada. Mostre o ramal ou, se o setor não existir, as opções disponíveis.

:::solucao
```python entrada="RH|compras|vendas|"
ramais = {"vendas": 201, "suporte": 305, "rh": 118}

while True:
    setor = input("Setor: ").strip().lower()
    if not setor:
        break
    if setor in ramais:
        print("Ramal", ramais[setor])
    else:
        print("Não encontrado. Opções:", ", ".join(sorted(ramais)))
```

```saida
Setor: RH
Ramal 118
Setor: compras
Não encontrado. Opções: rh, suporte, vendas
Setor: vendas
Ramal 201
Setor: 
```

Mostrar as opções ajuda mais do que dizer apenas "não encontrado". Como elas vêm do próprio dicionário, a mensagem nunca fica desatualizada.
:::
:::

:::exercicio basico 5. Três comprehensions
A partir de `["Python", "SQL", "Git", "HTML", "Pandas"]`, crie em uma linha cada: (1) a lista dos nomes com mais de 3 letras; (2) um dicionário de nome para tamanho; (3) o conjunto das iniciais.

:::solucao
```python
nomes = ["Python", "SQL", "Git", "HTML", "Pandas"]

print([nome for nome in nomes if len(nome) > 3])
print({nome: len(nome) for nome in nomes})
print(sorted({nome[0] for nome in nomes}))
```

```saida
['Python', 'HTML', 'Pandas']
{'Python': 6, 'SQL': 3, 'Git': 3, 'HTML': 4, 'Pandas': 6}
['G', 'H', 'P', 'S']
```
:::
:::

:::exercicio basico 6. Filiais
Dada a lista de tuplas `[("Centro", 1200), ("Norte", 800), ("Sul", 1500)]`, mostre o total vendido, a filial que mais vendeu e a participação de cada uma no total.

:::solucao
```python
filiais = [("Centro", 1200), ("Norte", 800), ("Sul", 1500)]

total = sum(valor for _, valor in filiais)
maior_valor, melhor = max((valor, nome) for nome, valor in filiais)

print("Total:", total)
print(f"Melhor: {melhor} ({maior_valor})")
for nome, valor in filiais:
    print(f"{nome}: {valor / total:.1%}")
```

```saida
Total: 3500
Melhor: Sul (1500)
Centro: 34.3%
Norte: 22.9%
Sul: 42.9%
```

Inverter a tupla para `(valor, nome)` faz `max` comparar pelo valor. As porcentagens somam 100,1% por causa do arredondamento, um efeito normal em relatórios.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 7. Histograma por faixa
Distribua as notas `[3.5, 7.0, 9.5, 6.0, 8.0, 4.9, 10.0, 7.5]` nas faixas "0 a 4.9", "5 a 6.9", "7 a 8.9" e "9 a 10", e mostre um gráfico de barras com `#`. Uma faixa sem notas deve aparecer com zero.

:::solucao
```python
notas = [3.5, 7.0, 9.5, 6.0, 8.0, 4.9, 10.0, 7.5]
FAIXAS = [("0 a 4.9", 5), ("5 a 6.9", 7), ("7 a 8.9", 9), ("9 a 10", 10.1)]

contagem = {nome: 0 for nome, _ in FAIXAS}
for nota in notas:
    for nome, limite in FAIXAS:
        if nota < limite:
            contagem[nome] += 1
            break

for nome, quantidade in contagem.items():
    print(f"{nome:<8} {'#' * quantidade} {quantidade}")
```

```saida
0 a 4.9  ## 2
5 a 6.9  # 1
7 a 8.9  ### 3
9 a 10   ## 2
```

As faixas são **dados**, e não uma sequência de `elif`. Criar outra exige só mais uma tupla. O dicionário começa com todas as faixas em zero, para que nenhuma desapareça do gráfico.
:::
:::

:::exercicio intermediario 8. Juntar pedidos
Some as quantidades dos pedidos de três dias: `{"pão": 30, "leite": 12}`, `{"pão": 25, "queijo": 4}` e `{"leite": 8, "queijo": 6, "pão": 28}`. Mostre do mais para o menos pedido.

:::solucao
```python
dias = [
    {"pão": 30, "leite": 12},
    {"pão": 25, "queijo": 4},
    {"leite": 8, "queijo": 6, "pão": 28},
]

totais = {}
for dia in dias:
    for produto, quantidade in dia.items():
        totais[produto] = totais.get(produto, 0) + quantidade

for produto in sorted(totais, key=totais.get, reverse=True):
    print(produto, totais[produto])
```

```saida
pão 83
leite 20
queijo 10
```

`dias[0] | dias[1] | dias[2]` não serve: com chaves repetidas, o último valor substitui os anteriores em vez de somar.
:::
:::

:::exercicio intermediario 9. Fila com prioridade
Simule um atendimento com os comandos `n Nome` (normal), `p Nome` (prioritário), `a` (atender) e `fim`. Os prioritários são sempre atendidos antes, e, dentro de cada grupo, vale a ordem de chegada.

:::solucao
```python entrada="n Ana|p Bia|n Caio|a|a|p Davi|a|a|a|fim"
prioritarios = []
normais = []

while True:
    comando, _, nome = input("> ").strip().partition(" ")
    if comando == "fim":
        break
    if comando == "n" and nome:
        normais.append(nome)
    elif comando == "p" and nome:
        prioritarios.append(nome)
    elif comando == "a":
        if prioritarios:
            print("Atender:", prioritarios.pop(0))
        elif normais:
            print("Atender:", normais.pop(0))
        else:
            print("Ninguém aguardando")
    else:
        print("Comando inválido")
```

```saida
> n Ana
> p Bia
> n Caio
> a
Atender: Bia
> a
Atender: Ana
> p Davi
> a
Atender: Davi
> a
Atender: Caio
> a
Ninguém aguardando
> fim
```

Duas filas simples são melhores que uma fila que precisa ser reordenada. `partition(" ")` separa no primeiro espaço e sempre devolve três partes, mesmo que não haja espaço, o que evita erros com o comando `a`. Para filas muito grandes, `collections.deque` substitui o `pop(0)`.
:::
:::

:::exercicio intermediario 10. Reposição de estoque
Liste os itens abaixo do mínimo, do que falta mais para o que falta menos, com a quantidade a comprar.

```python
estoque = [
    {"item": "parafuso", "quantidade": 40, "minimo": 50},
    {"item": "porca", "quantidade": 90, "minimo": 60},
    {"item": "arruela", "quantidade": 5, "minimo": 80},
    {"item": "broca", "quantidade": 2, "minimo": 3},
]
```

:::solucao
```python
estoque = [
    {"item": "parafuso", "quantidade": 40, "minimo": 50},
    {"item": "porca", "quantidade": 90, "minimo": 60},
    {"item": "arruela", "quantidade": 5, "minimo": 80},
    {"item": "broca", "quantidade": 2, "minimo": 3},
]

compras = [
    (dados["minimo"] - dados["quantidade"], dados["item"])
    for dados in estoque
    if dados["quantidade"] < dados["minimo"]
]
for falta, item in sorted(compras, reverse=True):
    print(f"{item}: comprar {falta}")
```

```saida
arruela: comprar 75
parafuso: comprar 10
broca: comprar 1
```

A lista de tuplas é uma estrutura **temporária**, criada só para ordenar. O estoque original continua intacto.
:::
:::

:::exercicio intermediario 11. Espelhar e girar
Uma imagem é uma lista de textos: `["#..", "##.", "..."]`. Mostre-a espelhada na horizontal (esquerda vira direita) e girada 90 graus no sentido horário.

:::solucao
```python
imagem = ["#..", "##.", "..."]

espelhada = [linha[::-1] for linha in imagem]
girada = ["".join(coluna) for coluna in zip(*imagem[::-1])]

print("\n".join(espelhada))
print()
print("\n".join(girada))
```

```saida
..#
.##
...

.##
.#.
...
```

Girar 90 graus equivale a virar a imagem de cabeça para baixo (`[::-1]`) e depois trocar linhas por colunas (`zip`). Se a lógica não for evidente, faça com um papel quadriculado.
:::
:::

:::exercicio intermediario 12. Sugestão de amizade
Em uma rede social, sugira para Ana as pessoas que são amigas de seus amigos e ainda não são amigas dela, com a quantidade de amigos em comum.

```python
amigos = {
    "Ana": {"Bia", "Caio"},
    "Bia": {"Ana", "Davi", "Eva"},
    "Caio": {"Ana", "Davi"},
    "Davi": {"Bia", "Caio"},
    "Eva": {"Bia"},
}
```

:::solucao
```python
amigos = {
    "Ana": {"Bia", "Caio"},
    "Bia": {"Ana", "Davi", "Eva"},
    "Caio": {"Ana", "Davi"},
    "Davi": {"Bia", "Caio"},
    "Eva": {"Bia"},
}
pessoa = "Ana"

candidatos = set()
for amigo in amigos[pessoa]:
    candidatos |= amigos[amigo]
candidatos -= amigos[pessoa] | {pessoa}

em_comum = {c: len(amigos[c] & amigos[pessoa]) for c in sorted(candidatos)}
for candidato in sorted(em_comum, key=em_comum.get, reverse=True):
    print(candidato, em_comum[candidato])
```

```saida
Davi 2
Eva 1
```

Um dicionário de conjuntos representa uma **rede**, e as perguntas viram operações entre conjuntos. O `sorted(candidatos)` torna o resultado estável quando há empate.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 13. Agrupar anagramas
Anagramas têm as mesmas letras em outra ordem. Agrupe `["roma", "amor", "ator", "mora", "rota", "casa"]` e mostre só os grupos com mais de uma palavra. É uma pergunta comum em entrevistas.

:::solucao
```python
palavras = ["roma", "amor", "ator", "mora", "rota", "casa"]

grupos = {}
for palavra in palavras:
    chave = "".join(sorted(palavra))
    grupos.setdefault(chave, []).append(palavra)

for grupo in grupos.values():
    if len(grupo) > 1:
        print(grupo)
```

```saida
['roma', 'amor', 'mora']
['ator', 'rota']
```

A ideia central é encontrar uma chave que seja **igual para todos os anagramas**: as letras em ordem. Comparar cada palavra com todas as outras também funciona, mas com dez mil palavras seriam cerca de cinquenta milhões de comparações.
:::
:::

:::exercicio desafiador 14. Jogo da velha
Dado um tabuleiro 3×3 como lista de textos, informe se X venceu, se O venceu, se houve empate ou se o jogo continua. As casas vazias são `.`.

:::solucao
```python
tabuleiros = [
    ["XO.", "OX.", "O.X"],
    ["XOX", "XOO", "OXX"],
    ["X..", ".O.", "..."],
]

for t in tabuleiros:
    linhas = list(t)
    colunas = ["".join(coluna) for coluna in zip(*t)]
    diagonais = [
        "".join(t[i][i] for i in range(3)),
        "".join(t[i][2 - i] for i in range(3)),
    ]
    trincas = linhas + colunas + diagonais

    if "XXX" in trincas:
        print("X venceu")
    elif "OOO" in trincas:
        print("O venceu")
    elif "." in "".join(t):
        print("O jogo continua")
    else:
        print("Empate")
```

```saida
X venceu
Empate
O jogo continua
```

Em vez de escrever oito condições, reúna as oito trincas em uma lista e pergunte se a vencedora está lá. A vitória é testada antes do empate, porque um tabuleiro cheio pode ter vencedor.
:::
:::

:::exercicio desafiador 15. Tabela do campeonato
A partir das partidas, monte a classificação: 3 pontos por vitória e 1 por empate. O desempate é por saldo de gols e, depois, por gols marcados.

```python
partidas = [
    ("Azul", 2, "Verde", 1),
    ("Preto", 0, "Azul", 0),
    ("Verde", 3, "Preto", 1),
]
```

:::solucao
```python
from operator import itemgetter

partidas = [
    ("Azul", 2, "Verde", 1),
    ("Preto", 0, "Azul", 0),
    ("Verde", 3, "Preto", 1),
]

tabela = {}
for casa, gols_casa, fora, gols_fora in partidas:
    for time, feitos, sofridos in [
        (casa, gols_casa, gols_fora),
        (fora, gols_fora, gols_casa),
    ]:
        dados = tabela.setdefault(time, {"time": time, "pontos": 0, "saldo": 0, "gols": 0})
        dados["gols"] += feitos
        dados["saldo"] += feitos - sofridos
        if feitos > sofridos:
            dados["pontos"] += 3
        elif feitos == sofridos:
            dados["pontos"] += 1

criterios = itemgetter("pontos", "saldo", "gols")
print(f"{'Time':<8}{'P':>3}{'SG':>4}{'GP':>4}")
for dados in sorted(tabela.values(), key=criterios, reverse=True):
    print(f"{dados['time']:<8}{dados['pontos']:>3}{dados['saldo']:>+4}{dados['gols']:>4}")
```

```saida
Time      P  SG  GP
Azul      4  +1   2
Verde     3  +1   4
Preto     1  -2   1
```

Cada partida é processada **duas vezes**, uma pelo ponto de vista de cada time. Assim as regras são escritas uma vez só. `itemgetter` com três campos produz uma tupla, e as tuplas já são comparadas critério a critério. Uma conferência útil: a soma dos saldos é sempre zero.
:::
:::

:::exercicio desafiador 16. Menor número de voos
Cada cidade tem uma lista de destinos diretos. Encontre o caminho com menos voos entre duas cidades, ou informe que não há.

```python
voos = {
    "Natal": ["Recife", "Fortaleza"],
    "Recife": ["Salvador", "Natal"],
    "Salvador": ["São Paulo"],
    "Fortaleza": ["São Paulo"],
    "São Paulo": ["Curitiba"],
}
```

**Dica:** explore primeiro tudo que está a um voo, depois tudo que está a dois, e assim por diante. Guarde as cidades já visitadas. Este é o problema mais difícil do módulo e pode ficar para uma segunda passagem: nenhum capítulo depende dele.

:::solucao
```python
voos = {
    "Natal": ["Recife", "Fortaleza"],
    "Recife": ["Salvador", "Natal"],
    "Salvador": ["São Paulo"],
    "Fortaleza": ["São Paulo"],
    "São Paulo": ["Curitiba"],
}

for origem, destino in [("Natal", "Curitiba"), ("Curitiba", "Natal")]:
    fila = [[origem]]
    visitadas = {origem}
    resposta = None

    while fila and resposta is None:
        caminho = fila.pop(0)
        atual = caminho[-1]
        if atual == destino:
            resposta = caminho
        for proxima in voos.get(atual, []):
            if proxima not in visitadas:
                visitadas.add(proxima)
                fila.append(caminho + [proxima])

    if resposta:
        print(" > ".join(resposta), f"({len(resposta) - 1} voos)")
    else:
        print(f"Não há rota de {origem} para {destino}")
```

```saida
Natal > Fortaleza > São Paulo > Curitiba (3 voos)
Não há rota de Curitiba para Natal
```

É a **busca em largura**, um dos algoritmos mais usados do mundo: mapas, redes e jogos dependem dele. A fila garante que caminhos curtos sejam examinados antes dos longos. O conjunto `visitadas` impede que o programa voe para sempre entre Natal e Recife. `caminho + [proxima]` cria uma lista nova de propósito. Com `append`, todos os caminhos seriam o mesmo objeto.
:::
:::

:::exercicio desafiador 17. O par que soma
Em `[35, 12, 50, 8, 27]`, encontre dois valores cuja soma seja 62, percorrendo a lista **uma única vez**.

:::solucao
```python
valores = [35, 12, 50, 8, 27]
ALVO = 62

vistos = set()
for valor in valores:
    if ALVO - valor in vistos:
        print(ALVO - valor, "+", valor)
        break
    vistos.add(valor)
else:
    print("Nenhum par")
```

```saida
12 + 50
```

A solução imediata usa dois laços e testa todos os pares. O truque é inverter a pergunta: para cada valor, **qual faltaria** para chegar ao alvo, e ele já apareceu? O conjunto responde de imediato. Trocar memória por velocidade é uma das ideias mais úteis da programação. Consultar **antes** de adicionar evita somar um valor com ele mesmo.
:::
:::

:::exercicio desafiador 18. Encontre os defeitos
O programa deveria separar as vendas por loja, descartar as de valor zero e mostrar as da loja A em ordem. Espera-se `{'A': [30, 10], 'B': [5]}` e `[10, 30]`. Há três defeitos.

```python
vendas = dict.fromkeys(["A", "B"], [])
for loja, valor in [("A", 30), ("B", 0), ("B", 0), ("A", 10), ("B", 5)]:
    vendas[loja].append(valor)

for loja in vendas:
    for valor in vendas[loja]:
        if valor == 0:
            vendas[loja].remove(valor)

ordenadas = vendas["A"].sort()
print(vendas)
print(ordenadas)
```

```saida
{'A': [5, 10, 30], 'B': [5, 10, 30]}
None
```

:::solucao
1. `dict.fromkeys(..., [])` usa **a mesma lista** nas duas lojas. Por isso os resultados são iguais.
2. Remover durante o laço pula itens. Neste caso o defeito fica **escondido** pelo primeiro: como a lista é a mesma, ela foi percorrida duas vezes, e a segunda passagem removeu o zero que a primeira pulou. Corrigindo só o defeito 1, a loja B mostraria `[0, 5]`.
3. `sort` altera a lista e devolve `None`. Além de `ordenadas` ficar vazia, a ordem original se perdeu.

```python
vendas = {loja: [] for loja in ["A", "B"]}
for loja, valor in [("A", 30), ("B", 0), ("B", 0), ("A", 10), ("B", 5)]:
    if valor != 0:
        vendas[loja].append(valor)

ordenadas = sorted(vendas["A"])
print(vendas)
print(ordenadas)
```

```saida
{'A': [30, 10], 'B': [5]}
[10, 30]
```

Descartar os zeros **na entrada** elimina o segundo laço por inteiro. Muitas vezes a melhor correção não é consertar um trecho, e sim torná-lo desnecessário.
:::
:::

## O que você já deve saber {#autoavaliacao}

- Escolher entre lista, tupla, conjunto e dicionário e justificar a escolha.
- Obter qualquer trecho de uma sequência com slicing.
- Contar, somar e agrupar com dicionários, sem consultar exemplos.
- Percorrer qualquer estrutura com o laço adequado, inclusive duas ao mesmo tempo.
- Escrever uma list comprehension e reconhecer quando um laço é melhor.
- Prever quando alterar uma variável afeta outra.
- Decidir entre não copiar, cópia rasa e cópia profunda.

Os três últimos pontos são os que mais separam quem decorou a sintaxe de quem entende a linguagem. Se ainda houver dúvida, refaça os exercícios dos capítulos [14](14-mutabilidade.html), [15](15-referencias.html) e [16](16-copias.html).

Para juntar tudo em um programa, faça o [projeto de prática: Campeonato](19-projeto-campeonato.html).

## Conteúdos relacionados {#relacionados}

- [Projeto de prática: Campeonato](19-projeto-campeonato.html)
- [Qual estrutura utilizar](17-qual-estrutura.html)
- [Trilha de estudos](/trilha.html#etapa-3)
- [Exercícios do módulo 2](/modulos/02-fundamentos/25-exercicios.html), para revisar a lógica

=== modulos/03-estruturas-de-dados/19-projeto-campeonato.html | Projeto de prática: Campeonato | Ler resultados de jogos, recusar os inválidos e montar a classificação. Um programa inteiro com as quatro estruturas, antes de conhecer funções.
## Objetivo {#objetivo}

Construir um programa que recebe os resultados de um campeonato e mostra a tabela de classificação. É um degrau entre a [Calculadora](/modulos/02-fundamentos/26-projeto-calculadora.html) e o [Cadastro de usuários](/modulos/04-funcoes/15-projeto-cadastro.html): tem cerca de 80 linhas e não exige nada além dos módulos 2 e 3.

**Você vai praticar:** [dicionários](07-dicionarios.html) dentro de [dicionários](12-estruturas-aninhadas.html), [conjuntos](06-conjuntos.html) para detectar repetição, [tuplas](05-tuplas.html) para ordenar por vários critérios e [validação](/modulos/02-fundamentos/23-validacao.html).

## Requisitos {#requisitos}

1. Os times são quatro, definidos no início do programa: Tigres, Leões, Raposas e Corujas. Cada par de times joga uma única vez.
2. Cada resultado é digitado em uma linha, no formato `Tigres 2 x 1 Leões`. Uma linha vazia encerra.
3. Uma linha inválida é recusada com uma mensagem que diz o motivo, e o programa continua. Os motivos são: formato errado, gols que não são números, time desconhecido, time contra si mesmo e jogo repetido.
4. Vitória vale 3 pontos, e empate, 1.
5. A classificação segue, nesta ordem: mais pontos, maior saldo de gols, mais gols marcados e ordem alfabética.
6. No final, o programa lista os jogos que faltam.

### Exemplo de uso {#exemplo-de-uso}

```texto
> Tigres 2 x 1 Leões
> Leões 1 x 1 Tigres
Esse jogo já foi registrado.
> Raposas 0 x 0 Corujas
>

   Time        P  J  Saldo
1. Tigres      3  1      1
2. Corujas     1  1      0
3. Raposas     1  1      0
4. Leões       0  1     -1

Faltam: Tigres x Raposas, Tigres x Corujas, Leões x Raposas, Leões x Corujas
```

## Planejamento {#planejamento}

Antes de programar, responda: quais **perguntas** o programa fará aos dados? Cada uma aponta para uma estrutura.

| Pergunta | Estrutura |
|---|---|
| Quais são os times, em que ordem? | Lista |
| Quantos pontos tem o time X? | Dicionário, com o time como chave |
| Quais são os números de cada time? | Um dicionário para cada time, dentro do primeiro |
| Este jogo já aconteceu? | Conjunto |
| Quem vem antes na classificação? | Lista de tuplas, que o Python compara item a item |

Falta uma decisão. `Tigres x Leões` e `Leões x Tigres` são o mesmo jogo. Para que o conjunto perceba, guarde o par sempre em ordem alfabética: `tuple(sorted([casa, fora]))`.

## Construção em etapas {#etapas}

Faça uma etapa por vez e execute. Se travar, abra primeiro a dica, e só depois a solução.

### Etapa 1: a tabela vazia {#etapa-1}

Crie a lista de times e, a partir dela, um dicionário em que cada time leva a outro dicionário, com `pontos`, `jogos`, `marcados` e `sofridos` em zero. Mostre o dicionário.

:::solucao Travou? Uma dica
Uma [dict comprehension](11-dict-e-set-comprehension.html) resolve: `{time: {...} for time in TIMES}`. Com um laço também funciona: comece com `tabela = {}` e acrescente uma chave por volta.
:::

:::solucao Ver uma solução para a etapa 1
```python
TIMES = ["Tigres", "Leões", "Raposas", "Corujas"]

tabela = {time: {"pontos": 0, "jogos": 0, "marcados": 0, "sofridos": 0} for time in TIMES}

print(tabela["Leões"])
print(len(tabela))
```

```saida
{'pontos': 0, 'jogos': 0, 'marcados': 0, 'sofridos': 0}
4
```

O dicionário interno é escrito dentro da comprehension, e por isso cada time recebe o seu. Com `dict.fromkeys(TIMES, {...})`, os quatro dividiriam o mesmo.
:::

### Etapa 2: registrar um jogo {#etapa-2}

Com um resultado fixo no código, `Tigres 2 x 1 Leões`, atualize os números dos **dois** times. O que é gol marcado para um é gol sofrido para o outro.

:::solucao Travou? Uma dica
As contas são as mesmas para os dois times, só trocam os valores. Percorra uma lista com duas tuplas, `(time, feitos, levados)`, uma para cada time, e escreva as contas uma vez só.
:::

:::solucao Ver uma solução para a etapa 2
```python
tabela = {time: {"pontos": 0, "jogos": 0, "marcados": 0, "sofridos": 0} for time in ["Tigres", "Leões"]}
casa, gols_casa, gols_fora, fora = "Tigres", 2, 1, "Leões"

for time, feitos, levados in [(casa, gols_casa, gols_fora), (fora, gols_fora, gols_casa)]:
    dados = tabela[time]
    dados["jogos"] += 1
    dados["marcados"] += feitos
    dados["sofridos"] += levados
    if feitos > levados:
        dados["pontos"] += 3
    elif feitos == levados:
        dados["pontos"] += 1

print(tabela["Tigres"])
print(tabela["Leões"])
```

```saida
{'pontos': 3, 'jogos': 1, 'marcados': 2, 'sofridos': 1}
{'pontos': 0, 'jogos': 1, 'marcados': 1, 'sofridos': 2}
```

`dados` não é uma cópia. É outro nome para o dicionário que está dentro da tabela, e por isso as alterações aparecem nela, como você viu em [referências](15-referencias.html).
:::

### Etapa 3: ler e conferir o formato {#etapa-3}

Leia linhas até receber uma vazia. Separe as partes, recuse o que não tiver o formato certo e converta os gols.

:::solucao Travou? Uma dica
`linha.split()` deve devolver cinco partes, e a do meio deve ser `x`. Confira isso antes de desempacotar. Para os gols, `isdecimal` recusa sinal, vírgula e letras.
:::

:::solucao Ver uma solução para a etapa 3
```python entrada="Tigres 2 x 1 Leões|Tigres 2 Leões|Tigres dois x 1 Leões|"
while True:
    linha = input("> ").strip()
    if not linha:
        break

    partes = linha.split()
    if len(partes) != 5 or partes[2] != "x":
        print("Use o formato: Tigres 2 x 1 Leões")
        continue
    casa, texto_casa, _, texto_fora, fora = partes
    if not (texto_casa.isdecimal() and texto_fora.isdecimal()):
        print("Os gols devem ser números inteiros.")
        continue

    print("Lido:", casa, int(texto_casa), int(texto_fora), fora)
```

```saida
> Tigres 2 x 1 Leões
Lido: Tigres 2 1 Leões
> Tigres 2 Leões
Use o formato: Tigres 2 x 1 Leões
> Tigres dois x 1 Leões
Os gols devem ser números inteiros.
>
```

O `or` da primeira condição protege a segunda: se não houver cinco partes, `partes[2]` nem é consultado.
:::

### Etapa 4: conferir as regras {#etapa-4}

Dentro do mesmo laço, depois do formato, recuse times desconhecidos, um time contra si mesmo e jogos repetidos. Só então registre, com o código da etapa 2.

:::solucao Travou? Uma dica
Crie `disputados = set()` antes do laço. A cada jogo, monte o par em ordem alfabética, pergunte se ele está `in disputados` e, se não estiver, use `add`.
:::

:::solucao Ver uma solução para a etapa 4
```python
TIMES = ["Tigres", "Leões", "Raposas", "Corujas"]
disputados = set()

for casa, fora in [("Tigres", "Leões"), ("Leões", "Tigres"), ("Tigres", "Panteras"), ("Corujas", "Corujas")]:
    desconhecidos = [time for time in (casa, fora) if time not in TIMES]
    if desconhecidos:
        print("Time desconhecido:", ", ".join(desconhecidos))
        continue
    if casa == fora:
        print("Um time não joga contra si mesmo.")
        continue
    jogo = tuple(sorted([casa, fora]))
    if jogo in disputados:
        print("Esse jogo já foi registrado.")
        continue
    disputados.add(jogo)
    print("Aceito:", jogo)
```

```saida
Aceito: ('Leões', 'Tigres')
Esse jogo já foi registrado.
Time desconhecido: Panteras
Um time não joga contra si mesmo.
```

Aqui os jogos vêm de uma lista, para testar as regras sem digitar. No programa, `casa` e `fora` vêm da etapa 3.
:::

### Etapa 5: a classificação {#etapa-5}

Ordene os times pelos quatro critérios e mostre a tabela em colunas.

:::solucao Travou? Uma dica
Tuplas são comparadas item a item, e o segundo só importa quando o primeiro empata. Monte uma tupla por time com os critérios na ordem certa. Para que o **maior** venha primeiro, use o número negativo, como no capítulo de [tuplas](05-tuplas.html).
:::

:::solucao Ver uma solução para a etapa 5
```python
tabela = {
    "Tigres": {"pontos": 3, "marcados": 2, "sofridos": 1},
    "Raposas": {"pontos": 1, "marcados": 0, "sofridos": 0},
    "Corujas": {"pontos": 1, "marcados": 0, "sofridos": 0},
}

ordem = []
for time, dados in tabela.items():
    saldo = dados["marcados"] - dados["sofridos"]
    ordem.append((-dados["pontos"], -saldo, -dados["marcados"], time))
ordem.sort()

for posicao, (_, _, _, time) in enumerate(ordem, start=1):
    print(f"{posicao}. {time:<10}{tabela[time]['pontos']:>3}")
```

```saida
1. Tigres      3
2. Corujas     1
3. Raposas     1
```

Corujas e Raposas empatam em tudo, e a ordem alfabética decide. O nome não leva sinal negativo, porque ali queremos do menor para o maior.
:::

### Etapa 6: os jogos que faltam {#etapa-6}

Percorra todos os pares possíveis, sem repetir, e mostre os que não estão em `disputados`.

:::solucao Travou? Uma dica
Para o primeiro time, os adversários são todos os seguintes. Para o segundo, também. Isso é uma fatia: `TIMES[i + 1:]`, com `i` vindo de `enumerate`.
:::

:::solucao Ver uma solução para a etapa 6
```python
TIMES = ["Tigres", "Leões", "Raposas", "Corujas"]
disputados = {("Leões", "Tigres"), ("Corujas", "Raposas")}

faltam = []
for i, casa in enumerate(TIMES):
    for fora in TIMES[i + 1:]:
        if tuple(sorted([casa, fora])) not in disputados:
            faltam.append(f"{casa} x {fora}")
print("Faltam:", ", ".join(faltam) if faltam else "nenhum jogo")
```

```saida
Faltam: Tigres x Raposas, Tigres x Corujas, Leões x Raposas, Leões x Corujas
```

São 6 pares para 4 times: 3 + 2 + 1. Sem a fatia, cada par apareceria duas vezes, e cada time jogaria contra si mesmo.
:::

## Solução completa {#solucao}

Junte as etapas e confira com a tabela de testes **antes** de abrir.

:::solucao Ver o programa completo
```python arquivo="campeonato.py" entrada="Tigres 2 x 1 Leões|Leões 1 x 1 Tigres|Raposas 0 x 0 Corujas|"
"""Classificação de um campeonato a partir dos resultados digitados."""

TIMES = ["Tigres", "Leões", "Raposas", "Corujas"]
PONTOS_VITORIA = 3
PONTOS_EMPATE = 1

tabela = {time: {"pontos": 0, "jogos": 0, "marcados": 0, "sofridos": 0} for time in TIMES}
disputados = set()

print("=== CAMPEONATO ===")
print("Times:", ", ".join(TIMES))
print("Digite cada resultado como: Tigres 2 x 1 Leões")
print("Enter, sem nada, encerra e mostra a classificação.")

while True:
    linha = input("> ").strip()
    if not linha:
        break

    # Formato
    partes = linha.split()
    if len(partes) != 5 or partes[2] != "x":
        print("Use o formato: Tigres 2 x 1 Leões")
        continue
    casa, texto_casa, _, texto_fora, fora = partes
    if not (texto_casa.isdecimal() and texto_fora.isdecimal()):
        print("Os gols devem ser números inteiros.")
        continue

    # Regras
    desconhecidos = [time for time in (casa, fora) if time not in tabela]
    if desconhecidos:
        print("Time desconhecido:", ", ".join(desconhecidos))
        continue
    if casa == fora:
        print("Um time não joga contra si mesmo.")
        continue
    jogo = tuple(sorted([casa, fora]))
    if jogo in disputados:
        print("Esse jogo já foi registrado.")
        continue

    # Registro
    disputados.add(jogo)
    gols_casa = int(texto_casa)
    gols_fora = int(texto_fora)
    for time, feitos, levados in [(casa, gols_casa, gols_fora), (fora, gols_fora, gols_casa)]:
        dados = tabela[time]
        dados["jogos"] += 1
        dados["marcados"] += feitos
        dados["sofridos"] += levados
        if feitos > levados:
            dados["pontos"] += PONTOS_VITORIA
        elif feitos == levados:
            dados["pontos"] += PONTOS_EMPATE

# Classificação: mais pontos, maior saldo, mais gols e, por fim, ordem alfabética
ordem = []
for time, dados in tabela.items():
    saldo = dados["marcados"] - dados["sofridos"]
    ordem.append((-dados["pontos"], -saldo, -dados["marcados"], time))
ordem.sort()

print(f"\n   {'Time':<10}{'P':>3}{'J':>3}{'Saldo':>7}")
for posicao, (_, saldo_negativo, _, time) in enumerate(ordem, start=1):
    dados = tabela[time]
    print(f"{posicao}. {time:<10}{dados['pontos']:>3}{dados['jogos']:>3}{-saldo_negativo:>7}")

faltam = []
for i, casa in enumerate(TIMES):
    for fora in TIMES[i + 1:]:
        if tuple(sorted([casa, fora])) not in disputados:
            faltam.append(f"{casa} x {fora}")
print("\nFaltam:", ", ".join(faltam) if faltam else "nenhum jogo")
```

```saida
=== CAMPEONATO ===
Times: Tigres, Leões, Raposas, Corujas
Digite cada resultado como: Tigres 2 x 1 Leões
Enter, sem nada, encerra e mostra a classificação.
> Tigres 2 x 1 Leões
> Leões 1 x 1 Tigres
Esse jogo já foi registrado.
> Raposas 0 x 0 Corujas
> 

   Time        P  J  Saldo
1. Tigres      3  1      1
2. Corujas     1  1      0
3. Raposas     1  1      0
4. Leões       0  1     -1

Faltam: Tigres x Raposas, Tigres x Corujas, Leões x Raposas, Leões x Corujas
```

**Análise.**

- As recusas vêm primeiro, cada uma com `continue`. Quem chega ao registro é um jogo válido.
- Nada é alterado antes da última verificação. Um jogo recusado não deixa pontos pela metade.
- Os pontos são somados a cada jogo, e o saldo é calculado no final. Guardar também o saldo criaria dois números que precisam concordar.
- O laço principal passa de trinta linhas. Separar a leitura, as regras e o registro em partes com nome é o assunto do [módulo 4](/modulos/04-funcoes/01-o-que-sao-funcoes.html).
:::

## Testes {#testes}

| Entrada | Resultado esperado | O que verifica |
|---|---|---|
| (vazio) | Todos com zero, em ordem alfabética, e seis jogos faltando | nenhum jogo |
| `Tigres 2 x 1 Leões` | Tigres com 3 pontos, Leões com 0 | vitória do primeiro |
| `Tigres 0 x 1 Leões` | Leões com 3 pontos | vitória do segundo |
| `Tigres 1 x 1 Leões` | 1 ponto para cada | empate |
| `Leões 1 x 0 Tigres` depois de `Tigres 1 x 1 Leões` | recusa, e a tabela não muda | jogo repetido ao contrário |
| `Tigres 2 Leões` | recusa por formato | partes faltando |
| `Tigres -1 x 0 Leões` | recusa por número | sinal |
| `Tigres 1 x 0 Panteras` | recusa por time | time desconhecido |
| `Tigres 1 x 0 Tigres` | recusa | mesmo time |

Acrescente uma conferência geral: com todos os jogos registrados, a soma dos saldos de todos os times precisa ser zero. Por quê?

:::solucao Resposta
Cada gol soma 1 no saldo de um time e tira 1 do saldo de outro. Se a soma não for zero, algum gol foi contado de um lado só.
:::

## Desafios extras {#desafios}

:::exercicio basico Aproveitamento
Acrescente uma coluna com o aproveitamento: os pontos conquistados divididos pelos pontos possíveis (3 por jogo), em porcentagem. Cuidado com quem ainda não jogou.

:::solucao
```python
for pontos, jogos in [(3, 1), (4, 2), (0, 0)]:
    aproveitamento = pontos / (jogos * 3) if jogos > 0 else 0
    print(f"{aproveitamento:.0%}")
```

```saida
100%
67%
0%
```

Sem o teste, um time sem jogos causaria `ZeroDivisionError`.
:::
:::

:::exercicio intermediario Aceitar maiúsculas e minúsculas
Aceite `tigres 2 X 1 LEÕES`, mas mostre sempre o nome oficial do time.

:::solucao
```python
TIMES = ["Tigres", "Leões", "Raposas", "Corujas"]
oficiais = {time.lower(): time for time in TIMES}

for digitado in ["tigres", "LEÕES", "panteras"]:
    print(digitado, "->", oficiais.get(digitado.lower()))
```

```saida
tigres -> Tigres
LEÕES -> Leões
panteras -> None
```

O dicionário liga a forma simplificada à oficial. Compare pela primeira e mostre a segunda. Para o `x`, use `partes[2].lower() != "x"`.
:::
:::

:::exercicio desafiador Desfazer o último jogo
Acrescente o comando `desfazer`, que retira o último resultado registrado. O que é preciso guardar para isso ser possível?

:::solucao
Guarde os **jogos** em uma lista e calcule a tabela a partir deles, só no final. Desfazer vira um `pop`:

```python
jogos = [("Tigres", 2, 1, "Leões"), ("Raposas", 0, 0, "Corujas")]

jogos.pop()

pontos = {}
for casa, gols_casa, gols_fora, fora in jogos:
    for time, feitos, levados in [(casa, gols_casa, gols_fora), (fora, gols_fora, gols_casa)]:
        ganhos = 3 if feitos > levados else 1 if feitos == levados else 0
        pontos[time] = pontos.get(time, 0) + ganhos
print(pontos)
```

```saida
{'Tigres': 3, 'Leões': 0}
```

O conjunto `disputados` também pode ser derivado de `jogos`. A outra saída seria subtrair pontos e gols com cuidado, e qualquer esquecimento deixaria a tabela errada. Guardar os fatos e calcular o resto é uma ideia que voltará no [projeto de estoque](/modulos/05-poo/23-projeto-estoque.html).
:::
:::

## Lista de conclusão {#conclusao}

- Todos os testes da tabela passam, e nenhuma entrada encerra o programa com um traceback.
- Uma linha recusada nunca altera a tabela.
- Você consegue dizer por que `tabela` é um dicionário e `disputados`, um conjunto.

Guarde o arquivo. Depois do capítulo de [organização de funções](/modulos/04-funcoes/13-organizacao.html), reescreva o programa com uma função para ler a linha, uma para registrar o jogo e uma para montar a classificação.

## Conteúdos relacionados {#relacionados}

- [Exercícios do módulo 3](18-exercicios.html)
- [Estruturas aninhadas](12-estruturas-aninhadas.html)
- [Todos os projetos](/projetos.html)
- Documentação oficial: [estruturas de dados](https://docs.python.org/pt-br/3/tutorial/datastructures.html), no tutorial
