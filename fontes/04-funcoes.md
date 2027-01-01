=== modulos/04-funcoes/01-o-que-sao-funcoes.html | O que são funções e por que utilizá-las | Dar um nome a um trecho de código para usá-lo quantas vezes for preciso, sem copiá-lo e sem precisar lembrar como ele funciona por dentro.
## Antes de começar {#antes-de-comecar}

Três problemas do módulo 3, para resolver sem consultar. Se dois deles travarem, revise os capítulos indicados antes de seguir.

:::exercicio basico Aquecimento: dias quentes
Com `maximas = [31, 18, 25, 36, 22]`, crie outra lista só com as temperaturas acima de 24.

:::solucao
```python
maximas = [31, 18, 25, 36, 22]
quentes = [graus for graus in maximas if graus > 24]
print(quentes)
```

```saida
[31, 25, 36]
```

Para revisar: [list comprehension](/modulos/03-estruturas-de-dados/10-list-comprehension.html).
:::
:::

:::exercicio basico Aquecimento: figurinhas repetidas
Com `figurinhas = [12, 7, 12, 30, 7, 12]`, conte quantas há de cada número e mostre só os números repetidos.

:::solucao
```python
figurinhas = [12, 7, 12, 30, 7, 12]

contagem = {}
for numero in figurinhas:
    contagem[numero] = contagem.get(numero, 0) + 1

for numero, quantidade in contagem.items():
    if quantidade > 1:
        print(numero, "aparece", quantidade, "vezes")
```

```saida
12 aparece 3 vezes
7 aparece 2 vezes
```

Para revisar: [dicionários](/modulos/03-estruturas-de-dados/07-dicionarios.html) e [métodos de dicionários](/modulos/03-estruturas-de-dados/08-metodos-de-dicionarios.html).
:::
:::

:::exercicio basico Aquecimento: o filme mais longo
Mostre o título do filme mais longo da lista abaixo, usando um laço.

```python
filmes = [
    {"titulo": "Aurora", "minutos": 94},
    {"titulo": "Maré Alta", "minutos": 131},
    {"titulo": "O Farol", "minutos": 109},
]
```

:::solucao
```python
filmes = [
    {"titulo": "Aurora", "minutos": 94},
    {"titulo": "Maré Alta", "minutos": 131},
    {"titulo": "O Farol", "minutos": 109},
]

mais_longo = filmes[0]
for filme in filmes:
    if filme["minutos"] > mais_longo["minutos"]:
        mais_longo = filme
print(mais_longo["titulo"])
```

```saida
Maré Alta
```

Para revisar: [listas de dicionários](/modulos/03-estruturas-de-dados/13-listas-de-dicionarios.html).
:::
:::

## O que é {#o-que-e}

Uma **função** é um bloco de código com nome, que realiza uma tarefa quando é **chamado**. Ela pode receber dados e pode devolver um resultado.

Você já usa funções desde o primeiro capítulo: `print`, `input`, `len`, `sum`, `sorted`. Alguém as escreveu uma vez, e milhões de programas as usam sem conhecer o código delas. Neste módulo, você passa a escrever as suas.

```python
def calcular_desconto(preco, percentual):
    return preco * percentual / 100


print(calcular_desconto(200, 15))
print(calcular_desconto(80, 5))
```

```saida
30.0
4.0
```

## Por que existe {#por-que-existe}

Considere um programa que mostra o preço final de três produtos, sem funções:

```python
preco = 200.0
final = preco - preco * 15 / 100
if final < 0:
    final = 0.0
print(f"Mochila: R$ {final:.2f}")

preco = 80.0
final = preco - preco * 5 / 100
if final < 0:
    final = 0.0
print(f"Caderno: R$ {final:.2f}")

preco = 35.0
final = preco - preco * 10 / 10
if final < 0:
    final = 0.0
print(f"Caneta: R$ {final:.2f}")
```

```saida
Mochila: R$ 170.00
Caderno: R$ 76.00
Caneta: R$ 0.00
```

A caneta saiu de graça. No terceiro bloco, alguém digitou `10` em vez de `100`. Ao ler três blocos quase iguais, é fácil não notar. Com uma função, a regra existe em **um** lugar:

```python
def preco_final(preco, percentual):
    final = preco - preco * percentual / 100
    return max(final, 0.0)


for nome, preco, percentual in [("Mochila", 200, 15), ("Caderno", 80, 5), ("Caneta", 35, 10)]:
    print(f"{nome}: R$ {preco_final(preco, percentual):.2f}")
```

```saida
Mochila: R$ 170.00
Caderno: R$ 76.00
Caneta: R$ 31.50
```

| Benefício | O que significa na prática |
|---|---|
| **Reutilização** | Escreve-se uma vez e usa-se em qualquer lugar |
| **Correção em um ponto só** | Mudou a regra? Altera-se uma linha |
| **Leitura** | `preco_final(preco, percentual)` diz o que acontece sem mostrar como |
| **Teste** | Um trecho com entrada e saída claras pode ser verificado isoladamente |
| **Divisão do trabalho** | Um problema grande vira vários pequenos |

:::analogia Comparação: a receita dentro da receita
Uma receita de torta diz "prepare a massa básica (página 12)". Quem escreveu não repetiu os passos da massa em cada torta. Se a massa for melhorada, todas as tortas melhoram. E quem lê a receita da torta entende o conjunto sem se perder nos detalhes da massa.
:::

## Como funciona {#como-funciona}

Há dois momentos distintos:

1. **Definição.** Com `def`, o Python registra o nome e guarda o bloco. **Nada do bloco é executado.**
2. **Chamada.** Ao encontrar o nome seguido de parênteses, o Python pausa onde está, executa o bloco e volta ao mesmo ponto com o resultado.

<figure class="diagrama"><svg viewBox="0 0 700 250" role="img" aria-label="O programa pausa na chamada, a função executa e devolve o valor ao ponto da chamada">
<text class="meio forte" x="155" y="22">programa</text><text class="meio forte" x="535" y="22">função dobrar</text>
<rect class="d-caixa" x="20" y="38" width="270" height="40" rx="6"/><text class="meio mono" x="155" y="63">def dobrar(numero): ...</text>
<path class="d-seta" d="M155 78V95"/>
<rect class="d-aqui" x="20" y="98" width="270" height="56" rx="6"/><text class="meio mono" x="155" y="122">a = dobrar(5)</text><text class="meio peq" x="155" y="142">pausa aqui e espera a resposta</text>
<path class="d-seta" d="M155 154V187"/>
<rect class="d-caixa" x="20" y="190" width="270" height="40" rx="6"/><text class="meio mono" x="155" y="215">print(a)</text>
<path class="d-seta" d="M290 112H417"/><text class="meio peq" x="353" y="103">envia 5</text>
<rect class="d-azul" x="420" y="60" width="230" height="140" rx="6"/><text class="meio mono" x="535" y="98">numero = 5</text><text class="meio mono" x="535" y="130">resultado = 5 * 2</text><text class="meio mono" x="535" y="162">return resultado</text>
<path class="d-seta" d="M420 143H293"/><text class="meio peq" x="355" y="163">devolve 10</text>
</svg><figcaption>A chamada é uma expressão. Depois que a função termina, dobrar(5) vale 10 naquele ponto do programa.</figcaption></figure>

Acompanhe linha a linha. As variáveis da função aparecem com o nome dela na frente e existem só enquanto ela está em execução:

:::rastreador

```python
def dobrar(numero):
    resultado = numero * 2
    return resultado

a = dobrar(5)
b = dobrar(a)
print(b)
```

```passos
A função é registrada. O bloco dela não é executado.
A linha contém uma chamada. O programa pausa e envia 5 para a função.
Dentro da função, numero vale 5. O dobro é calculado.
return devolve 10. As variáveis da função desaparecem, e a recebe o valor.
Segunda chamada, com o valor de a.
Agora numero vale 10. É uma execução nova, sem lembrança da anterior.
Devolve 20, que é guardado em b.
O programa segue normalmente.
```

:::

## Uma função é um contrato {#contrato}

Quem usa uma função só precisa saber três coisas:

1. **O que ela faz**, expresso no nome.
2. **O que ela recebe**, nos parâmetros.
3. **O que ela devolve.**

O interior pode ser reescrito por completo, e quem a usa nem percebe, desde que o contrato continue o mesmo. Essa separação entre **o que** e **como** se chama **abstração**, e é a ideia mais importante deste módulo.

## Quando criar uma função {#quando}

- O mesmo trecho aparece pela segunda vez.
- Você sentiu vontade de escrever um comentário explicando o que um bloco faz. O comentário costuma virar o nome da função.
- O trecho resolve um problema que tem nome próprio: calcular frete, validar CPF, ler um número.
- O programa principal ficou longo demais para ser lido de uma vez.

Não é preciso criar uma função para cada linha. Se o nome não disser nada além do que o código já diz, ela atrapalha.

## Exemplo prático: relatório de consumo {#exemplo-pratico}

Um programa pequeno, dividido em três funções. Leia primeiro as últimas linhas:

```python arquivo="consumo.py"
def media(valores):
    return sum(valores) / len(valores)


def classificar(consumo, referencia):
    if consumo > referencia * 1.2:
        return "alto"
    if consumo < referencia * 0.8:
        return "baixo"
    return "normal"


def mostrar_relatorio(consumos):
    referencia = media(consumos)
    print(f"Média: {referencia:.1f} kWh")
    for mes, consumo in enumerate(consumos, start=1):
        print(f"Mês {mes}: {consumo} kWh, {classificar(consumo, referencia)}")


mostrar_relatorio([180, 210, 150, 260])
```

```saida
Média: 200.0 kWh
Mês 1: 180 kWh, normal
Mês 2: 210 kWh, normal
Mês 3: 150 kWh, baixo
Mês 4: 260 kWh, alto
```

**Análise.**

- O programa principal tem **uma linha**, e ela diz o que acontece.
- Uma função pode chamar outras. `mostrar_relatorio` usa `media` e `classificar` sem saber como elas funcionam.
- Se a regra de "consumo alto" mudar de 20% para 30%, só `classificar` é alterada.
- `media` não sabe nada sobre energia. Serve para notas, temperaturas ou preços. Funções genéricas são as mais reaproveitadas.

## Erros comuns {#erros-comuns}

**Definir e esquecer de chamar.** O programa executa, não mostra nada e não dá erro. Uma função que ninguém chama nunca é executada.

**Esquecer os parênteses.** `media` é a função. `media(notas)` é o resultado dela. Sem os parênteses, `print(media)` mostra algo como `<function media at 0x000001F2...>`.

**Chamar antes de definir:**

```python erro="NameError"
saudar()


def saudar():
    print("Olá")
```

O arquivo é executado de cima para baixo. Na primeira linha, o nome `saudar` ainda não existe.

## Boas práticas {#boas-praticas}

- Uma função, uma tarefa. Se a descrição dela precisa de "e", talvez sejam duas.
- Deixe duas linhas em branco entre funções, como recomenda a PEP 8.
- Coloque as definições no início do arquivo e o programa principal no final.

## Exercícios {#exercicios}

:::exercicio basico Sua primeira função
Escreva `linha()`, que mostra 20 traços. Use-a antes e depois do texto `Relatório`.

:::solucao
```python
def linha():
    print("-" * 20)


linha()
print("Relatório")
linha()
```

```saida
--------------------
Relatório
--------------------
```

Para trocar o traço por outro sinal, basta alterar um lugar.
:::
:::

:::exercicio basico Leia as chamadas
Sem executar, diga o que é exibido:

```python
def avisar():
    print("B")

print("A")
avisar()
print("C")
avisar()
```

:::solucao
A, B, C, B, um por linha. A definição não exibe nada. Cada chamada executa o bloco e devolve o controle para a linha seguinte.
:::
:::

:::exercicio intermediario Encontre a função escondida
O programa repete um trecho. Identifique o que muda e o que permanece, e reescreva com uma função.

```python
notas_ana = [7, 9, 8]
media = sum(notas_ana) / len(notas_ana)
print("Ana:", "aprovada" if media >= 7 else "em recuperação")
notas_rui = [5, 6, 8]
media = sum(notas_rui) / len(notas_rui)
print("Rui:", "aprovado" if media >= 7 else "em recuperação")
```

:::solucao
Mudam o nome e as notas, que serão os parâmetros. Permanecem o cálculo e a regra de aprovação.

```python
def situacao(notas):
    media = sum(notas) / len(notas)
    return "aprovação" if media >= 7 else "recuperação"


print("Ana:", situacao([7, 9, 8]))
print("Rui:", situacao([5, 6, 8]))
```

```saida
Ana: aprovação
Rui: recuperação
```

A função **devolve** a situação em vez de exibi-la. Assim ela serve também para contar aprovados ou gravar em um arquivo. O capítulo sobre [`return`](03-return.html) desenvolve essa ideia.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Definição com def, parâmetros e argumentos](02-def-e-parametros.html)
- [Desenvolvimento de algoritmos em Python](/modulos/02-fundamentos/24-desenvolvimento-de-algoritmos.html)
- Documentação oficial: [definindo funções](https://docs.python.org/pt-br/3/tutorial/controlflow.html#defining-functions)

=== modulos/04-funcoes/02-def-e-parametros.html | Definição com def, parâmetros e argumentos | A sintaxe completa de uma função e o caminho que os dados percorrem até chegar a ela.
## Sintaxe {#sintaxe}

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Partes de uma função: palavra def, nome, parâmetros, dois-pontos, corpo recuado e return">
<rect class="d-caixa" x="150" y="62" width="400" height="112" rx="6"/>
<text class="mono" style="font-size:16px" x="170" y="95">def area(base, altura):</text><text class="mono" style="font-size:16px" x="208" y="125">resultado = base * altura</text><text class="mono" style="font-size:16px" x="208" y="155">return resultado</text>
<path class="d-linha" d="M185 78V40"/><text class="meio peq" x="185" y="32">palavra-chave</text>
<path class="d-linha" d="M230 78V52H290V40"/><text class="meio peq" x="290" y="32">nome</text>
<path class="d-linha" d="M320 78V56H400V40"/><text class="meio peq" x="400" y="32">parâmetros</text>
<path class="d-linha" d="M394 90H575"/><text class="peq" x="582" y="94">dois-pontos</text>
<path class="d-linha" d="M200 112V162"/><path class="d-linha" d="M200 137H132"/><text class="peq" x="22" y="134">corpo, recuado</text><text class="peq" x="22" y="150">4 espaços</text>
<path class="d-linha" d="M290 162V200"/><text class="meio peq" x="290" y="218">valor devolvido (opcional)</text>
</svg><figcaption>A primeira linha se chama assinatura. Ela contém tudo que é preciso saber para usar a função.</figcaption></figure>

```texto
def nome_da_funcao(parâmetro_1, parâmetro_2):
    corpo da função
    return resultado
```

- Os parênteses são obrigatórios, mesmo sem parâmetros: `def limpar_tela():`.
- O corpo termina quando o recuo termina.
- O corpo não pode ficar vazio. Use `pass` enquanto não o escreve.

## Parâmetro e argumento {#parametro-e-argumento}

As duas palavras são usadas como sinônimos em conversas, mas têm significados diferentes, e as mensagens de erro respeitam a diferença:

| Termo | O que é | Onde aparece |
|---|---|---|
| **Parâmetro** | O nome da variável que receberá o valor | Na definição: `def area(base, altura)` |
| **Argumento** | O valor enviado | Na chamada: `area(5, 3)` |

```python
def area(base, altura):
    return base * altura


largura = 5
print(area(largura, 3))
print(area(2 + 2, area(1, 2)))
```

```saida
15
8
```

- Os argumentos podem ser valores, variáveis ou expressões. Todos são calculados **antes** de a função começar.
- O nome da variável de fora (`largura`) não precisa coincidir com o do parâmetro (`base`). O que viaja é o valor, e não o nome.
- Uma chamada pode ser argumento de outra. A de dentro é resolvida primeiro.

## A quantidade precisa coincidir {#quantidade}

```python erro="TypeError"
def area(base, altura):
    return base * altura


print(area(5))
```

A mensagem diz exatamente o que faltou: `area() missing 1 required positional argument: 'altura'`. Com argumentos demais, ela seria `area() takes 2 positional arguments but 3 were given`.

O Python **não** confere os tipos. `area("oi", 3)` devolve `"oioioi"`, porque texto vezes número é uma operação válida. As [anotações de tipo](12-type-hints.html) ajudam a perceber esses enganos.

## O que acontece com os dados enviados {#referencias}

Cada parâmetro é um nome novo que passa a se referir ao **mesmo objeto** enviado. Nada é copiado. É a mesma regra da atribuição, vista em [Referências de objetos](/modulos/03-estruturas-de-dados/15-referencias.html), e tem as mesmas consequências:

:::rastreador

```python
def incluir(lista, item):
    lista.append(item)

def trocar(lista):
    lista = ["outra"]

compras = ["pão"]
incluir(compras, "leite")
trocar(compras)
print(compras)
```

```passos
A primeira função é registrada.
A segunda também.
Uma lista com um item.
A chamada envia a lista, e não uma cópia dela.
Dentro de incluir, lista é outro nome para a mesma lista. append altera o objeto, e compras mostra a mudança.
Agora a lista é enviada para trocar.
Aqui há uma reatribuição: o nome lista passa a apontar para outro objeto. compras não é afetada.
Resultado: a alteração aparece, e a reatribuição não.
```

:::

| Dentro da função | Efeito para quem chamou |
|---|---|
| Alterar o objeto: `lista.append(x)`, `d["a"] = 1` | **Visível** fora |
| Reatribuir o parâmetro: `lista = [...]`, `n += 1` com número | Nenhum |

Números, textos e tuplas são imutáveis, então uma função nunca consegue modificá-los para quem chamou. Listas, dicionários e conjuntos, sim. Se isso não for desejado, **não altere o que recebeu**: construa e devolva um objeto novo.

```python
def com_desconto(precos, percentual):
    return [preco * (1 - percentual / 100) for preco in precos]


tabela = [100.0, 250.0]
print(com_desconto(tabela, 10))
print(tabela)
```

```saida
[90.0, 225.0]
[100.0, 250.0]
```

## Nomes de funções {#nomes}

Uma função faz algo, então o nome deve ser um **verbo** ou uma pergunta, em minúsculas e com sublinhados:

| Tipo | Exemplos |
|---|---|
| Executa uma ação | `salvar_pedido`, `enviar_email` |
| Calcula e devolve | `calcular_frete`, `contar_vogais` |
| Responde sim ou não | `eh_par`, `tem_estoque`, `email_valido` |
| Converte | `celsius_para_fahrenheit` |

Quando o resultado é a própria identidade da função, um substantivo também funciona: `media(notas)`, `area(base, altura)`. Evite nomes vagos como `processar`, `fazer` ou `funcao1`.

## Exemplo prático: orçamento de pintura {#exemplo-pratico}

```python arquivo="pintura.py"
import math

RENDIMENTO = 10          # m² por litro, por demão
LITROS_POR_LATA = 3.6


def area_das_paredes(comprimento, largura, altura):
    return 2 * (comprimento + largura) * altura


def latas_necessarias(area, demaos):
    litros = area * demaos / RENDIMENTO
    return math.ceil(litros / LITROS_POR_LATA)


def mostrar_orcamento(comodo, comprimento, largura, altura, preco_lata):
    area = area_das_paredes(comprimento, largura, altura)
    latas = latas_necessarias(area, 2)
    print(f"{comodo}: {area:.1f} m², {latas} lata(s), R$ {latas * preco_lata:.2f}")


mostrar_orcamento("Sala", 5, 4, 2.7, 129.90)
mostrar_orcamento("Quarto", 3, 3, 2.7, 129.90)
```

```saida
Sala: 48.6 m², 3 lata(s), R$ 389.70
Quarto: 32.4 m², 2 lata(s), R$ 259.80
```

**Análise.**

- Cada função usa só o que recebe e as constantes do topo.
- `math.ceil` arredonda para cima, porque não se compra meia lata.
- `mostrar_orcamento` tem cinco parâmetros. É o limite do confortável: em `("Sala", 5, 4, 2.7, 129.90)` já é difícil saber qual número é qual. Os [argumentos nomeados](04-posicionais-e-nomeados.html) resolvem isso.
- O número 2, de demãos, está fixo dentro da função. Se um cliente quiser três, será preciso alterar o código. Um [parâmetro padrão](05-parametros-padrao.html) seria melhor.

## Alternativas {#alternativas}

Quando a lista de parâmetros cresce, considere:

| Situação | Alternativa |
|---|---|
| Os dados formam um registro | Receber um dicionário ou um [objeto](/modulos/05-poo/18-dataclasses.html), assunto do módulo 5 |
| Alguns valores quase nunca mudam | Parâmetros padrão |
| A função faz coisas demais | Dividi-la |

## Erros comuns {#erros-comuns}

**Pedir os dados dentro da função.** Uma função `area()` que chama `input` só serve para quem digita. Receba parâmetros e deixe a leitura por conta de quem chama.

**Trocar a ordem dos argumentos.** `area_das_paredes(2.7, 5, 4)` não dá erro, mas calcula outra coisa.

**Sobrescrever o parâmetro.** `def saudar(nome): nome = "Ana"` ignora o que foi enviado.

**Usar o nome de uma função embutida.** `def sum(a, b)` esconde a função original no resto do arquivo.

## Boas práticas {#boas-praticas}

- De zero a três parâmetros é o ideal. Acima de cinco, repense.
- Coloque primeiro o dado principal e depois os que ajustam o comportamento.
- Não altere listas e dicionários recebidos, a menos que esse seja o propósito declarado da função.

## Exercícios {#exercicios}

:::exercicio basico Apresentação
Escreva `apresentar(nome, cidade)`, que mostra `Ana mora em Belém.` Chame-a para duas pessoas.

:::solucao
```python
def apresentar(nome, cidade):
    print(f"{nome} mora em {cidade}.")


apresentar("Ana", "Belém")
apresentar("Rui", "Natal")
```

```saida
Ana mora em Belém.
Rui mora em Natal.
```
:::
:::

:::exercicio basico Repetir uma frase
Escreva `repetir(texto, vezes)`, que mostra o texto a quantidade pedida de vezes, uma por linha.

:::solucao
```python
def repetir(texto, vezes):
    for _ in range(vezes):
        print(texto)


repetir("Respire.", 3)
```

```saida
Respire.
Respire.
Respire.
```

O corpo de uma função aceita tudo que você já conhece: laços, condições e variáveis.
:::
:::

:::exercicio basico Cerca do terreno
Escreva `perimetro(largura, comprimento)`, que devolve quantos metros de cerca são necessários para um terreno retangular. Teste com 10 por 25.

:::solucao
```python
def perimetro(largura, comprimento):
    return 2 * (largura + comprimento)


print(perimetro(10, 25))
```

```saida
70
```
:::
:::

:::exercicio basico Conversores
Escreva `celsius_para_fahrenheit(celsius)` e `km_para_milhas(km)` (1 km = 0,621371 milha), devolvendo o resultado. Teste com 25 °C e 10 km.

:::solucao
```python
def celsius_para_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def km_para_milhas(km):
    return km * 0.621371


print(celsius_para_fahrenheit(25))
print(round(km_para_milhas(10), 2))
```

```saida
77.0
6.21
```

O arredondamento fica **fora** da função. Se ela arredondasse, quem precisasse de mais precisão não teria como obtê-la.
:::
:::

:::exercicio intermediario Contador de vogais
Escreva `contar_vogais(texto)`, que devolve a quantidade de vogais, com ou sem acento, em maiúsculas ou minúsculas. Use-a para descobrir qual palavra de uma lista tem mais vogais.

:::solucao
```python
def contar_vogais(texto):
    return sum(1 for letra in texto.lower() if letra in "aeiouáéíóúâêôãõà")


palavras = ["Python", "Ação", "Estudioso", "Uau"]
for palavra in palavras:
    print(palavra, contar_vogais(palavra))
print("Mais vogais:", max(palavras, key=contar_vogais))
```

```saida
Python 1
Ação 3
Estudioso 5
Uau 3
Mais vogais: Estudioso
```

Na última linha, a sua função é usada como critério, do mesmo modo que `len` em [Métodos de listas](/modulos/03-estruturas-de-dados/04-metodos-de-listas.html#key).
:::
:::

:::exercicio desafiador A função que estraga os dados
`normalizar` deveria devolver as notas em porcentagem da maior, mas a lista original também muda. Explique e corrija.

```python
def normalizar(notas):
    maior = max(notas)
    for i in range(len(notas)):
        notas[i] = notas[i] / maior * 100
    return notas
```

:::solucao
`notas` é a mesma lista de quem chamou, e `notas[i] = ...` altera esse objeto. A função devolve um resultado **e** modifica a entrada, o que ninguém espera. Construa uma lista nova:

```python
def normalizar(notas):
    maior = max(notas)
    return [nota / maior * 100 for nota in notas]


originais = [5, 10, 8]
print(normalizar(originais))
print(originais)
```

```saida
[50.0, 100.0, 80.0]
[5, 10, 8]
```

Copiar a lista no início da função também resolveria. A comprehension é mais curta e deixa evidente que nada é alterado.
:::
:::

## Conteúdos relacionados {#relacionados}

- [return e a diferença para print](03-return.html)
- [Argumentos posicionais e nomeados](04-posicionais-e-nomeados.html)
- [Referências de objetos](/modulos/03-estruturas-de-dados/15-referencias.html)
- Documentação oficial: [definições de função](https://docs.python.org/pt-br/3/reference/compound_stmts.html#function-definitions)

=== modulos/04-funcoes/03-return.html | return e a diferença para print | Mostrar um valor na tela e devolvê-lo ao programa são coisas diferentes. Confundi-las é o tropeço mais comum de quem começa com funções.
## O que é {#o-que-e}

`return` encerra a função e **devolve um valor** ao ponto em que ela foi chamada. A partir daí, a chamada inteira passa a valer esse resultado.

```python
def dobro(n):
    return n * 2


x = dobro(4) + 1
print(x)
```

```saida
9
```

## return e print {#return-e-print}

`print` escreve para uma **pessoa** ler. `return` entrega um valor para o **programa** usar.

<figure class="diagrama"><svg viewBox="0 0 700 215" role="img" aria-label="print envia o valor para a tela, onde ele termina; return envia o valor de volta para o programa, que pode reutilizá-lo">
<text class="forte" x="10" y="22">Com print</text><rect class="d-azul" x="10" y="40" width="130" height="50" rx="6"/><text class="meio" x="75" y="70">função</text><path class="d-seta" d="M140 65H217"/><text class="meio peq" x="179" y="56">10</text><rect class="d-caixa" x="220" y="40" width="130" height="50" rx="6"/><text class="meio" x="285" y="70">tela</text><text class="peq" x="370" y="61">O valor termina aqui.</text><text class="peq" x="370" y="79">O programa recebe None.</text>
<path class="d-guia" d="M10 112H690"/>
<text class="forte" x="10" y="140">Com return</text><rect class="d-azul" x="10" y="155" width="130" height="50" rx="6"/><text class="meio" x="75" y="185">função</text><path class="d-seta" d="M140 180H217"/><text class="meio peq" x="179" y="171">10</text><rect class="d-aqui" x="220" y="155" width="130" height="50" rx="6"/><text class="meio" x="285" y="185">programa</text><path class="d-seta" d="M350 180H407"/><text class="peq" x="415" y="166">guardar em variável, somar, comparar,</text><text class="peq" x="415" y="184">gravar em arquivo, enviar pela internet,</text><text class="peq" x="415" y="202">e também mostrar com print</text>
</svg><figcaption>Quem recebe um valor escolhe o que fazer com ele. Quem recebe um texto na tela não pode fazer mais nada.</figcaption></figure>

```python
def somar_mostrando(a, b):
    print(a + b)


def somar(a, b):
    return a + b


primeiro = somar_mostrando(2, 3)
segundo = somar(2, 3)
print("primeiro:", primeiro)
print("segundo:", segundo)
```

```saida
5
primeiro: None
segundo: 5
```

A primeira função mostrou 5 e devolveu `None`. Usar `primeiro` em uma conta geraria `TypeError`.

| | `print(valor)` | `return valor` |
|---|---|---|
| Destino | A tela | Quem chamou |
| Encerra a função | Não | Sim |
| O valor pode ser reutilizado | Não | Sim |
| Quantas vezes por chamada | Várias | Uma |

:::nota Por que no interpretador os dois parecem iguais?
O modo interativo exibe automaticamente o valor de cada expressão. Por isso `somar(2, 3)` e `somar_mostrando(2, 3)` mostram 5. Em um arquivo, só o segundo mostraria algo.
:::

## Funções sem return {#sem-return}

Toda função devolve alguma coisa. Se não houver `return`, ou se ele não tiver valor, o resultado é `None`. É o caso das funções que existem para **agir**, e não para calcular: `print`, `lista.append`, `lista.sort`.

O defeito clássico é um caminho esquecido:

```python
def desconto(categoria):
    if categoria == "estudante":
        return 0.5
    if categoria == "idoso":
        return 0.4


print(desconto("estudante"))
print(desconto("comum"))
```

```saida
0.5
None
```

Para `"comum"`, nenhuma condição foi atendida, e a função terminou sem devolver um número. O erro só apareceria mais tarde, em uma conta. Garanta que **todos os caminhos** devolvam um valor do mesmo tipo: aqui, falta `return 0.0` no final.

## return encerra a função {#encerra}

Nada depois de um `return` executado é alcançado. Isso permite tratar os casos especiais primeiro e deixar o caso normal sem recuo. A técnica se chama **retorno antecipado** ou cláusula de guarda:

```python
def calcular_frete(peso, distancia):
    if peso <= 0 or distancia <= 0:
        return None
    if peso > 30:
        return None
    if distancia < 10:
        return 0.0
    return 8.0 + peso * 0.5 + distancia * 0.1


for peso, distancia in [(2, 5), (4, 100), (50, 20), (0, 10)]:
    print(peso, distancia, calcular_frete(peso, distancia))
```

```saida
2 5 0.0
4 100 20.0
50 20 None
0 10 None
```

Compare com a alternativa: quatro níveis de `if` e `else` aninhados. Observe também a distinção entre `0.0` (frete grátis) e `None` (entrega impossível). São respostas diferentes e precisam de valores diferentes.

### Sair de laços {#sair-de-lacos}

`return` encerra a função inteira, não importa quantos laços estejam abertos. É a solução limpa para o problema de [sair de dois laços](/modulos/02-fundamentos/21-aninhadas.html#sair-de-dois):

```python
def primeiro_livre(sala):
    for fileira, poltronas in enumerate(sala, start=1):
        for numero, estado in enumerate(poltronas, start=1):
            if estado == "O":
                return fileira, numero
    return None


print(primeiro_livre(["XXX", "XOX", "OXX"]))
print(primeiro_livre(["XX", "XX"]))
```

```saida
(2, 2)
None
```

O `return None` fica **depois** dos laços, no recuo da função. Colocá-lo dentro do laço, em um `else`, é um erro frequente: a função desistiria no primeiro item que não servisse.

## Devolver vários valores {#varios}

Uma vírgula cria uma tupla, que pode ser [desempacotada](/modulos/03-estruturas-de-dados/05-tuplas.html#desempacotamento) por quem chamou:

```python
def resumir(valores):
    return min(valores), max(valores), sum(valores) / len(valores)


menor, maior, media = resumir([4, 9, 2, 7])
print(menor, maior, media)
```

```saida
2 9 5.5
```

Até três valores, a tupla é prática. Com mais, prefira um dicionário, para que quem chama não dependa da ordem.

## Separar cálculo e exibição {#separar}

A consequência prática de tudo isso é uma regra de projeto: **funções que calculam devolvem, e funções que exibem não calculam**. Uma função que só depende dos parâmetros e só devolve um resultado, sem alterar nada fora dela, é chamada de **função pura**. É a mais fácil de entender, testar e reutilizar.

## Exemplo prático: leitura validada {#exemplo-pratico}

No módulo 2, o [padrão de validação](/modulos/02-fundamentos/23-validacao.html#padrao-completo) precisava ser repetido para cada dado. Agora ele cabe em uma função:

```python arquivo="cadastro_atleta.py" entrada="quinze|15|1,75|-2|62,5"
import math


def ler_numero(mensagem, minimo, maximo):
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            numero = float(texto)
        except ValueError:
            print("Digite apenas o número.")
            continue
        if math.isfinite(numero) and minimo <= numero <= maximo:
            return numero
        print(f"O valor deve estar entre {minimo} e {maximo}.")


idade = int(ler_numero("Idade: ", 5, 100))
altura = ler_numero("Altura (m): ", 0.8, 2.5)
peso = ler_numero("Peso (kg): ", 15, 300)
print(f"{idade} anos, IMC {peso / altura ** 2:.1f}")
```

```saida
Idade: quinze
Digite apenas o número.
Idade: 15
Altura (m): 1,75
Peso (kg): -2
O valor deve estar entre 15 e 300.
Peso (kg): 62,5
15 anos, IMC 20.4
```

**Análise.**

- O `return` dentro do `while True` substitui o `break`: sai do laço e da função e entrega o valor.
- O programa principal lê três dados em três linhas, todos validados.
- Quem chama `ler_numero` tem uma **garantia**: o valor devolvido é um número dentro dos limites. Não é preciso verificar de novo.
- `int(...)` descarta as casas decimais. Alguém que digite `15,9` será registrado com 15 anos. Uma versão mais rigorosa teria uma função `ler_inteiro`.

## Conferir uma função com assert {#assert}

Uma função que devolve um valor pode ser conferida pelo próprio programa. `assert condição` não faz nada se a condição for verdadeira:

```python
def eh_par(n):
    return n % 2 == 0


assert eh_par(4)
assert not eh_par(7)
assert eh_par(0)
print("Tudo certo")
```

```saida
Tudo certo
```

Se for falsa, o programa para naquela linha com `AssertionError`. O texto depois da vírgula é opcional e aparece na mensagem:

```python erro="AssertionError"
def dobro(n):
    return n + 2


assert dobro(2) == 4
assert dobro(5) == 10, "dobro de 5 deveria ser 10"
```

O primeiro teste passou por coincidência, porque 2 + 2 e 2 × 2 dão o mesmo resultado. O segundo revelou o defeito. Por isso, teste com mais de um valor, e inclua o zero, o vazio e os limites.

:::atencao assert é para conferir o seu código, e não os dados da pessoa
O Python pode ser executado em um modo que ignora todos os `assert` (`python -O`). Para recusar o que alguém digitou, use `if`. Os testes automatizados, com ferramentas próprias, são o assunto do módulo 12.
:::

## Erros comuns {#erros-comuns}

**Ignorar o valor devolvido.** `dobro(4)` sozinho calcula e joga fora. Guarde: `x = dobro(4)`.

**`print(mostrar_relatorio())`.** Exibe o relatório e, em seguida, `None`, porque a função não devolve nada. Chame-a sem `print`.

**`return` com recuo errado.** Dentro do `for`, a função termina na primeira volta:

```python
def somar_tudo(valores):
    total = 0
    for valor in valores:
        total += valor
        return total


print(somar_tudo([10, 20, 30]))
```

```saida
10
```

**`return` fora de função.** Gera `SyntaxError: 'return' outside function`.

**Escrever `return print(x)`.** Devolve `None`.

## Boas práticas {#boas-praticas}

- Devolva sempre o mesmo tipo, ou o tipo e `None` para "não há resultado".
- Para uma resposta de sim ou não, devolva a própria condição: `return idade >= 18`, sem `if`.
- Trate os casos inválidos no começo, com retornos antecipados.

## Exercícios {#exercicios}

:::exercicio basico De print para return
A função abaixo mostra o tempo de uma música em segundos. Mude-a para **devolver** o valor e use-a para somar a duração de duas músicas, de 3min20s e 4min05s.

```python
def em_segundos(minutos, segundos):
    print(minutos * 60 + segundos)
```

:::solucao
```python
def em_segundos(minutos, segundos):
    return minutos * 60 + segundos


total = em_segundos(3, 20) + em_segundos(4, 5)
print(total)
```

```saida
445
```

Com `print`, a soma geraria `TypeError`, porque cada chamada devolveria `None`.
:::
:::

:::exercicio basico Pode dirigir?
Escreva `pode_dirigir(idade)`, que devolve `True` a partir de 18 anos. Confira com três `assert`: 17, 18 e 40.

:::solucao
```python
def pode_dirigir(idade):
    return idade >= 18


assert not pode_dirigir(17)
assert pode_dirigir(18)
assert pode_dirigir(40)
print("Tudo certo")
```

```saida
Tudo certo
```

O teste com 18 é o mais importante: ele separa `>=` de `>`.
:::
:::

:::exercicio basico Semáforo
Escreva `acao(cor)`, que devolve `"siga"`, `"atenção"` ou `"pare"` para verde, amarelo e vermelho. Para outra cor, devolva `None`.

:::solucao
```python
def acao(cor):
    if cor == "verde":
        return "siga"
    if cor == "amarelo":
        return "atenção"
    if cor == "vermelho":
        return "pare"
    return None


print(acao("amarelo"))
print(acao("azul"))
```

```saida
atenção
None
```

Cada `return` encerra a função, e por isso não é preciso `elif`. O `return None` do final é opcional, mas mostra que o caso foi pensado.
:::
:::

:::exercicio basico return ou print?
Para cada função, diga se deve devolver ou exibir: (1) calcular o imposto de uma nota; (2) mostrar o menu do programa; (3) verificar se um e-mail é válido; (4) formatar um valor como `R$ 1.234,50`.

:::solucao
1. Devolver.
2. Exibir: o propósito é aparecer na tela.
3. Devolver `True` ou `False`.
4. **Devolver** o texto. Formatar não é exibir: o texto pode ir para a tela, um arquivo ou um e-mail.
:::
:::

:::exercicio intermediario Verificador de primos
Escreva `eh_primo(n)`, com retorno antecipado, e use-a para listar os primos até 30.

:::solucao
```python
import math


def eh_primo(n):
    if n < 2:
        return False
    for divisor in range(2, math.isqrt(n) + 1):
        if n % divisor == 0:
            return False
    return True


print([n for n in range(31) if eh_primo(n)])
```

```saida
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

O `return False` dentro do laço para no primeiro divisor. O `return True` só é alcançado se nenhum for encontrado, e por isso fica fora do laço.
:::
:::

:::exercicio desafiador Moeda brasileira
Escreva `formatar_moeda(valor)`, que devolve textos como `R$ 1.234,50` e, para negativos, `-R$ 80,00`. Dica: `f"{valor:,.2f}"` produz `1,234.50`.

:::solucao
```python
def formatar_moeda(valor):
    sinal = "-" if valor < 0 else ""
    texto = f"{abs(valor):,.2f}"
    texto = texto.replace(",", "_").replace(".", ",").replace("_", ".")
    return f"{sinal}R$ {texto}"


for valor in [1234.5, -80, 0, 9876543.219]:
    print(formatar_moeda(valor))
```

```saida
R$ 1.234,50
-R$ 80,00
R$ 0,00
R$ 9.876.543,22
```

Trocar vírgula por ponto e ponto por vírgula diretamente não funciona, porque a segunda troca desfaria a primeira. O caractere temporário `_` resolve. Guarde esta função: ela será útil em todos os projetos.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Organização e reutilização de funções](13-organizacao.html)
- [Saída de dados com print()](/modulos/02-fundamentos/14-print.html)
- [Validação de entradas](/modulos/02-fundamentos/23-validacao.html)
- Documentação oficial: [a instrução `return`](https://docs.python.org/pt-br/3/reference/simple_stmts.html#the-return-statement)

=== modulos/04-funcoes/04-posicionais-e-nomeados.html | Argumentos posicionais e nomeados | Enviar valores pela ordem ou pelo nome, e projetar funções difíceis de chamar errado.
## O que é {#o-que-e}

Um argumento pode ser associado a um parâmetro de duas formas:

- **Posicional:** pela ordem. O primeiro argumento vai para o primeiro parâmetro.
- **Nomeado:** pelo nome do parâmetro, com `=`. A ordem deixa de importar.

```python
def agendar(cliente, dia, hora):
    print(f"{cliente}: dia {dia}, às {hora}h")


agendar("Ana", 12, 9)
agendar("Ana", hora=9, dia=12)
agendar(hora=9, dia=12, cliente="Ana")
```

```saida
Ana: dia 12, às 9h
Ana: dia 12, às 9h
Ana: dia 12, às 9h
```

## Por que existe {#por-que-existe}

Leia esta chamada e tente dizer o que ela faz: `criar_conta("Lia", 31, True, False, 5)`. Agora leia esta:

```texto
criar_conta("Lia", 31, receber_emails=True, administrador=False, limite_diario=5)
```

A segunda dispensa consultar a definição. Além da leitura, há segurança: em `agendar("Ana", 9, 12)`, os números trocados não geram erro nenhum. Só um cliente que aparece no dia errado.

Você já usa argumentos nomeados: `print(x, end="")`, `sorted(v, reverse=True)`, `enumerate(itens, start=1)`.

## Regras {#regras}

**1. Os posicionais vêm antes dos nomeados.** `agendar(cliente="Ana", 12, 9)` gera `SyntaxError: positional argument follows keyword argument`.

**2. Cada parâmetro recebe um valor só.**

```python erro="TypeError"
def agendar(cliente, dia, hora):
    print(cliente, dia, hora)


agendar("Ana", 12, cliente="Rui")
```

`"Ana"` já ocupou `cliente` pela posição. A mensagem é `agendar() got multiple values for argument 'cliente'`.

**3. O nome precisa existir.** Um engano de digitação é apontado pelo Python, que ainda sugere a correção: `agendar() got an unexpected keyword argument 'horas'. Did you mean 'hora'?`.

:::nota O = da chamada não cria variáveis
Em `agendar(dia=12)`, o `dia` à esquerda é o nome do **parâmetro**. É comum ver `agendar(dia=dia)`: o primeiro é o parâmetro, e o segundo, uma variável de quem chama. Por convenção, não há espaços em volta desse `=`.
:::

## Quando usar cada um {#quando}

| Use posicional | Use nomeado |
|---|---|
| Um ou dois argumentos de significado óbvio: `area(5, 3)` | Valores `True`, `False` ou `None` |
| A função já indica a ordem: `mover(origem, destino)` | Vários números seguidos |
| | Opções que ajustam o comportamento |
| | Qualquer caso em que você precisou consultar a definição |

## Exigir o nome: o asterisco {#somente-nomeados}

Quem escreve a função pode **obrigar** o uso do nome. Os parâmetros depois de um `*` só aceitam argumentos nomeados:

```python
def exportar(dados, *, com_cabecalho, separador):
    linhas = [separador.join(linha) for linha in dados]
    if com_cabecalho:
        linhas.insert(0, separador.join(["nome", "cidade"]))
    return "\n".join(linhas)


print(exportar([["Ana", "Natal"]], com_cabecalho=True, separador=";"))
```

```saida
nome;cidade
Ana;Natal
```

A chamada `exportar(dados, True, ";")` seria recusada: `exportar() takes 1 positional argument but 3 were given`. A função ficou **difícil de usar errado**, uma das melhores qualidades que uma função pode ter.

## Proibir o nome: a barra {#somente-posicionais}

O contrário também existe. Parâmetros antes de uma `/` só podem ser enviados pela posição:

```python
def distancia(a, b, /):
    return abs(a - b)


print(distancia(10, 4))
```

```saida
6
```

`distancia(a=10, b=4)` geraria `TypeError`. É útil quando os nomes não têm significado, ou quando se quer liberdade para mudá-los depois. Você raramente precisará escrever isso, mas precisa **reconhecer**, porque aparece na documentação oficial.

## Ler assinaturas na documentação {#ler-assinaturas}

Com o que foi visto, dá para interpretar qualquer assinatura:

```texto
sorted(iterable, /, *, key=None, reverse=False)
```

| Trecho | Significado |
|---|---|
| `iterable, /` | O primeiro só pode ser enviado pela posição |
| `*,` | Daqui em diante, só pelo nome |
| `key=None, reverse=False` | São opcionais, com estes valores se nada for informado |

Por isso `sorted(v, True)` não funciona e `sorted(v, reverse=True)` funciona.

## Exemplo prático: gerar um recibo {#exemplo-pratico}

```python arquivo="recibo.py"
def linha_do_recibo(descricao, valor, *, largura, preenchimento):
    preco = f"{valor:.2f}"
    return descricao + preenchimento * (largura - len(descricao) - len(preco)) + preco


def montar_recibo(titulo, itens, *, desconto, largura, preenchimento):
    linhas = [titulo.center(largura), "=" * largura]
    total = 0
    for descricao, valor in itens:
        linhas.append(
            linha_do_recibo(descricao, valor, largura=largura, preenchimento=preenchimento)
        )
        total += valor
    total -= desconto
    linhas.append(linha_do_recibo("TOTAL", total, largura=largura, preenchimento=" "))
    return "\n".join(linhas)


itens = [("Café", 6.5), ("Pão de queijo", 5.0)]
print(montar_recibo("Padaria Sol", itens, desconto=1.5, largura=30, preenchimento="."))
```

```saida
         Padaria Sol          
==============================
Café......................6.50
Pão de queijo.............5.00
TOTAL                    10.00
```

**Análise.**

- O que a função **processa** vai pela posição (`titulo`, `itens`). O que a **configura** exige nome.
- Sem os nomes, a chamada seria `montar_recibo("Padaria Sol", itens, 1.5, 30, ".")`, um enigma para quem lê.
- As duas funções devolvem texto. O recibo pode ser exibido, salvo ou enviado.
- Repetir `largura=largura` é normal: a função de fora repassa sua configuração para a de dentro.

## Erros comuns {#erros-comuns}

**Usar `:` em vez de `=`.** `agendar(dia: 12)` é sintaxe inválida.

**Renomear parâmetros sem cuidado.** Se outras partes do programa usam `agendar(dia=12)`, mudar o parâmetro para `data` quebra todas elas. O nome do parâmetro faz parte do contrato.

**Nomear tudo por hábito.** `area(base=5, altura=3)` é aceitável, mas `len(obj=lista)` nem funciona. Use nomes quando ajudam.

## Boas práticas {#boas-praticas}

- Exija nome para opções booleanas. `buscar("ana", True)` não diz nada. `buscar("ana", ignorar_acentos=True)` diz tudo.
- Coloque depois do `*` tudo que for configuração.
- Escolha nomes de parâmetros pensando em quem chama.

## Exercícios {#exercicios}

:::exercicio basico Moldura
Escreva `moldura(texto, *, simbolo)`, que devolve o texto entre dois símbolos, com espaços. `moldura("Frágil", simbolo="#")` resulta em `# Frágil #`.

:::solucao
```python
def moldura(texto, *, simbolo):
    return f"{simbolo} {texto} {simbolo}"


print(moldura("Frágil", simbolo="#"))
```

```saida
# Frágil #
```

O `*` obriga a escrever `simbolo=`. Sem ele, `moldura("#", "Frágil")` seria aceito, com os valores trocados.
:::
:::

:::exercicio basico Válida ou não?
Dada `def reservar(hotel, noites, *, cafe)`, quais chamadas são válidas? (1) `reservar("Sol", 3, True)`; (2) `reservar("Sol", 3, cafe=True)`; (3) `reservar(noites=3, hotel="Sol", cafe=False)`; (4) `reservar("Sol", cafe=True)`; (5) `reservar("Sol", hotel="Mar", noites=2, cafe=True)`.

:::solucao
Válidas: 2 e 3.

1. Inválida: `cafe` só aceita nome.
4. Inválida: falta `noites`.
5. Inválida: `hotel` recebeu dois valores.
:::
:::

:::exercicio intermediario Melhore a assinatura
A função é chamada assim: `enviar("ana@site.com", "Oi", True, False, 3)`. A definição é `def enviar(destino, texto, urgente, copia, tentativas)`. Reescreva a assinatura para que a chamada seja legível e mostre como ela ficaria. Faça a função devolver um resumo em texto.

:::solucao
```python
def enviar(destino, texto, *, urgente, copia, tentativas):
    marca = "[URGENTE] " if urgente else ""
    extra = ", com cópia" if copia else ""
    return f"{marca}{texto!r} para {destino}{extra}, até {tentativas} tentativas"


print(enviar("ana@site.com", "Oi", urgente=True, copia=False, tentativas=3))
```

```saida
[URGENTE] 'Oi' para ana@site.com, até 3 tentativas
```

Destino e texto são óbvios pela ordem. Os outros três são configuração e passaram a exigir nome. O próximo passo seria dar a eles [valores padrão](05-parametros-padrao.html).
:::
:::

## Conteúdos relacionados {#relacionados}

- [Parâmetros padrão](05-parametros-padrao.html)
- [`*args` e `**kwargs`](06-args-e-kwargs.html)
- Documentação oficial: [argumentos nomeados](https://docs.python.org/pt-br/3/tutorial/controlflow.html#keyword-arguments) e [parâmetros especiais](https://docs.python.org/pt-br/3/tutorial/controlflow.html#special-parameters)

=== modulos/04-funcoes/05-parametros-padrao.html | Parâmetros padrão | Valores usados quando o argumento não é informado, e a armadilha das listas como padrão.
## O que é {#o-que-e}

Um **parâmetro padrão** já traz um valor na definição. Se quem chama não enviar nada, esse valor é usado. O parâmetro se torna opcional.

```python
def saudar(nome, saudacao="Olá"):
    return f"{saudacao}, {nome}!"


print(saudar("Lia"))
print(saudar("Lia", "Bom dia"))
print(saudar("Lia", saudacao="Oi"))
```

```saida
Olá, Lia!
Bom dia, Lia!
Oi, Lia!
```

## Por que existe {#por-que-existe}

- **Simplicidade no caso comum.** Quem não precisa de ajustes não precisa saber que eles existem.
- **Evolução sem quebrar nada.** Uma função usada em cinquenta lugares pode ganhar uma opção nova. Com um valor padrão, as cinquenta chamadas continuam funcionando.

`print` é o melhor exemplo: aceita `sep`, `end`, `file` e `flush`, e você a usou por capítulos inteiros sem nenhum deles.

## Sintaxe e regras {#sintaxe}

```texto
def nome(obrigatório, opcional=valor):
```

Os obrigatórios vêm **antes** dos opcionais. Do contrário, o Python não saberia a quem pertence cada posição: `def f(a=1, b)` gera `SyntaxError: parameter without a default follows parameter with a default`. Depois de um `*`, essa restrição deixa de existir, pois todos são enviados pelo nome.

Com vários opcionais, informe só o que quer mudar:

```python
def ligar_servidor(porta=8000, *, endereco="127.0.0.1", depurar=False):
    return f"{endereco}:{porta}, depuração {'ligada' if depurar else 'desligada'}"


print(ligar_servidor())
print(ligar_servidor(9000))
print(ligar_servidor(depurar=True))
```

```saida
127.0.0.1:8000, depuração desligada
127.0.0.1:9000, depuração desligada
127.0.0.1:8000, depuração ligada
```

Escolha padrões **seguros**: a depuração vem desligada, e o endereço só aceita conexões do próprio computador. Quem não informar nada não corre risco.

## A armadilha: listas e dicionários como padrão {#armadilha}

O valor padrão é criado **uma única vez**, quando o `def` é executado, e reaproveitado em todas as chamadas. Com valores imutáveis, não faz diferença. Com uma lista, faz:

:::rastreador

```python
def anotar(item, lista=[]):
    lista.append(item)
    return lista

a = anotar("pão")
b = anotar("leite")
print(a)
print(b)
```

```passos
A lista padrão é criada agora, uma vez só, junto com a função.
Chamada sem informar a lista: será usada a padrão.
O item entra na lista padrão, que pertence à função.
Devolve uma referência a essa mesma lista. a passa a apontar para ela.
Outra chamada sem informar a lista.
A lista padrão não está vazia: "pão" continua lá. "leite" é acrescentado, e a também muda.
b aponta para a mesma lista que a.
a mostra os dois itens, embora só "pão" tenha sido pedido.
b também. Só existe uma lista.
```

:::

### A solução: None {#none}

Use `None` como padrão e crie a lista **dentro** da função, a cada chamada:

```python
def anotar(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista


print(anotar("pão"))
print(anotar("leite"))
print(anotar("café", ["chá"]))
```

```saida
['pão']
['leite']
['chá', 'café']
```

A regra vale para listas, dicionários, conjuntos e qualquer objeto mutável. Teste com `is None`, e não com `if not lista`: uma lista vazia enviada de propósito também é falsa e seria trocada por outra.

### O mesmo efeito com valores calculados {#calculados}

Uma expressão no padrão também é avaliada só uma vez:

```python
import time


def registrar(evento, momento=time.time()):      # defeito: a hora fica congelada
    return momento


primeiro = registrar("início")
time.sleep(0.01)
print(primeiro == registrar("fim"))
```

```saida
True
```

Os dois eventos ficaram com a hora em que o programa **começou**. A correção é a mesma: `momento=None` e, dentro da função, `if momento is None: momento = time.time()`.

## None como "não informado" {#nao-informado}

`None` também distingue "não foi informado" de "foi informado com zero ou vazio":

```python
def filtrar(precos, minimo=None, maximo=None):
    resultado = []
    for preco in precos:
        if minimo is not None and preco < minimo:
            continue
        if maximo is not None and preco > maximo:
            continue
        resultado.append(preco)
    return resultado


precos = [0, 15, 40, 90]
print(filtrar(precos))
print(filtrar(precos, minimo=10))
print(filtrar(precos, maximo=0))
```

```saida
[0, 15, 40, 90]
[15, 40, 90]
[0]
```

Com `if maximo and preco > maximo`, a última chamada devolveria tudo, porque `0` é falso. É um defeito comum em filtros de busca.

## Exemplo prático: gerador de senhas {#exemplo-pratico}

```python arquivo="senhas.py" pular="1"
import secrets
import string


def gerar_senha(tamanho=16, *, numeros=True, simbolos=True, evitar="Il1O0"):
    """Gera uma senha aleatória com letras e, opcionalmente, números e símbolos."""
    caracteres = string.ascii_letters
    if numeros:
        caracteres += string.digits
    if simbolos:
        caracteres += "!@#$%&*?"
    permitidos = [c for c in caracteres if c not in evitar]
    return "".join(secrets.choice(permitidos) for _ in range(tamanho))


print(gerar_senha())
print(gerar_senha(8, simbolos=False))
print(gerar_senha(evitar=""))
```

Uma saída possível:

```texto
q7#MnpR?2xVtK&sd
hT4wzaYe
O@c1kUjv0*WgS9tL
```

**Análise.**

- `gerar_senha()` já entrega uma senha boa. O caso mais comum é também o mais simples.
- `tamanho` pode ir pela posição, porque `gerar_senha(8)` é claro. As outras opções exigem nome.
- O padrão de `evitar` elimina caracteres que se confundem na leitura. É um texto, imutável, e portanto seguro como padrão.
- `secrets` é o módulo indicado para senhas. `random`, visto no módulo 2, é previsível demais para isso.

## Erros comuns {#erros-comuns}

**Padrão mutável.** `lista=[]`, `opcoes={}`. É o erro mais conhecido da linguagem, e as ferramentas de análise de código o apontam.

**Padrão que esconde um engano.** `def transferir(valor, destino="conta principal")` faz uma transferência ir para o lugar errado quando alguém esquece o destino. O que é essencial deve ser obrigatório.

**Repetir o padrão em quem chama.** Se a função principal repassa `taxa=0.05` e a interna tem `taxa=0.04`, qual vale? Defina o padrão em um lugar só.

## Boas práticas {#boas-praticas}

- Obrigatório é o que a função não pode adivinhar. Opcional é o que tem uma resposta certa na maioria das vezes.
- Use só valores imutáveis como padrão.
- Combine com `*` para que as opções sejam sempre nomeadas.

## Exercícios {#exercicios}

:::exercicio basico Cumprimentar
Escreva `cumprimentar(nome, saudacao="Olá")`, que devolve `Olá, Ana!`. Chame-a com e sem a saudação.

:::solucao
```python
def cumprimentar(nome, saudacao="Olá"):
    return f"{saudacao}, {nome}!"


print(cumprimentar("Ana"))
print(cumprimentar("Rui", "Bom dia"))
```

```saida
Olá, Ana!
Bom dia, Rui!
```
:::
:::

:::exercicio basico Placar
Escreva `placar(casa, fora, gols_casa=0, gols_fora=0)`, que devolve um texto como `Tigres 0 x 0 Leões`. Mostre o placar inicial e, depois, com 2 gols só para o time de fora.

:::solucao
```python
def placar(casa, fora, gols_casa=0, gols_fora=0):
    return f"{casa} {gols_casa} x {gols_fora} {fora}"


print(placar("Tigres", "Leões"))
print(placar("Tigres", "Leões", gols_fora=2))
```

```saida
Tigres 0 x 0 Leões
Tigres 0 x 2 Leões
```

Com o nome do argumento, dá para mudar o segundo padrão sem informar o primeiro.
:::
:::

:::exercicio basico Potência
Escreva `potencia(base, expoente=2)`. Mostre o quadrado de 7 e o cubo de 2.

:::solucao
```python
def potencia(base, expoente=2):
    return base ** expoente


print(potencia(7))
print(potencia(2, 3))
```

```saida
49
8
```
:::
:::

:::exercicio intermediario Encontre o defeito
Explique o resultado e corrija:

```python
def nova_ficha(nome, dados={}):
    dados["nome"] = nome
    return dados


ana = nova_ficha("Ana")
rui = nova_ficha("Rui")
print(ana["nome"])
```

:::solucao
Mostra `Rui`. O dicionário padrão é um só, compartilhado pelas duas fichas, e a segunda chamada sobrescreveu o nome.

```python
def nova_ficha(nome, dados=None):
    ficha = dict(dados) if dados is not None else {}
    ficha["nome"] = nome
    return ficha


ana = nova_ficha("Ana")
rui = nova_ficha("Rui", {"cidade": "Belém"})
print(ana, rui)
```

```saida
{'nome': 'Ana'} {'cidade': 'Belém', 'nome': 'Rui'}
```

A versão corrigida também **copia** o dicionário recebido, para não alterar os dados de quem chamou.
:::
:::

:::exercicio desafiador Texto em colunas
Escreva `quebrar(texto, largura=40, *, recuo="")`, que divide um texto em linhas de no máximo `largura` caracteres, sem cortar palavras, com o `recuo` no início de cada uma. Devolva uma lista de linhas.

:::solucao
```python
def quebrar(texto, largura=40, *, recuo=""):
    linhas = []
    atual = recuo
    for palavra in texto.split():
        separador = "" if atual == recuo else " "
        if atual != recuo and len(atual) + len(separador) + len(palavra) > largura:
            linhas.append(atual)
            atual = recuo + palavra
        else:
            atual += separador + palavra
    if atual != recuo:
        linhas.append(atual)
    return linhas


texto = "Funções pequenas são mais fáceis de ler, testar e reutilizar."
print("\n".join(quebrar(texto, 24)))
print("\n".join(quebrar(texto, 30, recuo="> ")))
```

```saida
Funções pequenas são
mais fáceis de ler,
testar e reutilizar.
> Funções pequenas são mais
> fáceis de ler, testar e
> reutilizar.
```

Dois casos-limite: a última linha precisa ser acrescentada depois do laço, e uma palavra maior que a largura fica sozinha na linha, em vez de causar um laço infinito. A biblioteca padrão tem o módulo `textwrap` para isso.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Argumentos posicionais e nomeados](04-posicionais-e-nomeados.html)
- [Mutabilidade e imutabilidade](/modulos/03-estruturas-de-dados/14-mutabilidade.html)
- Documentação oficial: [valores de argumento padrão](https://docs.python.org/pt-br/3/tutorial/controlflow.html#default-argument-values) e [módulo `secrets`](https://docs.python.org/pt-br/3/library/secrets.html)

=== modulos/04-funcoes/06-args-e-kwargs.html | *args e **kwargs | Funções que aceitam uma quantidade livre de argumentos, e o caminho inverso: espalhar uma lista ou um dicionário em uma chamada.
## O que é {#o-que-e}

Alguns problemas não têm um número fixo de dados. `print` aceita um valor ou vinte. Para escrever funções assim, há dois recursos:

- **`*args`** reúne os argumentos **posicionais** que sobraram em uma **tupla**.
- **`**kwargs`** reúne os argumentos **nomeados** que sobraram em um **dicionário**.

```python
def mostrar(*args, **kwargs):
    print("args:", args)
    print("kwargs:", kwargs)


mostrar(1, 2, cor="azul", tamanho=3)
mostrar()
```

```saida
args: (1, 2)
kwargs: {'cor': 'azul', 'tamanho': 3}
args: ()
kwargs: {}
```

O que cria o efeito são os **asteriscos**. Os nomes `args` (de *arguments*) e `kwargs` (de *keyword arguments*) são uma convenção. Quando houver um nome melhor, use-o: `*precos`, `**atributos`.

## Por que existe {#por-que-existe}

- Para funções em que a quantidade varia por natureza: somar valores, juntar textos, registrar mensagens.
- Para funções que **repassam** argumentos a outra sem precisar conhecê-los.
- Para ler código de bibliotecas, onde esses dois parâmetros aparecem o tempo todo.

## Como funciona {#como-funciona}

O Python preenche primeiro os parâmetros comuns. Só o que sobra vai para as estruturas com asterisco:

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Na chamada pedido('Ana', 'café', 'pão', mesa=4), 'Ana' vai para cliente, 'café' e 'pão' formam a tupla itens e mesa=4 forma o dicionário extras">
<text class="peq" x="10" y="30">chamada</text>
<text class="mono" x="100" y="31">pedido(</text>
<rect class="d-caixa" x="165" y="10" width="75" height="32" rx="6"/><text class="meio mono" x="202" y="31">"Ana"</text>
<rect class="d-aqui" x="265" y="10" width="80" height="32" rx="6"/><text class="meio mono" x="305" y="31">"café"</text>
<rect class="d-aqui" x="360" y="10" width="80" height="32" rx="6"/><text class="meio mono" x="400" y="31">"pão"</text>
<rect class="d-azul" x="490" y="10" width="90" height="32" rx="6"/><text class="meio mono" x="535" y="31">mesa=4</text><text class="mono" x="590" y="31">)</text>
<path class="d-seta" d="M202 42V107"/><path class="d-seta" d="M305 42L338 107"/><path class="d-seta" d="M400 42L366 107"/><path class="d-seta" d="M535 42V107"/>
<text class="peq" x="10" y="133">definição</text>
<text class="mono" x="100" y="134">pedido(</text><text class="meio mono" x="202" y="134">cliente,</text><text class="meio mono" x="352" y="134">*itens,</text><text class="meio mono" x="535" y="134">**extras)</text>
<path class="d-guia" d="M10 155H690"/>
<text class="peq" x="10" y="190">resultado</text>
<text class="meio mono" x="202" y="190">'Ana'</text><text class="meio mono" x="352" y="190">('café', 'pão')</text><text class="meio mono" x="535" y="190">{'mesa': 4}</text>
<text class="meio peq" x="202" y="212">um valor</text><text class="meio peq" x="352" y="212">tupla</text><text class="meio peq" x="535" y="212">dicionário</text>
</svg><figcaption>Cada argumento tem um destino só. A tupla e o dicionário recebem apenas o que nenhum outro parâmetro aceitou.</figcaption></figure>

```python
def pedido(cliente, *itens, **extras):
    print(f"{cliente}: {len(itens)} item(ns)")
    for item in itens:
        print(" -", item)
    for nome, valor in extras.items():
        print(f"   {nome}: {valor}")


pedido("Ana", "café", "pão", mesa=4, observacao="sem açúcar")
pedido("Rui")
```

```saida
Ana: 2 item(ns)
 - café
 - pão
   mesa: 4
   observacao: sem açúcar
Rui: 0 item(ns)
```

### A ordem na definição {#ordem}

```texto
def funcao(comuns, *args, somente_nomeados, **kwargs):
```

Tudo que vem depois de `*args` só pode ser enviado pelo nome, porque a tupla absorve qualquer posicional restante. É a mesma regra do [asterisco sozinho](04-posicionais-e-nomeados.html#somente-nomeados). E nada pode vir depois de `**kwargs`: `SyntaxError: parameters cannot follow var-keyword parameter`.

```python
def juntar(*partes, separador=" "):
    return separador.join(str(parte) for parte in partes)


print(juntar("a", 1, True))
print(juntar(2026, 12, 31, separador="-"))
```

```saida
a 1 True
2026-12-31
```

## O caminho inverso: espalhar na chamada {#espalhar}

Na **definição**, o asterisco reúne. Na **chamada**, ele faz o contrário: espalha uma estrutura em argumentos separados.

| Onde | `*` | `**` |
|---|---|---|
| Na definição | Reúne posicionais em uma tupla | Reúne nomeados em um dicionário |
| Na chamada | Espalha uma sequência em posicionais | Espalha um dicionário em nomeados |

```python
def agendar(cliente, dia, hora):
    print(f"{cliente}: dia {dia}, às {hora}h")


dados = ["Ana", 12, 9]
ficha = {"cliente": "Rui", "hora": 14, "dia": 3}

agendar(*dados)
agendar(**ficha)
print(*dados, sep=" | ")
```

```saida
Ana: dia 12, às 9h
Rui: dia 3, às 14h
Ana | 12 | 9
```

- `agendar(*dados)` equivale a `agendar("Ana", 12, 9)`.
- `agendar(**ficha)` equivale a `agendar(cliente="Rui", hora=14, dia=3)`. As chaves precisam ser textos e coincidir com os parâmetros. Uma chave a mais gera `TypeError`.
- Agora fica claro o truque de [transpor uma tabela](/modulos/03-estruturas-de-dados/12-estruturas-aninhadas.html): em `zip(*tabela)`, cada linha vira um argumento de `zip`.

## Repassar argumentos {#repassar}

Uma função pode receber tudo e entregar a outra, sem conhecer os detalhes:

```python
def avisar(*valores, **opcoes):
    print("[sistema]", *valores, **opcoes)


avisar("Backup concluído")
avisar("Arquivos:", 12, 40, sep=" / ")
```

```saida
[sistema] Backup concluído
[sistema] / Arquivos: / 12 / 40
```

`avisar` aceita `sep`, `end` e tudo que `print` aceitar, mesmo opções que surgirem no futuro. Essa técnica é a base dos decoradores, assunto do módulo 9.

## Exemplo prático: gerador de HTML {#exemplo-pratico}

Uma função que cria qualquer elemento HTML, com qualquer conteúdo e quaisquer atributos:

```python arquivo="marcacao.py"
from html import escape


def elemento(nome, *conteudo, **atributos):
    partes = [nome]
    for chave, valor in atributos.items():
        chave = chave.rstrip("_").replace("_", "-")
        partes.append(f'{chave}="{escape(str(valor))}"')
    return f"<{' '.join(partes)}>{''.join(conteudo)}</{nome}>"


titulo = elemento("h1", "Relatório")
link = elemento("a", "abrir", href="/vendas?ano=2026&mes=12", class_="botao")
print(elemento("div", titulo, link, id="topo", data_versao=3))
```

```saida
<div id="topo" data-versao="3"><h1>Relatório</h1><a href="/vendas?ano=2026&amp;mes=12" class="botao">abrir</a></div>
```

**Análise.**

- `*conteudo` permite um filho, vários ou nenhum. Como cada elemento é um texto, o resultado de uma chamada serve de argumento para outra.
- `class` é uma palavra reservada e não pode ser nome de argumento. Por convenção, usa-se `class_`, e a função remove o sublinhado final.
- `escape` protege os **valores dos atributos** contra caracteres especiais. O **conteúdo** não é protegido, porque pode conter outros elementos. Se ele viesse de um usuário, seria obrigatório aplicar `escape` antes de enviá-lo.

## Alternativas {#alternativas}

| Situação | Prefira |
|---|---|
| Os dados já estão em uma lista | Um parâmetro comum: `def media(notas)` |
| As opções possíveis são conhecidas | Parâmetros nomeados com valor padrão |
| A quantidade varia, e quem chama escreve os valores um a um | `*args` |
| Repassar tudo para outra função | `*args, **kwargs` |

Compare `media([7, 8, 9])` com `media(7, 8, 9)`. Como notas quase sempre vêm de uma lista, a primeira forma é melhor. A própria biblioteca segue a regra: `sum` recebe uma coleção.

## Erros comuns {#erros-comuns}

**Enviar a lista sem espalhá-la:**

```python erro="TypeError"
def total(*valores):
    return sum(valores)


print(total([10, 20]))
```

`valores` é `([10, 20],)`, uma tupla com **uma lista** dentro. `sum` tenta calcular `0 + [10, 20]`. O correto é `total(*[10, 20])` ou `total(10, 20)`.

**Esconder enganos com `**kwargs`.** Uma função que aceita qualquer nome não reclama de nomes errados:

```python
def criar_janela(titulo, **opcoes):
    largura = opcoes.get("largura", 800)
    return f"{titulo}: {largura}px"


print(criar_janela("Editor", largra=1024))
```

```saida
Editor: 800px
```

O engano em `largra` passou em silêncio. Com `def criar_janela(titulo, *, largura=800)`, o Python apontaria o erro e sugeriria o nome certo.

**Esperar uma lista em `args`.** É uma tupla. `args.append(x)` gera `AttributeError`.

## Boas práticas {#boas-praticas}

- Use nomes descritivos: `*precos` diz mais que `*args`. Reserve `*args, **kwargs` para o repasse genérico.
- Não use `**kwargs` por preguiça de listar os parâmetros. Uma assinatura explícita é a melhor documentação.
- Se a função exige ao menos um valor, declare-o: `def maior(primeiro, *demais)`.

## Exercícios {#exercicios}

:::exercicio basico Trajeto
Escreva `trajeto(*cidades)`, que devolve as cidades unidas por ` > `. Teste com três cidades.

:::solucao
```python
def trajeto(*cidades):
    return " > ".join(cidades)


print(trajeto("Recife", "Olinda", "Natal"))
```

```saida
Recife > Olinda > Natal
```

Dentro da função, `cidades` é uma tupla, e `join` aceita qualquer sequência de textos.
:::
:::

:::exercicio basico Multiplicar tudo
Escreva `multiplicar(*numeros)`, que devolve o produto de todos os argumentos. O que deve devolver sem argumentos?

:::solucao
```python
def multiplicar(*numeros):
    produto = 1
    for numero in numeros:
        produto *= numero
    return produto


print(multiplicar(2, 3, 4))
print(multiplicar(*[5, 5]))
print(multiplicar())
```

```saida
24
25
1
```

Sem argumentos, o resultado é 1, o elemento neutro da multiplicação, assim como `sum([])` é 0. A biblioteca padrão oferece `math.prod`, que recebe uma coleção.
:::
:::

:::exercicio intermediario Preveja os destinos
Para `def f(a, b=2, *c, d=4, **e): print(a, b, c, d, e)`, o que mostram `f(1)`, `f(1, 5, 6, 7)`, `f(1, d=9, z=0)` e `f(*"xyz", **{"d": 1})`?

:::solucao
```python
def f(a, b=2, *c, d=4, **e):
    print(a, b, c, d, e)


f(1)
f(1, 5, 6, 7)
f(1, d=9, z=0)
f(*"xyz", **{"d": 1})
```

```saida
1 2 () 4 {}
1 5 (6, 7) 4 {}
1 2 () 9 {'z': 0}
x y ('z',) 1 {}
```

Na última, o texto é espalhado letra a letra. `x` vai para `a`, `y` para `b`, e sobra `z` para a tupla.
:::
:::

:::exercicio desafiador Busca com filtros livres
Escreva `buscar(registros, **filtros)`, que devolve os dicionários em que **todos** os campos informados têm o valor pedido. `buscar(produtos, cor="azul", tamanho="M")` deve funcionar para quaisquer campos.

:::solucao
```python
def buscar(registros, **filtros):
    return [
        registro
        for registro in registros
        if all(campo in registro and registro[campo] == valor for campo, valor in filtros.items())
    ]


produtos = [
    {"nome": "Camisa", "cor": "azul", "tamanho": "M"},
    {"nome": "Calça", "cor": "azul", "tamanho": "G"},
    {"nome": "Boné", "cor": "azul"},
]
print([p["nome"] for p in buscar(produtos, cor="azul", tamanho="M")])
print([p["nome"] for p in buscar(produtos, cor="azul")])
print(len(buscar(produtos)))
```

```saida
['Camisa']
['Camisa', 'Calça', 'Boné']
3
```

Sem filtros, `all` de uma sequência vazia é `True`, e todos são devolvidos. O teste `campo in registro` diferencia um campo ausente de um campo com valor `None`. Aqui `**kwargs` é a escolha certa, porque os nomes dos campos dependem dos dados, e não da função.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Parâmetros padrão](05-parametros-padrao.html)
- [Tuplas: desempacotamento](/modulos/03-estruturas-de-dados/05-tuplas.html#desempacotamento)
- Documentação oficial: [listas arbitrárias de argumentos](https://docs.python.org/pt-br/3/tutorial/controlflow.html#arbitrary-argument-lists) e [desempacotando listas de argumentos](https://docs.python.org/pt-br/3/tutorial/controlflow.html#unpacking-argument-lists)

=== modulos/04-funcoes/07-escopo.html | Escopo local e global | Onde cada nome existe, por quanto tempo, e por que uma função não deve depender de variáveis de fora.
## O que é {#o-que-e}

**Escopo** é a região do programa em que um nome pode ser usado. Uma variável criada dentro de uma função é **local**: nasce na chamada, só é visível ali e desaparece no fim. Uma variável criada fora de todas as funções é **global**: existe durante todo o programa.

```python erro="NameError"
def calcular():
    resultado = 42
    print("dentro:", resultado)


calcular()
print("fora:", resultado)
```

A função mostra 42. A última linha falha, porque `resultado` não existe fora dela.

## Por que existe {#por-que-existe}

Imagine que todos os nomes fossem compartilhados. Para usar uma função, você precisaria conferir se ela não sobrescreve alguma variável sua. Com escopos separados, a sua função pode usar `i`, `total` ou `nome` sem interferir em nenhuma outra parte. É isso que permite combinar código de pessoas que nunca se falaram.

:::rastreador

```python
taxa = 10

def calcular(valor):
    taxa = 5
    return valor + taxa

print(calcular(100))
print(taxa)
```

```passos
Cria a variável global taxa.
Registra a função.
Chama a função com 100.
Dentro da função, a atribuição cria outra variável taxa, local. A global continua valendo 10.
O cálculo usa a local: 105. Em seguida, valor e taxa locais desaparecem.
A global nunca foi alterada.
```

:::

## Como o Python procura um nome {#legb}

Ao encontrar um nome, o Python procura em até quatro lugares, nesta ordem, e usa o primeiro que achar. A regra é conhecida pela sigla **LEGB**:

<figure class="diagrama"><svg viewBox="0 0 700 290" role="img" aria-label="Quatro escopos, um dentro do outro: local, envolvente, global e embutido. A busca vai de dentro para fora">
<rect class="d-caixa" x="10" y="10" width="430" height="270" rx="8"/><text class="forte" x="26" y="34">B, embutido</text><text class="mono peq" x="26" y="54">print, len, range, sum</text>
<rect class="d-caixa" x="40" y="68" width="370" height="198" rx="8"/><text class="forte" x="56" y="92">G, global</text><text class="mono peq" x="56" y="112">nomes criados no arquivo</text>
<rect class="d-azul" x="70" y="126" width="310" height="126" rx="8"/><text class="forte" x="86" y="150">E, envolvente</text><text class="peq" x="86" y="169">função que contém outra função</text>
<rect class="d-aqui" x="100" y="182" width="250" height="56" rx="8"/><text class="forte" x="116" y="205">L, local</text><text class="peq" x="116" y="225">a função em execução</text>
<path class="d-seta" d="M350 210H500V48"/><text class="peq" x="515" y="205">1. começa aqui</text><text class="peq" x="515" y="150">2. depois, aqui</text><text class="peq" x="515" y="98">3. em seguida, aqui</text><text class="peq" x="515" y="50">4. por último, aqui</text>
</svg><figcaption>A busca vai de dentro para fora e nunca no sentido contrário. Se o nome não estiver em nenhum dos quatro, ocorre NameError.</figcaption></figure>

Por isso uma função **enxerga** as globais e as funções embutidas, mas o programa principal não enxerga o que é local.

```python
MOEDA = "R$"


def formatar(valor):
    return f"{MOEDA} {valor:.2f}"


print(formatar(9.9))
```

```saida
R$ 9.90
```

### O que cria um escopo {#o-que-cria}

Funções criam. `if`, `for`, `while` e `with` **não** criam: uma variável definida dentro deles continua existindo depois. As comprehensions têm a própria variável de repetição, que não vaza.

```python
for numero in range(3):
    ultimo = numero

print(numero, ultimo)
```

```saida
2 2
```

## Ler é diferente de atribuir {#ler-e-atribuir}

Uma função pode ler uma global. Mas, se houver **qualquer atribuição** ao nome dentro da função, ele é considerado local na função **inteira**, até nas linhas anteriores à atribuição:

```python erro="UnboundLocalError"
total = 0


def somar(valor):
    total = total + valor


somar(5)
```

A mensagem é `cannot access local variable 'total' where it is not associated with a value`. Por causa da atribuição, `total` é local. O lado direito tenta ler essa local, que ainda não tem valor. A global não é consultada.

A regra vale para a **reatribuição**. Alterar um objeto global com um método não é atribuir, e funciona:

```python
historico = []


def registrar(evento):
    historico.append(evento)


registrar("login")
print(historico)
```

```saida
['login']
```

Funciona, mas esconde uma dependência. A próxima seção trata disso.

## A instrução global {#global}

`global` declara que a atribuição deve afetar a variável de fora:

```python
contador = 0


def contar():
    global contador
    contador += 1


contar()
contar()
print(contador)
```

```saida
2
```

É importante reconhecê-la, e quase sempre é melhor evitá-la.

| Problema de depender de globais | Consequência |
|---|---|
| A assinatura mente | `contar()` não revela que altera algo |
| O resultado depende do passado | A mesma chamada dá respostas diferentes |
| Difícil de testar | É preciso preparar e limpar as globais a cada teste |
| Difícil de investigar | Qualquer função pode ter mudado o valor |

A alternativa é tornar a dependência visível: **receber por parâmetro e devolver com `return`**.

```python
def contar(contador):
    return contador + 1


visitas = 0
visitas = contar(visitas)
visitas = contar(visitas)
print(visitas)
```

```saida
2
```

:::nota Constantes globais são bem-vindas
O problema são as globais que **mudam**. Valores fixos, em maiúsculas no topo do arquivo, como `MOEDA` ou `TAXA_DE_ENTREGA`, são lidos por qualquer função sem risco.
:::

## Funções dentro de funções e nonlocal {#nonlocal}

Uma função pode ser definida dentro de outra. A interna enxerga as variáveis da externa, e isso continua valendo mesmo **depois** de a externa terminar. Uma função que carrega variáveis consigo é chamada de **closure**:

:::rastreador

```python
def criar_contador():
    total = 0
    def contar():
        nonlocal total
        total += 1
        return total
    return contar

visitas = criar_contador()
a = visitas()
b = visitas()
print(a, b)
```

```passos
Registra criar_contador.
Chama a função e guardará o que ela devolver em visitas.
Cria a variável total, local de criar_contador.
Registra a função interna contar. Ela tem acesso a total.
Devolve a própria função contar, sem executá-la. criar_contador termina.
visitas é a função contar. A chamada a executa.
total ainda existe, porque contar precisa dela. nonlocal permite reatribuí-la.
Devolve 1.
Segunda chamada.
O valor foi conservado: total passa de 1 para 2.
Devolve 2.
Mostra 1 2. Nenhuma variável global foi usada para a contagem.
```

:::

`nonlocal` faz pela função externa o que `global` faz pelo arquivo. Sem ela, `total += 1` geraria `UnboundLocalError`. Para escrever a sua, siga sempre o mesmo molde, em três passos:

1. a função externa recebe ou cria as variáveis;
2. a função interna é definida ali dentro e usa essas variáveis;
3. a externa devolve a interna **sem parênteses**, para entregar a função, e não o resultado dela.

Esse molde basta para os exercícios deste módulo. No módulo 9, ele será a base dos decorators.

## Exemplo prático: remover as globais {#exemplo-pratico}

Um programa que funciona, mas em que tudo depende de tudo:

```python
saldo = 100.0
extrato = []


def sacar(valor):
    global saldo
    if valor <= saldo:
        saldo -= valor
        extrato.append(-valor)


sacar(30)
print(saldo, extrato)
```

```saida
70.0 [-30]
```

Com duas contas, ele já não serve. Reescrito com dependências explícitas:

```python arquivo="conta.py"
def criar_conta(titular, saldo=0.0):
    return {"titular": titular, "saldo": saldo, "extrato": []}


def sacar(conta, valor):
    """Retira o valor, se houver saldo. Devolve True se o saque foi feito."""
    if valor <= 0 or valor > conta["saldo"]:
        return False
    conta["saldo"] -= valor
    conta["extrato"].append(-valor)
    return True


ana = criar_conta("Ana", 100.0)
rui = criar_conta("Rui", 20.0)
print(sacar(ana, 30), sacar(rui, 50))
print(ana)
print(rui)
```

```saida
True False
{'titular': 'Ana', 'saldo': 70.0, 'extrato': [-30]}
{'titular': 'Rui', 'saldo': 20.0, 'extrato': []}
```

**Análise.**

- `sacar(ana, 30)` mostra na própria chamada qual conta será alterada.
- As mesmas funções servem para quantas contas houver.
- `sacar` **altera** o dicionário recebido. Aqui esse é o propósito da função, e a docstring informa isso.
- O retorno `True` ou `False` permite que quem chama decida o que mostrar.
- Dados e funções que andam sempre juntos são exatamente o que uma **classe** organiza. É o assunto do [módulo 5](/modulos/05-poo/01-o-que-e-poo.html).

## Erros comuns {#erros-comuns}

**Usar por engano uma variável de fora.** Uma função que esqueceu um parâmetro pode funcionar por acaso, porque existe uma global de mesmo nome. Ela quebra ao ser usada em outro arquivo.

**Esconder uma função embutida.** `lista = [1, 2]` não causa problema, mas `list = [1, 2]` faz `list("abc")` falhar com `'list' object is not callable`. A global foi encontrada antes da embutida.

**Achar que `if` cria escopo.** Se a condição for falsa, a variável criada dentro dele não existe, e a leitura posterior falha.

## Boas práticas {#boas-praticas}

- Uma função deve depender só dos parâmetros e de constantes.
- Coloque o programa principal dentro de uma função `main()`. Assim, as variáveis dele deixam de ser globais. O capítulo sobre [organização](13-organizacao.html#main) mostra como.
- Se você precisou de `global`, considere um dicionário recebido por parâmetro ou um [objeto](/modulos/05-poo/02-procedural-e-oo.html), assunto do módulo 5.

## Exercícios {#exercicios}

:::exercicio basico Qual valor é exibido?
```python
x = 1

def f():
    x = 2
    g()

def g():
    print(x)

f()
```

:::solucao
Mostra `1`. O escopo de `g` é determinado por onde ela foi **escrita**, e não por quem a chamou. O `x` de `f` é local de `f` e não é visível em `g`, que encontra o global.
:::
:::

:::exercicio basico Saudação sob medida
Complete a função para que ela devolva outra função, já com o cumprimento escolhido:

```texto
def criar_saudacao(cumprimento):
    def saudar(nome):
        ...
    ...

bom_dia = criar_saudacao("Bom dia")
print(bom_dia("Ana"))
```

O resultado esperado é `Bom dia, Ana!`.

:::solucao
```python
def criar_saudacao(cumprimento):
    def saudar(nome):
        return f"{cumprimento}, {nome}!"
    return saudar


bom_dia = criar_saudacao("Bom dia")
boa_noite = criar_saudacao("Boa noite")
print(bom_dia("Ana"))
print(boa_noite("Rui"))
```

```saida
Bom dia, Ana!
Boa noite, Rui!
```

`cumprimento` só é lido, e por isso não precisa de `nonlocal`. Se a última linha da função fosse `return saudar()`, ocorreria `TypeError`, porque faltaria o nome.
:::
:::

:::exercicio intermediario Elimine a global
Reescreva sem `global`, de modo que a função sirva para qualquer carrinho:

```python
carrinho = []
total = 0

def adicionar(nome, preco):
    global total
    carrinho.append(nome)
    total += preco

adicionar("Livro", 40)
```

:::solucao
```python
def adicionar(carrinho, nome, preco):
    carrinho.append({"nome": nome, "preco": preco})


def total(carrinho):
    return sum(item["preco"] for item in carrinho)


compras = []
adicionar(compras, "Livro", 40)
adicionar(compras, "Caneta", 5)
print(total(compras))
```

```saida
45
```

Além de remover a global, a solução deixou de **guardar** o total. Ele é calculado a partir dos itens, e nunca fica desatualizado.
:::
:::

:::exercicio desafiador Limitador de tentativas
Escreva `criar_limitador(maximo)`, que devolve uma função. Cada chamada dela devolve `True` enquanto o limite não for ultrapassado e `False` depois disso. Dois limitadores devem ser independentes.

:::solucao
```python
def criar_limitador(maximo):
    usadas = 0

    def tentar():
        nonlocal usadas
        if usadas >= maximo:
            return False
        usadas += 1
        return True

    return tentar


login = criar_limitador(2)
envio = criar_limitador(1)
print(login(), login(), login())
print(envio(), envio())
```

```saida
True True False
True False
```

Cada chamada a `criar_limitador` cria uma variável `usadas` nova. `login` e `envio` são funções diferentes, cada uma com a própria contagem.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Definição com def, parâmetros e argumentos](02-def-e-parametros.html#referencias)
- [Funções como objetos de primeira classe](08-primeira-classe.html)
- Documentação oficial: [nomes e ligações](https://docs.python.org/pt-br/3/reference/executionmodel.html#naming-and-binding) e [regras para variáveis locais e globais](https://docs.python.org/pt-br/3/faq/programming.html#what-are-the-rules-for-local-and-global-variables-in-python)

=== modulos/04-funcoes/08-primeira-classe.html | Funções como objetos de primeira classe | Uma função é um valor como outro qualquer: pode ser guardada, enviada e devolvida.
## O que é {#o-que-e}

Em Python, funções são **objetos**, como números e listas. Dizer que são "de primeira classe" significa que não há restrição especial para elas. Uma função pode ser:

- atribuída a uma variável;
- guardada em listas e dicionários;
- enviada como argumento;
- devolvida por outra função.

```python
def dobrar(n):
    return n * 2


operacao = dobrar
print(operacao(5))
print(dobrar.__name__, type(dobrar), callable(dobrar))
```

```saida
10
dobrar <class 'function'> True
```

## Função e resultado da função {#funcao-e-resultado}

Tudo neste capítulo depende de uma distinção. Os **parênteses** executam. Sem eles, o nome se refere à função em si:

| Expressão | O que é |
|---|---|
| `dobrar` | A função. Nada é executado |
| `dobrar(5)` | O número 10 |

Você já usou isso: em `sorted(palavras, key=len)`, `len` vai sem parênteses, porque é `sorted` que deverá chamá-la, uma vez para cada palavra.

## Por que existe {#por-que-existe}

Porque muitos algoritmos são iguais, exceto por **um passo**. Ordenar é sempre o mesmo procedimento, mas o critério varia. Em vez de uma função para ordenar por nome, outra por preço e outra por data, existe uma só, que recebe o critério. O comportamento passa a ser um parâmetro.

Uma função que recebe ou devolve outra se chama **função de ordem superior**.

## Receber uma função {#receber}

```python
def aplicar_em_todos(valores, transformar):
    return [transformar(valor) for valor in valores]


def com_imposto(preco):
    return round(preco * 1.08, 2)


print(aplicar_em_todos([10, 25], com_imposto))
print(aplicar_em_todos(["ana", "rui"], str.upper))
print(aplicar_em_todos(["10", "7"], int))
```

```saida
[10.8, 27.0]
['ANA', 'RUI']
[10, 7]
```

`aplicar_em_todos` não sabe o que `transformar` faz. Só exige que aceite um valor e devolva outro. Funções próprias, métodos (`str.upper`) e tipos (`int`) servem igualmente.

A biblioteca já tem essa função: `map(int, textos)` aplica, e `filter(eh_par, numeros)` seleciona. As duas produzem os valores sob demanda, e por isso costumam ser envolvidas em `list()`. Para a maioria dos casos, uma [comprehension](/modulos/03-estruturas-de-dados/10-list-comprehension.html) é mais legível.

## Guardar em um dicionário {#dicionario}

Um menu com muitas opções costuma virar uma sequência longa de `elif`. Um dicionário que associa cada opção a uma função é mais curto e mais fácil de ampliar:

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="O texto digitado é procurado no dicionário, que entrega a função correspondente, executada em seguida">
<rect class="d-caixa" x="10" y="65" width="130" height="50" rx="6"/><text class="meio peq" x="75" y="86">digitado</text><text class="meio mono" x="75" y="105">"*"</text>
<path class="d-seta" d="M140 90H207"/>
<rect class="d-caixa" x="210" y="10" width="240" height="160" rx="6"/><text class="meio forte" x="330" y="34">OPERACOES</text>
<text class="mono" x="235" y="66">"+"</text><text class="mono" x="310" y="66">somar</text>
<rect class="d-aqui" x="222" y="76" width="216" height="30" rx="4"/><text class="mono" x="235" y="96">"*"</text><text class="mono" x="310" y="96">multiplicar</text>
<text class="mono" x="235" y="128">"-"</text><text class="mono" x="310" y="128">subtrair</text>
<path class="d-seta" d="M438 91H517"/><text class="meio peq" x="484" y="82">função</text>
<rect class="d-azul" x="520" y="65" width="170" height="50" rx="6"/><text class="meio mono" x="605" y="86">funcao(6, 7)</text><text class="meio peq" x="605" y="105">devolve 42</text>
</svg><figcaption>O dicionário escolhe a função, e os parênteses a executam. São dois passos separados.</figcaption></figure>

```python
def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


OPERACOES = {"+": somar, "-": subtrair, "*": multiplicar}

for a, simbolo, b in [(6, "*", 7), (6, "-", 7), (6, "%", 7)]:
    funcao = OPERACOES.get(simbolo)
    if funcao is None:
        print(f"Operação desconhecida: {simbolo}")
    else:
        print(f"{a} {simbolo} {b} = {funcao(a, b)}")
```

```saida
6 * 7 = 42
6 - 7 = -1
Operação desconhecida: %
```

Os valores do dicionário **não** têm parênteses. Com `{"+": somar()}`, a função seria executada na criação do dicionário, e daria erro. A biblioteca padrão já tem essas operações prontas no módulo `operator`.

## Devolver uma função {#devolver}

Uma função pode fabricar outras, já configuradas:

```python
def criar_desconto(percentual):
    def aplicar(preco):
        return round(preco * (1 - percentual / 100), 2)
    return aplicar


estudante = criar_desconto(50)
funcionario = criar_desconto(20)
print(estudante(80), funcionario(80))
```

```saida
40.0 64.0
```

Cada função devolvida lembra o próprio `percentual`. É uma closure, como o contador do [capítulo anterior](07-escopo.html#nonlocal).

## Exemplo prático: validação configurável {#exemplo-pratico}

Cada campo de um formulário tem as próprias regras. Em vez de um bloco de `if` por campo, as regras são **dados**:

```python arquivo="validacao.py"
def preenchido(texto):
    return "" if texto.strip() else "é obrigatório"


def tem_arroba(texto):
    return "" if "@" in texto else "precisa ter @"


def tamanho_minimo(minimo):
    def verificar(texto):
        return "" if len(texto) >= minimo else f"precisa de {minimo} caracteres ou mais"
    return verificar


REGRAS = {
    "nome": [preenchido, tamanho_minimo(3)],
    "email": [preenchido, tem_arroba],
    "senha": [tamanho_minimo(8)],
}


def validar(dados):
    erros = []
    for campo, regras in REGRAS.items():
        for regra in regras:
            problema = regra(dados.get(campo, ""))
            if problema:
                erros.append(f"{campo} {problema}")
                break
    return erros


print(validar({"nome": "Lia", "email": "lia@site.com", "senha": "segredo123"}))
print(validar({"nome": "Jo", "email": "", "senha": "123"}))
```

```saida
[]
['nome precisa de 3 caracteres ou mais', 'email é obrigatório', 'senha precisa de 8 caracteres ou mais']
```

**Análise.**

- Todas as regras seguem o **mesmo contrato**: recebem um texto e devolvem a descrição do problema, ou um texto vazio.
- `tamanho_minimo(3)` tem parênteses, porque é uma chamada que **devolve** a regra. `preenchido` não tem, porque já é a regra.
- Acrescentar um campo é acrescentar uma linha em `REGRAS`. A função `validar` não muda.
- O `break` evita mostrar dois problemas do mesmo campo. Um e-mail vazio já não precisa da mensagem sobre o @.

## Erros comuns {#erros-comuns}

**Enviar o resultado em vez da função:**

```python erro="TypeError"
def dobrar(n):
    return n * 2


print(list(map(dobrar(2), [1, 2, 3])))
```

`dobrar(2)` é 4, e `map` tenta chamar `4(1)`. A mensagem `'int' object is not callable` quase sempre indica parênteses a mais ou um nome de função sobrescrito.

**Esquecer os parênteses ao executar.** `if usuario_ativo:` é sempre verdadeiro quando `usuario_ativo` é uma função. O correto é `if usuario_ativo():`.

**Contratos diferentes no mesmo dicionário.** Se algumas funções recebem dois argumentos e outras um, a chamada única deixa de funcionar.

## Boas práticas {#boas-praticas}

- Troque sequências longas de `elif` que só escolhem uma ação por um dicionário de funções.
- Documente o que se espera da função recebida: quantos argumentos e o que devolve.
- Não use essa técnica quando duas ou três condições resolvem. Um `if` é mais direto.

## Exercícios {#exercicios}

:::exercicio basico Aplicar a todos
Escreva `aplicar(funcao, itens)`, que devolve uma lista com o resultado da função para cada item. Teste com `len` e com `str.upper`, para `["sol", "chuva"]`.

:::solucao
```python
def aplicar(funcao, itens):
    return [funcao(item) for item in itens]


palavras = ["sol", "chuva"]
print(aplicar(len, palavras))
print(aplicar(str.upper, palavras))
```

```saida
[3, 5]
['SOL', 'CHUVA']
```

`len` é enviada sem parênteses. Quem a chama é `aplicar`.
:::
:::

:::exercicio basico Com ou sem parênteses?
Corrija as linhas erradas: (1) `sorted(nomes, key=len())`; (2) `texto = input`; (3) `acoes = {"sair": encerrar()}`; (4) `list(map(str, numeros))`.

:::solucao
1. `sorted(nomes, key=len)`: quem chama é `sorted`.
2. `texto = input()`: sem parênteses, `texto` seria a própria função.
3. `acoes = {"sair": encerrar}`: do contrário, o programa encerraria ao criar o dicionário.
4. Está correta.
:::
:::

:::exercicio intermediario Melhor segundo um critério
Escreva `melhor(itens, criterio)`, que devolve o item com o maior valor de `criterio(item)`, sem usar `max`. Para uma lista vazia, devolva `None`. Teste com a palavra mais longa e com o número mais distante de zero.

:::solucao
```python
def melhor(itens, criterio):
    escolhido = None
    maior_valor = None
    for item in itens:
        valor = criterio(item)
        if maior_valor is None or valor > maior_valor:
            escolhido, maior_valor = item, valor
    return escolhido


print(melhor(["sol", "estrela", "lua"], len))
print(melhor([3, -9, 5], abs))
print(melhor([], len))
```

```saida
estrela
-9
None
```

O critério é calculado uma vez por item e guardado. É essencialmente o que `max(itens, key=criterio)` faz.
:::
:::

:::exercicio desafiador Encadear transformações
Escreva `compor(*funcoes)`, que devolve uma função que aplica todas em sequência. `compor(str.strip, str.lower, sem_espacos)` deve limpar um texto nas três etapas.

:::solucao
```python
def compor(*funcoes):
    def aplicar(valor):
        for funcao in funcoes:
            valor = funcao(valor)
        return valor
    return aplicar


def sem_espacos(texto):
    return "-".join(texto.split())


gerar_endereco = compor(str.strip, str.lower, sem_espacos)
print(gerar_endereco("  Guia   de Python "))
print(compor()("igual"))
```

```saida
guia-de-python
igual
```

A função reúne três ideias: `*args`, funções como argumentos e closure. Sem nenhuma função, o valor sai como entrou.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Funções lambda](09-lambda.html)
- [Métodos de listas: o parâmetro key](/modulos/03-estruturas-de-dados/04-metodos-de-listas.html#key)
- Documentação oficial: [programação funcional](https://docs.python.org/pt-br/3/howto/functional.html) e [módulo `operator`](https://docs.python.org/pt-br/3/library/operator.html)

=== modulos/04-funcoes/09-lambda.html | Funções lambda | Funções de uma expressão só, escritas no lugar em que são usadas.
## O que é {#o-que-e}

`lambda` cria uma função pequena, sem nome, formada por **uma única expressão**. O valor da expressão é devolvido automaticamente.

```python
precos = [("Mouse", 80), ("Cabo", 25), ("Teclado", 140)]
print(sorted(precos, key=lambda item: item[1]))
```

```saida
[('Cabo', 25), ('Mouse', 80), ('Teclado', 140)]
```

As duas formas abaixo são equivalentes:

<figure class="diagrama"><svg viewBox="0 0 700 180" role="img" aria-label="A função def preco com parâmetro item e return item[1] corresponde a lambda item: item[1]">
<text class="peq" x="10" y="42">com def</text><text class="mono" style="font-size:16px" x="110" y="34">def preco(</text><rect class="d-azul" x="208" y="14" width="52" height="28" rx="4"/><text class="meio mono" style="font-size:16px" x="234" y="34">item</text><text class="mono" style="font-size:16px" x="264" y="34">):</text>
<text class="mono" style="font-size:16px" x="148" y="66">return</text><rect class="d-aqui" x="214" y="47" width="82" height="28" rx="4"/><text class="meio mono" style="font-size:16px" x="255" y="66">item[1]</text>
<path class="d-guia" d="M10 96H690"/>
<text class="peq" x="10" y="142">com lambda</text><text class="mono" style="font-size:16px" x="110" y="143">lambda</text><rect class="d-azul" x="180" y="123" width="52" height="28" rx="4"/><text class="meio mono" style="font-size:16px" x="206" y="143">item</text><text class="mono" style="font-size:16px" x="235" y="143">:</text><rect class="d-aqui" x="254" y="123" width="82" height="28" rx="4"/><text class="meio mono" style="font-size:16px" x="295" y="143">item[1]</text>
<text class="peq" x="400" y="34">O parâmetro e a expressão</text><text class="peq" x="400" y="52">são os mesmos.</text><text class="peq" x="400" y="134">Desaparecem o nome,</text><text class="peq" x="400" y="152">os parênteses e o return.</text>
</svg><figcaption>lambda não faz nada que def não faça. É uma forma mais curta para funções descartáveis.</figcaption></figure>

## Por que existe {#por-que-existe}

Algumas funções são usadas uma vez, em um só lugar, e são tão curtas que dar um nome a elas atrapalha. O critério de uma ordenação é o caso típico: com `lambda`, ele fica à vista, ao lado de `sorted`.

O nome vem do cálculo lambda, um sistema matemático dos anos 1930 baseado em funções. Você não precisa conhecê-lo.

## Sintaxe {#sintaxe}

```texto
lambda parâmetros: expressão
```

| Permitido | Não permitido |
|---|---|
| Nenhum, um ou vários parâmetros | Atribuição com `=` |
| Valores padrão, `*args` e `**kwargs` | `return`, `for`, `while`, `if` em bloco |
| Expressão condicional: `a if x else b` | Várias linhas de instruções |
| Chamar outras funções | Docstring e anotações de tipo |

Escrever `lambda x: return x` gera `SyntaxError`: `return` é uma instrução, e só cabe uma expressão.

## Usos principais {#usos}

### Critério de ordenação {#ordenacao}

```python
alunos = [
    {"nome": "Rui", "nota": 8.5},
    {"nome": "Ana", "nota": 9.0},
    {"nome": "Bia", "nota": 8.5},
]

for aluno in sorted(alunos, key=lambda a: (-a["nota"], a["nome"])):
    print(aluno["nome"], aluno["nota"])
```

```saida
Ana 9.0
Bia 8.5
Rui 8.5
```

A tupla define dois critérios. O sinal de menos inverte só a nota: da maior para a menor, e, no empate, por nome em ordem alfabética. É a solução prometida em [Métodos de listas](/modulos/03-estruturas-de-dados/04-metodos-de-listas.html). O sinal só funciona com números. Para inverter textos, faça duas ordenações, da menos importante para a mais importante, pois `sorted` preserva a ordem dos empatados.

### Com max, min e outras funções {#max-e-min}

```python
estoque = {"parafuso": 120, "porca": 45, "arruela": 300}
print(max(estoque, key=lambda nome: estoque[nome]))
print(min(estoque.items(), key=lambda par: par[1]))
```

```saida
arruela
('porca', 45)
```

### Ações curtas em um dicionário {#dicionario}

```python
conversoes = {
    "km para milhas": lambda km: km * 0.621371,
    "celsius para fahrenheit": lambda c: c * 9 / 5 + 32,
}
for nome, converter in conversoes.items():
    print(f"{nome}: {converter(100):.1f}")
```

```saida
km para milhas: 62.1
celsius para fahrenheit: 212.0
```

## Quando preferir def {#preferir-def}

| Situação | Motivo |
|---|---|
| Vai dar um nome a ela: `dobro = lambda n: n * 2` | A PEP 8 recomenda `def`. Nos erros, uma lambda aparece como `<lambda>`, sem nome |
| Será usada em mais de um lugar | O nome evita repetir a regra |
| Precisou de uma condição dentro de outra | A leitura fica difícil |
| Merece explicação ou teste | Só `def` aceita docstring |

Regra prática: se você precisou parar para decifrar a lambda, escreva `def`.

## Alternativas {#alternativas}

Nem sempre é preciso criar uma função. Se já existe uma que faz o trabalho, envie-a diretamente: `key=len` em vez de `key=lambda x: len(x)`. Para acessar campos, o módulo `operator` tem funções prontas:

```python
from operator import itemgetter

alunos = [{"nome": "Rui", "nota": 8.5}, {"nome": "Ana", "nota": 9.0}]
print(max(alunos, key=itemgetter("nota"))["nome"])
```

```saida
Ana
```

E, no lugar de `map` e `filter` com lambda, prefira a comprehension:

```python
numeros = [1, 2, 3, 4]
print(list(map(lambda n: n ** 2, filter(lambda n: n % 2 == 0, numeros))))
print([n ** 2 for n in numeros if n % 2 == 0])
```

```saida
[4, 16]
[4, 16]
```

## Exemplo prático: ranking com desempate {#exemplo-pratico}

```python arquivo="campeonato.py"
times = [
    {"nome": "Azul", "vitorias": 5, "empates": 2, "saldo": 7},
    {"nome": "Verde", "vitorias": 5, "empates": 2, "saldo": 9},
    {"nome": "Branco", "vitorias": 6, "empates": 0, "saldo": 4},
]


def pontos(time):
    return time["vitorias"] * 3 + time["empates"]


tabela = sorted(times, key=lambda t: (-pontos(t), -t["vitorias"], -t["saldo"], t["nome"]))
for posicao, time in enumerate(tabela, start=1):
    print(f"{posicao}. {time['nome']:<7} {pontos(time)} pts  saldo {time['saldo']:+d}")
```

```saida
1. Branco  18 pts  saldo +4
2. Verde   17 pts  saldo +9
3. Azul    17 pts  saldo +7
```

**Análise.**

- O regulamento inteiro (pontos, vitórias, saldo, nome) está em uma linha, na ordem de importância.
- `pontos` é usada em dois lugares e tem significado próprio. Por isso é uma função com nome, e a lambda a chama.
- Com a chave terminando no nome, a ordem nunca depende de como a lista estava antes.

## Erros comuns {#erros-comuns}

**Criar lambdas em um laço.** A variável é consultada quando a função **executa**, e não quando é criada:

```python
acoes = [lambda: numero for numero in range(3)]
print([acao() for acao in acoes])

acoes = [lambda numero=numero: numero for numero in range(3)]
print([acao() for acao in acoes])
```

```saida
[2, 2, 2]
[0, 1, 2]
```

Na primeira lista, as três funções olham para a mesma variável, que terminou em 2. Na segunda, o valor padrão é avaliado na criação e fica guardado em cada uma. É a característica dos [parâmetros padrão](05-parametros-padrao.html#armadilha) trabalhando a seu favor. O mesmo aconteceria com `def` dentro do laço.

**Usar o resultado em vez da função.** `key=lambda` já é a função. Não a execute.

**Ordenar com campos ausentes.** `lambda p: p["preco"]` gera `KeyError` se algum registro não tiver o campo. Use `p.get("preco", 0)` se houver um padrão que faça sentido.

## Boas práticas {#boas-praticas}

- Uma lambda deve caber na linha e ser entendida de imediato.
- Dê ao parâmetro um nome que lembre o item: `lambda aluno: aluno["nota"]`. Uma letra é aceitável quando o contexto é óbvio.

## Exercícios {#exercicios}

:::exercicio basico Do mais novo ao mais velho
Ordene `[("Ana", 31), ("Davi", 19), ("Lia", 25)]` pela idade, com `sorted` e uma lambda.

:::solucao
```python
pessoas = [("Ana", 31), ("Davi", 19), ("Lia", 25)]
print(sorted(pessoas, key=lambda pessoa: pessoa[1]))
```

```saida
[('Davi', 19), ('Lia', 25), ('Ana', 31)]
```

A lambda recebe **um** item da lista, uma tupla, e devolve o valor que serve para comparar.
:::
:::

:::exercicio basico Ordene de três formas
Ordene `["Pera", "uva", "Abacaxi", "kiwi"]` por tamanho, pela última letra e em ordem alfabética sem diferenciar maiúsculas.

:::solucao
```python
frutas = ["Pera", "uva", "Abacaxi", "kiwi"]
print(sorted(frutas, key=len))
print(sorted(frutas, key=lambda fruta: fruta[-1]))
print(sorted(frutas, key=str.lower))
```

```saida
['uva', 'Pera', 'kiwi', 'Abacaxi']
['Pera', 'uva', 'Abacaxi', 'kiwi']
['Abacaxi', 'kiwi', 'Pera', 'uva']
```

Só a segunda precisa de lambda. Nas outras, já existe uma função pronta.
:::
:::

:::exercicio intermediario Agenda do dia
Ordene as tarefas: primeiro as não concluídas, depois por prioridade (1 é a mais alta) e, por fim, por horário.

```python
tarefas = [
    {"titulo": "Relatório", "feita": False, "prioridade": 2, "hora": "09:00"},
    {"titulo": "Café", "feita": True, "prioridade": 3, "hora": "08:00"},
    {"titulo": "Reunião", "feita": False, "prioridade": 1, "hora": "14:00"},
    {"titulo": "Revisão", "feita": False, "prioridade": 1, "hora": "10:30"},
]
```

:::solucao
```python
tarefas = [
    {"titulo": "Relatório", "feita": False, "prioridade": 2, "hora": "09:00"},
    {"titulo": "Café", "feita": True, "prioridade": 3, "hora": "08:00"},
    {"titulo": "Reunião", "feita": False, "prioridade": 1, "hora": "14:00"},
    {"titulo": "Revisão", "feita": False, "prioridade": 1, "hora": "10:30"},
]
ordem = sorted(tarefas, key=lambda t: (t["feita"], t["prioridade"], t["hora"]))
print([t["titulo"] for t in ordem])
```

```saida
['Revisão', 'Reunião', 'Relatório', 'Café']
```

`False` vem antes de `True`, porque equivalem a 0 e 1. Horários com dois dígitos podem ser comparados como texto.
:::
:::

:::exercicio desafiador Quando a lambda não serve
A expressão abaixo classifica temperaturas. Reescreva-a de forma legível e explique por que é melhor.

```python
f = lambda t: "frio" if t < 15 else "ameno" if t < 25 else "quente" if t < 35 else "extremo"
```

:::solucao
```python
def classificar_temperatura(graus):
    """Descreve uma temperatura em graus Celsius."""
    if graus < 15:
        return "frio"
    if graus < 25:
        return "ameno"
    if graus < 35:
        return "quente"
    return "extremo"


print([classificar_temperatura(t) for t in (10, 15, 30, 35)])
```

```saida
['frio', 'ameno', 'quente', 'extremo']
```

A função tem um nome que explica o propósito, aceita docstring e mostra uma regra por linha. Acrescentar uma faixa é acrescentar duas linhas. A lambda já tinha nome (`f`), e portanto não havia vantagem em usá-la.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Funções como objetos de primeira classe](08-primeira-classe.html)
- [Listas de dicionários](/modulos/03-estruturas-de-dados/13-listas-de-dicionarios.html)
- Documentação oficial: [expressões lambda](https://docs.python.org/pt-br/3/tutorial/controlflow.html#lambda-expressions) e [técnicas de ordenação](https://docs.python.org/pt-br/3/howto/sorting.html)

=== modulos/04-funcoes/10-recursao.html | Funções recursivas | Funções que chamam a si mesmas para resolver uma versão menor do mesmo problema.
## O que é {#o-que-e}

Uma função **recursiva** chama a si mesma. Ela resolve um problema reduzindo-o a uma versão menor dele próprio, até chegar a um caso tão simples que a resposta é imediata.

O fatorial é o exemplo clássico. `4!` é `4 × 3 × 2 × 1`, e também `4 × 3!`:

```python
def fatorial(n):
    if n <= 1:
        return 1
    return n * fatorial(n - 1)


print(fatorial(4))
```

```saida
24
```

## Por que existe {#por-que-existe}

Para o fatorial, um laço seria suficiente. A recursão mostra seu valor em dados que **contêm a si mesmos**: pastas dentro de pastas, comentários com respostas que têm respostas, categorias com subcategorias. A quantidade de níveis é desconhecida, e um número fixo de laços aninhados não resolve.

## As duas partes obrigatórias {#partes}

| Parte | O que faz | No fatorial |
|---|---|---|
| **Caso base** | Responde sem nova chamada. É o que encerra | `if n <= 1: return 1` |
| **Passo recursivo** | Chama a função com um problema **menor** | `n * fatorial(n - 1)` |

Sem caso base, ou se o problema não diminuir, as chamadas não terminam.

## Como funciona {#como-funciona}

Cada chamada tem as próprias variáveis e fica **pausada** à espera da chamada que fez. O Python guarda essas chamadas em uma pilha: a última a entrar é a primeira a terminar. No rastreador, "2ª" indica a segunda chamada ativa:

:::rastreador

```python
def fatorial(n):
    if n <= 1:
        return 1
    menor = fatorial(n - 1)
    return n * menor

print(fatorial(3))
```

```passos
A função é registrada.
Primeira chamada, com n igual a 3.
3 é menor ou igual a 1? Não.
Para continuar, é preciso conhecer fatorial(2). Esta chamada fica em pausa.
Segunda chamada, com o próprio n, igual a 2. A primeira continua existindo.
Precisa de fatorial(1). A segunda também fica em pausa.
Terceira chamada: n é 1. Este é o caso base.
Devolve 1. A terceira chamada termina, e a segunda recebe o valor em menor.
A segunda calcula 2 * 1, devolve 2 e termina.
A primeira calcula 3 * 2 e devolve 6.
```

:::

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="As chamadas descem de fatorial(3) até fatorial(1) e os resultados sobem: 1, 2 e 6">
<text class="meio forte" x="350" y="20">as chamadas descem, e os resultados sobem</text>
<rect class="d-caixa" x="240" y="40" width="220" height="40" rx="6"/><text class="meio mono" x="350" y="65">3 * fatorial(2)</text>
<rect class="d-caixa" x="240" y="112" width="220" height="40" rx="6"/><text class="meio mono" x="350" y="137">2 * fatorial(1)</text>
<rect class="d-aqui" x="240" y="184" width="220" height="40" rx="6"/><text class="meio mono" x="350" y="209">1</text><text class="peq" x="475" y="209">caso base</text>
<path class="d-seta" d="M290 80V109"/><path class="d-seta" d="M290 152V181"/>
<path class="d-seta" d="M410 184V155"/><path class="d-seta" d="M410 112V83"/><path class="d-seta" d="M460 60H547"/>
<text class="peq" style="text-anchor:end" x="278" y="100">chama</text><text class="peq" style="text-anchor:end" x="278" y="172">chama</text><text class="peq" x="422" y="172">devolve 1</text><text class="peq" x="422" y="100">devolve 2</text><text class="peq" x="555" y="65">devolve 6</text>
</svg><figcaption>Nenhuma multiplicação acontece na descida. Elas são feitas na volta, da chamada mais interna para a mais externa.</figcaption></figure>

## Como pensar de forma recursiva {#como-pensar}

Não tente acompanhar todas as chamadas de cabeça. Faça três perguntas:

1. **Qual é a menor entrada possível, e qual a resposta para ela?** Esse é o caso base.
2. **Supondo que a função já funcione para um problema menor**, como uso esse resultado para resolver o meu?
3. **Cada chamada se aproxima do caso base?**

O passo 2 é uma questão de confiança: assuma que a chamada interna funciona e concentre-se só no nível atual.

## Exemplo prático: tamanho de pastas {#exemplo-pratico}

Uma pasta contém arquivos e outras pastas. Os arquivos são representados pelo tamanho em kB, e as pastas, por dicionários:

```python arquivo="pastas.py"
projeto = {
    "leia-me.txt": 4,
    "imagens": {
        "logo.png": 120,
        "fotos": {"equipe.jpg": 900, "sede.jpg": 750},
    },
    "codigo": {"main.py": 8, "testes": {}},
}


def tamanho(pasta):
    total = 0
    for conteudo in pasta.values():
        if isinstance(conteudo, dict):
            total += tamanho(conteudo)
        else:
            total += conteudo
    return total


def mostrar(pasta, nivel=0):
    for nome, conteudo in pasta.items():
        if isinstance(conteudo, dict):
            print(f"{'  ' * nivel}{nome}/ ({tamanho(conteudo)} kB)")
            mostrar(conteudo, nivel + 1)
        else:
            print(f"{'  ' * nivel}{nome} ({conteudo} kB)")


mostrar(projeto)
print("Total:", tamanho(projeto), "kB")
```

```saida
leia-me.txt (4 kB)
imagens/ (1770 kB)
  logo.png (120 kB)
  fotos/ (1650 kB)
    equipe.jpg (900 kB)
    sede.jpg (750 kB)
codigo/ (8 kB)
  main.py (8 kB)
  testes/ (0 kB)
Total: 1782 kB
```

**Análise.**

- O caso base não aparece em um `if` separado. Uma pasta sem subpastas simplesmente não faz novas chamadas, e a pasta vazia devolve 0.
- A função funciona para qualquer profundidade, sem nenhuma alteração.
- `nivel` acompanha a profundidade. Cada chamada recebe o valor aumentado, e o da chamada anterior não muda.
- `mostrar` calcula o tamanho de cada pasta de novo. Em estruturas enormes, seria melhor calcular uma vez e guardar.

## Limites {#limites}

O Python limita a quantidade de chamadas pendentes, por padrão a cerca de mil, para que um erro não esgote a memória:

```python erro="RecursionError"
def contagem(n):
    return contagem(n - 1)


contagem(3)
```

A função passa por zero e continua com números negativos, porque não há caso base que a encerre. O erro é `RecursionError: maximum recursion depth exceeded`.

O mesmo erro surge em uma função **correta** com uma entrada grande, como `fatorial(5000)`. O limite pode ser alterado com `sys.setrecursionlimit`, mas a solução adequada é usar um laço.

## O custo de recalcular {#custo}

Na sequência de Fibonacci, cada número é a soma dos dois anteriores. A tradução direta funciona, mas é muito lenta:

```python
chamadas = 0


def fibonacci(n):
    global chamadas
    chamadas += 1
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


for n in (10, 20, 25):
    chamadas = 0
    print(n, fibonacci(n), chamadas)
```

```saida
10 55 177
20 6765 21891
25 75025 242785
```

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Árvore de chamadas de fibonacci(5): fibonacci(3) é calculado duas vezes e fibonacci(2), três">
<path class="d-linha" d="M350 42L200 78M350 42L510 78M200 104L110 138M200 104L290 138M510 104L440 138M510 104L590 138M110 164L70 198M110 164L150 198"/>
<rect class="d-caixa" x="320" y="14" width="60" height="28" rx="5"/><text class="meio mono" x="350" y="33">f(5)</text>
<rect class="d-caixa" x="170" y="76" width="60" height="28" rx="5"/><text class="meio mono" x="200" y="95">f(4)</text><rect class="d-aqui" x="480" y="76" width="60" height="28" rx="5"/><text class="meio mono" x="510" y="95">f(3)</text>
<rect class="d-aqui" x="80" y="136" width="60" height="28" rx="5"/><text class="meio mono" x="110" y="155">f(3)</text><rect class="d-azul" x="260" y="136" width="60" height="28" rx="5"/><text class="meio mono" x="290" y="155">f(2)</text><rect class="d-azul" x="410" y="136" width="60" height="28" rx="5"/><text class="meio mono" x="440" y="155">f(2)</text><rect class="d-caixa" x="560" y="136" width="60" height="28" rx="5"/><text class="meio mono" x="590" y="155">f(1)</text>
<rect class="d-azul" x="40" y="196" width="60" height="28" rx="5"/><text class="meio mono" x="70" y="215">f(2)</text><rect class="d-caixa" x="120" y="196" width="60" height="28" rx="5"/><text class="meio mono" x="150" y="215">f(1)</text>
<text class="peq" x="330" y="200">f(3) é calculado duas vezes, e f(2), três.</text><text class="peq" x="330" y="218">As chamadas de f(2) foram omitidas.</text>
</svg><figcaption>O trabalho repetido cresce rapidamente. Para n igual a 30, seriam mais de dois milhões de chamadas.</figcaption></figure>

A solução é **lembrar** os resultados já calculados, técnica chamada de *memoização*. A biblioteca padrão faz isso com uma linha antes da função:

```python
from functools import cache


@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(100))
```

```saida
354224848179261915075
```

O `@cache` é um **decorador**, tema do módulo 9. Ele guarda cada resultado em um dicionário e só executa a função para argumentos novos. Só é adequado para funções puras, em que o mesmo argumento sempre dá o mesmo resultado.

## Recursão ou laço? {#recursao-ou-laco}

| | Laço | Recursão |
|---|---|---|
| Sequência simples: somar, contar, buscar | **Preferível** | Funciona, com mais custo |
| Dados aninhados com profundidade desconhecida | Exige controlar uma pilha manualmente | **Natural** |
| Memória | Constante | Uma chamada pendente por nível |
| Limite | Nenhum | Cerca de mil níveis |

Tudo que se faz com recursão também se faz com laço, e o contrário. Em Python, use o laço por padrão e a recursão quando a estrutura dos dados for recursiva.

## Erros comuns {#erros-comuns}

**Esquecer o `return` na chamada recursiva.** Se a última linha for `fatorial(n - 1)` sem `return`, o resultado se perde, e a função devolve `None`.

**Caso base que pode ser pulado.** Com `if n == 0`, a chamada `f(-1)` ou `f(2.5)` nunca chega a zero. Prefira `<=` e valide a entrada.

**Lista compartilhada entre chamadas.** Usar `resultado=[]` como padrão acumula valores de execuções anteriores. É a [armadilha dos padrões mutáveis](05-parametros-padrao.html#armadilha).

## Boas práticas {#boas-praticas}

- Escreva o caso base primeiro, no início da função.
- Teste com a menor entrada, depois com a seguinte.
- Se a profundidade depender de dados externos, considere um laço com uma lista servindo de pilha.

## Exercícios {#exercicios}

:::exercicio basico Somar até n
Escreva `somar_ate(n)`, recursiva, que devolve 1 + 2 + ... + n. Para 0, devolve 0.

:::solucao
```python
def somar_ate(n):
    if n <= 0:
        return 0
    return n + somar_ate(n - 1)


print(somar_ate(4))
```

```saida
10
```

A soma até 4 é 4 mais a soma até 3. Encontrar essa frase é metade da solução.
:::
:::

:::exercicio basico Contagem regressiva
Escreva `contagem(n)`, recursiva, que mostra de `n` até 1 e depois `Fim`. Identifique o caso base.

:::solucao
```python
def contagem(n):
    if n <= 0:
        print("Fim")
        return
    print(n)
    contagem(n - 1)


contagem(3)
```

```saida
3
2
1
Fim
```

O caso base é `n <= 0`. O `return` sem valor apenas encerra a função.
:::
:::

:::exercicio intermediario Achatar listas
Escreva `achatar(itens)`, que transforma `[1, [2, [3, 4]], 5]` em `[1, 2, 3, 4, 5]`, com qualquer profundidade.

:::solucao
```python
def achatar(itens):
    resultado = []
    for item in itens:
        if isinstance(item, list):
            resultado.extend(achatar(item))
        else:
            resultado.append(item)
    return resultado


print(achatar([1, [2, [3, 4]], 5]))
print(achatar([[], [[]]]))
```

```saida
[1, 2, 3, 4, 5]
[]
```

`extend` acrescenta os itens da lista já achatada. Com `append`, o aninhamento seria mantido.
:::
:::

:::exercicio desafiador Caminho até um arquivo
Usando a estrutura de pastas do exemplo, escreva `procurar(pasta, alvo)`, que devolve o caminho completo, como `imagens/fotos/sede.jpg`, ou `None`.

:::solucao
```python
def procurar(pasta, alvo):
    for nome, conteudo in pasta.items():
        if nome == alvo:
            return nome
        if isinstance(conteudo, dict):
            caminho = procurar(conteudo, alvo)
            if caminho is not None:
                return f"{nome}/{caminho}"
    return None


projeto = {"leia-me.txt": 4, "imagens": {"logo.png": 120, "fotos": {"sede.jpg": 750}}}
print(procurar(projeto, "sede.jpg"))
print(procurar(projeto, "nada.txt"))
```

```saida
imagens/fotos/sede.jpg
None
```

Cada nível acrescenta o próprio nome ao caminho que recebeu do nível de baixo. O erro típico é escrever `return procurar(conteudo, alvo)` diretamente: a busca terminaria na primeira subpasta, mesmo sem encontrar nada.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Estruturas aninhadas](/modulos/03-estruturas-de-dados/12-estruturas-aninhadas.html)
- [Escopo local e global](07-escopo.html)
- Documentação oficial: [`functools.cache`](https://docs.python.org/pt-br/3/library/functools.html#functools.cache) e [`sys.setrecursionlimit`](https://docs.python.org/pt-br/3/library/sys.html#sys.setrecursionlimit)

=== modulos/04-funcoes/11-docstrings.html | Docstrings | A documentação que mora dentro da função e que o editor, o help() e as outras pessoas conseguem ler.
## O que é {#o-que-e}

Uma **docstring** é um texto colocado como **primeira instrução** de uma função, um módulo ou uma classe para explicar o que ele faz. O Python a guarda junto com o objeto.

```python
def area_do_triangulo(base, altura):
    """Calcula a área de um triângulo a partir da base e da altura."""
    return base * altura / 2


print(area_do_triangulo(6, 4))
print(area_do_triangulo.__doc__)
```

```saida
12.0
Calcula a área de um triângulo a partir da base e da altura.
```

## Por que existe {#por-que-existe}

Um comentário só é visto por quem abre o arquivo. A docstring acompanha a função aonde ela for:

- O editor a mostra quando você digita o nome da função ou passa o mouse sobre ela.
- `help(funcao)` a exibe no terminal.
- Ferramentas geram páginas inteiras de documentação a partir delas.

```python
def area_do_triangulo(base, altura):
    """Calcula a área de um triângulo a partir da base e da altura."""
    return base * altura / 2


help(area_do_triangulo)
```

```saida
Help on function area_do_triangulo in module __main__:

area_do_triangulo(base, altura)
    Calcula a área de um triângulo a partir da base e da altura.
```

## Docstring ou comentário? {#docstring-ou-comentario}

| | Docstring | Comentário |
|---|---|---|
| Para quem | Quem vai **usar** a função | Quem vai **alterar** o código |
| Responde | O que faz, o que recebe, o que devolve | Por que foi feito assim |
| Disponível em execução | Sim, em `__doc__` | Não, é descartado |
| Sintaxe | `"""texto"""` na primeira linha do corpo | `# texto` em qualquer lugar |

## Sintaxe e convenções {#sintaxe}

As convenções estão na [PEP 257](https://peps.python.org/pep-0257/). Para funções simples, basta uma linha:

- três aspas duplas, mesmo quando cabe em uma linha;
- uma frase que diz o que a função faz, com ponto final;
- sem linha em branco antes ou depois.

Quando há mais a dizer, use a forma longa: um resumo de uma linha, uma linha em branco e os detalhes.

```python
def calcular_parcela(valor, taxa, meses):
    """Calcula a parcela fixa de um financiamento.

    Usa o sistema de prestações iguais (Tabela Price). Com taxa zero,
    o valor é apenas dividido pelo número de meses.

    Args:
        valor: quantia financiada, em reais.
        taxa: juros mensais em porcentagem. Para 1,5%, informe 1.5.
        meses: quantidade de parcelas, a partir de 1.

    Returns:
        O valor da parcela, arredondado para centavos.
    """
    if taxa == 0:
        return round(valor / meses, 2)
    juros = taxa / 100
    return round(valor * juros / (1 - (1 + juros) ** -meses), 2)


print(calcular_parcela(10000, 1.5, 24))
print(calcular_parcela(1200, 0, 12))
```

```saida
499.24
100.0
```

A docstring resolve dúvidas que a assinatura não resolve: a taxa é 1.5 ou 0.015? Mensal ou anual? O resultado vem arredondado? São justamente os pontos em que alguém erraria.

As seções `Args` e `Returns` seguem o estilo do Google, um dos mais usados. Há outros, como o do NumPy e o do Sphinx. O Python não exige nenhum. Dentro de um projeto, use sempre o mesmo.

## O que escrever {#o-que-escrever}

| Inclua | Evite |
|---|---|
| O que a função faz, do ponto de vista de quem a usa | Como ela faz, passo a passo |
| Unidades e formatos: reais, porcentagem, `AAAA-MM-DD` | Repetir o nome: "Função que calcula parcela" |
| Casos especiais: lista vazia, zero, `None` | Informações que mudam: autor, data de alteração |
| Se altera algum argumento | O óbvio: "valor: o valor" |

Compare:

```python
def media(notas):
    """Função que recebe notas e retorna a média."""
    return sum(notas) / len(notas) if notas else None


def media_melhor(notas):
    """Devolve a média aritmética, ou None se a lista estiver vazia."""
    return sum(notas) / len(notas) if notas else None


print(media_melhor([]))
```

```saida
None
```

A primeira não acrescenta nada ao nome. A segunda informa a única coisa que surpreenderia alguém.

## Exemplos que se testam {#doctest}

Uma docstring pode conter exemplos no formato do interpretador. O módulo `doctest`, da biblioteca padrão, executa esses exemplos e compara os resultados:

```python arquivo="textos.py"
def abreviar(nome):
    """Reduz os nomes do meio à inicial.

    >>> abreviar("Maria Clara Souza Lima")
    'Maria C. S. Lima'
    >>> abreviar("Ana")
    'Ana'
    """
    partes = nome.split()
    if len(partes) < 3:
        return nome
    meio = [f"{parte[0]}." for parte in partes[1:-1]]
    return " ".join([partes[0], *meio, partes[-1]])


if __name__ == "__main__":
    import doctest

    print(doctest.testmod())
```

```saida
TestResults(failed=0, attempted=2)
```

Dois exemplos executados, nenhuma falha. Se alguém alterar a função e o exemplo deixar de valer, o `doctest` mostra o esperado e o obtido. Também é possível testar um arquivo sem escrever nada nele, com `python -m doctest textos.py -v`. A linha `if __name__ == "__main__"` é explicada em [Organização de funções](13-organizacao.html#main).

O `doctest` é ótimo para garantir que a documentação está correta. Para testar de verdade um programa, o módulo 12 apresenta o `pytest`.

## Docstring de módulo {#modulo}

O próprio arquivo pode ter uma. Ela fica na primeira linha, antes dos `import`, e resume o propósito do arquivo:

```texto
"""Funções para formatar e validar textos digitados pelo usuário."""

import unicodedata
```

## Exemplo prático: funções prontas para compartilhar {#exemplo-pratico}

```python arquivo="medidas.py"
"""Conversões usadas em receitas culinárias."""

ML_POR_XICARA = 240


def xicaras_para_ml(xicaras):
    """Converte xícaras em mililitros, considerando 240 ml por xícara."""
    return xicaras * ML_POR_XICARA


def ajustar_receita(ingredientes, porcoes, desejadas):
    """Recalcula as quantidades para outro número de porções.

    Args:
        ingredientes: dicionário com o nome e a quantidade de cada item.
        porcoes: quantas porções a receita original rende.
        desejadas: quantas porções se quer preparar.

    Returns:
        Um dicionário novo. O original não é alterado.
    """
    fator = desejadas / porcoes
    return {nome: round(quantidade * fator, 1) for nome, quantidade in ingredientes.items()}


print(xicaras_para_ml(1.5))
print(ajustar_receita({"farinha (g)": 300, "ovos": 2}, porcoes=4, desejadas=6))
```

```saida
360.0
{'farinha (g)': 450.0, 'ovos': 3.0}
```

**Análise.**

- A função curta tem uma docstring curta. O tamanho acompanha a necessidade.
- A frase "Um dicionário novo. O original não é alterado" responde a uma dúvida que todo leitor do [módulo 3](/modulos/03-estruturas-de-dados/15-referencias.html) teria.
- O valor de 240 ml está documentado porque a medida varia entre países.

## Erros comuns {#erros-comuns}

**Colocar o texto antes do `def` ou depois de outra instrução.** Só a **primeira instrução do corpo** é uma docstring. Em outro lugar, o texto é ignorado, e `__doc__` é `None`.

**Usar `#` esperando que apareça em `help`.** Comentários não são guardados.

**Deixar a docstring desatualizada.** Uma documentação errada é pior que nenhuma, porque alguém confiará nela. Ao alterar a função, releia a docstring.

**Confundir docstring com `return`.** Uma função que só tem docstring é válida, mas devolve `None`.

## Boas práticas {#boas-praticas}

- Escreva a docstring **antes** do corpo. Se for difícil resumir a função em uma frase, ela provavelmente faz coisas demais.
- Documente toda função usada fora do próprio arquivo. Uma função interna e óbvia pode dispensar.
- Comece com um verbo: "Calcula", "Devolve", "Lê".

## Exercícios {#exercicios}

:::exercicio basico Uma frase
Escreva docstrings de uma linha para: (1) `eh_par(n)`, que devolve `True` ou `False`; (2) `remover_repetidos(lista)`, que mantém a ordem e não altera a original; (3) `ler_idade()`, que insiste até receber um valor de 0 a 120.

:::solucao
1. `"""Indica se o número é divisível por 2."""`
2. `"""Devolve uma nova lista sem repetidos, na ordem da primeira aparição."""`
3. `"""Pede a idade até receber um número inteiro de 0 a 120."""`

As três dizem o que importa para quem usa e omitem o modo como foi feito.
:::
:::

:::exercicio intermediario Documente e teste
Escreva `contar_palavras(texto)`, que devolve um dicionário com a frequência de cada palavra, sem diferenciar maiúsculas. Inclua uma docstring com dois exemplos e confira com `doctest`.

:::solucao
```python
def contar_palavras(texto):
    """Conta as ocorrências de cada palavra, sem diferenciar maiúsculas.

    A pontuação não é removida.

    >>> contar_palavras("Sol e lua e sol")
    {'sol': 2, 'e': 2, 'lua': 1}
    >>> contar_palavras("")
    {}
    """
    contagem = {}
    for palavra in texto.lower().split():
        contagem[palavra] = contagem.get(palavra, 0) + 1
    return contagem


import doctest

print(doctest.testmod())
```

```saida
TestResults(failed=0, attempted=2)
```

A frase sobre a pontuação registra uma limitação. Sem ela, alguém descobriria sozinho que `"sol,"` e `"sol"` são contadas separadamente.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Comentários](/modulos/01-introducao/11-comentarios.html)
- [Type hints](12-type-hints.html)
- Documentação oficial: [strings de documentação](https://docs.python.org/pt-br/3/tutorial/controlflow.html#documentation-strings), [`doctest`](https://docs.python.org/pt-br/3/library/doctest.html) e [PEP 257](https://peps.python.org/pep-0257/)

=== modulos/04-funcoes/12-type-hints.html | Type hints | Anotar os tipos que uma função espera e devolve, para que o editor encontre enganos antes da execução.
## O que é {#o-que-e}

**Type hints**, ou anotações de tipo, informam na assinatura o tipo de cada parâmetro e do resultado:

```python
def repetir(texto: str, vezes: int = 2) -> str:
    """Repete o texto a quantidade de vezes indicada."""
    return texto * vezes


print(repetir("ab"))
print(repetir("ab", 3))
```

```saida
abab
ababab
```

Lê-se: "`repetir` recebe um texto e um inteiro, cujo padrão é 2, e devolve um texto".

## Por que existe {#por-que-existe}

Uma função como `def buscar(dados, chave)` deixa dúvidas. `dados` é uma lista? Um dicionário? O que volta quando não há resultado? Com anotações, a resposta está na primeira linha: `def buscar(dados: list[str], chave: str) -> int | None`.

- **O editor ajuda mais.** Ao saber que algo é `str`, ele sugere os métodos de texto e sublinha usos incorretos.
- **Erros aparecem antes de executar.** Verificadores leem o código e apontam incompatibilidades.
- **A documentação não envelhece em silêncio.** Um verificador percebe quando a anotação e o código divergem.

## O Python não verifica as anotações {#nao-verifica}

Este é o ponto mais importante do capítulo. Durante a execução, as anotações são **ignoradas**:

```python
def dobrar(numero: int) -> int:
    return numero * 2


print(dobrar("oi"))
print(dobrar.__annotations__)
```

```saida
oioi
{'numero': <class 'int'>, 'return': <class 'int'>}
```

Nenhum erro. A palavra *hint* significa dica. Portanto, uma anotação **não substitui a validação** de dados digitados por alguém ou recebidos de fora.

Quem verifica são ferramentas externas, que analisam o código sem executá-lo:

| Ferramenta | Como usar |
|---|---|
| VS Code com a extensão Python | Na configuração `python.analysis.typeCheckingMode`, troque `off` por `basic` ou `standard`. Os problemas são sublinhados enquanto você digita |
| mypy | `pip install mypy` e depois `mypy arquivo.py` no terminal |

No exemplo acima, as duas apontariam que o argumento é `str`, quando se esperava `int`. O `pip`, que instala ferramentas e bibliotecas, será explicado no [módulo 8](/modulos/08-modulos-pacotes/09-pip-pypi.html). Até lá, o VS Code é suficiente.

## Sintaxe {#sintaxe}

<figure class="diagrama"><svg viewBox="0 0 700 150" role="img" aria-label="Dois-pontos anotam o parâmetro, o valor padrão vem depois do tipo e a seta anota o resultado">
<text class="mono" style="font-size:16px" x="60" y="80">def repetir(</text><rect class="d-azul" x="177" y="60" width="106" height="30" rx="4"/><text class="mono" style="font-size:16px" x="183" y="80">texto: str</text><text class="mono" style="font-size:16px" x="288" y="80">,</text><rect class="d-azul" x="306" y="60" width="144" height="30" rx="4"/><text class="mono" style="font-size:16px" x="312" y="80">vezes: int = 2</text><text class="mono" style="font-size:16px" x="455" y="80">)</text><rect class="d-aqui" x="474" y="60" width="66" height="30" rx="4"/><text class="mono" style="font-size:16px" x="479" y="80">-> str</text><text class="mono" style="font-size:16px" x="543" y="80">:</text>
<path class="d-linha" d="M230 60V36"/><text class="meio peq" x="230" y="28">nome: tipo</text>
<path class="d-linha" d="M378 90V114"/><text class="meio peq" x="378" y="132">o padrão vem depois do tipo</text>
<path class="d-linha" d="M507 60V36"/><text class="meio peq" x="507" y="28">tipo do resultado</text>
</svg><figcaption>Com anotação, o valor padrão leva espaços em volta do sinal de igual. Sem anotação, não.</figcaption></figure>

| Tipo | Anotação | Exemplo de valor |
|---|---|---|
| Básicos | `int`, `float`, `str`, `bool` | `5`, `2.5`, `"oi"`, `True` |
| Lista de textos | `list[str]` | `["a", "b"]` |
| Dicionário | `dict[str, float]` | `{"pão": 1.5}` |
| Conjunto | `set[int]` | `{1, 2}` |
| Tupla de tamanho fixo | `tuple[str, int]` | `("Ana", 30)` |
| Tupla de qualquer tamanho | `tuple[int, ...]` | `(1, 2, 3)` |
| Um tipo ou outro | `int \| str` | `5` ou `"5"` |
| Pode não haver valor | `str \| None` | `"Ana"` ou `None` |
| Não devolve nada | `-> None` | funções como `print` |
| Qualquer coisa | `Any`, do módulo `typing` | sem verificação |

Três detalhes:

- `float` aceita também inteiros. `area(5, 3)` está correto com `base: float`.
- Em `*args: int`, anota-se o tipo de **cada** argumento.
- Variáveis também aceitam anotação: `estoque: dict[str, int] = {}`. É útil para coleções vazias, em que o conteúdo não é evidente. Em `idade = 30`, é desnecessária.

:::nota Formas antigas
Em códigos mais velhos, você encontrará `List[str]`, `Dict[str, int]` e `Optional[str]`, importados de `typing`. Equivalem a `list[str]` (desde o Python 3.9), `dict[str, int]` e `str | None` (desde o 3.10). Prefira as atuais. O módulo 9 aprofunda o assunto.
:::

## A anotação que evita mais defeitos {#none}

`| None` avisa que o resultado pode não existir, e o verificador cobra o tratamento:

```python
def buscar_telefone(agenda: dict[str, str], nome: str) -> str | None:
    """Devolve o telefone, ou None se o nome não estiver na agenda."""
    return agenda.get(nome)


agenda = {"Ana": "9999-0001"}
for nome in ("Ana", "Rui"):
    telefone = buscar_telefone(agenda, nome)
    if telefone is None:
        print(f"{nome} não está na agenda.")
    else:
        print(f"{nome}: final {telefone[-4:]}")
```

```saida
Ana: final 0001
Rui não está na agenda.
```

Sem o `if`, `telefone[-4:]` falharia para Rui, com `TypeError`. O verificador apontaria a linha **antes**, porque a anotação admite `None`.

## Funções e registros {#funcoes-e-registros}

:::nota Opcional na primeira leitura
As duas anotações desta seção aparecem em projetos maiores. Se `list[str]` e `str | None` ainda são novidade, leia uma vez e siga. Nenhum programa depende delas para funcionar.
:::

Para um parâmetro que é uma função, use `Callable`, com a lista de tipos recebidos e o tipo devolvido:

```python
from collections.abc import Callable


def aplicar(valores: list[float], funcao: Callable[[float], float]) -> list[float]:
    return [funcao(valor) for valor in valores]


print(aplicar([1.0, 2.5], lambda x: x * 10))
```

```saida
[10.0, 25.0]
```

Para dicionários usados como registros, `dict[str, str | int]` não diz quais chaves existem. `TypedDict` descreve cada uma:

```python
from typing import TypedDict


class Produto(TypedDict):
    nome: str
    preco: float
    estoque: int


def valor_em_estoque(produtos: list[Produto]) -> float:
    return sum(p["preco"] * p["estoque"] for p in produtos)


caneta: Produto = {"nome": "Caneta", "preco": 2.5, "estoque": 40}
print(valor_em_estoque([caneta]))
print(type(caneta))
```

```saida
100.0
<class 'dict'>
```

O registro continua sendo um dicionário comum. A diferença é que o editor passa a sugerir as chaves e a apontar `p["preço"]` como inexistente. A palavra `class` é o assunto do [módulo 5](/modulos/05-poo/03-classes-e-objetos.html). Aqui, basta ler o bloco como uma lista de campos.

## Exemplo prático: boletim anotado {#exemplo-pratico}

```python arquivo="boletim.py"
from typing import TypedDict


class Aluno(TypedDict):
    nome: str
    notas: list[float]


def media(notas: list[float]) -> float | None:
    """Devolve a média, ou None se não houver notas."""
    if not notas:
        return None
    return sum(notas) / len(notas)


def situacao(valor: float | None, minimo: float = 7.0) -> str:
    """Descreve a situação do aluno a partir da média."""
    if valor is None:
        return "sem notas"
    return "aprovação" if valor >= minimo else "recuperação"


def boletim(alunos: list[Aluno]) -> dict[str, str]:
    """Associa o nome de cada aluno à sua situação."""
    return {aluno["nome"]: situacao(media(aluno["notas"])) for aluno in alunos}


turma: list[Aluno] = [
    {"nome": "Ana", "notas": [8, 9.5]},
    {"nome": "Rui", "notas": [5, 6]},
    {"nome": "Bia", "notas": []},
]
for nome, resultado in boletim(turma).items():
    print(f"{nome}: {resultado}")
```

```saida
Ana: aprovação
Rui: recuperação
Bia: sem notas
```

**Análise.**

- Dá para entender o programa lendo **só as assinaturas**: notas viram uma média, que vira uma situação.
- `media` admite `None`, e `situacao` aceita `None`. As anotações das duas funções se encaixam.
- `Aluno` tem nome próprio. `list[Aluno]` é muito mais claro que `list[dict[str, str | list[float]]]`.

## Erros comuns {#erros-comuns}

**Confundir `:` com `=`.** `def f(x=int)` não anota. Define a própria classe `int` como valor padrão.

**Anotar o que não é verdade.** `-> str` em uma função que às vezes devolve `None` engana quem lê.

**Escrever `list(str)` ou `[str]`.** O correto é `list[str]`.

**Usar `any` no lugar de `Any`.** `any`, em minúsculas, é a função embutida.

**Aceitar `Any` para calar o verificador.** Isso desliga a verificação e a propaga para tudo que usa aquele valor.

## Boas práticas {#boas-praticas}

- Anote as assinaturas das funções. Dentro do corpo, os tipos geralmente são deduzidos.
- Seja específico no que devolve e flexível no que recebe.
- Em scripts de poucas linhas, as anotações são opcionais. Em projetos com várias pessoas ou vários arquivos, são o padrão do mercado.

A partir daqui, os exemplos do curso usam anotações nas funções principais.

## Exercícios {#exercicios}

:::exercicio basico Escreva as assinaturas
Anote: (1) `media(notas)`, que recebe números e devolve um número; (2) `iniciais(nome)`, que devolve um texto; (3) `contar(palavras)`, que recebe uma lista de textos e devolve a contagem de cada um; (4) `mostrar_menu()`, que só exibe; (5) `dividir_conta(total, pessoas)`, que devolve o valor por pessoa e o resto.

:::solucao
```texto
def media(notas: list[float]) -> float:
def iniciais(nome: str) -> str:
def contar(palavras: list[str]) -> dict[str, int]:
def mostrar_menu() -> None:
def dividir_conta(total: float, pessoas: int) -> tuple[float, float]:
```
:::
:::

:::exercicio intermediario Seja o verificador
Sem executar, aponte os quatro problemas que um verificador de tipos encontraria:

```python
def maior(numeros: list[int]) -> int:
    if not numeros:
        return None
    return max(numeros)

def saudar(nome: str, vezes: int = "2") -> None:
    return f"Olá, {nome}" * vezes

print(maior(["a", "b"]))
```

:::solucao
1. `maior` pode devolver `None`, mas anuncia `int`. O correto é `-> int | None`.
2. O padrão de `vezes` é um texto, e a anotação diz `int`. Deveria ser `2`.
3. `saudar` devolve um texto, mas anuncia `None`. O correto é `-> str`.
4. `maior` recebe uma lista de textos onde se espera uma lista de inteiros.

Em execução, só o segundo causaria um erro, ao chamar `saudar` sem informar `vezes`. Os outros passariam despercebidos.
:::
:::

:::exercicio desafiador Anote um programa
Anote o código abaixo com um `TypedDict` para o pedido e assinaturas completas.

```python
def total(pedido, desconto=0):
    bruto = sum(preco * quantidade for preco, quantidade in pedido["itens"])
    return bruto * (1 - desconto)

def maior_pedido(pedidos):
    return max(pedidos, key=total, default=None)
```

:::solucao
```python
from typing import TypedDict


class Pedido(TypedDict):
    cliente: str
    itens: list[tuple[float, int]]


def total(pedido: Pedido, desconto: float = 0) -> float:
    """Soma os itens. O desconto é uma fração: 0.1 equivale a 10%."""
    bruto = sum(preco * quantidade for preco, quantidade in pedido["itens"])
    return bruto * (1 - desconto)


def maior_pedido(pedidos: list[Pedido]) -> Pedido | None:
    """Devolve o pedido de maior valor, ou None se a lista estiver vazia."""
    return max(pedidos, key=total, default=None)


pedidos: list[Pedido] = [
    {"cliente": "Ana", "itens": [(10.0, 2), (5.0, 1)]},
    {"cliente": "Rui", "itens": [(40.0, 1)]},
]
print(maior_pedido(pedidos))
print(maior_pedido([]))
```

```saida
{'cliente': 'Rui', 'itens': [(40.0, 1)]}
None
```

O `default=None` do original já indicava que o retorno pode ser `None`. `total` serve como `key` porque `desconto` é opcional.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Docstrings](11-docstrings.html)
- [Funções como objetos de primeira classe](08-primeira-classe.html)
- Documentação oficial: [módulo `typing`](https://docs.python.org/pt-br/3/library/typing.html) e [anotações de função](https://docs.python.org/pt-br/3/tutorial/controlflow.html#function-annotations)

=== modulos/04-funcoes/13-organizacao.html | Organização e reutilização de funções | Como dividir um programa em partes, por onde começar e como a calculadora do módulo 2 fica quando é bem organizada.
## O que é {#o-que-e}

Saber escrever funções é uma parte. A outra é decidir **quais** funções criar, o que cada uma deve fazer e como elas se combinam. É o que diferencia um código que funciona de um código que outras pessoas conseguem manter.

## Uma responsabilidade por função {#responsabilidade}

Uma função deve ter **um motivo para mudar**. A seguinte tem quatro:

```python entrada="8;6;10"
def notas():
    texto = input("Notas separadas por ;: ")
    valores = [float(parte) for parte in texto.split(";")]
    media = sum(valores) / len(valores)
    print(f"Média: {media:.1f}")
    print("Situação:", "aprovação" if media >= 7 else "recuperação")


notas()
```

```saida
Notas separadas por ;: 8;6;10
Média: 8.0
Situação: aprovação
```

Ela lê, converte, calcula e exibe. Não é possível calcular a média de notas que venham de um arquivo, nem testá-la sem digitar. Separadas, as partes servem a outros usos:

```python entrada="8;6;10"
def converter_notas(texto: str) -> list[float]:
    return [float(parte) for parte in texto.split(";")]


def media(notas: list[float]) -> float:
    return sum(notas) / len(notas)


def situacao(valor: float) -> str:
    return "aprovação" if valor >= 7 else "recuperação"


resultado = media(converter_notas(input("Notas separadas por ;: ")))
print(f"Média: {resultado:.1f}")
print("Situação:", situacao(resultado))
```

```saida
Notas separadas por ;: 8;6;10
Média: 8.0
Situação: aprovação
```

## Entrada, regras e saída {#camadas}

Na maioria dos programas, há três tipos de função. Mantê-los separados é a decisão de organização que mais traz retorno:

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="main coordena três grupos de funções: entrada, regras e saída. As regras não usam input nem print">
<rect class="d-caixa" x="260" y="10" width="180" height="46" rx="6"/><text class="meio mono" x="350" y="31">main()</text><text class="meio peq" x="350" y="48">coordena a ordem</text>
<path class="d-seta" d="M290 56L130 97"/><path class="d-seta" d="M350 56V97"/><path class="d-seta" d="M410 56L570 97"/>
<rect class="d-azul" x="20" y="100" width="200" height="120" rx="6"/><text class="meio forte" x="120" y="124">Entrada</text><text class="meio mono peq" x="120" y="150">ler_numero</text><text class="meio mono peq" x="120" y="170">escolher_opcao</text><text class="meio peq" x="120" y="202">usa input</text>
<rect class="d-aqui" x="250" y="100" width="200" height="120" rx="6"/><text class="meio forte" x="350" y="124">Regras</text><text class="meio mono peq" x="350" y="150">calcular_frete</text><text class="meio mono peq" x="350" y="170">email_valido</text><text class="meio peq" x="350" y="202">sem input e sem print</text>
<rect class="d-azul" x="480" y="100" width="200" height="120" rx="6"/><text class="meio forte" x="580" y="124">Saída</text><text class="meio mono peq" x="580" y="150">mostrar_tabela</text><text class="meio mono peq" x="580" y="170">mostrar_erro</text><text class="meio peq" x="580" y="202">usa print</text>
</svg><figcaption>As regras são a parte mais valiosa. Sem input nem print, elas podem ser testadas e reaproveitadas em um site ou aplicativo.</figcaption></figure>

Um teste mental: se o programa de terminal virasse um site, quais funções continuariam iguais? Todas as **regras** deveriam.

## A função main e o bloco final {#main}

O programa principal também merece uma função. Por convenção, ela se chama `main` e é chamada na última linha, dentro de uma condição:

```python arquivo="saudacao.py"
def saudar(nome: str) -> str:
    return f"Olá, {nome}!"


def main() -> None:
    print(saudar("Lia"))


if __name__ == "__main__":
    main()
```

```saida
Olá, Lia!
```

`__name__` é uma variável que o Python cria em todo arquivo. O valor depende de como ele foi iniciado:

| Situação | Valor de `__name__` | `main()` executa? |
|---|---|---|
| `python saudacao.py` | `"__main__"` | Sim |
| `import saudacao`, em outro arquivo | `"saudacao"` | Não |

Assim, o mesmo arquivo serve como programa e como fonte de funções para outros. Sem a condição, importar `saudar` executaria o programa inteiro. Além disso, as variáveis de `main` são locais, e nenhuma função pode depender delas por acidente.

## Reutilizar em outro arquivo {#reutilizar}

Uma função genérica pode ser usada em vários programas, sem copiar e colar. Coloque-a em um arquivo e importe-a em outro **da mesma pasta**:

```python arquivo="formatos.py" pular="1"
"""Formatação de valores no padrão brasileiro."""


def moeda(valor: float) -> str:
    """Formata como R$ 1.234,50."""
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "_").replace(".", ",").replace("_", ".")
```

```python arquivo="loja.py" pular="1"
from formatos import moeda

print(moeda(1234.5))
```

```saida
R$ 1.234,50
```

O nome no `import` é o do arquivo, sem `.py`. Uma correção em `moeda` passa a valer em todos os programas que a importam. Os módulos e pacotes são o assunto do [módulo 8](/modulos/08-modulos-pacotes/01-o-que-sao-modulos.html).

## Por onde começar {#por-onde-comecar}

Uma técnica confiável é escrever **de cima para baixo**: comece pelo `main`, como se as funções já existissem.

1. Escreva o programa principal em poucas linhas, chamando funções com bons nomes.
2. Crie cada função com a assinatura, a docstring e um valor provisório.
3. Implemente uma por vez, testando antes de seguir.

```python arquivo="viagem.py"
def custo_combustivel(km: float, km_por_litro: float, preco_litro: float) -> float:
    """Calcula o gasto com combustível no trajeto."""
    return km / km_por_litro * preco_litro


def custo_pedagios(valores: list[float]) -> float:
    """Soma os pedágios do trajeto."""
    return 0.0  # provisório


def main() -> None:
    total = custo_combustivel(450, 12.5, 6.0) + custo_pedagios([9.5, 12.0])
    print(f"Por pessoa: R$ {total / 3:.2f}")


if __name__ == "__main__":
    main()
```

```saida
Por pessoa: R$ 72.00
```

O programa já executa do início ao fim, embora uma parte ainda seja provisória. Basta agora trocar `0.0` por `sum(valores)`.

## Ordem dentro do arquivo {#ordem}

```texto
"""Docstring do arquivo."""

import da biblioteca padrão

CONSTANTES

funções de regras
funções de entrada e saída
main()

if __name__ == "__main__":
    main()
```

Uma função pode chamar outra definida **mais abaixo**. O que importa é que ambas existam no momento da execução, e, como `main()` é chamada na última linha, todas já foram registradas.

## Exemplo prático: a calculadora com funções {#exemplo-pratico}

No [projeto do módulo 2](/modulos/02-fundamentos/26-projeto-calculadora.html), a leitura de números aparecia duas vezes, e o programa era um bloco único de quase setenta linhas. Esta versão se comporta exatamente do mesmo modo:

```python arquivo="calculadora.py" entrada="4|7,5|zero|0|2|9|1|0,1|0.2|0"
"""Calculadora de terminal com as quatro operações."""

import math
import operator

MENU = "1 Somar   2 Subtrair   3 Multiplicar   4 Dividir   0 Sair"
AVISO_NUMERO = "Digite apenas o número, como 12 ou 3,5."
OPERACOES = {
    "1": ("+", operator.add),
    "2": ("-", operator.sub),
    "3": ("×", operator.mul),
    "4": ("÷", operator.truediv),
}


def formatar(numero: float) -> str:
    """Mostra até 12 dígitos significativos, com vírgula decimal."""
    return f"{numero:.12g}".replace(".", ",")


def ler_numero(mensagem: str, *, aceita_zero: bool = True) -> float:
    """Pede um número até receber um valor finito e permitido."""
    while True:
        try:
            numero = float(input(mensagem).strip().replace(",", "."))
        except ValueError:
            print(AVISO_NUMERO)
            continue
        if not math.isfinite(numero):
            print(AVISO_NUMERO)
        elif numero == 0 and not aceita_zero:
            print("Não é possível dividir por zero.")
        else:
            return numero


def escolher_operacao() -> str | None:
    """Mostra o menu até receber uma opção válida. Devolve None para sair."""
    while True:
        print(MENU)
        opcao = input("Operação: ").strip()
        if opcao == "0":
            return None
        if opcao in OPERACOES:
            return opcao
        print("Opção inexistente. Escolha de 0 a 4.\n")


def main() -> None:
    calculos = 0
    print("=== CALCULADORA ===")
    while True:
        opcao = escolher_operacao()
        if opcao is None:
            break
        simbolo, calcular = OPERACOES[opcao]
        a = ler_numero("Primeiro número: ")
        b = ler_numero("Segundo número: ", aceita_zero=opcao != "4")
        print(f"{formatar(a)} {simbolo} {formatar(b)} = {formatar(calcular(a, b))}\n")
        calculos += 1
    print(f"Cálculos realizados: {calculos}. Até logo!")


if __name__ == "__main__":
    main()
```

```saida
=== CALCULADORA ===
1 Somar   2 Subtrair   3 Multiplicar   4 Dividir   0 Sair
Operação: 4
Primeiro número: 7,5
Segundo número: zero
Digite apenas o número, como 12 ou 3,5.
Segundo número: 0
Não é possível dividir por zero.
Segundo número: 2
7,5 ÷ 2 = 3,75

1 Somar   2 Subtrair   3 Multiplicar   4 Dividir   0 Sair
Operação: 9
Opção inexistente. Escolha de 0 a 4.

1 Somar   2 Subtrair   3 Multiplicar   4 Dividir   0 Sair
Operação: 1
Primeiro número: 0,1
Segundo número: 0.2
0,1 + 0,2 = 0,3

1 Somar   2 Subtrair   3 Multiplicar   4 Dividir   0 Sair
Operação: 0
Cálculos realizados: 2. Até logo!
```

**O que mudou.**

- **A leitura existe uma vez só.** A diferença entre os dois números virou o parâmetro `aceita_zero`.
- **O `if` das operações virou dados.** Para incluir potência, bastam uma linha em `OPERACOES` e a opção no menu.
- **`main` conta a história do programa** em poucas linhas, sem detalhes de validação.
- **O número de linhas quase não mudou.** O ganho não é o tamanho, é poder ler, testar e alterar cada parte separadamente.

Alterar a estrutura sem mudar o comportamento se chama **refatorar**. O modo seguro é fazer uma mudança por vez e repetir os mesmos testes depois de cada uma.

## Quanto dividir? {#quanto-dividir}

| Sinal | O que fazer |
|---|---|
| Você precisa rolar a tela para ler a função | Dividir |
| O nome tem "e": `ler_e_salvar` | Provavelmente, dividir |
| Há comentários separando partes: "agora calcula o total" | Cada parte pode ser uma função |
| Um parâmetro `True`/`False` escolhe entre dois comportamentos sem relação | Duas funções |
| A função tem uma linha óbvia e é usada uma vez | Talvez não precise existir |
| Dois trechos são parecidos **por coincidência**, com motivos diferentes para mudar | Manter separados |

Repetir é ruim, mas unir à força o que é diferente também é. Uma regra prática comum: na segunda repetição, desconfie; na terceira, extraia.

## Erros comuns {#erros-comuns}

**Regras que exibem mensagens.** Se `sacar` chama `print("Saldo insuficiente")`, ela não serve para um aplicativo. Devolva o resultado e deixe a exibição para quem chamou.

**`main()` chamando `main()` para repetir.** Cada repetição empilha uma chamada, até o `RecursionError`. Use um laço.

**Dar ao seu arquivo o nome de um módulo.** Um arquivo `random.py` ou `operator.py` na pasta do projeto pode ser importado no lugar do original.

**Um arquivo de "utilidades" sem critério.** Agrupe por assunto: `formatos.py`, `validacao.py`.

## Boas práticas {#boas-praticas}

- Leia o `main` em voz alta. Se ele descreve o que o programa faz, a divisão está boa.
- Mantenha as regras livres de `input` e `print`.
- Reorganize quando o programa funciona, e não enquanto ainda procura um defeito.

## Exercícios {#exercicios}

:::exercicio basico Classifique as funções
Diga se cada uma é de entrada, de regra ou de saída: (1) `ler_data()`; (2) `dias_entre(inicio, fim)`; (3) `mostrar_fatura(fatura)`; (4) `cpf_valido(cpf)`; (5) `formatar_cpf(cpf)`.

:::solucao
1. Entrada.
2. Regra.
3. Saída.
4. Regra.
5. **Regra**: devolve um texto, sem exibir. Ela pode ser usada pela saída, mas não depende da tela.
:::
:::

:::exercicio intermediario Separe as responsabilidades
Reorganize em funções, com `main`:

```python entrada="80|40|"
itens = []
while True:
    linha = input("Preço (vazio para terminar): ")
    if not linha:
        break
    itens.append(float(linha))
total = sum(itens)
if total > 100:
    total = total * 0.9
print(f"Total: {total:.2f}")
```

:::solucao
```python entrada="80|40|"
LIMITE_DESCONTO = 100
DESCONTO = 0.10


def total_com_desconto(precos: list[float]) -> float:
    """Soma os preços e aplica o desconto acima do limite."""
    total = sum(precos)
    return total * (1 - DESCONTO) if total > LIMITE_DESCONTO else total


def ler_precos() -> list[float]:
    """Lê preços até receber uma linha vazia."""
    precos = []
    while True:
        linha = input("Preço (vazio para terminar): ")
        if not linha:
            return precos
        precos.append(float(linha))


def main() -> None:
    print(f"Total: {total_com_desconto(ler_precos()):.2f}")


if __name__ == "__main__":
    main()
```

```saida
Preço (vazio para terminar): 80
Preço (vazio para terminar): 40
Preço (vazio para terminar): 
Total: 108.00
```

A regra do desconto agora pode ser conferida sem digitar nada: `total_com_desconto([80, 40])` deve ser 108.
:::
:::

:::exercicio desafiador Planeje de cima para baixo
Um programa sorteia uma palavra e a pessoa tenta adivinhá-la letra a letra, com seis erros permitidos. Escreva **somente** o `main`, as assinaturas e as docstrings. Implemente depois as funções de regra.

:::solucao
As assinaturas:

```texto
def esconder(palavra: str, letras: set[str]) -> str:
    """Mostra as letras já descobertas e troca as demais por _."""

def venceu(palavra: str, letras: set[str]) -> bool:
    """Indica se todas as letras da palavra foram descobertas."""

def ler_letra(ja_usadas: set[str]) -> str:
    """Pede uma única letra que ainda não tenha sido usada."""
```

As regras e o programa principal, com as letras vindas de uma lista para facilitar o teste:

```python
MAXIMO_DE_ERROS = 6


def esconder(palavra: str, letras: set[str]) -> str:
    """Mostra as letras já descobertas e troca as demais por _."""
    return " ".join(letra if letra in letras else "_" for letra in palavra)


def venceu(palavra: str, letras: set[str]) -> bool:
    """Indica se todas as letras da palavra foram descobertas."""
    return set(palavra) <= letras


def jogar(palavra: str, tentativas: list[str]) -> bool:
    """Processa as tentativas em ordem e devolve True em caso de vitória."""
    usadas: set[str] = set()
    for letra in tentativas:
        usadas.add(letra)
        print(esconder(palavra, usadas))
        if venceu(palavra, usadas):
            return True
        if len(usadas - set(palavra)) >= MAXIMO_DE_ERROS:
            return False
    return False


print("Vitória!" if jogar("arara", ["e", "a", "r"]) else "Derrota.")
```

```saida
_ _ _ _ _
a _ a _ a
a r a r a
Vitória!
```

Os conjuntos simplificam as regras: vencer é ter `set(palavra)` contido nas letras usadas, e os erros são a diferença entre os dois. Falta apenas trocar a lista por `ler_letra` e sortear a palavra com `random.choice`.
:::
:::

:::pratica Reorganize o seu Campeonato
Se você fez o [projeto de prática](/modulos/03-estruturas-de-dados/19-projeto-campeonato.html) do módulo 3, reescreva-o agora com funções: uma para interpretar a linha digitada, uma para registrar o jogo e uma para montar a classificação. A tabela de testes dele continua valendo: o comportamento não pode mudar.
:::

## Conteúdos relacionados {#relacionados}

- [Projeto Calculadora, versão original](/modulos/02-fundamentos/26-projeto-calculadora.html)
- [Desenvolvimento de algoritmos em Python](/modulos/02-fundamentos/24-desenvolvimento-de-algoritmos.html)
- [Projeto 2: Cadastro de usuários](15-projeto-cadastro.html)
- Documentação oficial: [`__main__`, ambiente de código principal](https://docs.python.org/pt-br/3/library/__main__.html)

=== modulos/04-funcoes/14-exercicios.html | Exercícios do módulo 4 | Dezoito problemas sobre funções, da primeira assinatura à recursão e à reorganização de programas inteiros.
## Como aproveitar {#como-aproveitar}

- Escreva primeiro a **assinatura e a docstring**. Só depois, o corpo.
- As funções devem **devolver** resultados. Deixe `print` para o programa que as chama, salvo indicação em contrário.
- Teste cada função isoladamente, com um caso comum, um caso vazio e um caso-limite.
- Depois de resolver, releia: o nome diz o que ela faz? Ela depende de algo além dos parâmetros?

## Básico {#basico}

:::exercicio basico 1. Preveja a saída
```python
def f(a):
    print(a)

def g(a):
    return a
    print("fim")

x = f(1)
y = g(2)
print(x, y)
print(f)
```

Diga o que mostram as chamadas e por que a última linha é diferente das outras.

:::solucao
Aparecem `1` e depois `None 2`. `f` exibe o valor, mas não devolve nada, e `x` recebe `None`. Em `g`, o texto `fim` nunca é exibido, porque `return` encerra a função antes.

A última linha mostra a própria função, algo como `<function f at 0x...>`. Sem parênteses, nada é executado.
:::
:::

:::exercicio basico 2. Eventos que se cruzam
Escreva `cruzam(inicio_a, fim_a, inicio_b, fim_b)`, que indica se dois eventos ocorrem ao mesmo tempo em algum momento. Um evento que começa exatamente quando o outro termina **não** cruza.

:::solucao
```python
def cruzam(inicio_a: float, fim_a: float, inicio_b: float, fim_b: float) -> bool:
    """Indica se os dois intervalos têm algum momento em comum."""
    return inicio_a < fim_b and inicio_b < fim_a


print(cruzam(9, 11, 10, 12))
print(cruzam(9, 11, 11, 12))
print(cruzam(9, 18, 10, 11))
```

```saida
True
False
True
```

A condição já é um valor booleano, e por isso é devolvida diretamente, sem `if`. O terceiro teste, com um evento dentro do outro, é o que as soluções com muitos `if` costumam errar.
:::
:::

:::exercicio basico 3. Etiqueta configurável
Escreva `etiqueta(produto, preco, *, moeda="R$", destaque=False)`, que devolve `Café: R$ 12.50`. Com destaque, o nome vem em maiúsculas e há `***` antes e depois.

:::solucao
```python
def etiqueta(produto: str, preco: float, *, moeda: str = "R$", destaque: bool = False) -> str:
    """Monta o texto da etiqueta de preço de um produto."""
    nome = produto.upper() if destaque else produto
    texto = f"{nome}: {moeda} {preco:.2f}"
    return f"*** {texto} ***" if destaque else texto


print(etiqueta("Café", 12.5))
print(etiqueta("Café", 2.3, moeda="US$", destaque=True))
```

```saida
Café: R$ 12.50
*** CAFÉ: US$ 2.30 ***
```
:::
:::

:::exercicio basico 4. Resumo de temperaturas
Escreva `resumir(temperaturas)`, que devolve a menor, a maior e a amplitude (diferença entre as duas). Para uma lista vazia, devolva `None`. Mostre como chamar a função com segurança.

:::solucao
```python
def resumir(temperaturas: list[float]) -> tuple[float, float, float] | None:
    """Devolve (menor, maior, amplitude), ou None se não houver dados."""
    if not temperaturas:
        return None
    menor, maior = min(temperaturas), max(temperaturas)
    return menor, maior, maior - menor


for dados in ([18, 25, 21], []):
    resumo = resumir(dados)
    if resumo is None:
        print("Sem medições.")
    else:
        menor, maior, amplitude = resumo
        print(f"De {menor} a {maior}, amplitude {amplitude}")
```

```saida
De 18 a 25, amplitude 7
Sem medições.
```

Desempacotar diretamente, com `menor, maior, amplitude = resumir([])`, geraria `TypeError`. A anotação `| None` avisa quem chama.
:::
:::

:::exercicio basico 5. Conserte as chamadas
Dada `def reservar(sala, dia, hora=9, *, projetor=False)`, explique e corrija: (1) `reservar("A")`; (2) `reservar("A", 12, 14, True)`; (3) `reservar("A", hora=14, 12)`; (4) `reservar("A", 12, sala="B")`; (5) `reservar("A", 12, projector=True)`.

:::solucao
1. Falta `dia`, que é obrigatório: `reservar("A", 12)`.
2. `projetor` só aceita nome: `reservar("A", 12, 14, projetor=True)`.
3. Um posicional não pode vir depois de um nomeado: `reservar("A", 12, hora=14)`.
4. `sala` recebe dois valores: `reservar("B", 12)`.
5. O nome está errado, e o Python sugere o correto: `reservar("A", 12, projetor=True)`.
:::
:::

:::exercicio basico 6. Quem muda o quê?
O que é exibido, e por quê?

```python
def ajustar(numero, lista, texto):
    numero += 1
    lista += [1]
    texto += "!"

n, v, t = 5, [], "oi"
ajustar(n, v, t)
print(n, v, t)
```

:::solucao
Mostra `5 [1] oi`. Números e textos são imutáveis, então `+=` cria outro objeto e o associa ao nome **local**. Em listas, `+=` altera o próprio objeto, como `extend`, e a mudança é visível fora. Com `lista = lista + [1]`, a lista de fora não mudaria.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 7. Validador de CPF
Os dois últimos dígitos de um CPF são calculados a partir dos anteriores. Para o primeiro, multiplique os 9 dígitos iniciais por 10, 9, 8 até 2 e some. Se o resto da divisão por 11 for menor que 2, o dígito é 0. Senão, é 11 menos o resto. Para o segundo, repita com 10 dígitos e pesos de 11 a 2. Escreva `cpf_valido(cpf)`, que aceita pontos e traço.

:::solucao
```python
def digito_verificador(numeros: list[int]) -> int:
    """Calcula o próximo dígito a partir dos anteriores."""
    pesos = range(len(numeros) + 1, 1, -1)
    resto = sum(numero * peso for numero, peso in zip(numeros, pesos)) % 11
    return 0 if resto < 2 else 11 - resto


def cpf_valido(cpf: str) -> bool:
    """Confere os dígitos verificadores. Não consulta se o CPF existe."""
    digitos = cpf.strip().replace(".", "").replace("-", "")
    if len(digitos) != 11 or not digitos.isdecimal() or len(set(digitos)) == 1:
        return False
    numeros = [int(digito) for digito in digitos]
    return (
        numeros[9] == digito_verificador(numeros[:9])
        and numeros[10] == digito_verificador(numeros[:10])
    )


for cpf in ("111.444.777-35", "111.444.777-36", "111.111.111-11", "123", "abc"):
    print(cpf, cpf_valido(cpf))
```

```saida
111.444.777-35 True
111.444.777-36 False
111.111.111-11 False
123 False
abc False
```

O mesmo cálculo serve aos dois dígitos, porque os pesos dependem da quantidade de números recebidos. Sequências repetidas passam na conta, mas não são CPFs válidos, e por isso há um teste específico.
:::
:::

:::exercicio intermediario 8. Montador de endereços
Escreva `montar_url(base, *partes, **parametros)`. `montar_url("https://example.com/", "produtos", 42, cor="azul claro")` deve produzir um endereço válido. Use `quote` e `urlencode`, do módulo `urllib.parse`, para tratar espaços e símbolos.

:::solucao
```python
from urllib.parse import quote, urlencode


def montar_url(base: str, *partes: object, **parametros: object) -> str:
    """Junta a base, as partes do caminho e os parâmetros de busca."""
    caminho = "/".join([base.rstrip("/"), *(quote(str(parte), safe="") for parte in partes)])
    return f"{caminho}?{urlencode(parametros)}" if parametros else caminho


print(montar_url("https://example.com/", "produtos", 42, cor="azul claro", pagina=2))
print(montar_url("https://example.com", "a/b"))
```

```saida
https://example.com/produtos/42?cor=azul+claro&pagina=2
https://example.com/a%2Fb
```

A segunda chamada mostra por que `quote` importa: a barra que faz parte do **dado** não pode ser confundida com a que separa o caminho. `object` indica que qualquer tipo é aceito, pois tudo será convertido em texto.
:::
:::

:::exercicio intermediario 9. Cupom sem efeito colateral
Um carrinho é `{"cliente": "Ana", "itens": [{"nome": "Livro", "preco": 50.0}]}`. Escreva `aplicar_cupom(carrinho, percentual)`, que devolve um carrinho com os preços reduzidos **sem alterar** o original, nem os itens dele.

:::solucao
```python
def aplicar_cupom(carrinho: dict, percentual: float) -> dict:
    """Devolve um novo carrinho com desconto. O original não é alterado."""
    fator = 1 - percentual / 100
    itens = [{**item, "preco": round(item["preco"] * fator, 2)} for item in carrinho["itens"]]
    return {**carrinho, "itens": itens}


original = {"cliente": "Ana", "itens": [{"nome": "Livro", "preco": 50.0}]}
novo = aplicar_cupom(original, 10)
print(novo)
print(original)
```

```saida
{'cliente': 'Ana', 'itens': [{'nome': 'Livro', 'preco': 45.0}]}
{'cliente': 'Ana', 'itens': [{'nome': 'Livro', 'preco': 50.0}]}
```

`carrinho.copy()` não bastaria: a cópia rasa compartilharia a lista e os itens. Aqui são recriados só os níveis que mudam. Veja [Cópias rasas e profundas](/modulos/03-estruturas-de-dados/16-copias.html).
:::
:::

:::exercicio intermediario 10. Listagem de arquivos
Ordene como um gerenciador de arquivos: pastas primeiro e, dentro de cada grupo, do maior para o menor, com empate resolvido pelo nome, sem diferenciar maiúsculas.

```python
arquivos = [
    {"nome": "notas.txt", "pasta": False, "tamanho": 10},
    {"nome": "Fotos", "pasta": True, "tamanho": 900},
    {"nome": "Agenda.txt", "pasta": False, "tamanho": 10},
    {"nome": "docs", "pasta": True, "tamanho": 1200},
    {"nome": "video.mp4", "pasta": False, "tamanho": 5000},
]
```

:::solucao
```python
arquivos = [
    {"nome": "notas.txt", "pasta": False, "tamanho": 10},
    {"nome": "Fotos", "pasta": True, "tamanho": 900},
    {"nome": "Agenda.txt", "pasta": False, "tamanho": 10},
    {"nome": "docs", "pasta": True, "tamanho": 1200},
    {"nome": "video.mp4", "pasta": False, "tamanho": 5000},
]


def ordem_de_exibicao(arquivo: dict) -> tuple[bool, int, str]:
    """Chave de ordenação: pastas, maiores e, no empate, nome."""
    return (not arquivo["pasta"], -arquivo["tamanho"], arquivo["nome"].lower())


print([a["nome"] for a in sorted(arquivos, key=ordem_de_exibicao)])
```

```saida
['docs', 'Fotos', 'video.mp4', 'Agenda.txt', 'notas.txt']
```

`not arquivo["pasta"]` é `False` para pastas, e `False` vem antes de `True`. Com três critérios, uma função com nome e docstring é mais clara que uma lambda.
:::
:::

:::exercicio intermediario 11. Interpretador de comandos
Crie um dicionário de comandos e a função `executar(linha)`. `executar("somar 2 3")` deve devolver `5.0`, `executar("inverter abc")`, `cba`, e `executar("repetir ha 3")`, `hahaha`. Trate comando desconhecido, linha vazia e quantidade errada de argumentos.

:::solucao
```python
def somar(a: str, b: str) -> str:
    return str(float(a) + float(b))


def inverter(texto: str) -> str:
    return texto[::-1]


def repetir(texto: str, vezes: str) -> str:
    return texto * int(vezes)


COMANDOS = {"somar": (somar, 2), "inverter": (inverter, 1), "repetir": (repetir, 2)}


def executar(linha: str) -> str:
    """Interpreta 'comando arg1 arg2' e devolve o resultado ou a explicação do erro."""
    partes = linha.split()
    if not partes:
        return "Digite um comando."
    nome, *argumentos = partes
    if nome not in COMANDOS:
        return f"Comando desconhecido: {nome}. Use {', '.join(COMANDOS)}."
    funcao, quantidade = COMANDOS[nome]
    if len(argumentos) != quantidade:
        return f"{nome} precisa de {quantidade} argumento(s), e não de {len(argumentos)}."
    return funcao(*argumentos)


for linha in ("somar 2 3", "inverter abc", "repetir ha 3", "somar 2", "voar", ""):
    print(executar(linha))
```

```saida
5.0
cba
hahaha
somar precisa de 2 argumento(s), e não de 1.
Comando desconhecido: voar. Use somar, inverter, repetir.
Digite um comando.
```

`executar("somar dois 3")` ainda falharia, com `ValueError`. Cada comando poderia validar os próprios argumentos. O módulo 7 mostra [uma forma melhor](/modulos/07-excecoes/07-capturar-ou-propagar.html#fronteira), que trata isso em um lugar só.
:::
:::

:::exercicio intermediario 12. A função misteriosa
Descubra o que faz, dê bons nomes e acrescente anotações de tipo e uma docstring com exemplos testáveis:

```python
def x(l, n=1):
    r = {}
    for i in l:
        r[i] = r.get(i, 0) + 1
    return sorted([k for k in r if r[k] > n])
```

:::solucao
```python
def repetidos(itens: list[str], limite: int = 1) -> list[str]:
    """Lista, em ordem alfabética, os itens que aparecem mais que o limite.

    >>> repetidos(["b", "a", "b", "c", "a", "b"])
    ['a', 'b']
    >>> repetidos(["b", "a", "b", "c", "a", "b"], limite=2)
    ['b']
    >>> repetidos([])
    []
    """
    contagem: dict[str, int] = {}
    for item in itens:
        contagem[item] = contagem.get(item, 0) + 1
    return sorted(item for item, vezes in contagem.items() if vezes > limite)


import doctest

print(doctest.testmod())
```

```saida
TestResults(failed=0, attempted=3)
```

O comportamento é idêntico. O que mudou foi o tempo que a próxima pessoa levará para entender. Repare no "mais que o limite": com `limite=2`, é preciso aparecer três vezes.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 13. Todas as ordens possíveis
Escreva `permutacoes(texto)`, recursiva, que devolve todas as formas de ordenar as letras. Para `"sol"`, são 6.

:::solucao
```python
def permutacoes(texto: str) -> list[str]:
    """Devolve todas as ordenações das letras do texto."""
    if len(texto) <= 1:
        return [texto]
    resultado = []
    for i, letra in enumerate(texto):
        restante = texto[:i] + texto[i + 1:]
        for final in permutacoes(restante):
            resultado.append(letra + final)
    return resultado


print(permutacoes("sol"))
print(len(permutacoes("python")))
```

```saida
['sol', 'slo', 'osl', 'ols', 'lso', 'los']
720
```

O raciocínio: cada letra pode ser a primeira, e o restante é o mesmo problema com uma letra a menos. A quantidade é o fatorial do tamanho. Com 12 letras, já seriam 479 milhões. A biblioteca tem `itertools.permutations`, que as produz uma por vez.
:::
:::

:::exercicio desafiador 14. Torre de Hanói
Há discos de tamanhos diferentes empilhados no pino A, do maior, embaixo, ao menor. Mova todos para C, um por vez, sem nunca colocar um maior sobre um menor. Escreva `hanoi(discos, origem, destino, apoio)`, que devolve a lista de movimentos.

:::solucao
Para mover `n` discos de A para C: mova os `n - 1` de cima para B, mova o maior para C e, por fim, mova os `n - 1` de B para C.

```python
def hanoi(discos: int, origem: str = "A", destino: str = "C", apoio: str = "B") -> list[str]:
    """Devolve os movimentos necessários, em ordem."""
    if discos == 0:
        return []
    return [
        *hanoi(discos - 1, origem, apoio, destino),
        f"{origem}→{destino}",
        *hanoi(discos - 1, apoio, destino, origem),
    ]


print(hanoi(2))
print(hanoi(3))
print([len(hanoi(n)) for n in range(1, 11)])
```

```saida
['A→B', 'A→C', 'B→C']
['A→C', 'A→B', 'C→B', 'A→C', 'B→A', 'B→C', 'A→C']
[1, 3, 7, 15, 31, 63, 127, 255, 511, 1023]
```

É o melhor exemplo da confiança recursiva: não é preciso imaginar todos os movimentos, só supor que a função já sabe mover `n - 1` discos. A quantidade é 2ⁿ - 1, o mínimo possível.
:::
:::

:::exercicio desafiador 15. Lembrar resultados
Escreva `memorizar(funcao)`, que devolve uma versão da função que guarda os resultados e não repete cálculos para os mesmos argumentos. Não use `functools`.

:::solucao
```python
from collections.abc import Callable


def memorizar(funcao: Callable) -> Callable:
    """Devolve uma versão que guarda o resultado de cada combinação de argumentos."""
    guardados = {}

    def versao(*args):
        if args not in guardados:
            guardados[args] = funcao(*args)
        return guardados[args]

    return versao


def quadrado_lento(n: int) -> int:
    print(f"calculando {n}...")
    return n * n


quadrado = memorizar(quadrado_lento)
print(quadrado(4))
print(quadrado(4))
print(quadrado(5))
```

```saida
calculando 4...
16
16
calculando 5...
25
```

`args` é uma tupla e, portanto, serve como chave, desde que os argumentos sejam imutáveis. O teste `args not in guardados` funciona mesmo quando o resultado é `None`, o que não aconteceria com `guardados.get(args)`. Você acabou de escrever, em essência, um decorador.
:::
:::

:::exercicio desafiador 16. Conversa com respostas
Cada comentário tem `autor`, `texto` e `respostas`, uma lista de comentários. Escreva `contar(comentarios)`, com o total em todos os níveis, e `formatar(comentarios)`, que devolve as linhas com recuo.

:::solucao
```python
def contar(comentarios: list[dict]) -> int:
    """Conta os comentários e todas as respostas, em qualquer nível."""
    return sum(1 + contar(comentario["respostas"]) for comentario in comentarios)


def formatar(comentarios: list[dict], nivel: int = 0) -> list[str]:
    """Devolve uma linha por comentário, recuada conforme o nível."""
    linhas = []
    for comentario in comentarios:
        linhas.append(f"{'    ' * nivel}{comentario['autor']}: {comentario['texto']}")
        linhas.extend(formatar(comentario["respostas"], nivel + 1))
    return linhas


conversa = [
    {"autor": "Ana", "texto": "Gostei do artigo.", "respostas": [
        {"autor": "Rui", "texto": "Eu também!", "respostas": [
            {"autor": "Ana", "texto": "Já leu a parte 2?", "respostas": []},
        ]},
    ]},
    {"autor": "Leo", "texto": "Onde está o código?", "respostas": []},
]
print(contar(conversa), "comentários")
print("\n".join(formatar(conversa)))
```

```saida
4 comentários
Ana: Gostei do artigo.
    Rui: Eu também!
        Ana: Já leu a parte 2?
Leo: Onde está o código?
```

Em `contar`, o caso base está implícito: a soma de uma lista vazia é 0. `formatar` devolve linhas em vez de exibi-las, e o mesmo resultado poderia ir para um arquivo.
:::
:::

:::exercicio desafiador 17. Reorganize o programa
O código funciona, mas só para um produto. Reorganize-o em regras sem `print`, com dependências explícitas e uma função `main`.

```python
estoque = {"caneta": 10}
vendas = []
ultima = None

def vender():
    global ultima
    quantidade = 3
    if estoque["caneta"] >= quantidade:
        estoque["caneta"] = estoque["caneta"] - quantidade
        vendas.append(("caneta", quantidade))
        ultima = "caneta"
        print("Vendido!")
    else:
        print("Estoque insuficiente")

vender()
print(estoque)
```

:::solucao
```python
def vender(estoque: dict[str, int], produto: str, quantidade: int) -> bool:
    """Baixa o estoque, se houver o suficiente. Indica se a venda foi feita."""
    if quantidade <= 0 or estoque.get(produto, 0) < quantidade:
        return False
    estoque[produto] -= quantidade
    return True


def processar(estoque: dict[str, int], pedidos: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """Tenta vender cada pedido, em ordem, e devolve os que foram atendidos."""
    atendidos = []
    for produto, quantidade in pedidos:
        if vender(estoque, produto, quantidade):
            atendidos.append((produto, quantidade))
    return atendidos


def main() -> None:
    estoque = {"caneta": 10, "caderno": 2}
    vendas = processar(estoque, [("caneta", 3), ("caderno", 5), ("régua", 1)])
    print("Atendidos:", vendas)
    print("Estoque:", estoque)


if __name__ == "__main__":
    main()
```

```saida
Atendidos: [('caneta', 3)]
Estoque: {'caneta': 7, 'caderno': 2}
```

- As três globais desapareceram. `ultima` era redundante: é `vendas[-1]`, quando houver vendas.
- Produto inexistente e quantidade negativa, que antes não eram tratados, agora são recusados. Com quantidade negativa, a venda **aumentaria** o estoque.
- `processar` usa um laço, e não uma comprehension, porque cada volta **altera** o estoque. Comprehensions são para construir valores.
:::
:::

:::exercicio desafiador 18. Encontre os defeitos
`somar_distintos` deveria somar os valores sem contar repetições e devolver 0 para uma lista vazia. Há quatro defeitos. Encontre-os antes de executar.

```python
def somar_distintos(valores, vistos=[]):
    sum = 0
    for valor in valores:
        if valor in vistos:
            continue
        vistos.append(valor)
        sum += valor
        return sum
    print(0)


print(somar_distintos([1, 2, 2, 3]))
print(somar_distintos([1, 2, 2, 3]))
```

:::solucao
As duas chamadas deveriam mostrar 6, mas mostram 1 e 2.

1. **`vistos=[]` é compartilhada entre as chamadas.** Na segunda, o 1 já foi "visto".
2. **O `return` está dentro do laço** e encerra a função no primeiro valor novo.
3. **`print(0)` no lugar de `return`.** Para uma lista vazia, a função devolve `None`.
4. **`sum` esconde a função embutida.** Aqui não causa erro, mas impede usá-la, e ela resolveria tudo.

```python
def somar_distintos(valores: list[int]) -> int:
    """Soma os valores, contando cada um apenas uma vez."""
    return sum(set(valores))


print(somar_distintos([1, 2, 2, 3]))
print(somar_distintos([1, 2, 2, 3]))
print(somar_distintos([]))
```

```saida
6
6
0
```

Corrigir os quatro pontos seria aceitável. Mas a estrutura adequada, um conjunto, elimina o laço, a lista auxiliar e o parâmetro.
:::
:::

## O que você já deve saber {#autoavaliacao}

- Escrever uma função com parâmetros, valor padrão, retorno, docstring e anotações, sem consultar.
- Explicar a diferença entre `print` e `return` para outra pessoa.
- Decidir quais argumentos devem ser posicionais e quais devem exigir nome.
- Prever se uma função altera os dados de quem a chamou.
- Enviar uma função como argumento, com `def` ou com `lambda`.
- Identificar o caso base e o passo recursivo.
- Separar entrada, regras e saída em um programa.

O primeiro e o último são os mais importantes para o restante do curso. Se ainda houver dúvida, refaça os exercícios dos capítulos [3](03-return.html) e [13](13-organizacao.html) antes de iniciar o projeto.

## Conteúdos relacionados {#relacionados}

- [Projeto 2: Cadastro de usuários](15-projeto-cadastro.html), o próximo passo
- [Trilha de estudos](/trilha.html#etapa-3)
- [Exercícios do módulo 3](/modulos/03-estruturas-de-dados/18-exercicios.html), para revisar as estruturas

=== modulos/04-funcoes/15-projeto-cadastro.html | Projeto 2: Cadastro de usuários | Um programa completo com inclusão, listagem, busca, alteração e exclusão, em que as regras não sabem que existe um terminal.
## Objetivo {#objetivo}

Construir um cadastro que mantenha os dados **sempre corretos**, não importa o que a pessoa digite. As cinco operações (incluir, listar, buscar, alterar e excluir) aparecem em quase todo sistema que você encontrará na vida profissional.

O foco aqui é a **organização**. Um cadastro como este pode ser escrito em um bloco único de 150 linhas. Você vai escrevê-lo como um conjunto de funções pequenas, cada uma fácil de testar.

**Você vai praticar:** [dicionários](/modulos/03-estruturas-de-dados/07-dicionarios.html), [return](03-return.html), [parâmetros nomeados](04-posicionais-e-nomeados.html) e [padrão](05-parametros-padrao.html), [funções como valores](08-primeira-classe.html), [lambda](09-lambda.html), [type hints](12-type-hints.html) e [organização](13-organizacao.html).

:::nota Use dados fictícios
Nomes, e-mails e idades reais são dados pessoais, protegidos por lei. Em estudos e testes, invente todos.
:::

## Requisitos {#requisitos}

1. Cada usuário tem código, nome, e-mail e idade. O código é gerado pelo programa e **nunca é reaproveitado**.
2. Não pode haver dois usuários com o mesmo e-mail, sem diferenciar maiúsculas.
3. O nome tem ao menos 2 letras, o e-mail tem formato válido, e a idade vai de 0 a 120.
4. A listagem é em ordem alfabética. A busca é por parte do nome, sem diferenciar acentos nem maiúsculas.
5. Na alteração, Enter mantém o valor atual de cada campo.
6. A exclusão pede confirmação.
7. Um dado inválido gera uma explicação e pede **só aquele** dado outra vez.
8. Nenhuma função tem mais de uma responsabilidade, e as regras não usam `input` nem `print`.

Os dados ficam na memória e desaparecem quando o programa fecha. Gravá-los em arquivo é assunto do [módulo 6](/modulos/06-strings-datas-arquivos/07-escrita-e-modos.html).

### Exemplo de uso {#exemplo-de-uso}

```texto
=== CADASTRO DE USUÁRIOS ===

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 1
Nome: João Lima
E-mail: joao@site
  E-mail inválido. Use o formato ana@site.com.
E-mail: joao@site.com
Idade: trinta
  Digite um número inteiro.
Idade: 30
Cadastro de João Lima concluído.

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 1
Nome: Ana Souza
E-mail: JOAO@site.com
  Este e-mail já pertence a João Lima.
E-mail: ana@site.com
Idade: 25
Cadastro de Ana Souza concluído.

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 0
Até logo! Usuários cadastrados: 1.
```

## Planejamento {#planejamento}

### Como guardar os dados {#dados}

| Opção | Consequência |
|---|---|
| Lista de dicionários | Simples, mas achar um código exige percorrer tudo |
| Dicionário com o **e-mail** como chave | Garante e-mail único, mas a chave muda quando a pessoa troca de e-mail |
| Dicionário com o **código** como chave | Acesso direto, e o código nunca muda |

A terceira é a escolhida. E de onde vem o próximo código? Usar a quantidade de usuários mais um parece razoável, até alguém ser excluído: com os códigos 1, 2 e 3, ao excluir o 1, o próximo seria 3, que já existe. O cadastro precisa guardar o próximo código:

```texto
{
    "proximo_id": 3,
    "usuarios": {
        1: {"id": 1, "nome": "João Lima", "email": "joao@site.com", "idade": 30},
        2: {"id": 2, "nome": "Ana Souza", "email": "ana@site.com", "idade": 25},
    },
}
```

### Quem faz o quê {#camadas}

<figure class="diagrama"><svg viewBox="0 0 700 320" role="img" aria-label="main chama as ações do menu; as ações usam entrada, saída e regras; somente as regras alteram os dados do cadastro">
<rect class="d-caixa" x="270" y="10" width="160" height="40" rx="6"/><text class="meio mono" x="350" y="35">main</text>
<path class="d-seta" d="M350 50V77"/><text class="peq" x="360" y="69">escolhe pelo dicionário ACOES</text>
<rect class="d-caixa" x="170" y="80" width="360" height="46" rx="6"/><text class="meio forte" x="350" y="100">ações do menu</text><text class="meio mono peq" x="350" y="117">acao_incluir, acao_buscar, ...</text>
<path class="d-seta" d="M230 126L130 167"/><path class="d-seta" d="M350 126V167"/><path class="d-seta" d="M470 126L570 167"/>
<rect class="d-azul" x="30" y="170" width="190" height="56" rx="6"/><text class="meio forte" x="125" y="192">entrada</text><text class="meio mono peq" x="125" y="212">ler_campo</text>
<rect class="d-aqui" x="255" y="170" width="190" height="56" rx="6"/><text class="meio forte" x="350" y="192">regras</text><text class="meio mono peq" x="350" y="212">incluir, buscar, ...</text>
<rect class="d-azul" x="480" y="170" width="190" height="56" rx="6"/><text class="meio forte" x="575" y="192">saída</text><text class="meio mono peq" x="575" y="212">mostrar_tabela</text>
<path class="d-seta" d="M350 226V267"/><text class="peq" x="360" y="252">só as regras alteram os dados</text>
<rect class="d-verde" x="255" y="270" width="190" height="40" rx="6"/><text class="meio mono" x="350" y="295">cadastro</text>
</svg><figcaption>Se um dia este cadastro virar um site, main, ações, entrada e saída serão trocadas. As regras continuarão as mesmas.</figcaption></figure>

### Como uma regra comunica um problema {#problemas}

`incluir` pode ser recusada por vários motivos. Devolver `False` não diria qual. Exibir a mensagem dentro dela violaria o requisito 8. A convenção deste projeto: a regra **devolve a descrição do problema**, e um texto vazio significa que deu certo. Quem chamou decide o que fazer com ela. No módulo 7, você conhecerá o mecanismo próprio da linguagem para isso, as exceções.

## Guardar cada etapa com Git {#git}

O **Git** registra versões do projeto. Se uma etapa nova estragar o que funcionava, você volta à anterior. Quase toda equipe de programação o utiliza, e o módulo 13 é dedicado a ele. Por enquanto, quatro comandos bastam.

Instale-o a partir do [site oficial](https://git-scm.com/downloads), com as opções sugeridas, e abra um terminal novo. Uma vez por computador, diga quem você é. Esse nome e esse e-mail ficam gravados em cada versão e serão visíveis se um dia você publicar o projeto:

```terminal
git config --global user.name "Ana Souza"
git config --global user.email "ana@exemplo.com"
git config --global init.defaultBranch main
```

Uma vez por projeto, dentro da pasta dele, comece o registro:

```terminal
git init
```

Ao terminar cada etapa, com a conferência passando, escolha os arquivos e grave a versão com uma frase que diga o que mudou:

```terminal
git add cadastro.py conferencia.py
git commit -m "Etapa 1: dados e limpeza"
```

Para ver o histórico, da versão mais nova para a mais antiga:

```terminal
git log --oneline
```

```texto
ba00bd0 Etapa 2: validações
189d7a8 Etapa 1: dados e limpeza
```

O código no início identifica a versão e será diferente no seu computador. `git status` mostra, a qualquer momento, o que mudou desde a última gravação.

:::atencao Para desfazer
`git restore cadastro.py` devolve o arquivo ao estado da última versão gravada e **descarta** o que foi escrito depois. Não há como recuperar. Use só quando quiser mesmo abandonar as mudanças.
:::

## Construção em etapas {#etapas}

Comece pelas regras e deixe o terminal para o fim. Cada etapa acrescenta funções ao mesmo arquivo, `cadastro.py`.

As conferências usam [`assert`](03-return.html#assert) e ficam em outro arquivo, `conferencia.py`, na mesma pasta. Ele começa com esta linha:

```python arquivo="conferencia.py" pular="1"
from cadastro import *
```

O `*` traz todos os nomes de `cadastro.py`, e assim a linha não muda a cada etapa. Em um arquivo de conferência isso é cômodo. Em programas, prefira listar os nomes, para que se saiba de onde vem cada um.

Ao terminar uma etapa, acrescente a conferência dela **ao final** desse arquivo e execute `python conferencia.py`. Se nada aparecer, tudo passou: grave a versão e siga. Se aparecer `AssertionError`, a linha indicada diz o que falhou.

Tente cada etapa antes de abrir qualquer bloco. Se travar, abra primeiro a dica.

:::nota Os tipos podem ficar para o fim
As soluções usam `TypedDict` e `Callable`, que são opcionais. Se as anotações estiverem atrapalhando, escreva `dict` no lugar de `Usuario` e de `Cadastro`, deixe `ler_campo` sem anotações e acrescente-as quando o programa funcionar.
:::

### Etapa 1: os dados {#etapa-1}

Declare os tipos `Usuario` e `Cadastro` com `TypedDict`. Escreva `novo_cadastro()`, que devolve um cadastro vazio, `limpar_nome(texto)`, que elimina espaços extras, e `limpar_email(texto)`, que padroniza em minúsculas.

:::solucao Travou? Uma dica por função
- `novo_cadastro` só devolve um dicionário com duas chaves: `proximo_id`, que começa em 1, e `usuarios`, um dicionário vazio.
- `limpar_nome`: `split()` sem argumentos separa por qualquer quantidade de espaços. Junte de novo com `" ".join(...)`.
- `limpar_email` são dois métodos de texto em sequência.
:::

:::solucao Ver uma solução para a etapa 1
```python arquivo="cadastro.py" pular="1"
"""Cadastro de usuários em memória, usado pelo terminal."""

import unicodedata
from collections.abc import Callable
from typing import Any, TypedDict

IDADE_MAXIMA = 120
AVISO_IDADE = "Digite um número inteiro."


class Usuario(TypedDict):
    id: int
    nome: str
    email: str
    idade: int


class Cadastro(TypedDict):
    proximo_id: int
    usuarios: dict[int, Usuario]


def novo_cadastro() -> Cadastro:
    """Cria um cadastro vazio."""
    return {"proximo_id": 1, "usuarios": {}}


def limpar_nome(texto: str) -> str:
    """Remove espaços das pontas e repetidos."""
    return " ".join(texto.split())


def limpar_email(texto: str) -> str:
    """Padroniza o e-mail em minúsculas, sem espaços nas pontas."""
    return texto.strip().lower()
```
:::

```python arquivo="conferencia.py" pular="1"
assert limpar_nome("  Ana   Souza ") == "Ana Souza"
assert limpar_email(" ANA@Site.com ") == "ana@site.com"
assert novo_cadastro()["usuarios"] == {}
```

Por que uma função para criar o cadastro vazio, e não uma variável global? Porque cada teste poderá começar com um cadastro próprio.

### Etapa 2: as validações {#etapa-2}

Escreva `problema_nome`, `problema_idade` e `problema_email`. Cada uma devolve a descrição do problema ou um texto vazio. A última recebe também o cadastro, para conferir repetições, e um código a ignorar: ao alterar um usuário, o próprio e-mail dele não é repetido.

:::solucao Travou? Uma dica por função
- `problema_nome`: o requisito fala em **letras**, e não em caracteres. `isalpha` diz se um caractere é letra. Conte quantos são.
- `problema_idade`: uma expressão condicional com a comparação encadeada `0 <= idade <= IDADE_MAXIMA`.
- `problema_email`: comece pelo formato e, se estiver certo, percorra os usuários procurando o mesmo e-mail. `partition("@")` corta o texto no primeiro `@` e devolve três partes: o que vem antes, o próprio `@` e o que vem depois.
:::

:::solucao Ver uma solução para a etapa 2
```python arquivo="cadastro.py" pular="1"
def problema_nome(nome: str) -> str:
    """Descreve o problema do nome, ou devolve um texto vazio."""
    letras = sum(1 for caractere in nome if caractere.isalpha())
    return "" if letras >= 2 else "O nome precisa ter ao menos 2 letras."


def problema_idade(idade: int) -> str:
    """Descreve o problema da idade, ou devolve um texto vazio."""
    return "" if 0 <= idade <= IDADE_MAXIMA else f"A idade deve estar entre 0 e {IDADE_MAXIMA}."


def problema_email(cadastro: Cadastro, email: str, id_usuario: int | None = None) -> str:
    """Confere o formato e a repetição. Ignora o próprio usuário, se informado."""
    parte_local, _, dominio = email.partition("@")
    partes_do_dominio = dominio.split(".")
    if (
        not parte_local
        or email.count("@") != 1
        or len(email.split()) != 1
        or len(partes_do_dominio) < 2
        or "" in partes_do_dominio
    ):
        return "E-mail inválido. Use o formato ana@site.com."
    for outro in cadastro["usuarios"].values():
        if outro["email"] == email and outro["id"] != id_usuario:
            return f"Este e-mail já pertence a {outro['nome']}."
    return ""
```

Em `problema_nome`, contar com `len(nome)` aceitaria `"12"` e `"--"`, que têm dois caracteres e nenhuma letra.

A conferência de formato do e-mail é propositalmente simples. A única prova de que um endereço existe é enviar uma mensagem a ele.
:::

```python arquivo="conferencia.py" pular="1"
vazio = novo_cadastro()
assert problema_nome("Lu") == ""
for errado in ("", "A", "12", "--", "A1"):
    assert problema_nome(errado) != "", errado
assert problema_idade(0) == "" and problema_idade(121) != ""
assert problema_email(vazio, "ana@site.com") == ""
for errado in ("ana", "@site.com", "ana@site", "ana@.com", "a b@site.com"):
    assert problema_email(vazio, errado) != "", errado
```

### Etapa 3: incluir {#etapa-3}

Incluir e alterar precisam das mesmas verificações. Coloque-as em uma função só, `gravar(cadastro, usuario)`, a **única** que escreve em `usuarios`. Depois escreva `incluir`, que monta o usuário, chama `gravar` e só avança o próximo código se tudo deu certo.

:::solucao Travou? Uma dica por função
- `gravar`: chame as três funções da etapa 2. Se alguma devolver um texto, devolva-o sem gravar. Uma sequência de `if` funciona. Depois de pronta, tente reduzi-la com `or`.
- `incluir`: o código do usuário é o `proximo_id` do cadastro. Monte o dicionário com os dados já limpos, envie-o a `gravar` e só some 1 a `proximo_id` se não houve problema.
:::

:::solucao Ver uma solução para a etapa 3
```python arquivo="cadastro.py" pular="1"
def gravar(cadastro: Cadastro, usuario: Usuario) -> str:
    """Guarda o usuário se todos os dados forem válidos. Devolve o problema, se houver."""
    problema = (
        problema_nome(usuario["nome"])
        or problema_email(cadastro, usuario["email"], usuario["id"])
        or problema_idade(usuario["idade"])
    )
    if not problema:
        cadastro["usuarios"][usuario["id"]] = usuario
    return problema


def incluir(cadastro: Cadastro, nome: str, email: str, idade: int) -> str:
    """Inclui um usuário com um código novo. Devolve o problema, se houver."""
    usuario: Usuario = {
        "id": cadastro["proximo_id"],
        "nome": limpar_nome(nome),
        "email": limpar_email(email),
        "idade": idade,
    }
    problema = gravar(cadastro, usuario)
    if not problema:
        cadastro["proximo_id"] += 1
    return problema
```

`a or b or c` devolve o primeiro valor verdadeiro, ou o último, se nenhum for. Como um texto vazio é falso, o resultado é o primeiro problema encontrado, ou `""`.
:::

```python arquivo="conferencia.py" pular="1"
teste = novo_cadastro()
assert incluir(teste, " João  Lima ", "JOAO@site.com", 30) == ""
assert teste["usuarios"][1]["nome"] == "João Lima"
assert "já pertence" in incluir(teste, "Outro", "joao@site.com", 20)
assert len(teste["usuarios"]) == 1 and teste["proximo_id"] == 2
```

### Etapa 4: listar e buscar {#etapa-4}

Para que `joa` encontre `João`, os dois textos precisam ser simplificados antes da comparação. O módulo `unicodedata` faz isso em dois passos:

```python
import unicodedata

separado = unicodedata.normalize("NFD", "ã")
print(len("ã"), len(separado))
for caractere in separado:
    print(unicodedata.category(caractere))
```

```saida
1 2
Ll
Mn
```

`normalize("NFD", ...)` separa a letra do acento: um caractere virou dois. `category` diz o tipo de cada um: `Ll` é uma letra minúscula, e `Mn`, uma marca que se junta à letra anterior, como acentos, til e cedilha. Basta descartar os `Mn`. O [módulo 6](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html) explica o que há por trás.

:::solucao Travou? Uma dica por função
- `simplificar`: o modelo está no texto acima. Normalize com `"NFD"`, percorra os caracteres e junte os que não são da categoria `"Mn"`.
- `listar`: `sorted` sobre `cadastro["usuarios"].values()`, com uma lambda que devolve o nome simplificado.
- `buscar`: simplifique o trecho e o nome, e use `in`.
:::

:::solucao Ver uma solução para a etapa 4
```python arquivo="cadastro.py" pular="1"
def simplificar(texto: str) -> str:
    """Remove acentos e diferenças entre maiúsculas e minúsculas, para comparar."""
    separado = unicodedata.normalize("NFD", texto.casefold())
    return "".join(letra for letra in separado if unicodedata.category(letra) != "Mn")


def listar(cadastro: Cadastro) -> list[Usuario]:
    """Devolve os usuários em ordem alfabética."""
    return sorted(cadastro["usuarios"].values(), key=lambda u: simplificar(u["nome"]))


def buscar(cadastro: Cadastro, trecho: str) -> list[Usuario]:
    """Devolve os usuários cujo nome contém o trecho, sem diferenciar acentos."""
    procurado = simplificar(limpar_nome(trecho))
    return [u for u in listar(cadastro) if procurado in simplificar(u["nome"])]
```

`buscar` usa `listar` e já recebe os dados em ordem. O nome **guardado** mantém os acentos: a simplificação serve só para comparar.
:::

```python arquivo="conferencia.py" pular="1"
assert simplificar("JOÃO Conceição") == "joao conceicao"
assert incluir(teste, "Ana Joana", "ana@site.com", 25) == ""
assert [u["nome"] for u in buscar(teste, "JOA")] == ["Ana Joana", "João Lima"]
```

### Etapa 5: alterar e excluir {#etapa-5}

`alterar(cadastro, id_usuario, *, nome=None, email=None, idade=None)` muda só o que foi informado. Atenção ao caso em que o nome novo é válido, mas o e-mail não: **nada** pode ser alterado.

:::solucao Travou? Uma dica por função
- `alterar`: encontre o usuário com `get`. Monte um dicionário **novo**, em que cada campo é o valor recebido ou, se ele for `None`, o atual. Entregue-o a `gravar`, que já confere tudo.
- `excluir`: `pop(codigo, None)` retira e devolve o usuário, ou devolve `None` se ele não existir.
:::

:::solucao Ver uma solução para a etapa 5
```python arquivo="cadastro.py" pular="1"
def alterar(
    cadastro: Cadastro,
    id_usuario: int,
    *,
    nome: str | None = None,
    email: str | None = None,
    idade: int | None = None,
) -> str:
    """Altera só os campos informados. Devolve o problema, se houver."""
    atual = cadastro["usuarios"].get(id_usuario)
    if atual is None:
        return "Usuário não encontrado."
    novo: Usuario = {
        "id": id_usuario,
        "nome": atual["nome"] if nome is None else limpar_nome(nome),
        "email": atual["email"] if email is None else limpar_email(email),
        "idade": atual["idade"] if idade is None else idade,
    }
    return gravar(cadastro, novo)


def excluir(cadastro: Cadastro, id_usuario: int) -> bool:
    """Remove o usuário. Indica se ele existia."""
    return cadastro["usuarios"].pop(id_usuario, None) is not None
```

A função monta um dicionário **novo** e só o guarda se estiver todo correto. Alterar o existente campo a campo deixaria o usuário pela metade quando o segundo campo fosse recusado. O teste é `is None`, e não `if idade`, porque 0 é uma idade válida.
:::

```python arquivo="conferencia.py" pular="1"
assert alterar(teste, 1, idade=0) == ""
assert teste["usuarios"][1]["idade"] == 0
assert alterar(teste, 1, nome="Novo", email="ana@site.com") != ""
assert teste["usuarios"][1]["nome"] == "João Lima"
assert excluir(teste, 2) and not excluir(teste, 2)
assert incluir(teste, "Bia", "bia@site.com", 40) == "" and 3 in teste["usuarios"]
```

Neste ponto, o cadastro inteiro funciona, e nenhuma linha foi digitada no terminal.

### Etapa 6: entrada e saída {#etapa-6}

Os três campos são lidos do mesmo modo: pedir, converter, conferir e repetir. O que varia é **como converter** e **como conferir**, e as duas coisas são funções. Escreva `ler_campo(mensagem, converter, encontrar_problema, *, atual=None, aviso="Valor inválido.")`, além de `escolher_usuario` e `mostrar_tabela`.

:::solucao Travou? Uma dica por função
- `ler_campo`: é o `ler_numero` do capítulo sobre [return](03-return.html), com duas partes trocadas por funções recebidas. `converter(texto)` entra no lugar de `float(texto)`, e `encontrar_problema(valor)`, no lugar da comparação com os limites.
- A mensagem para uma conversão que falha depende do dado. Receba-a em um parâmetro, `aviso`.
- `escolher_usuario`: a conversão para `int` pode falhar, e o código pode não existir. Os dois casos têm a mesma resposta.
- `mostrar_tabela`: trate a lista vazia primeiro. Depois, a largura da coluna é o tamanho do maior nome.
:::

:::solucao Ver uma solução para a etapa 6
```python arquivo="cadastro.py" pular="1"
def ler_campo(
    mensagem: str,
    converter: Callable[[str], Any],
    encontrar_problema: Callable[[Any], str],
    *,
    atual: Any = None,
    aviso: str = "Valor inválido.",
) -> Any:
    """Pede um dado até que seja válido. Com valor atual, Enter o mantém."""
    while True:
        texto = input(mensagem)
        if atual is not None and not texto.strip():
            return atual
        try:
            valor = converter(texto)
        except ValueError:
            print(f"  {aviso}")
            continue
        problema = encontrar_problema(valor)
        if not problema:
            return valor
        print(f"  {problema}")


def escolher_usuario(cadastro: Cadastro) -> Usuario | None:
    """Pede um código e devolve o usuário, ou None se ele não existir."""
    try:
        usuario = cadastro["usuarios"].get(int(input("Código do usuário: ")))
    except ValueError:
        usuario = None
    if usuario is None:
        print("Nenhum usuário tem esse código.")
    return usuario


def mostrar_tabela(usuarios: list[Usuario]) -> None:
    """Exibe os usuários em colunas."""
    if not usuarios:
        print("Nenhum usuário encontrado.")
        return
    largura = max(len(u["nome"]) for u in usuarios)
    for u in usuarios:
        print(f"{u['id']:>3}  {u['nome']:<{largura}}  {u['idade']:>3} anos  {u['email']}")
```

`{u['nome']:<{largura}}` usa uma variável dentro da formatação, e a coluna se ajusta ao maior nome.
:::

### Etapa 7: ações e menu {#etapa-7}

Cada opção do menu é uma função que recebe o cadastro. Um dicionário associa a tecla ao título e à função, e o próprio menu é gerado a partir dele.

:::solucao Travou? Uma dica por função
- Comece por `acao_listar`, que tem uma linha, e por um `main` só com a opção 2. Execute. Acrescente uma ação por vez.
- Cada ação recebe o cadastro, lê o que precisa com as funções da etapa 6, chama **uma** regra e mostra o resultado.
- `problema_email` precisa do cadastro, e `ler_campo` só envia o valor. Uma lambda completa: `lambda valor: problema_email(cadastro, valor)`.
:::

:::solucao Ver uma solução para a etapa 7
```python arquivo="cadastro.py" pular="1"
def acao_incluir(cadastro: Cadastro) -> None:
    nome = ler_campo("Nome: ", limpar_nome, problema_nome)
    email = ler_campo("E-mail: ", limpar_email, lambda valor: problema_email(cadastro, valor))
    idade = ler_campo("Idade: ", int, problema_idade, aviso=AVISO_IDADE)
    print(incluir(cadastro, nome, email, idade) or f"Cadastro de {nome} concluído.")


def acao_listar(cadastro: Cadastro) -> None:
    mostrar_tabela(listar(cadastro))


def acao_buscar(cadastro: Cadastro) -> None:
    mostrar_tabela(buscar(cadastro, input("Parte do nome: ")))


def acao_alterar(cadastro: Cadastro) -> None:
    usuario = escolher_usuario(cadastro)
    if usuario is None:
        return
    codigo = usuario["id"]
    print("Pressione Enter para manter o valor atual.")
    nome = ler_campo(f"Nome [{usuario['nome']}]: ", limpar_nome, problema_nome, atual=usuario["nome"])
    email = ler_campo(
        f"E-mail [{usuario['email']}]: ",
        limpar_email,
        lambda valor: problema_email(cadastro, valor, codigo),
        atual=usuario["email"],
    )
    idade = ler_campo(
        f"Idade [{usuario['idade']}]: ",
        int,
        problema_idade,
        atual=usuario["idade"],
        aviso=AVISO_IDADE,
    )
    print(alterar(cadastro, codigo, nome=nome, email=email, idade=idade) or "Dados atualizados.")


def acao_excluir(cadastro: Cadastro) -> None:
    usuario = escolher_usuario(cadastro)
    if usuario is None:
        return
    resposta = input(f"Excluir {usuario['nome']}? Digite SIM para confirmar: ")
    if resposta.strip().upper() == "SIM" and excluir(cadastro, usuario["id"]):
        print("Usuário excluído.")
    else:
        print("Nada foi excluído.")


ACOES: dict[str, tuple[str, Callable[[Cadastro], None]]] = {
    "1": ("Incluir", acao_incluir),
    "2": ("Listar", acao_listar),
    "3": ("Buscar", acao_buscar),
    "4": ("Alterar", acao_alterar),
    "5": ("Excluir", acao_excluir),
}


def main() -> None:
    cadastro = novo_cadastro()
    menu = "   ".join(f"{tecla} {titulo}" for tecla, (titulo, _) in ACOES.items())
    print("=== CADASTRO DE USUÁRIOS ===")
    while True:
        print(f"\n{menu}   0 Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao in ACOES:
            _, executar = ACOES[opcao]
            executar(cadastro)
        else:
            print("Opção inexistente.")
    print(f"Até logo! Usuários cadastrados: {len(cadastro['usuarios'])}.")


if __name__ == "__main__":
    main()
```
:::

## Solução completa {#solucao}

:::solucao Ver o programa completo
```python arquivo="cadastro.py" entrada="1|João Lima|joao@site|joao@site.com|trinta|30|1|Ana Souza|JOAO@site.com|ana@site.com|25|2|3|joa|4|1||joao.lima@site.com||5|2|sim|7|0"
"""Cadastro de usuários em memória, usado pelo terminal."""

import unicodedata
from collections.abc import Callable
from typing import Any, TypedDict

IDADE_MAXIMA = 120
AVISO_IDADE = "Digite um número inteiro."


class Usuario(TypedDict):
    id: int
    nome: str
    email: str
    idade: int


class Cadastro(TypedDict):
    proximo_id: int
    usuarios: dict[int, Usuario]


# ---------- Regras: sem input e sem print ----------

def novo_cadastro() -> Cadastro:
    """Cria um cadastro vazio."""
    return {"proximo_id": 1, "usuarios": {}}


def limpar_nome(texto: str) -> str:
    """Remove espaços das pontas e repetidos."""
    return " ".join(texto.split())


def limpar_email(texto: str) -> str:
    """Padroniza o e-mail em minúsculas, sem espaços nas pontas."""
    return texto.strip().lower()


def simplificar(texto: str) -> str:
    """Remove acentos e diferenças entre maiúsculas e minúsculas, para comparar."""
    separado = unicodedata.normalize("NFD", texto.casefold())
    return "".join(letra for letra in separado if unicodedata.category(letra) != "Mn")


def problema_nome(nome: str) -> str:
    """Descreve o problema do nome, ou devolve um texto vazio."""
    letras = sum(1 for caractere in nome if caractere.isalpha())
    return "" if letras >= 2 else "O nome precisa ter ao menos 2 letras."


def problema_idade(idade: int) -> str:
    """Descreve o problema da idade, ou devolve um texto vazio."""
    return "" if 0 <= idade <= IDADE_MAXIMA else f"A idade deve estar entre 0 e {IDADE_MAXIMA}."


def problema_email(cadastro: Cadastro, email: str, id_usuario: int | None = None) -> str:
    """Confere o formato e a repetição. Ignora o próprio usuário, se informado."""
    parte_local, _, dominio = email.partition("@")
    partes_do_dominio = dominio.split(".")
    if (
        not parte_local
        or email.count("@") != 1
        or len(email.split()) != 1
        or len(partes_do_dominio) < 2
        or "" in partes_do_dominio
    ):
        return "E-mail inválido. Use o formato ana@site.com."
    for outro in cadastro["usuarios"].values():
        if outro["email"] == email and outro["id"] != id_usuario:
            return f"Este e-mail já pertence a {outro['nome']}."
    return ""


def gravar(cadastro: Cadastro, usuario: Usuario) -> str:
    """Guarda o usuário se todos os dados forem válidos. Devolve o problema, se houver."""
    problema = (
        problema_nome(usuario["nome"])
        or problema_email(cadastro, usuario["email"], usuario["id"])
        or problema_idade(usuario["idade"])
    )
    if not problema:
        cadastro["usuarios"][usuario["id"]] = usuario
    return problema


def incluir(cadastro: Cadastro, nome: str, email: str, idade: int) -> str:
    """Inclui um usuário com um código novo. Devolve o problema, se houver."""
    usuario: Usuario = {
        "id": cadastro["proximo_id"],
        "nome": limpar_nome(nome),
        "email": limpar_email(email),
        "idade": idade,
    }
    problema = gravar(cadastro, usuario)
    if not problema:
        cadastro["proximo_id"] += 1
    return problema


def alterar(
    cadastro: Cadastro,
    id_usuario: int,
    *,
    nome: str | None = None,
    email: str | None = None,
    idade: int | None = None,
) -> str:
    """Altera só os campos informados. Devolve o problema, se houver."""
    atual = cadastro["usuarios"].get(id_usuario)
    if atual is None:
        return "Usuário não encontrado."
    novo: Usuario = {
        "id": id_usuario,
        "nome": atual["nome"] if nome is None else limpar_nome(nome),
        "email": atual["email"] if email is None else limpar_email(email),
        "idade": atual["idade"] if idade is None else idade,
    }
    return gravar(cadastro, novo)


def excluir(cadastro: Cadastro, id_usuario: int) -> bool:
    """Remove o usuário. Indica se ele existia."""
    return cadastro["usuarios"].pop(id_usuario, None) is not None


def listar(cadastro: Cadastro) -> list[Usuario]:
    """Devolve os usuários em ordem alfabética."""
    return sorted(cadastro["usuarios"].values(), key=lambda u: simplificar(u["nome"]))


def buscar(cadastro: Cadastro, trecho: str) -> list[Usuario]:
    """Devolve os usuários cujo nome contém o trecho, sem diferenciar acentos."""
    procurado = simplificar(limpar_nome(trecho))
    return [u for u in listar(cadastro) if procurado in simplificar(u["nome"])]


# ---------- Entrada ----------

def ler_campo(
    mensagem: str,
    converter: Callable[[str], Any],
    encontrar_problema: Callable[[Any], str],
    *,
    atual: Any = None,
    aviso: str = "Valor inválido.",
) -> Any:
    """Pede um dado até que seja válido. Com valor atual, Enter o mantém."""
    while True:
        texto = input(mensagem)
        if atual is not None and not texto.strip():
            return atual
        try:
            valor = converter(texto)
        except ValueError:
            print(f"  {aviso}")
            continue
        problema = encontrar_problema(valor)
        if not problema:
            return valor
        print(f"  {problema}")


def escolher_usuario(cadastro: Cadastro) -> Usuario | None:
    """Pede um código e devolve o usuário, ou None se ele não existir."""
    try:
        usuario = cadastro["usuarios"].get(int(input("Código do usuário: ")))
    except ValueError:
        usuario = None
    if usuario is None:
        print("Nenhum usuário tem esse código.")
    return usuario


# ---------- Saída ----------

def mostrar_tabela(usuarios: list[Usuario]) -> None:
    """Exibe os usuários em colunas."""
    if not usuarios:
        print("Nenhum usuário encontrado.")
        return
    largura = max(len(u["nome"]) for u in usuarios)
    for u in usuarios:
        print(f"{u['id']:>3}  {u['nome']:<{largura}}  {u['idade']:>3} anos  {u['email']}")


# ---------- Ações do menu ----------

def acao_incluir(cadastro: Cadastro) -> None:
    nome = ler_campo("Nome: ", limpar_nome, problema_nome)
    email = ler_campo("E-mail: ", limpar_email, lambda valor: problema_email(cadastro, valor))
    idade = ler_campo("Idade: ", int, problema_idade, aviso=AVISO_IDADE)
    print(incluir(cadastro, nome, email, idade) or f"Cadastro de {nome} concluído.")


def acao_listar(cadastro: Cadastro) -> None:
    mostrar_tabela(listar(cadastro))


def acao_buscar(cadastro: Cadastro) -> None:
    mostrar_tabela(buscar(cadastro, input("Parte do nome: ")))


def acao_alterar(cadastro: Cadastro) -> None:
    usuario = escolher_usuario(cadastro)
    if usuario is None:
        return
    codigo = usuario["id"]
    print("Pressione Enter para manter o valor atual.")
    nome = ler_campo(f"Nome [{usuario['nome']}]: ", limpar_nome, problema_nome, atual=usuario["nome"])
    email = ler_campo(
        f"E-mail [{usuario['email']}]: ",
        limpar_email,
        lambda valor: problema_email(cadastro, valor, codigo),
        atual=usuario["email"],
    )
    idade = ler_campo(
        f"Idade [{usuario['idade']}]: ",
        int,
        problema_idade,
        atual=usuario["idade"],
        aviso=AVISO_IDADE,
    )
    print(alterar(cadastro, codigo, nome=nome, email=email, idade=idade) or "Dados atualizados.")


def acao_excluir(cadastro: Cadastro) -> None:
    usuario = escolher_usuario(cadastro)
    if usuario is None:
        return
    resposta = input(f"Excluir {usuario['nome']}? Digite SIM para confirmar: ")
    if resposta.strip().upper() == "SIM" and excluir(cadastro, usuario["id"]):
        print("Usuário excluído.")
    else:
        print("Nada foi excluído.")


ACOES: dict[str, tuple[str, Callable[[Cadastro], None]]] = {
    "1": ("Incluir", acao_incluir),
    "2": ("Listar", acao_listar),
    "3": ("Buscar", acao_buscar),
    "4": ("Alterar", acao_alterar),
    "5": ("Excluir", acao_excluir),
}


# ---------- Programa principal ----------

def main() -> None:
    cadastro = novo_cadastro()
    menu = "   ".join(f"{tecla} {titulo}" for tecla, (titulo, _) in ACOES.items())
    print("=== CADASTRO DE USUÁRIOS ===")
    while True:
        print(f"\n{menu}   0 Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao in ACOES:
            _, executar = ACOES[opcao]
            executar(cadastro)
        else:
            print("Opção inexistente.")
    print(f"Até logo! Usuários cadastrados: {len(cadastro['usuarios'])}.")


if __name__ == "__main__":
    main()
```

```saida
=== CADASTRO DE USUÁRIOS ===

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 1
Nome: João Lima
E-mail: joao@site
  E-mail inválido. Use o formato ana@site.com.
E-mail: joao@site.com
Idade: trinta
  Digite um número inteiro.
Idade: 30
Cadastro de João Lima concluído.

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 1
Nome: Ana Souza
E-mail: JOAO@site.com
  Este e-mail já pertence a João Lima.
E-mail: ana@site.com
Idade: 25
Cadastro de Ana Souza concluído.

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 2
  2  Ana Souza   25 anos  ana@site.com
  1  João Lima   30 anos  joao@site.com

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 3
Parte do nome: joa
  1  João Lima   30 anos  joao@site.com

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 4
Código do usuário: 1
Pressione Enter para manter o valor atual.
Nome [João Lima]: 
E-mail [joao@site.com]: joao.lima@site.com
Idade [30]: 
Dados atualizados.

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 5
Código do usuário: 2
Excluir Ana Souza? Digite SIM para confirmar: sim
Usuário excluído.

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 7
Opção inexistente.

1 Incluir   2 Listar   3 Buscar   4 Alterar   5 Excluir   0 Sair
Opção: 0
Até logo! Usuários cadastrados: 1.
```
:::

## Análise da solução {#analise}

- **Os dados são validados duas vezes, por motivos diferentes.** `ler_campo` valida para **ajudar a pessoa**, que corrige um campo de cada vez. `gravar` valida para **proteger os dados**, não importa de onde venham. Em um site, a primeira ficaria no navegador, e a segunda, no servidor. Só a segunda é indispensável.
- **As mesmas funções servem às duas validações.** A regra da idade está escrita em um só lugar.
- **`lambda` adapta uma função.** `ler_campo` espera uma verificação que receba um valor, mas `problema_email` precisa também do cadastro. A lambda completa o que falta.
- **`print(incluir(...) or "concluído")`** exibe o problema ou, se ele for vazio, a mensagem de sucesso.
- **Acrescentar uma opção** exige uma função e uma linha em `ACOES`. O menu e o laço principal não mudam.
- **Quase toda função recebe `cadastro`.** Quando dados e funções andam sempre juntos, é sinal de que formam uma coisa só. É exatamente o que uma classe representa, e é o ponto de partida do [módulo 5](/modulos/05-poo/02-procedural-e-oo.html).

## Testes {#testes}

Como as regras não dependem do terminal, podem ser testadas de uma vez. Salve na mesma pasta e execute `python testes.py`:

```python arquivo="testes.py" pular="1"
from cadastro import alterar, buscar, excluir, incluir, novo_cadastro

cadastro = novo_cadastro()

# Inclusão e padronização dos dados
assert incluir(cadastro, "  João   Lima ", " JOAO@Site.com ", 30) == ""
assert cadastro["usuarios"][1]["nome"] == "João Lima"
assert cadastro["usuarios"][1]["email"] == "joao@site.com"

# Recusas: nada pode ser gravado
assert "já pertence a João Lima" in incluir(cadastro, "Outro", "joao@SITE.com", 20)
for nome in ("", "A", "12", "--"):
    assert incluir(cadastro, nome, "a@site.com", 20) != "", nome
assert incluir(cadastro, "Ana", "ana@site.com", 121) != ""
for email in ("", "ana", "ana@", "@site.com", "ana@site", "a b@site.com", "a@@site.com", "a@.com", "a@site."):
    assert incluir(cadastro, "Ana", email, 20) != "", email
assert len(cadastro["usuarios"]) == 1

# Busca sem acento e com maiúsculas diferentes
assert incluir(cadastro, "Ana Joana", "ana@site.com", 25) == ""
assert [u["nome"] for u in buscar(cadastro, "JOA")] == ["Ana Joana", "João Lima"]
assert buscar(cadastro, "xyz") == []

# Alteração parcial, e alteração recusada que não muda nada
assert alterar(cadastro, 1, idade=0) == ""
assert cadastro["usuarios"][1]["idade"] == 0
assert alterar(cadastro, 1, email="joao@site.com") == ""
assert alterar(cadastro, 1, nome="Novo", email="ana@site.com") != ""
assert cadastro["usuarios"][1]["nome"] == "João Lima"
assert alterar(cadastro, 99, nome="Ninguém") == "Usuário não encontrado."

# Exclusão, sem reaproveitar códigos
assert excluir(cadastro, 2) and not excluir(cadastro, 2)
assert incluir(cadastro, "Bia", "ana@site.com", 40) == ""
assert list(cadastro["usuarios"]) == [1, 3]

print("Todos os testes passaram.")
```

```saida
Todos os testes passaram.
```

O `import` só funciona sem abrir o menu por causa da condição `if __name__ == "__main__"`. O que depende do terminal precisa ser conferido manualmente:

| Ação | Digite | Esperado |
|---|---|---|
| Menu | `9`, depois Enter vazio | aviso e menu de novo, nos dois casos |
| Incluir | nome `12`, depois `Ana` | um aviso, e só o nome é pedido outra vez |
| Incluir | idade `trinta`, `-1` e `30` | dois avisos, e só a idade é pedida outra vez |
| Buscar | Enter vazio | todos os usuários |
| Alterar | código `abc` e código `99` | aviso e volta ao menu |
| Alterar | Enter nos três campos | nada muda |
| Alterar | o próprio e-mail, em maiúsculas | aceito, pois não é repetição |
| Excluir | `não` na confirmação | nada é excluído |

## Erros comuns neste projeto {#erros-comuns}

- **Ao alterar, o e-mail do próprio usuário é recusado.** A verificação de repetição não está ignorando o código dele.
- **Depois de excluir, um usuário novo substitui outro.** O código foi calculado com `len(usuarios) + 1`.
- **A idade 0 não é salva.** Foi usado `if idade:` em vez de `if idade is not None:`.
- **`RuntimeError: dictionary changed size during iteration`.** O dicionário foi alterado durante o próprio laço. Encontre primeiro, exclua depois.
- **Os testes abrem o menu.** Falta a condição antes de `main()`.

## Desafios extras {#desafios}

:::exercicio basico Resumo do cadastro
Escreva `resumir(cadastro)`, que devolve a quantidade de usuários, a média de idade e o nome da pessoa mais nova. Decida o que devolver se o cadastro estiver vazio e acrescente a opção ao menu.

:::solucao
```python arquivo="resumo.py" pular="1"
from cadastro import Cadastro, incluir, novo_cadastro


def resumir(cadastro: Cadastro) -> tuple[int, float, str] | None:
    """Devolve (quantidade, média de idade, mais novo), ou None se estiver vazio."""
    usuarios = cadastro["usuarios"].values()
    if not usuarios:
        return None
    media = sum(u["idade"] for u in usuarios) / len(usuarios)
    mais_novo = min(usuarios, key=lambda u: u["idade"])
    return len(usuarios), media, mais_novo["nome"]


cadastro = novo_cadastro()
print(resumir(cadastro))
incluir(cadastro, "Ana", "ana@site.com", 25)
incluir(cadastro, "Rui", "rui@site.com", 40)
print(resumir(cadastro))
```

```saida
None
(2, 32.5, 'Ana')
```

Para o menu, crie `acao_resumir(cadastro)`, que exibe o resultado, e acrescente `"6": ("Resumo", acao_resumir)` a `ACOES`.
:::
:::

:::exercicio intermediario Ordenação à escolha
Escreva `ordenar(usuarios, por="nome", *, decrescente=False)`, que aceita `nome`, `idade` ou `email`, sem uma sequência de `if`. Um critério desconhecido deve usar o nome.

:::solucao
```python arquivo="ordenacao.py" pular="1"
from cadastro import Usuario, incluir, listar, novo_cadastro, simplificar

CRITERIOS = {
    "nome": lambda u: simplificar(u["nome"]),
    "idade": lambda u: u["idade"],
    "email": lambda u: u["email"],
}


def ordenar(usuarios: list[Usuario], por: str = "nome", *, decrescente: bool = False) -> list[Usuario]:
    """Devolve uma nova lista ordenada pelo critério escolhido."""
    criterio = CRITERIOS.get(por, CRITERIOS["nome"])
    return sorted(usuarios, key=criterio, reverse=decrescente)


cadastro = novo_cadastro()
for nome, email, idade in [("Érica", "z@site.com", 31), ("Davi", "b@site.com", 52), ("Fábio", "a@site.com", 19)]:
    incluir(cadastro, nome, email, idade)
usuarios = listar(cadastro)
print([u["nome"] for u in ordenar(usuarios)])
print([u["nome"] for u in ordenar(usuarios, "idade", decrescente=True)])
print([u["nome"] for u in ordenar(usuarios, "email")])
```

```saida
['Davi', 'Érica', 'Fábio']
['Davi', 'Érica', 'Fábio']
['Fábio', 'Davi', 'Érica']
```

Sem `simplificar`, `Érica` ficaria depois de `Fábio`, porque letras acentuadas têm códigos maiores que as demais.
:::
:::

:::exercicio desafiador Importar em lote
Escreva `importar(cadastro, texto)`, que recebe várias linhas no formato `nome;email;idade`, inclui as válidas e devolve a quantidade incluída e a lista de problemas, com o número de cada linha. Linhas vazias são ignoradas. Nenhuma regra de validação deve ser repetida.

:::solucao
```python arquivo="importacao.py" pular="1"
from cadastro import Cadastro, incluir, novo_cadastro


def importar_linha(cadastro: Cadastro, linha: str) -> str:
    """Inclui o usuário descrito na linha. Devolve o problema, se houver."""
    partes = linha.split(";")
    if len(partes) != 3:
        return "Use o formato nome;email;idade."
    nome, email, idade = partes
    try:
        return incluir(cadastro, nome, email, int(idade))
    except ValueError:
        return "A idade não é um número inteiro."


def importar(cadastro: Cadastro, texto: str) -> tuple[int, list[str]]:
    """Inclui as linhas válidas. Devolve a quantidade e os problemas encontrados."""
    incluidos = 0
    problemas = []
    for numero, linha in enumerate(texto.splitlines(), start=1):
        if not linha.strip():
            continue
        problema = importar_linha(cadastro, linha)
        if problema:
            problemas.append(f"Linha {numero}: {problema}")
        else:
            incluidos += 1
    return incluidos, problemas


dados = """Ana Souza;ana@site.com;25
Rui;rui@site;40

Leo;ANA@site.com;33
Bia;bia@site.com;dez
Caio;caio@site.com
Eva;eva@site.com;61"""

quantidade, problemas = importar(novo_cadastro(), dados)
print("Incluídos:", quantidade)
print("\n".join(problemas))
```

```saida
Incluídos: 2
Linha 2: E-mail inválido. Use o formato ana@site.com.
Linha 4: Este e-mail já pertence a Ana Souza.
Linha 5: A idade não é um número inteiro.
Linha 6: Use o formato nome;email;idade.
```

Este desafio mostra o resultado da organização: uma forma de entrada totalmente nova, e **nenhuma** alteração em `cadastro.py`. As regras foram reaproveitadas com um `import`.
:::
:::

## Lista de conclusão {#conclusao}

- O arquivo `testes.py` passa por inteiro, e os testes manuais da tabela também.
- Nenhuma função de regra contém `input` ou `print`.
- Nenhuma função usa `global`.
- Cada função tem um nome que dispensa explicação, anotações de tipo e, exceto nas ações do menu, uma docstring.
- Você consegue explicar por que `alterar` monta um dicionário novo.

Guarde o arquivo. No [módulo 5](/modulos/05-poo/02-procedural-e-oo.html), você verá como uma classe reúne os dados e as funções que os recebem, e o [projeto 3](/modulos/05-poo/23-projeto-estoque.html) aplica essa organização a um sistema parecido com este. No [módulo 6](/modulos/06-strings-datas-arquivos/07-escrita-e-modos.html), aprenderá a gravar dados em arquivos, para que não se percam ao fechar o programa.

## Conteúdos relacionados {#relacionados}

- [Organização e reutilização de funções](13-organizacao.html)
- [Listas de dicionários e dicionários com listas](/modulos/03-estruturas-de-dados/13-listas-de-dicionarios.html)
- [Todos os projetos](/projetos.html)
- Documentação oficial: [`typing.TypedDict`](https://docs.python.org/pt-br/3/library/typing.html#typing.TypedDict), [`unicodedata`](https://docs.python.org/pt-br/3/library/unicodedata.html) e [a instrução `assert`](https://docs.python.org/pt-br/3/reference/simple_stmts.html#the-assert-statement)

