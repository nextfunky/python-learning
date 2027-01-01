=== modulos/02-fundamentos/01-entrada-processamento-saida.html | Entrada, processamento e saída | O esqueleto da maioria dos programas: obter dados, transformá-los e apresentar o resultado.
## O que é {#o-que-e}

O modelo **entrada, processamento e saída** divide um programa em três responsabilidades:

- **Entrada**: obter os dados com que o programa vai trabalhar.
- **Processamento**: aplicar as regras e os cálculos.
- **Saída**: apresentar ou guardar o resultado.

Você viu a ideia no [módulo 1](/modulos/01-introducao/01-o-que-e-programacao.html#como-funciona). Agora ela vira método: é por essas três perguntas que se começa a planejar um programa.

## Por que existe {#por-que-existe}

Um programa que mistura leitura de dados, conta e exibição na mesma linha funciona, mas é difícil de alterar. Quando as três partes estão separadas, cada mudança tem um lugar certo:

| O que mudou | Parte afetada |
|---|---|
| Os dados virão de um arquivo, e não do teclado | Só a entrada |
| A regra de desconto passou de 10% para 12% | Só o processamento |
| O resultado precisa aparecer em uma página web | Só a saída |

Essa separação reaparece em escala maior nas camadas de um sistema, assunto do módulo 11. O hábito começa aqui, em programas de dez linhas.

## Como funciona {#como-funciona}

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Fontes de entrada, o processamento no centro e os destinos de saída">
<text class="meio forte" x="110" y="22">Entrada</text><text class="meio forte" x="350" y="22">Processamento</text><text class="meio forte" x="590" y="22">Saída</text>
<rect class="d-caixa" x="20" y="40" width="180" height="38" rx="6"/><text class="meio" x="110" y="64">teclado: input()</text><rect class="d-caixa" x="20" y="92" width="180" height="38" rx="6"/><text class="meio" x="110" y="116">arquivo (módulo 6)</text><rect class="d-caixa" x="20" y="144" width="180" height="38" rx="6"/><text class="meio" x="110" y="168">banco, rede (10 e 14)</text>
<path class="d-seta" d="M200 59H232V103H257"/><path class="d-seta" d="M200 111H257"/><path class="d-seta" d="M200 163H232V119H257"/>
<rect class="d-azul" x="260" y="40" width="180" height="142" rx="6"/><text class="meio" x="350" y="92">variáveis</text><text class="meio" x="350" y="116">cálculos</text><text class="meio" x="350" y="140">decisões, repetições</text>
<path class="d-seta" d="M440 103H468V59H497"/><path class="d-seta" d="M440 111H497"/><path class="d-seta" d="M440 119H468V163H497"/>
<rect class="d-caixa" x="500" y="40" width="180" height="38" rx="6"/><text class="meio" x="590" y="64">tela: print()</text><rect class="d-caixa" x="500" y="92" width="180" height="38" rx="6"/><text class="meio" x="590" y="116">arquivo (módulo 6)</text><rect class="d-caixa" x="500" y="144" width="180" height="38" rx="6"/><text class="meio" x="590" y="168">banco, rede (10 e 14)</text>
<text class="meio peq" x="350" y="218">Neste módulo a entrada é o teclado e a saída é a tela. O centro é o que não muda.</text>
</svg><figcaption>As pontas podem ser trocadas. Um processamento bem separado serve para qualquer combinação.</figcaption></figure>

## Sintaxe mínima {#sintaxe}

Duas funções bastam para conversar com quem usa o programa:

- `input("mensagem")` mostra a mensagem, espera a pessoa digitar e pressionar <kbd>Enter</kbd> e devolve **um texto**;
- `print(...)` mostra valores na tela.

Cada uma tem um capítulo próprio adiante: [input()](13-input.html) e [print()](14-print.html).

## Exemplo básico {#exemplo-basico}

```python arquivo="retangulo.py" entrada="5|3"
# Entrada
base = float(input("Base em metros: "))
altura = float(input("Altura em metros: "))

# Processamento
area = base * altura

# Saída
print("Área:", area, "m²")
```

```saida
Base em metros: 5
Altura em metros: 3
Área: 15.0 m²
```

**Análise.**

- `input` devolve texto. Para calcular, é preciso converter, e `float(...)` transforma o texto `"5"` no número `5.0`.
- Os nomes `base`, `altura` e `area` guardam os valores para uso posterior.
- Nos quadros de saída desta documentação aparecem também os valores digitados, como você os veria no terminal.

## Exemplo prático: orçamento de pintura {#exemplo-pratico}

**Pedido:** "Quero saber quantas latas de tinta comprar e quanto vou gastar. Uma lata cobre 40 m² e custa R$ 189,90."

Antes do código, responda às três perguntas:

| Pergunta | Resposta |
|---|---|
| O que entra? | Largura e altura da parede e número de demãos |
| O que sai? | Quantidade de latas e custo total |
| Qual é a regra? | Área × demãos ÷ 40, arredondado para cima, porque não se compra meia lata |

```python arquivo="pintura.py" entrada="12|3|2"
import math

RENDIMENTO_POR_LATA = 40      # m² por lata
PRECO_DA_LATA = 189.90

# Entrada
largura = float(input("Largura da parede (m): "))
altura = float(input("Altura da parede (m): "))
demaos = int(input("Número de demãos: "))

# Processamento
area_total = largura * altura * demaos
latas = math.ceil(area_total / RENDIMENTO_POR_LATA)
custo = latas * PRECO_DA_LATA

# Saída
print()
print("Área a pintar:", area_total, "m²")
print("Latas:", latas)
print(f"Custo: R$ {custo:.2f}")
```

```saida
Largura da parede (m): 12
Altura da parede (m): 3
Número de demãos: 2

Área a pintar: 72.0 m²
Latas: 2
Custo: R$ 379.80
```

**Análise.**

- `math.ceil` arredonda para cima: 72 ÷ 40 é 1,8, e o resultado é 2. Um arredondamento comum daria o mesmo aqui, mas falharia com 1,2 lata, que também exige comprar 2.
- Os valores fixos têm nome e ficam no topo. Quando o preço mudar, há um único lugar para alterar.
- `f"...{custo:.2f}"` mostra o número com duas casas decimais. O recurso é explicado em [Formatação de strings](15-f-strings.html).

## Alternativa: tudo em uma linha {#alternativa}

```python entrada="5|3"
print("Área:", float(input("Base: ")) * float(input("Altura: ")), "m²")
```

```saida
Base: 5
Altura: 3
Área: 15.0 m²
```

O resultado é igual, mas nada tem nome, não há como conferir um valor intermediário e qualquer alteração exige reler a linha inteira. Código curto não é o mesmo que código simples.

## Erros comuns {#erros-comuns}

**Calcular antes de ler.** Uma variável só existe depois da linha que a cria. A ordem entrada, processamento e saída evita esse erro naturalmente.

**Esquecer a conversão.** Sem `int` ou `float`, o valor lido é texto:

```python entrada="5" erro="TypeError"
lado = input("Lado: ")
print(lado * lado)
```

A mensagem é `TypeError: can't multiply sequence by non-int of type 'str'`. O Python está dizendo que não sabe multiplicar texto por texto.

**Pedir dados sem dizer o formato.** "Digite o valor:" deixa dúvidas. "Altura em metros (ex.: 1.75):" não deixa.

## Boas práticas {#boas-praticas}

- Preencha a tabela "o que entra, o que sai, qual é a regra" antes de programar.
- Leia todas as entradas no início, sempre que possível.
- Dê nome a cada resultado intermediário relevante.
- Durante o desenvolvimento, troque os `input` por valores fixos (`largura = 12`). Você testa mais rápido e recoloca a leitura no final.

## Exercícios {#exercicios}

:::exercicio basico Planeje antes
Sem escrever código, preencha a tabela "entra, sai, regra" para: (1) converter temperatura de Celsius para Fahrenheit; (2) descobrir quanto falta para uma meta de economia.

:::solucao
| Problema | Entra | Sai | Regra |
|---|---|---|---|
| Temperatura | graus Celsius | graus Fahrenheit | C × 9 ÷ 5 + 32 |
| Meta | valor da meta e valor guardado | valor que falta | meta − guardado |

No segundo caso, surge uma pergunta: o que mostrar se a pessoa já passou da meta? A subtração daria um número negativo. Perceber isso no planejamento é mais barato do que depois.
:::
:::

:::exercicio basico Conversor de temperatura
Implemente o primeiro problema do exercício anterior. Para `25`, a saída deve ser `77.0 °F`.

:::solucao
```python entrada="25"
celsius = float(input("Temperatura em °C: "))

fahrenheit = celsius * 9 / 5 + 32

print(fahrenheit, "°F")
```

```saida
Temperatura em °C: 25
77.0 °F
```
:::
:::

:::exercicio intermediario Consumo de combustível
Leia a distância percorrida, os litros abastecidos e o preço do litro. Mostre o consumo médio (km por litro) e o custo por quilômetro. Teste com 450 km, 36 litros e R$ 6,00.

:::solucao
```python entrada="450|36|6"
distancia = float(input("Distância (km): "))
litros = float(input("Litros abastecidos: "))
preco_litro = float(input("Preço do litro (R$): "))

consumo_medio = distancia / litros
custo_por_km = litros * preco_litro / distancia

print("Consumo:", consumo_medio, "km/l")
print("Custo por km: R$", custo_por_km)
```

```saida
Distância (km): 450
Litros abastecidos: 36
Preço do litro (R$): 6
Consumo: 12.5 km/l
Custo por km: R$ 0.48
```

Se a pessoa digitar `0` litros ou `0` km, ocorre `ZeroDivisionError`. O tratamento é tema de [Validação de entradas](23-validacao.html).
:::
:::

## Conteúdos relacionados {#relacionados}

- [Variáveis](02-variaveis.html): como os valores são guardados
- [Entrada de dados com input()](13-input.html) e [Saída de dados com print()](14-print.html)
- Documentação oficial: [entrada e saída](https://docs.python.org/pt-br/3/tutorial/inputoutput.html)

=== modulos/02-fundamentos/02-variaveis.html | Variáveis | Nomes que se referem a valores. Entender essa frase ao pé da letra evita muita confusão mais adiante.
## O que é {#o-que-e}

Uma **variável** é um **nome** que se refere a um **valor** guardado na memória. Ela é criada na primeira vez que recebe um valor, com o sinal `=`.

```python
cidade = "Salvador"
populacao = 2_400_000
print(cidade, populacao)
```

```saida
Salvador 2400000
```

O sublinhado em `2_400_000` só facilita a leitura. O Python o ignora.

## Por que existe {#por-que-existe}

Sem variáveis, todo valor teria de ser repetido onde fosse usado. Dar um nome resolve três problemas:

1. **Reaproveitar** um valor sem calculá-lo de novo.
2. **Alterar** em um lugar só.
3. **Explicar** o que o número significa. `0.08` não diz nada. `percentual_fgts` diz.

## Como funciona {#como-funciona}

Leia `=` como **"passa a se referir a"**, e não como "é igual a". A linha é executada da direita para a esquerda:

1. O lado direito é calculado e resulta em um valor.
2. O nome do lado esquerdo passa a se referir a esse valor.

<figure class="diagrama"><svg viewBox="0 0 700 245" role="img" aria-label="Nomes apontam para valores: antes e depois de uma nova atribuição">
<text class="forte" x="10" y="22">Depois de: preco = 50 e valor = preco</text><text class="forte" x="380" y="22">Depois de: preco = 80</text>
<rect class="d-azul" x="10" y="50" width="100" height="42" rx="6"/><text class="meio mono" x="60" y="76">preco</text><rect class="d-azul" x="10" y="130" width="100" height="42" rx="6"/><text class="meio mono" x="60" y="156">valor</text>
<rect class="d-caixa" x="210" y="90" width="90" height="42" rx="21"/><text class="meio mono" x="255" y="116">50</text><path class="d-seta" d="M110 71L208 103"/><path class="d-seta" d="M110 151L208 120"/>
<path class="d-guia" d="M345 40V190"/>
<rect class="d-azul" x="380" y="50" width="100" height="42" rx="6"/><text class="meio mono" x="430" y="76">preco</text><rect class="d-azul" x="380" y="130" width="100" height="42" rx="6"/><text class="meio mono" x="430" y="156">valor</text>
<rect class="d-aqui" x="580" y="50" width="90" height="42" rx="21"/><text class="meio mono" x="625" y="76">80</text><rect class="d-caixa" x="580" y="130" width="90" height="42" rx="21"/><text class="meio mono" x="625" y="156">50</text><path class="d-seta" d="M480 71H577"/><path class="d-seta" d="M480 151H577"/>
<text class="meio peq" x="350" y="225">Só o nome que recebeu a nova atribuição mudou de alvo. O valor 50 continua o mesmo.</text>
</svg><figcaption>A atribuição liga um nome a um valor. Ela não altera o valor antigo nem os outros nomes ligados a ele.</figcaption></figure>

:::analogia Comparação: etiquetas, e não caixas
É comum ouvir que a variável é uma caixa em que se guarda um valor. Em Python, a imagem mais fiel é a de uma **etiqueta** amarrada ao valor. Um mesmo objeto pode ter duas etiquetas, e uma etiqueta pode ser retirada de um objeto e amarrada em outro. Com números e textos as duas imagens dão o mesmo resultado. Com listas, [no módulo 3](/modulos/03-estruturas-de-dados/15-referencias.html), só a das etiquetas explica o que acontece.
:::

Acompanhe a execução:

:::rastreador

```python
preco = 50
valor = preco
preco = 80
print(preco, valor)
```

```passos
O nome preco passa a se referir a 50.
O lado direito é avaliado: preco vale 50. O nome valor passa a se referir ao mesmo 50.
preco passa a se referir a 80. O nome valor não é afetado.
São exibidos os valores atuais de cada nome.
```

:::

## Sintaxe {#sintaxe}

```texto
nome = expressão
```

A **expressão** pode ser um valor (`10`), outra variável (`preco`), um cálculo (`preco * 2`) ou o resultado de uma função (`input("Nome: ")`).

### Regras para nomes {#regras}

| Regra | Válido | Inválido |
|---|---|---|
| Letras, números e sublinhado | `nota_1` | `nota-1`, `nota 1` |
| Não começa com número | `turma2` | `2turma` |
| Não pode ser palavra reservada | `classe` | `class`, `if`, `for` |
| Diferencia maiúsculas | `total` e `Total` são nomes distintos | |

As convenções para escolher *bons* nomes estão no [próximo capítulo](03-constantes-e-nomes.html).

## Usar o próprio valor para calcular o novo {#atualizar}

```python
saldo = 100
saldo = saldo + 50
saldo = saldo - 30
print(saldo)
```

```saida
120
```

Na matemática, `saldo = saldo + 50` seria impossível. Aqui não há contradição: primeiro calcula-se o lado direito com o valor atual (100 + 50) e só depois o nome recebe o resultado. Há uma forma abreviada, `saldo += 50`, estudada em [Operadores aritméticos](10-operadores-aritmeticos.html#atribuicao).

## Atribuições múltiplas {#multiplas}

```python
largura, altura = 1920, 1080
print(largura, altura)

a = 1
b = 2
a, b = b, a          # troca os valores
print(a, b)
```

```saida
1920 1080
2 1
```

Na troca, o lado direito inteiro é avaliado antes de qualquer atribuição. Por isso nenhum valor se perde. Em linguagens sem esse recurso, usa-se uma terceira variável:

```python
a = 1
b = 2

temporaria = a
a = b
b = temporaria
print(a, b)
```

```saida
2 1
```

Vale entender as duas formas. A segunda mostra o raciocínio, e a primeira é a usada em Python.

## O tipo pertence ao valor {#tipo}

Você não declara o tipo da variável. O mesmo nome pode se referir a valores de tipos diferentes ao longo do programa:

```python
codigo = 105
print(type(codigo))
codigo = "A-105"
print(type(codigo))
```

```saida
<class 'int'>
<class 'str'>
```

É permitido, mas raramente é boa ideia. Quem lê espera que `codigo` seja sempre a mesma coisa.

## Exemplo prático: fechamento de caixa {#exemplo-pratico}

```python arquivo="caixa.py"
saldo_inicial = 200.00
vendas_dinheiro = 1350.50
vendas_cartao = 2890.00
retirada = 400.00
valor_contado = 1148.50

vendas_total = vendas_dinheiro + vendas_cartao
saldo_esperado = saldo_inicial + vendas_dinheiro - retirada
diferenca = valor_contado - saldo_esperado

print("Total vendido:", vendas_total)
print("Esperado na gaveta:", saldo_esperado)
print("Diferença:", diferenca)
```

```saida
Total vendido: 4240.5
Esperado na gaveta: 1150.5
Diferença: -2.0
```

**Análise.** Cada etapa tem um nome, então a conta pode ser conferida por alguém que não programa. As vendas no cartão entram no total vendido, mas não no dinheiro da gaveta. Essa regra de negócio fica visível na linha de `saldo_esperado`. A diferença negativa indica falta de R$ 2,00.

## Erros comuns {#erros-comuns}

**Usar antes de criar, ou digitar o nome de outra forma.**

```python erro="NameError"
total_vendas = 100
print(total_venda)
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 2, in <module>
    print(total_venda)
          ^^^^^^^^^^^
NameError: name 'total_venda' is not defined. Did you mean: 'total_vendas'?
```

**Inverter os lados.** `10 = idade` gera `SyntaxError`. O nome fica sempre à esquerda.

**Achar que variáveis continuam ligadas por uma fórmula.** Depois de `total = preco * 2`, mudar `preco` não atualiza `total`. É preciso executar o cálculo de novo.

**Usar o nome de uma função embutida.** Esta é traiçoeira, porque a linha errada não gera erro:

```python erro="TypeError"
print = "relatório"
print("Olá")
```

A segunda linha falha com `TypeError: 'str' object is not callable`, pois `print` deixou de ser a função. O mesmo acontece com `input`, `sum`, `max`, `list` e `str`. Se ocorrer no modo interativo, `del print` desfaz.

## Boas práticas {#boas-praticas}

- Crie a variável perto do ponto em que será usada.
- Mantenha um significado e um tipo por nome.
- Prefira criar um nome novo a reaproveitar um antigo: `preco_com_desconto` em vez de sobrescrever `preco`.

## Exercícios {#exercicios}

:::exercicio basico Preveja os valores
Quais são os valores de `x`, `y` e `z` no final?

```python
x = 4
y = x * 2
x = y + 1
z = x
x = 0
```

:::solucao
`x` vale `0`, `y` vale `8` e `z` vale `9`.

Passo a passo: `y` é 4 × 2 = 8. `x` passa a ser 8 + 1 = 9. `z` se refere ao mesmo 9. A última linha muda somente `x`.
:::
:::

:::exercicio basico Nomes válidos
Quais nomes são aceitos pelo Python? `media_final`, `3lugar`, `lugar3`, `valor total`, `_interno`, `class`, `Class`, `e-mail`.

:::solucao
Aceitos: `media_final`, `lugar3`, `_interno` e `Class`.

Recusados: `3lugar` começa com número, `valor total` tem espaço, `class` é palavra reservada e `e-mail` seria interpretado como `e` menos `mail`.

`Class` é aceito porque maiúsculas e minúsculas são diferentes, mas não é um bom nome: confunde quem lê.
:::
:::

:::exercicio intermediario Rotação de turnos
As variáveis `manha`, `tarde` e `noite` guardam os nomes de três pessoas. Faça a rotação: quem está de manhã vai para a tarde, quem está à tarde vai para a noite e quem está à noite vai para a manhã. Resolva de duas formas, com e sem atribuição múltipla.

:::solucao
```python
manha, tarde, noite = "Ana", "Bruno", "Carla"
tarde, noite, manha = manha, tarde, noite
print(manha, tarde, noite)

manha, tarde, noite = "Ana", "Bruno", "Carla"
guardada = noite
noite = tarde
tarde = manha
manha = guardada
print(manha, tarde, noite)
```

```saida
Carla Ana Bruno
Carla Ana Bruno
```

Na segunda forma a ordem é essencial. Se a primeira linha fosse `tarde = manha`, o nome de Bruno se perderia antes de ser copiado para `noite`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Constantes e convenções de nomes](03-constantes-e-nomes.html)
- [Tipos de dados: visão geral](04-tipos-de-dados.html)
- Documentação oficial: [atribuição na referência da linguagem](https://docs.python.org/pt-br/3/reference/simple_stmts.html#assignment-statements) e [nomes](https://docs.python.org/pt-br/3/reference/lexical_analysis.html#identifiers)

=== modulos/02-fundamentos/03-constantes-e-nomes.html | Constantes e convenções de nomes | Escolher bons nomes é a forma mais barata de documentar um programa. Este capítulo mostra como fazer isso no padrão do Python.
## O que é uma constante {#o-que-e}

Uma **constante** é um valor que não deve mudar durante a execução: o número de dias da semana, uma taxa definida em contrato, um limite do sistema. Em Python ela é escrita em maiúsculas, com palavras separadas por sublinhado:

```python
DIAS_POR_SEMANA = 7
TAXA_ENTREGA = 12.90
TENTATIVAS_MAXIMAS = 3
print(DIAS_POR_SEMANA, TAXA_ENTREGA, TENTATIVAS_MAXIMAS)
```

```saida
7 12.9 3
```

## Por que existe {#por-que-existe}

O valor escrito diretamente no meio do código é chamado de **número mágico**: ninguém sabe de onde veio. Compare:

```python
horas = 180

# Com números mágicos
print(horas * 25.5 * 0.89)

# Com constantes
VALOR_HORA = 25.5
FATOR_LIQUIDO = 0.89          # 100% menos 11% de descontos
print(horas * VALOR_HORA * FATOR_LIQUIDO)
```

```saida
4085.1
4085.1
```

As constantes também evitam um defeito comum. Se a taxa aparece em oito lugares e você altera sete, o programa passa a calcular de duas formas diferentes, sem nenhum aviso.

## Como funciona: é uma convenção {#convencao}

Python **não impede** que uma constante seja alterada. O nome em maiúsculas é um acordo entre programadores: "não mude isto".

```python
PI = 3.14159
PI = 3                        # o Python aceita
print(PI)
```

```saida
3
```

Outras linguagens têm palavras como `const`. Em Python, a proteção vem das pessoas e das ferramentas: um editor com análise de tipos pode avisar sobre a reatribuição se você escrever a anotação `Final`, vista no módulo 9.

## Convenções da PEP 8 {#pep8}

| O que nomear | Convenção | Exemplo |
|---|---|---|
| Variáveis e funções | minúsculas com sublinhado (*snake_case*) | `preco_total`, `calcular_media` |
| Constantes | maiúsculas com sublinhado | `LIMITE_DE_CREDITO` |
| Classes ([módulo 5](/modulos/05-poo/03-classes-e-objetos.html)) | iniciais maiúsculas, sem separador | `ContaCorrente` |
| Arquivos e módulos | minúsculas, com sublinhado se ajudar | `controle_estoque.py` |

Outras linguagens usam `precoTotal` (*camelCase*). Funciona em Python, mas foge do padrão que todos esperam encontrar.

## Como escolher um bom nome {#bons-nomes}

| Evite | Prefira | Motivo |
|---|---|---|
| `x`, `aux`, `dados2` | `idade`, `saldo_anterior`, `clientes_ativos` | O nome deve dizer o que é |
| `qtdPrdVnd` | `produtos_vendidos` | Abreviações economizam segundos e custam minutos |
| `lista_de_nomes_dos_clientes_cadastrados` | `nomes_clientes` | Longo demais também atrapalha |
| `tempo` | `tempo_segundos` | A unidade evita erros de cálculo |
| `flag` | `pagamento_confirmado` | Um booleano deve soar como uma afirmação |
| `nao_encontrado = False` | `encontrado = True` | Negações duplas confundem |

Nomes curtos são aceitáveis em trechos pequenos e contextos tradicionais: `i` em uma repetição numérica, `x` e `y` em coordenadas.

### Português ou inglês? {#idioma}

Projetos profissionais costumam ser escritos em inglês, porque equipes e bibliotecas usam esse idioma. Esta documentação usa português para que o vocabulário não seja mais um obstáculo. Em um projeto real, siga o padrão do time e não misture idiomas no mesmo código.

### Acentos {#acentos}

Python aceita `preço` e `número` como nomes. Mesmo assim, evite: ferramentas antigas podem falhar, e quem usa outro teclado terá dificuldade para digitar. Em **textos** entre aspas, use acentos normalmente.

## Palavras reservadas {#palavras-reservadas}

Alguns nomes pertencem à linguagem e não podem ser usados. Você pode consultá-los:

```python
import keyword

print(keyword.iskeyword("class"))
print(keyword.iskeyword("classe"))
print(len(keyword.kwlist), "palavras reservadas")
print(keyword.kwlist[:8])
```

```saida
True
False
35 palavras reservadas
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await']
```

Quando o nome natural é reservado, a convenção é acrescentar um sublinhado ao final: `class_`, `from_`.

## Exemplo prático: antes e depois {#exemplo-pratico}

As duas versões calculam a mesma coisa. Tente entender a primeira antes de ler a segunda.

```python
a = 3200
b = 2
c = a * 0.1
d = b * 189.59
e = a - c + d
print(e)
```

```saida
3259.18
```

```python
PERCENTUAL_PLANO_SAUDE = 0.10
AUXILIO_POR_DEPENDENTE = 189.59

salario_bruto = 3200
dependentes = 2

desconto_plano = salario_bruto * PERCENTUAL_PLANO_SAUDE
auxilio_total = dependentes * AUXILIO_POR_DEPENDENTE
valor_a_receber = salario_bruto - desconto_plano + auxilio_total

print(valor_a_receber)
```

```saida
3259.18
```

**Análise.** Nenhuma conta mudou. A segunda versão dispensa comentários, separa o que é regra (constantes) do que é dado (variáveis) e permite conferir cada parcela. Se alguém perguntar por que o resultado foi R$ 3.259,18, a resposta está escrita.

## Erros comuns {#erros-comuns}

- **Constante para tudo.** `UM = 1` não ajuda. Nomeie o *significado*, e não o valor: `PRIMEIRA_PAGINA = 1`.
- **Nome que mente.** Se `total_com_desconto` guarda o valor sem desconto, quem lê vai errar com confiança. Mudou o conteúdo, mude o nome.
- **Nomes quase iguais.** `valor`, `valor1` e `valores` no mesmo trecho são um convite à troca.
- **Confundir `l`, `O` e `I`.** Em algumas fontes são idênticos a 1 e 0. A PEP 8 pede para evitá-los como nomes de uma letra.

## Boas práticas {#boas-praticas}

- Coloque as constantes no topo do arquivo, depois das importações.
- Para renomear, use <kbd>F2</kbd> no VS Code. Ele altera todas as ocorrências corretamente.
- Leia o código em voz alta. Se a frase não faz sentido, o nome provavelmente pode melhorar.

## Exercícios {#exercicios}

:::exercicio basico Corrija os nomes
Reescreva os nomes seguindo a PEP 8: `NomeCliente` (variável), `taxa_juros` (constante), `VALORtotal` (variável), `relatorio-mensal.py` (arquivo).

:::solucao
- `nome_cliente`
- `TAXA_JUROS`
- `valor_total`
- `relatorio_mensal.py`. O hífen é aceito pelo sistema operacional, mas impede que o arquivo seja importado por outro programa Python.
:::
:::

:::exercicio intermediario Elimine os números mágicos
Reescreva com constantes e bons nomes. O programa calcula o preço de uma corrida por aplicativo.

```python
k = 8.5
m = 20
v = 5 + k * 1.8 + m * 0.3
print(v)
```

```saida
26.3
```

:::solucao
```python
TARIFA_BASE = 5
PRECO_POR_KM = 1.8
PRECO_POR_MINUTO = 0.3

distancia_km = 8.5
duracao_minutos = 20

preco_corrida = (
    TARIFA_BASE
    + distancia_km * PRECO_POR_KM
    + duracao_minutos * PRECO_POR_MINUTO
)
print(preco_corrida)
```

```saida
26.3
```

Deduzir que `1.8` é preço por quilômetro e `0.3` é preço por minuto exigiu algum esforço. É esse esforço que os nomes poupam ao próximo leitor.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Variáveis](02-variaveis.html)
- [Comentários](/modulos/01-introducao/11-comentarios.html#nomes): bons nomes reduzem a necessidade deles
- Documentação oficial: [PEP 8, convenções de nomes](https://peps.python.org/pep-0008/#naming-conventions) e [módulo `keyword`](https://docs.python.org/pt-br/3/library/keyword.html)

=== modulos/02-fundamentos/04-tipos-de-dados.html | Tipos de dados: visão geral | O tipo define o que um valor representa e o que se pode fazer com ele. Um panorama antes de estudar cada tipo a fundo.
## O que é {#o-que-e}

Todo valor em Python tem um **tipo**. O tipo determina duas coisas: **que informação** o valor representa e **quais operações** são possíveis.

```repl
>>> type(42)
<class 'int'>
>>> type(3.14)
<class 'float'>
>>> type("42")
<class 'str'>
>>> type(True)
<class 'bool'>
```

`42` e `"42"` parecem iguais na tela, mas são valores diferentes. O primeiro é uma quantidade. O segundo é um texto formado por dois caracteres.

## Por que existe {#por-que-existe}

Na memória só há números binários. É o tipo que diz como interpretá-los e que impede operações sem sentido. Somar dois preços faz sentido. Somar um preço com um nome, não. O mesmo operador também pode ter significados diferentes conforme o tipo:

```repl
>>> 3 + 4
7
>>> "3" + "4"
'34'
>>> 3 * 4
12
>>> "3" * 4
'3333'
```

## Os tipos básicos {#tipos-basicos}

| Tipo | Representa | Exemplos | Capítulo |
|---|---|---|---|
| `int` | Números inteiros | `0`, `-15`, `1_000_000` | [Inteiros](05-inteiros.html) |
| `float` | Números com parte decimal | `3.14`, `-0.5`, `2.0` | [Decimais](06-decimais.html) |
| `str` | Texto | `"Olá"`, `""`, `"123"` | [Strings](07-strings.html) |
| `bool` | Verdadeiro ou falso | `True`, `False` | [Booleanos](08-booleanos.html) |
| `NoneType` | Ausência de valor | `None` | Abaixo |

As coleções (`list`, `tuple`, `set`, `dict`) agrupam vários valores e são o assunto do [módulo 3](/modulos/03-estruturas-de-dados/01-visao-geral.html). Uma delas aparece antes, em exemplos deste módulo: a **lista**, escrita entre colchetes, como `[8, 5, 9]`. O capítulo de repetição traz [o mínimo sobre listas](19-for-e-range.html#minimo-listas).

### None {#none}

`None` representa "não há valor". É diferente de zero e de texto vazio, que *são* valores:

| Situação | Valor adequado |
|---|---|
| O cliente tem saldo zero | `0` |
| O cliente deixou a observação em branco | `""` |
| Ainda não sabemos o telefone do cliente | `None` |

Para testar, use `is`:

```python
telefone = None
if telefone is None:
    print("Telefone não informado")
```

```saida
Telefone não informado
```

## Como escolher o tipo {#como-escolher}

A pergunta certa não é "parece número?", e sim **"vou fazer contas com isto?"**.

<figure class="diagrama"><svg viewBox="0 0 700 300" role="img" aria-label="Árvore de decisão para escolher entre bool, int, float e str">
<path class="d-azul" d="M170 10L300 55L170 100L40 55Z"/><text class="meio" x="170" y="51">só há duas</text><text class="meio" x="170" y="68">respostas possíveis?</text>
<path class="d-seta" d="M300 55H427"/><text class="peq" x="345" y="47">sim</text><rect class="d-verde" x="430" y="34" width="250" height="42" rx="6"/><text class="meio" x="555" y="60">bool: ativo, pago, maior de idade</text>
<path class="d-seta" d="M170 100V127"/><text class="peq" x="178" y="118">não</text>
<path class="d-azul" d="M170 130L300 170L170 210L40 170Z"/><text class="meio" x="170" y="175">vou fazer contas?</text>
<path class="d-seta" d="M300 170H337"/><text class="peq" x="306" y="162">sim</text><path class="d-azul" d="M425 130L510 170L425 210L340 170Z"/><text class="meio" x="425" y="166">pode ter</text><text class="meio" x="425" y="183">fração?</text>
<path class="d-seta" d="M510 170H547"/><text class="peq" x="516" y="162">sim</text><rect class="d-verde" x="550" y="149" width="130" height="42" rx="6"/><text class="meio" x="615" y="175">float</text>
<path class="d-seta" d="M425 210V247"/><text class="peq" x="433" y="230">não</text><rect class="d-verde" x="360" y="250" width="130" height="42" rx="6"/><text class="meio" x="425" y="276">int</text>
<path class="d-seta" d="M170 210V247"/><text class="peq" x="178" y="230">não</text><rect class="d-verde" x="70" y="250" width="200" height="42" rx="6"/><text class="meio" x="170" y="276">str: nome, CEP, telefone</text>
</svg><figcaption>Três perguntas resolvem a maior parte dos casos.</figcaption></figure>

CPF, CEP, telefone e número de matrícula são **textos**. Ninguém soma dois CEPs, e guardar como número traz um problema concreto:

```python
cep_como_numero = 1310100
cep_como_texto = "01310100"
print(cep_como_numero, "tem", len(str(cep_como_numero)), "dígitos")
print(cep_como_texto, "tem", len(cep_como_texto), "dígitos")
```

```saida
1310100 tem 7 dígitos
01310100 tem 8 dígitos
```

O zero à esquerda não existe em um número. Quem recebe `1310100` não tem como saber que um dígito se perdeu.

:::nota E dinheiro?
`float` serve para estudar e para muitos cálculos, mas tem pequenas imprecisões que importam em sistemas financeiros. As alternativas estão em [Números decimais](06-decimais.html#dinheiro).
:::

## Verificar o tipo {#verificar}

```python
valor = 19.90
print(type(valor))
print(isinstance(valor, float))
print(isinstance(valor, (int, float)))
```

```saida
<class 'float'>
True
True
```

- `type(valor)` informa o tipo. É útil para investigar.
- `isinstance(valor, tipo)` responde se o valor é daquele tipo. É a forma indicada dentro de condições, e aceita vários tipos entre parênteses.

## Exemplo prático: ficha de um produto {#exemplo-pratico}

```python arquivo="produto.py"
codigo_barras = "0789123456784"   # str: começa com zero, não se calcula
descricao = "Café torrado 500 g"  # str
quantidade = 48                   # int: não existe meio pacote
preco = 18.75                     # float: tem centavos
ativo = True                      # bool: vendido ou não
fornecedor = None                 # ainda não definido

valor_em_estoque = quantidade * preco

print(descricao, "-", codigo_barras)
print("Em estoque: R$", valor_em_estoque)
print("À venda:", ativo)
print("Fornecedor:", fornecedor)
```

```saida
Café torrado 500 g - 0789123456784
Em estoque: R$ 900.0
À venda: True
Fornecedor: None
```

**Análise.** O tipo de cada campo foi uma decisão sobre o significado do dado. Ao multiplicar `int` por `float`, o resultado é `float`, e por isso aparece `900.0`.

## Erros comuns {#erros-comuns}

- **Pôr aspas em número.** `idade = "30"` cria um texto. `idade + 1` falhará.
- **Usar vírgula decimal.** `preco = 18,75` não é um erro de sintaxe: cria uma tupla com dois números, `(18, 75)`. O defeito aparece só mais tarde.

```repl
>>> preco = 18,75
>>> preco
(18, 75)
>>> type(preco)
<class 'tuple'>
```

- **Confundir `None` com `"None"`.** O segundo é um texto de quatro letras.

## Boas práticas {#boas-praticas}

- Decida o tipo pelo uso, e não pela aparência.
- Converta os dados assim que chegam ao programa e trabalhe com o tipo certo dali em diante.
- Quando um resultado parecer estranho, o primeiro teste é `print(type(valor))`.

## Exercícios {#exercicios}

:::exercicio basico Escolha o tipo
Indique o tipo mais adequado: (1) número de filhos; (2) altura em metros; (3) placa de carro; (4) número da casa; (5) se o e-mail foi confirmado; (6) data de cancelamento de um contrato ainda ativo.

:::solucao
1. `int`
2. `float`
3. `str`
4. `str`: existem "12A" e "s/n", e não se faz conta com o número da casa.
5. `bool`
6. `None` enquanto não houver cancelamento. Depois, um valor de data ([módulo 6](/modulos/06-strings-datas-arquivos/04-date-time-datetime.html)).
:::
:::

:::exercicio intermediario Preveja o resultado
O que mostra cada linha? Uma delas gera erro.

1. `print("5" * 3)`
2. `print(5 * 3)`
3. `print("5" + "3")`
4. `print("5" + 3)`
5. `print(5 + 3.0)`

:::solucao
1. `555`: texto repetido três vezes.
2. `15`
3. `53`: textos unidos.
4. **Erro**: `TypeError: can only concatenate str (not "int") to str`.
5. `8.0`: misturar `int` e `float` resulta em `float`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Conversão de tipos](09-conversao-de-tipos.html)
- [O que é Python](/modulos/01-introducao/09-o-que-e-python.html#tipagem): tipagem dinâmica e forte
- Documentação oficial: [tipos embutidos](https://docs.python.org/pt-br/3/library/stdtypes.html) e [`isinstance`](https://docs.python.org/pt-br/3/library/functions.html#isinstance)

=== modulos/02-fundamentos/05-inteiros.html | Números inteiros (int) | Contagens, quantidades e posições: valores exatos, sem limite de tamanho, e as operações que só fazem sentido com eles.
## O que é {#o-que-e}

O tipo `int` representa números **sem parte fracionária**: positivos, negativos e zero.

```python
alunos = 32
temperatura = -4
populacao_brasil = 212_000_000
print(alunos, temperatura, populacao_brasil)
```

```saida
32 -4 212000000
```

## Quando usar {#quando-usar}

Use `int` para o que se **conta**: itens, pessoas, tentativas, páginas, posições. Se faz sentido dizer "dois e meio", o tipo é outro.

Inteiros são **exatos**. Uma soma de inteiros nunca acumula erro de arredondamento, ao contrário do que ocorre com `float`. Por isso alguns sistemas guardam dinheiro em centavos: R$ 19,90 vira `1990`.

## Como funciona: sem limite de tamanho {#tamanho}

Em muitas linguagens um inteiro ocupa um espaço fixo e "estoura" ao passar do limite. Em Python ele cresce conforme a necessidade:

```python
print(2 ** 64)
print(2 ** 200)
```

```saida
18446744073709551616
1606938044258990275541962092341162602522202993782792835301376
```

O custo é proporcional ao tamanho: contas com números de milhares de dígitos são mais lentas. No uso comum, isso não é perceptível.

## Escrever inteiros {#escrever}

| Forma | Exemplo | Observação |
|---|---|---|
| Decimal | `1500` | |
| Com separador visual | `1_500_000` | O sublinhado é ignorado |
| Binário | `0b1010` | Vale 10 |
| Hexadecimal | `0xFF` | Vale 255; comum em cores e endereços |

Zeros à esquerda não são permitidos: `08` gera `SyntaxError`. E o ponto não separa milhares: `1.500` é o decimal um e meio.

## Divisão inteira e resto {#divisao-e-resto}

Dois operadores são especialmente úteis com inteiros:

- `//` devolve o **quociente**: quantas vezes o divisor cabe inteiro;
- `%` devolve o **resto**: o que sobra.

```repl
>>> 17 // 5
3
>>> 17 % 5
2
>>> divmod(17, 5)
(3, 2)
```

<figure class="diagrama"><svg viewBox="0 0 700 150" role="img" aria-label="Dezessete unidades divididas em três grupos de cinco, com resto dois">
<rect class="d-azul" x="10" y="20" width="180" height="60" rx="6"/><text class="meio" x="100" y="55">5</text><rect class="d-azul" x="200" y="20" width="180" height="60" rx="6"/><text class="meio" x="290" y="55">5</text><rect class="d-azul" x="390" y="20" width="180" height="60" rx="6"/><text class="meio" x="480" y="55">5</text><rect class="d-aqui" x="580" y="20" width="72" height="60" rx="6"/><text class="meio" x="616" y="55">2</text>
<path class="d-linha" d="M10 95V105H570V95"/><text class="meio mono" x="290" y="128">17 // 5 = 3 grupos inteiros</text><path class="d-linha" d="M580 95V105H652V95"/><text class="meio mono" x="612" y="128">17 % 5 = 2</text>
</svg><figcaption>Quociente e resto são as duas respostas da mesma divisão.</figcaption></figure>

### Para que serve o resto {#usos-do-resto}

| Necessidade | Expressão |
|---|---|
| Saber se `n` é par | `n % 2 == 0` |
| Saber se `n` é múltiplo de 5 | `n % 5 == 0` |
| Pegar o último dígito | `n % 10` |
| Remover o último dígito | `n // 10` |
| Dar a volta em um ciclo (relógio, dias da semana) | `(hora + 5) % 24` |

:::atencao Números negativos
`-7 // 2` resulta em `-4`, e não em `-3`. O `//` arredonda sempre **para baixo**, e o vizinho inferior de -3,5 é -4. Por consequência, `-7 % 2` é `1`. Outras linguagens, como C#, arredondam em direção ao zero.
:::

## Exemplo básico: converter segundos {#exemplo-basico}

:::rastreador

```python
total = 7384
horas = total // 3600
resto = total % 3600
minutos = resto // 60
segundos = resto % 60
print(horas, "h", minutos, "min", segundos, "s")
```

```passos
O tempo total, em segundos.
Uma hora tem 3600 segundos. Eles cabem 2 vezes em 7384.
Depois de separar as horas, sobram 184 segundos.
Nesses 184 segundos cabem 3 minutos inteiros.
O que sobra dos minutos são 4 segundos.
O resultado é apresentado.
```

:::

## Exemplo prático: embalagem de pedidos {#exemplo-pratico}

Uma fábrica envia garrafas em caixas de 12. O pedido pode não fechar caixas exatas.

```python arquivo="embalagem.py"
GARRAFAS_POR_CAIXA = 12

pedido = 100

caixas_cheias, avulsas = divmod(pedido, GARRAFAS_POR_CAIXA)

caixas_total = caixas_cheias
if avulsas > 0:
    caixas_total = caixas_total + 1

print("Caixas cheias:", caixas_cheias)
print("Garrafas na última caixa:", avulsas)
print("Total de caixas a despachar:", caixas_total)
```

```saida
Caixas cheias: 8
Garrafas na última caixa: 4
Total de caixas a despachar: 9
```

**Análise.** `divmod` devolve quociente e resto de uma vez, e a atribuição múltipla dá um nome a cada um. O `if` é necessário porque um pedido de 96 garrafas fecha 8 caixas exatas, sem uma nona. Teste com 96, 97 e 0.

## Funções úteis {#funcoes}

```repl
>>> abs(-15)
15
>>> max(4, 9, 2)
9
>>> min(4, 9, 2)
2
>>> pow(2, 10)
1024
>>> (255).bit_length()
8
```

O módulo `math` acrescenta outras, como o máximo divisor comum e o fatorial:

```python
import math

print(math.gcd(48, 36))
print(math.factorial(5))
print(math.isqrt(50))
```

```saida
12
120
7
```

`math.isqrt` devolve a parte inteira da raiz quadrada, sem passar por `float`.

## Erros comuns {#erros-comuns}

**Usar `/` quando se quer um inteiro.** A divisão comum sempre devolve `float`, mesmo exata:

```repl
>>> 10 / 5
2.0
>>> 10 // 5
2
```

A diferença importa quando o valor será usado como quantidade de repetições ou posição: `range(10 / 5)` gera `TypeError`.

**Dividir por zero.** `10 // 0` e `10 % 0` geram `ZeroDivisionError`.

**Escrever milhar com ponto.** `salario = 3.500` vale três e meio.

## Boas práticas {#boas-praticas}

- Use `1_000_000` em vez de `1000000`. Contar zeros é uma fonte de erros.
- Prefira `divmod` quando precisar do quociente e do resto juntos.
- Dê nome ao divisor: `total // SEGUNDOS_POR_HORA` explica mais que `total // 3600`.

## Exercícios {#exercicios}

:::exercicio basico O que o resto revela
Mostre o resto da divisão por 2 de cada um destes números: 10, 7, 0 e -7. O que o resto informa sobre o número?

:::solucao
```python
print(10 % 2)
print(7 % 2)
print(0 % 2)
print(-7 % 2)
```

```saida
0
1
0
1
```

Resto 0 indica um número par, e resto 1, um ímpar. Zero é par. Em Python o resto de um negativo dividido por 2 também é 0 ou 1, mas em algumas linguagens `-7 % 2` vale -1. No capítulo de [condicionais](16-condicionais.html#exercicios), essa conta vira uma decisão.
:::
:::

:::exercicio intermediario Horário futuro
São 22 horas. Que horas serão daqui a 50 horas? E quantos dias inteiros terão se passado? Resolva com `//` e `%`.

:::solucao
```python
HORAS_POR_DIA = 24
agora = 22
espera = 50

horario = (agora + espera) % HORAS_POR_DIA
viradas = (agora + espera) // HORAS_POR_DIA

print("Horário:", horario)
print("Viradas de dia:", viradas)
print("Dias inteiros de espera:", espera // HORAS_POR_DIA)
```

```saida
Horário: 0
Viradas de dia: 3
Dias inteiros de espera: 2
```

O enunciado permite duas leituras. Em 50 horas cabem **2** dias inteiros, mas o calendário vira **3** vezes, porque a contagem começou às 22h. Quando uma palavra admite duas interpretações, pergunte ou deixe explícito qual delas o programa usa.
:::
:::

:::exercicio desafiador Soma dos dígitos
Dado um número de três dígitos, mostre a soma deles usando apenas `//` e `%`. Para 482, o resultado é 14. Depois explique como faria para um número com qualquer quantidade de dígitos.

:::solucao
```python
numero = 482

unidade = numero % 10
dezena = numero // 10 % 10
centena = numero // 100

print(centena + dezena + unidade)
```

```saida
14
```

Para qualquer tamanho, repete-se o mesmo passo: somar o último dígito e removê-lo, até o número acabar. A repetição é feita com [`while`](18-while.html):

```python
numero = 90817
soma = 0
while numero > 0:
    soma = soma + numero % 10
    numero = numero // 10
print(soma)
```

```saida
25
```
:::
:::

## Conteúdos relacionados {#relacionados}

- [Números decimais (float)](06-decimais.html)
- [Operadores aritméticos e de atribuição](10-operadores-aritmeticos.html)
- Documentação oficial: [tipos numéricos](https://docs.python.org/pt-br/3/library/stdtypes.html#numeric-types-int-float-complex), [`divmod`](https://docs.python.org/pt-br/3/library/functions.html#divmod) e [módulo `math`](https://docs.python.org/pt-br/3/library/math.html)

=== modulos/02-fundamentos/06-decimais.html | Números decimais (float) | Medidas, médias e porcentagens. E por que 0.1 + 0.2 não dá exatamente 0.3, nem em Python nem em outras linguagens.
## O que é {#o-que-e}

O tipo `float` representa números com parte fracionária. O nome vem de **ponto flutuante**, a técnica usada para guardá-los na memória. Em Python, o separador decimal é o **ponto**.

```python
altura = 1.78
saldo = -250.75
distancia = 1.5e8         # notação científica: 1,5 x 10 elevado a 8
print(altura, saldo, distancia)
```

```saida
1.78 -250.75 150000000.0
```

## Quando usar {#quando-usar}

Use `float` para o que se **mede** ou resulta de divisão: peso, distância, temperatura, média, porcentagem. Para o que se conta, use [`int`](05-inteiros.html).

Uma operação com pelo menos um `float` resulta em `float`, e a divisão com `/` também, mesmo entre inteiros:

```repl
>>> 2 + 1.0
3.0
>>> 7 / 2
3.5
>>> 6 / 2
3.0
```

## Como funciona: a precisão é limitada {#precisao}

Abra o interpretador e teste:

```repl
>>> 0.1 + 0.2
0.30000000000000004
>>> 0.1 + 0.2 == 0.3
False
```

Não é um defeito do Python. O mesmo ocorre em JavaScript, C#, Java e C, porque todas usam o mesmo padrão (IEEE 754), implementado no processador.

A causa está na conversão para binário. Em base 10, ⅓ não tem representação finita: 0,333... nunca termina. Em base 2, quem não termina é 0,1. Como a memória é limitada (64 bits por número), guarda-se o valor mais próximo possível.

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="Os números representáveis são pontos em uma reta; 0,1 cai entre dois deles e é guardado no mais próximo">
<path class="d-linha" d="M30 100H670"/><path class="d-linha" d="M110 88V112M270 88V112M430 88V112M590 88V112"/>
<text class="meio peq" x="110" y="134">representável</text><text class="meio peq" x="270" y="134">representável</text><text class="meio peq" x="430" y="134">representável</text><text class="meio peq" x="590" y="134">representável</text>
<path class="d-seta" d="M375 48V96"/><text class="meio" x="375" y="38">0,1 exato</text><path class="d-seta" d="M380 78H424V86"/>
<circle class="d-aqui" cx="430" cy="100" r="8"/><text class="meio mono" x="500" y="72">valor guardado</text>
<text class="meio peq" x="350" y="172">Valor guardado para 0.1: 0,1000000000000000055511151231... (distâncias fora de escala)</text>
</svg><figcaption>Um float não é "quase um número qualquer". É exatamente o número representável mais próximo do que você escreveu.</figcaption></figure>

O erro é minúsculo, cerca de 15 a 17 dígitos significativos estão corretos, e para a maioria dos usos é irrelevante. Ele importa em três situações: **comparar** valores, **acumular** muitas operações e **lidar com dinheiro**.

:::analogia Comparação: a régua
Uma régua milimetrada não mostra 2,3417 cm. Você anota a marca mais próxima. Quem mede uma mesa nem percebe. Quem empilha mil peças medidas assim nota a diferença no total.
:::

## Comparar floats {#comparar}

Não use `==` com resultados de cálculos. Use `math.isclose`, que considera iguais valores muito próximos:

```python
import math

total = 0.1 + 0.2
print(total == 0.3)
print(math.isclose(total, 0.3))
```

```saida
False
True
```

Com `<` e `>` o cuidado é nos limites. Se a regra é "a partir de 0,3", um total de 0,29999999999999998 ficaria de fora.

## Arredondar {#arredondar}

| Necessidade | Recurso | Exemplo | Resultado |
|---|---|---|---|
| Arredondar um valor | `round(x, casas)` | `round(3.14159, 2)` | `3.14` |
| Sempre para baixo | `math.floor(x)` | `math.floor(3.9)` | `3` |
| Sempre para cima | `math.ceil(x)` | `math.ceil(3.1)` | `4` |
| Descartar a fração | `int(x)` | `int(3.9)` | `3` |
| Só exibir com 2 casas | f-string | `f"{2.5:.2f}"` | `2.50` |

:::atencao round e o meio exato
`round(2.5)` resulta em `2`, e `round(3.5)` em `4`. No empate, o Python arredonda para o **par** mais próximo. A regra, chamada de arredondamento bancário, evita que grandes somas fiquem sistematicamente maiores. Não é a regra ensinada na escola.
:::

**Arredondar e formatar são coisas diferentes.** `round` cria outro número. A f-string só muda a aparência e preserva o valor. Durante os cálculos, mantenha a precisão completa e arredonde apenas no final.

## Dinheiro {#dinheiro}

Veja o que acontece ao converter R$ 19,90 para centavos:

```repl
>>> 19.90 * 100
1989.9999999999998
>>> int(19.90 * 100)
1989
```

Um centavo desapareceu. Em um sistema com milhares de operações, isso vira diferença no fechamento. Há duas soluções profissionais.

**1. Trabalhar em centavos, com inteiros.** Toda a conta é exata, e a divisão por 100 acontece só na exibição:

```python
preco_centavos = 1990
total_centavos = preco_centavos * 3
print(f"R$ {total_centavos / 100:.2f}")
```

```saida
R$ 59.70
```

**2. Usar o tipo `Decimal`**, que guarda os dígitos decimais exatamente:

```python
from decimal import Decimal, ROUND_HALF_UP

preco = Decimal("19.90")
desconto = preco * Decimal("0.075")
print(desconto)
print(desconto.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
print(Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))
```

```saida
1.49250
1.49
True
```

`quantize` arredonda para o número de casas indicado e permite escolher a regra. Crie o `Decimal` sempre a partir de **texto**. `Decimal(0.1)` recebe o `float` já impreciso e herda o erro.

| Critério | `float` | Centavos em `int` | `Decimal` |
|---|---|---|---|
| Exatidão com dinheiro | Não | Sim | Sim |
| Velocidade | Maior | Maior | Menor |
| Porcentagens e divisões | Simples | Exige cuidado com o arredondamento | Simples, com regra explícita |
| Uso típico | Medidas, ciência, gráficos | Sistemas de pagamento | Sistemas financeiros e fiscais |

:::nota O que usamos nesta documentação
Os exemplos com preços usam `float` para manter o foco no assunto do capítulo. Em um sistema real que cobra pessoas, use centavos ou `Decimal`.
:::

## Exemplo prático: média ponderada {#exemplo-pratico}

```python arquivo="media.py"
prova = 7.3
trabalho = 9.0
participacao = 8.5

PESO_PROVA = 0.5
PESO_TRABALHO = 0.3
PESO_PARTICIPACAO = 0.2

media = (
    prova * PESO_PROVA
    + trabalho * PESO_TRABALHO
    + participacao * PESO_PARTICIPACAO
)

print("Valor calculado:", media)
print(f"Média final: {media:.1f}")
```

```saida
Valor calculado: 8.05
Média final: 8.1
```

**Análise.** Os pesos somam 1, então não é preciso dividir no final. O valor completo permanece em `media`, e o arredondamento só existe na exibição. Se a regra de aprovação for "média a partir de 7", a decisão deve usar o valor calculado ou o arredondado? É uma decisão de negócio, e precisa ser igual em todo o sistema.

## Valores especiais {#especiais}

`float("inf")` representa infinito, e `float("nan")` ("não é um número") o resultado de operações indefinidas. O `nan` tem uma propriedade curiosa: não é igual nem a si mesmo.

```repl
>>> nan = float("nan")
>>> nan == nan
False
>>> import math
>>> math.isnan(nan)
True
```

Isso importa porque `float(input())` aceita alguém digitar `nan` ou `inf`. A [validação de entradas](23-validacao.html) deve prever o caso.

## Erros comuns {#erros-comuns}

- **Vírgula decimal.** `1,78` cria uma tupla. `float("1,78")` gera `ValueError`.
- **Comparar com `==`.** `0.1 + 0.2 == 0.3` é `False`. Use `math.isclose`.
- **Arredondar no meio do cálculo.** Cada arredondamento perde informação, e as perdas se somam.
- **Usar `int()` para arredondar.** `int(2.99)` é `2`: a fração é descartada, e não arredondada.

## Boas práticas {#boas-praticas}

- Arredonde uma vez, no fim, e apenas o que será mostrado ou gravado.
- Registre em um comentário a regra de arredondamento exigida pelo negócio.
- Se dinheiro de verdade está envolvido, não use `float`.

## Exercícios {#exercicios}

:::exercicio basico Qual função?
Um elevador leva 8 pessoas. Quantas viagens são necessárias para 50 pessoas? Escolha entre `round`, `floor`, `ceil` e `int` e justifique.

:::solucao
```python
import math

print(50 / 8)
print(math.ceil(50 / 8))
```

```saida
6.25
7
```

`ceil`, porque as 2 pessoas que sobram precisam de mais uma viagem. `round`, `floor` e `int` dariam 6 e deixariam gente esperando.
:::
:::

:::exercicio intermediario Dez parcelas de dez centavos
Some 0.1 dez vezes, com o operador `+`, e compare com 1.0 usando `==`. Explique o resultado e corrija a comparação. Depois, experimente `0.1 * 10`.

:::solucao
```python
import math

soma = 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1 + 0.1

print(soma)
print(soma == 1.0)
print(math.isclose(soma, 1.0))
print(0.1 * 10 == 1.0)
```

```saida
0.9999999999999999
False
True
True
```

Cada 0.1 guardado é ligeiramente diferente de um décimo, e cada soma arredonda de novo. Depois de tantas operações, o resultado é o vizinho de 1.0. A multiplicação arredonda uma vez só e, por acaso, acerta. Um cálculo que dá certo por acaso é mais um motivo para usar `isclose`.
:::
:::

:::exercicio desafiador Divisão sem perder centavos
Divida R$ 100,00 em 3 parcelas, de modo que a soma seja exatamente R$ 100,00. Trabalhe em centavos e coloque a diferença na primeira parcela.

:::solucao
```python
total_centavos = 10_000
parcelas = 3

valor_base = total_centavos // parcelas
sobra = total_centavos % parcelas
primeira = valor_base + sobra

print("1ª parcela: R$", primeira / 100)
print("Demais:", parcelas - 1, "x R$", valor_base / 100)
print("Confere:", primeira + valor_base * (parcelas - 1) == total_centavos)
```

```saida
1ª parcela: R$ 33.34
Demais: 2 x R$ 33.33
Confere: True
```

O quociente é o valor de cada parcela e o resto é o que falta distribuir. A última linha verifica a propriedade mais importante: nada se perdeu.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Números inteiros (int)](05-inteiros.html)
- [Formatação de strings e f-strings](15-f-strings.html): exibir com o número certo de casas
- Documentação oficial: [aritmética de ponto flutuante](https://docs.python.org/pt-br/3/tutorial/floatingpoint.html), [módulo `decimal`](https://docs.python.org/pt-br/3/library/decimal.html) e [`round`](https://docs.python.org/pt-br/3/library/functions.html#round)

=== modulos/02-fundamentos/07-strings.html | Strings (str) | Texto como dado: criar, combinar, medir, acessar partes e transformar, sem nunca alterar o original.
## O que é {#o-que-e}

Uma **string** (`str`) é uma sequência de caracteres entre aspas. Letras, números, espaços, pontuação, emojis e quebras de linha são todos caracteres.

```python
nome = "Joana Lima"
frase = 'Aspas simples também funcionam'
vazia = ""
endereco = """Rua das Flores, 120
Centro
Curitiba"""
print(nome, len(nome))
print(len(vazia))
print(endereco)
```

```saida
Joana Lima 10
0
Rua das Flores, 120
Centro
Curitiba
```

`len` devolve a quantidade de caracteres. O espaço entre nome e sobrenome conta.

## Por que merece atenção {#por-que}

Quase todo dado que entra em um programa chega como texto: o que se digita, o conteúdo de um arquivo, a resposta de um site. Saber limpar e transformar strings é uma habilidade diária. Este capítulo cobre o essencial, e o [módulo 6](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html) aprofunda.

## Como funciona: uma sequência com posições {#como-funciona}

Cada caractere ocupa uma posição numerada, chamada **índice**. A contagem começa em **zero**. Índices negativos contam a partir do fim.

<figure class="diagrama"><svg viewBox="0 0 700 170" role="img" aria-label="Índices positivos e negativos da string PYTHON">
<text class="peq" x="10" y="38">índice</text><text class="peq" x="10" y="92">caractere</text><text class="peq" x="10" y="146">negativo</text>
<rect class="d-aqui" x="110" y="60" width="90" height="54"/><rect class="d-caixa" x="200" y="60" width="90" height="54"/><rect class="d-caixa" x="290" y="60" width="90" height="54"/><rect class="d-caixa" x="380" y="60" width="90" height="54"/><rect class="d-caixa" x="470" y="60" width="90" height="54"/><rect class="d-caixa" x="560" y="60" width="90" height="54"/>
<text class="meio mono" style="font-size:20px" x="155" y="94">P</text><text class="meio mono" style="font-size:20px" x="245" y="94">y</text><text class="meio mono" style="font-size:20px" x="335" y="94">t</text><text class="meio mono" style="font-size:20px" x="425" y="94">h</text><text class="meio mono" style="font-size:20px" x="515" y="94">o</text><text class="meio mono" style="font-size:20px" x="605" y="94">n</text>
<text class="meio mono" x="155" y="38">0</text><text class="meio mono" x="245" y="38">1</text><text class="meio mono" x="335" y="38">2</text><text class="meio mono" x="425" y="38">3</text><text class="meio mono" x="515" y="38">4</text><text class="meio mono" x="605" y="38">5</text>
<text class="meio mono" x="155" y="146">-6</text><text class="meio mono" x="245" y="146">-5</text><text class="meio mono" x="335" y="146">-4</text><text class="meio mono" x="425" y="146">-3</text><text class="meio mono" x="515" y="146">-2</text><text class="meio mono" x="605" y="146">-1</text>
</svg><figcaption>O primeiro caractere está no índice 0, e o último em len(texto) - 1, ou simplesmente em -1.</figcaption></figure>

```repl
>>> linguagem = "Python"
>>> linguagem[0]
'P'
>>> linguagem[-1]
'n'
>>> linguagem[0:2]
'Py'
>>> linguagem[2:]
'thon'
```

`texto[inicio:fim]` extrai um pedaço. O início está incluído, e o fim **não**. A técnica se chama *slicing* e tem um [capítulo próprio](/modulos/03-estruturas-de-dados/03-indexacao-e-slicing.html) no módulo 3.

:::nota Por que começar em zero?
O índice indica a distância até o início. O primeiro caractere está a zero posições do começo. A convenção é compartilhada pela maioria das linguagens.
:::

## Combinar textos {#combinar}

```python
nome = "Joana"
sobrenome = "Lima"

print(nome + " " + sobrenome)      # concatenação
print("-" * 20)                    # repetição
print(f"{nome} {sobrenome}")       # f-string
```

```saida
Joana Lima
--------------------
Joana Lima
```

Unir textos com `+` chama-se **concatenar**. O operador só une texto com texto. Para misturar outros tipos, a [f-string](15-f-strings.html) é a melhor opção, porque converte automaticamente.

## Procurar {#procurar}

```repl
>>> email = "ana@exemplo.com"
>>> "@" in email
True
>>> email.count("e")
2
>>> email.find("@")
3
>>> email.find("#")
-1
>>> email.endswith(".com")
True
```

`in` responde sim ou não. `find` devolve a posição, ou `-1` se não encontrar.

## Transformar {#transformar}

**Métodos** são funções que pertencem a um valor, chamadas com ponto: `valor.metodo()`. Os mais usados em strings:

| Método | O que devolve | Exemplo | Resultado |
|---|---|---|---|
| `upper()` | Tudo em maiúsculas | `"Ação".upper()` | `"AÇÃO"` |
| `lower()` | Tudo em minúsculas | `"SIM".lower()` | `"sim"` |
| `strip()` | Sem espaços nas pontas | `"  oi ".strip()` | `"oi"` |
| `replace(a, b)` | Troca `a` por `b` | `"1,5".replace(",", ".")` | `"1.5"` |
| `title()` | Iniciais maiúsculas | `"ana lima".title()` | `"Ana Lima"` |
| `split()` | Lista de pedaços | `"a b c".split()` | `["a", "b", "c"]` |

`title()` é simples demais para nomes brasileiros: `"maria da silva".title()` resulta em `"Maria Da Silva"`.

## Strings são imutáveis {#imutaveis}

Nenhum método altera a string original. Todos **devolvem uma nova**:

```python
nome = "  ana  "
nome.strip()
print(repr(nome))

nome = nome.strip()
print(repr(nome))
```

```saida
'  ana  '
'ana'
```

A primeira chamada criou uma string sem espaços, que foi descartada porque ninguém a guardou. Na segunda, o nome passou a se referir ao resultado. `repr` mostra as aspas e revela espaços invisíveis.

Pela mesma razão, não é possível trocar um caractere pela posição:

```python erro="TypeError"
nome = "Ana"
nome[0] = "E"
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 2, in <module>
    nome[0] = "E"
    ~~~~^^^
TypeError: 'str' object does not support item assignment
```

## Caracteres especiais {#escapes}

A barra invertida inicia uma **sequência de escape**:

| Sequência | Significado |
|---|---|
| `\n` | Quebra de linha |
| `\t` | Tabulação |
| `\\` | Uma barra invertida |
| `\"` e `\'` | Aspas dentro do texto |

Em caminhos do Windows isso causa surpresa. `"C:\novo"` contém uma quebra de linha, por causa de `\n`. Use uma **string bruta**, com `r` na frente, que não interpreta escapes:

```python
print("C:\novo")
print(r"C:\novo")
```

```saida
C:
ovo
C:\novo
```

## Exemplo prático: padronizar um cadastro {#exemplo-pratico}

Pessoas digitam de formas diferentes. Antes de guardar ou comparar, padronize:

```python arquivo="cadastro.py" entrada="  mariana COSTA |  Mariana.Costa@Exemplo.COM "
nome = input("Nome completo: ")
email = input("E-mail: ")

nome = nome.strip().title()
email = email.strip().lower()

posicao_arroba = email.find("@")
usuario = email[:posicao_arroba]
dominio = email[posicao_arroba + 1:]
iniciais = nome[0] + nome[nome.find(" ") + 1]

print("Nome:", nome)
print("E-mail:", email)
print("Usuário:", usuario)
print("Domínio:", dominio)
print("Iniciais:", iniciais)
```

```saida
Nome completo:   mariana COSTA 
E-mail:   Mariana.Costa@Exemplo.COM 
Nome: Mariana Costa
E-mail: mariana.costa@exemplo.com
Usuário: mariana.costa
Domínio: exemplo.com
Iniciais: MC
```

**Análise.**

- `nome.strip().title()` encadeia métodos: o resultado do primeiro recebe o segundo. Lê-se da esquerda para a direita.
- `email[:posicao_arroba]` vai do início até antes do `@`. O `+ 1` na outra fatia pula o próprio `@`.
- O programa supõe que há um `@` e um sobrenome. Se `find` devolver `-1`, as fatias dão resultados errados **sem gerar erro**. Verificar antes é papel da [validação](23-validacao.html).

## Erros comuns {#erros-comuns}

**Esquecer de guardar o resultado do método.** `nome.upper()` sozinho não muda nada.

**Índice que não existe.** Em uma palavra de 6 letras, o último índice é 5:

```repl
>>> "Python"[6]
Traceback (most recent call last):
  ...
IndexError: string index out of range
```

**Comparar sem padronizar.** `"Sim" == "sim"` é `False`. Compare com `resposta.strip().lower() == "sim"`.

**Duas strings lado a lado.** `"Olá" "mundo"` vira `"Olámundo"`, sem aviso. É útil para quebrar textos longos entre parênteses, mas costuma ser uma vírgula esquecida.

## Boas práticas {#boas-praticas}

- Limpe o texto logo depois de recebê-lo, e trabalhe com a versão limpa.
- Prefira f-strings à concatenação com `+`.
- Use `repr(texto)` ao investigar um problema. Espaços e quebras de linha ficam visíveis.

## Exercícios {#exercicios}

:::exercicio basico Partes de um código
Um produto tem o código `"BR-2027-0458"`. Extraia o país, o ano e o número com slicing.

:::solucao
```python
codigo = "BR-2027-0458"

print(codigo[:2])
print(codigo[3:7])
print(codigo[8:])
```

```saida
BR
2027
0458
```

Alternativa: `codigo.split("-")` separa pelos hífens e funciona mesmo que os tamanhos mudem.
:::
:::

:::exercicio intermediario Mascarar um cartão
Dado um número de cartão com 16 dígitos em uma string, mostre apenas os quatro últimos, com asteriscos no lugar dos demais: `************3456`.

:::solucao
```python
cartao = "4000123412343456"

visiveis = cartao[-4:]
mascara = "*" * (len(cartao) - 4)
print(mascara + visiveis)
```

```saida
************3456
```

`cartao[-4:]` começa no quarto caractere a partir do fim. Usar `len(cartao) - 4` em vez de `12` faz o código funcionar com cartões de outros tamanhos.
:::
:::

:::exercicio desafiador Palíndromo
Um palíndromo é lido igual nos dois sentidos, como "Socorram me subi no onibus em Marrocos". Escreva um programa que ignore espaços e maiúsculas. Dica: `texto[::-1]` devolve o texto invertido.

:::solucao
```python
frase = "Socorram me subi no onibus em Marrocos"

limpa = frase.lower().replace(" ", "")
invertida = limpa[::-1]

print(limpa)
print("É palíndromo?", limpa == invertida)
```

```saida
socorrammesubinoonibusemmarrocos
É palíndromo? True
```

A frase foi escrita sem acentos de propósito. Com "ônibus", `ô` e `o` seriam caracteres diferentes e a comparação falharia. Remover acentos exige o módulo `unicodedata`, tratado no [módulo 6](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html).
:::
:::

## Conteúdos relacionados {#relacionados}

- [Formatação de strings e f-strings](15-f-strings.html)
- [Primeiro programa: Hello World](/modulos/01-introducao/04-hello-world.html#aspas): aspas e quebras de linha
- Documentação oficial: [textos no tutorial](https://docs.python.org/pt-br/3/tutorial/introduction.html#text) e [métodos de string](https://docs.python.org/pt-br/3/library/stdtypes.html#string-methods)

=== modulos/02-fundamentos/08-booleanos.html | Booleanos (bool) | Verdadeiro ou falso: o tipo que sustenta toda decisão e toda repetição.
## O que é {#o-que-e}

O tipo `bool` tem apenas dois valores: `True` (verdadeiro) e `False` (falso), sempre com a inicial maiúscula e sem aspas.

```python
cadastro_ativo = True
pagamento_atrasado = False
print(cadastro_ativo, pagamento_atrasado)
print(type(cadastro_ativo))
```

```saida
True False
<class 'bool'>
```

O nome homenageia o matemático George Boole, que no século XIX mostrou que o raciocínio lógico podia ser tratado como cálculo.

## Por que existe {#por-que-existe}

Programas tomam decisões, e toda decisão se reduz a uma pergunta de sim ou não. O saldo é suficiente? A senha confere? Ainda há itens na lista? O booleano é a resposta.

## Como funciona: vem de comparações {#como-funciona}

Raramente se escreve `True` ou `False` à mão. Eles costumam ser o resultado de uma expressão:

```repl
>>> 10 > 5
True
>>> 10 == 5
False
>>> "a" in "banana"
True
>>> "abc".isdecimal()
False
```

E o resultado pode ser guardado em uma variável:

```python
idade = 20
tem_ingresso = True

maior_de_idade = idade >= 18
pode_entrar = maior_de_idade and tem_ingresso

print("Maior de idade:", maior_de_idade)
print("Pode entrar:", pode_entrar)
```

```saida
Maior de idade: True
Pode entrar: True
```

Dar nome a uma condição explica o motivo da decisão. Quem lê `if pode_entrar:` não precisa decifrar a regra. Os operadores `and`, `or` e `not` são o assunto de [Operadores relacionais e lógicos](11-operadores-relacionais-e-logicos.html).

## Valores que contam como falso {#verdade}

Em uma condição, o Python aceita qualquer valor e o interpreta como verdadeiro ou falso. A regra é: **o que é zero ou vazio conta como falso. O resto conta como verdadeiro.**

| Contam como falso | Contam como verdadeiro |
|---|---|
| `False`, `None` | `True` |
| `0`, `0.0` | Qualquer outro número, inclusive negativos |
| `""` (texto vazio) | Qualquer texto com ao menos um caractere |
| `[]`, `{}` e outras coleções vazias | Coleções com ao menos um item |

A função `bool` mostra a interpretação:

```repl
>>> bool("")
False
>>> bool(" ")
True
>>> bool("False")
True
>>> bool(-1)
True
```

`" "` tem um caractere, o espaço. `"False"` é um texto não vazio, e o conteúdo não importa.

O uso mais comum é testar se algo foi preenchido:

```python entrada=" "
nome = input("Nome: ").strip()
if nome:
    print("Olá,", nome)
else:
    print("Nome não informado")
```

```saida
Nome:  
Nome não informado
```

## Exemplo prático: liberação de empréstimo {#exemplo-pratico}

```python arquivo="emprestimo.py"
RENDA_MINIMA = 2000
COMPROMETIMENTO_MAXIMO = 0.30

renda = 4500
parcela = 1200
nome_negativado = False
cliente_ha_meses = 14

renda_suficiente = renda >= RENDA_MINIMA
parcela_cabe_na_renda = parcela <= renda * COMPROMETIMENTO_MAXIMO
relacionamento_minimo = cliente_ha_meses >= 12

aprovado = (
    renda_suficiente
    and parcela_cabe_na_renda
    and relacionamento_minimo
    and not nome_negativado
)

print("Renda suficiente:", renda_suficiente)
print("Parcela cabe na renda:", parcela_cabe_na_renda)
print("Tempo de relacionamento:", relacionamento_minimo)
print("Aprovado:", aprovado)
```

```saida
Renda suficiente: True
Parcela cabe na renda: True
Tempo de relacionamento: True
Aprovado: True
```

**Análise.** Cada regra virou uma variável com nome. Se o cliente perguntar por que foi recusado, basta olhar qual delas é falsa. Uma única expressão com todas as contas daria o mesmo resultado, mas responderia apenas "não".

## bool é um tipo de inteiro {#bool-e-int}

Por razões históricas, `True` vale 1 e `False` vale 0 em contas:

```python
respostas_certas = (4 > 3) + (2 == 5) + (10 != 7)
print(respostas_certas)
print(isinstance(True, int))
```

```saida
2
True
```

Isso permite contar condições satisfeitas. Tem também um efeito inesperado: `isinstance(True, int)` é `True`, o que importa ao verificar se um valor é numérico.

## Erros comuns {#erros-comuns}

**Minúsculas.** `true` gera `NameError`, com a sugestão `Did you mean: 'True'?`.

**Aspas.** `ativo = "False"` é um texto, e conta como verdadeiro.

**Comparar com True.** `if ativo == True:` funciona, mas é redundante. Escreva `if ativo:` e, para o contrário, `if not ativo:`.

**Escrever um `if` só para devolver o booleano.**

```python
idade = 20

# Mais longo do que o necessário
if idade >= 18:
    adulto = True
else:
    adulto = False

# Equivalente
adulto = idade >= 18
print(adulto)
```

```saida
True
```

**Confundir "vazio" com "zero" quando zero é válido.** Se `desconto = 0` é uma informação legítima, `if desconto:` a trata como ausente. Use `if desconto is not None:`.

## Boas práticas {#boas-praticas}

- Nomeie como uma afirmação: `esta_ativo`, `tem_estoque`, `pode_editar`.
- Prefira nomes positivos. `if not nao_disponivel` cansa quem lê.
- Quebre condições longas em variáveis com nome.

## Exercícios {#exercicios}

:::exercicio basico Verdadeiro ou falso?
Preveja o resultado de `bool(x)` para: `0`, `"0"`, `0.0`, `"  "`, `None`, `-5` e `""`.

:::solucao
| Valor | `bool(valor)` | Motivo |
|---|---|---|
| `0` | `False` | zero |
| `"0"` | `True` | texto com um caractere |
| `0.0` | `False` | zero |
| `"  "` | `True` | texto com dois espaços |
| `None` | `False` | ausência de valor |
| `-5` | `True` | número diferente de zero |
| `""` | `False` | texto vazio |
:::
:::

:::exercicio intermediario Contar requisitos
Uma vaga tem quatro requisitos: Python, SQL, Git e inglês. Com quatro booleanos, mostre quantos a pessoa atende e se ela é chamada para a entrevista (é preciso atender pelo menos três, e Python é obrigatório).

:::solucao
```python
sabe_python = True
sabe_sql = True
sabe_git = False
fala_ingles = True

atendidos = sabe_python + sabe_sql + sabe_git + fala_ingles
chamar = sabe_python and atendidos >= 3

print("Requisitos atendidos:", atendidos)
print("Chamar para entrevista:", chamar)
```

```saida
Requisitos atendidos: 3
Chamar para entrevista: True
```

Teste também com `sabe_python = False` e os outros três verdadeiros: são três requisitos, mas o resultado deve ser `False`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Operadores relacionais e lógicos](11-operadores-relacionais-e-logicos.html)
- [Condicionais: if, elif e else](16-condicionais.html)
- Documentação oficial: [teste do valor verdade](https://docs.python.org/pt-br/3/library/stdtypes.html#truth-value-testing)

=== modulos/02-fundamentos/09-conversao-de-tipos.html | Conversão de tipos | Passar de texto para número, de número para texto e lidar com o que não pode ser convertido.
## O que é {#o-que-e}

**Converter** é criar, a partir de um valor, outro valor de um tipo diferente. O original não muda.

```repl
>>> int("42")
42
>>> float("3.5")
3.5
>>> str(42)
'42'
>>> bool(1)
True
```

## Por que existe {#por-que-existe}

Os dados chegam em um formato e são necessários em outro. O teclado e os arquivos entregam texto, e as contas precisam de números. O resultado é um número, e a mensagem precisa de texto. Como o Python não mistura tipos em silêncio, a conversão precisa ser pedida.

## Conversão implícita e explícita {#implicita-e-explicita}

**Implícita** é a que o Python faz sozinho, quando não há risco de perder informação. Entre números, `int` vira `float`:

```repl
>>> 5 + 2.5
7.5
```

**Explícita** é a que você pede, com `int()`, `float()`, `str()` ou `bool()`. Entre texto e número, ela é sempre necessária.

:::nota Por que o Python não converte `"5" + 3` sozinho?
Porque há duas respostas razoáveis: `8` e `"53"`. Diante da dúvida, a linguagem prefere parar a escolher por você.
:::

## Tabela de conversões {#tabela}

| Conversão | Resultado | Observação |
|---|---|---|
| `int("42")` | `42` | Espaços nas pontas são aceitos |
| `int("-7")` | `-7` | |
| `int(3.99)` | `3` | Descarta a fração, sem arredondar |
| `int("3.99")` | `ValueError` | O texto não é um inteiro |
| `int("")` | `ValueError` | Texto vazio não vira zero |
| `float("3.99")` | `3.99` | |
| `float("7")` | `7.0` | |
| `float("3,99")` | `ValueError` | O separador é o ponto |
| `str(3.50)` | `'3.5'` | O zero final não faz parte do número |
| `bool("False")` | `True` | Só o texto vazio é falso |
| `int(True)` | `1` | |

Para converter `"3.99"` em inteiro são necessários dois passos, `int(float("3.99"))`. A exigência é proposital: obriga você a reconhecer que está jogando fora os centavos.

## Quando a conversão falha {#falha}

```python erro="ValueError"
idade = int("vinte")
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 1, in <module>
    idade = int("vinte")
ValueError: invalid literal for int() with base 10: 'vinte'
```

A mensagem mostra o texto que não pôde ser convertido, entre aspas. Se aparecer `''`, a entrada estava vazia.

Se o texto vem de uma pessoa, essa falha **vai** acontecer. Como tratá-la é o tema de [Validação de entradas](23-validacao.html).

## Números no formato brasileiro {#formato-brasileiro}

Pessoas digitam `1.250,90`. Para converter, retire os pontos de milhar e troque a vírgula por ponto, nessa ordem:

:::rastreador

```python
texto = "1.250,90"
sem_milhar = texto.replace(".", "")
padrao = sem_milhar.replace(",", ".")
valor = float(padrao)
print(valor * 2)
```

```passos
O texto como a pessoa digitou.
O ponto de milhar é removido.
A vírgula decimal vira ponto. Agora o texto está no formato que o Python entende.
A conversão funciona e valor é um número.
Com um número é possível calcular.
```

:::

A ordem importa. Se a vírgula fosse trocada primeiro, o texto viraria `1.250.90` e a remoção dos pontos resultaria em `125090`.

## Exemplo prático: etiqueta de pedido {#exemplo-pratico}

```python arquivo="etiqueta.py" entrada="3|45,90"
# Entrada: tudo chega como texto
texto_quantidade = input("Quantidade: ")
texto_preco = input("Preço unitário: ")

# Conversão: do formato da pessoa para o formato do programa
quantidade = int(texto_quantidade)
preco = float(texto_preco.replace(",", "."))

# Processamento: só números
total = quantidade * preco

# Saída: de volta ao formato da pessoa
total_formatado = f"{total:.2f}".replace(".", ",")
print("Total: R$ " + total_formatado)
```

```saida
Quantidade: 3
Preço unitário: 45,90
Total: R$ 137,70
```

**Análise.** A conversão acontece nas bordas do programa: na entrada, de texto para número, e na saída, de número para texto. No meio existem apenas números. Esse desenho evita converter várias vezes o mesmo dado e concentra os possíveis erros em um lugar.

## Conversão entre outras bases {#bases}

`int` aceita um segundo argumento, a base em que o texto está escrito:

```repl
>>> int("1010", 2)
10
>>> int("FF", 16)
255
>>> bin(10), hex(255)
('0b1010', '0xff')
```

## Erros comuns {#erros-comuns}

**Converter e não guardar.** `int(idade)` sozinho não altera `idade`:

```python erro="TypeError"
idade = "30"
int(idade)
print(idade + 1)
```

O correto é `idade = int(idade)`.

**Usar `int` em valores com centavos.** `int("45.90")` falha, e `int(45.90)` perde os centavos.

**Converter o que não será calculado.** `int("01310100")` destrói o zero de um CEP.

**Concatenar número.** `"Total: " + 10` falha. Use `f"Total: {10}"` ou `print("Total:", 10)`.

## Boas práticas {#boas-praticas}

- Converta na borda: assim que o dado entra e só quando for sair.
- Use nomes que mostrem o estado: `texto_preco` antes, `preco` depois.
- Trate a possibilidade de falha sempre que o dado vier de fora.

## Exercícios {#exercicios}

:::exercicio basico Preveja
Qual o resultado ou erro de cada expressão? `int("  12  ")`, `int("12.0")`, `int(12.9)`, `float("12")`, `str(12) + "3"`, `int("12") + 3`.

:::solucao
- `int("  12  ")` → `12`
- `int("12.0")` → `ValueError`
- `int(12.9)` → `12`
- `float("12")` → `12.0`
- `str(12) + "3"` → `'123'`
- `int("12") + 3` → `15`
:::
:::

:::exercicio intermediario Conversor de moeda
Leia um valor em reais no formato brasileiro (`1.500,50`) e a cotação do dólar (`5,00`) e mostre o valor em dólares, arredondado para duas casas e com vírgula decimal.

:::solucao
```python entrada="1.500,50|5,00"
texto_reais = input("Valor em R$: ")
texto_cotacao = input("Cotação do dólar: ")

reais = float(texto_reais.replace(".", "").replace(",", "."))
cotacao = float(texto_cotacao.replace(",", "."))

dolares = reais / cotacao
print("US$", str(round(dolares, 2)).replace(".", ","))
```

```saida
Valor em R$: 1.500,50
Cotação do dólar: 5,00
US$ 300,1
```

`str` converte o resultado em texto, para que `replace` possa trocar o ponto. Mostrar sempre duas casas, como em `300,10`, é assunto das [f-strings](15-f-strings.html).

Há uma ambiguidade difícil: se alguém digitar `1.500` querendo dizer mil e quinhentos, funciona. Se digitar `1.50` querendo dizer um e cinquenta, o programa entende 150. Nenhuma conversão resolve isso sozinha. A solução é orientar na mensagem, com um exemplo do formato esperado.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Entrada de dados com input()](13-input.html)
- [Validação de entradas](23-validacao.html): o que fazer quando a conversão falha
- Documentação oficial: [`int`](https://docs.python.org/pt-br/3/library/functions.html#int), [`float`](https://docs.python.org/pt-br/3/library/functions.html#float) e [`str`](https://docs.python.org/pt-br/3/library/functions.html#func-str)

=== modulos/02-fundamentos/10-operadores-aritmeticos.html | Operadores aritméticos e de atribuição | As sete operações matemáticas do Python e a forma abreviada de atualizar uma variável.
## O que é {#o-que-e}

Um **operador** é um símbolo que realiza uma operação. Os valores sobre os quais ele age são os **operandos**. Em `7 + 2`, o operador é `+` e os operandos são `7` e `2`. O conjunto é uma **expressão**, e toda expressão produz um valor.

## Os operadores {#operadores}

| Operador | Operação | Exemplo | Resultado |
|---|---|---|---|
| `+` | Adição | `7 + 2` | `9` |
| `-` | Subtração | `7 - 2` | `5` |
| `*` | Multiplicação | `7 * 2` | `14` |
| `/` | Divisão | `7 / 2` | `3.5` |
| `//` | Divisão inteira | `7 // 2` | `3` |
| `%` | Resto | `7 % 2` | `1` |
| `**` | Potência | `7 ** 2` | `49` |

O sinal de menos também funciona com um só operando: `-saldo` inverte o sinal.

### Três divisões, três perguntas {#divisoes}

| Pergunta | Operador | 17 dividido por 5 |
|---|---|---|
| Quanto dá exatamente? | `/` | `3.4` |
| Quantas vezes cabe inteiro? | `//` | `3` |
| Quanto sobra? | `%` | `2` |

`/` sempre devolve `float`. `//` e `%` entre inteiros devolvem `int`. Os usos do resto estão em [Números inteiros](05-inteiros.html#divisao-e-resto).

### Potências e raízes {#potencias}

A raiz quadrada é uma potência de expoente ½. Funciona com qualquer raiz:

```python
print(9 ** 2)
print(81 ** 0.5)
print(27 ** (1 / 3))
print(2 ** -1)
```

```saida
81
9.0
3.0
0.5
```

:::atencao `^` não é potência
Em planilhas, `2^3` vale 8. Em Python, `^` é uma operação entre bits, e `2 ^ 3` resulta em `1`, sem nenhum erro. Use `**`.
:::

## Tipo do resultado {#tipo-do-resultado}

| Operandos | Operador | Resultado |
|---|---|---|
| `int` e `int` | `+` `-` `*` `//` `%` | `int` |
| `int` e `int` | `/` | `float` |
| `int` e `float` | qualquer um | `float` |
| `str` e `str` | `+` | `str` (união) |
| `str` e `int` | `*` | `str` (repetição) |

## Operadores de atribuição {#atribuicao}

Atualizar uma variável com base no próprio valor é tão comum que há uma forma abreviada:

| Abreviado | Equivale a |
|---|---|
| `x += 5` | `x = x + 5` |
| `x -= 5` | `x = x - 5` |
| `x *= 2` | `x = x * 2` |
| `x /= 2` | `x = x / 2` |
| `x //= 2` | `x = x // 2` |
| `x %= 2` | `x = x % 2` |
| `x **= 2` | `x = x ** 2` |

:::rastreador

```python
pontos = 10
pontos += 5
pontos *= 2
pontos -= 4
pontos //= 5
print(pontos)
```

```passos
A variável começa com 10.
10 + 5: pontos passa a valer 15.
15 * 2: pontos passa a valer 30.
30 - 4: pontos passa a valer 26.
26 // 5: pontos passa a valer 5, o quociente inteiro.
O valor final é exibido.
```

:::

A vantagem não é só digitar menos. `total += preco` diz "acrescente ao total", que é exatamente a intenção. A variável precisa existir antes: `total += 1` sem um `total` anterior gera `NameError`.

:::nota E o `++`?
Linguagens como C# e JavaScript têm `contador++`. Python não tem. Escreva `contador += 1`.
:::

## Exemplo básico {#exemplo-basico}

```python
preco = 250.00
percentual = 12

desconto = preco * percentual / 100
preco_final = preco - desconto

print("Desconto:", desconto)
print("Preço final:", preco_final)
```

```saida
Desconto: 30.0
Preço final: 220.0
```

### Porcentagens {#porcentagens}

| Objetivo | Expressão |
|---|---|
| Calcular 12% de um valor | `valor * 12 / 100` ou `valor * 0.12` |
| Aumentar 12% | `valor * 1.12` |
| Reduzir 12% | `valor * 0.88` |
| Quanto `a` representa de `b`, em % | `a / b * 100` |
| Variação de `antes` para `depois`, em % | `(depois - antes) / antes * 100` |

Aumentar 10% e depois reduzir 10% **não** volta ao valor original: `100 * 1.10 * 0.90` dá 99. A segunda porcentagem é calculada sobre um valor maior.

## Exemplo prático: simulação de investimento {#exemplo-pratico}

Juros compostos: a cada mês, o rendimento é calculado sobre o saldo já acumulado. A fórmula do montante é *capital × (1 + taxa) ^ meses*.

```python arquivo="investimento.py"
capital = 5000.00
taxa_mensal = 0.8          # em porcentagem
meses = 24

fator = 1 + taxa_mensal / 100
montante = capital * fator ** meses
rendimento = montante - capital
percentual_total = rendimento / capital * 100

print(f"Montante:   R$ {montante:.2f}")
print(f"Rendimento: R$ {rendimento:.2f}")
print(f"No período: {percentual_total:.2f}%")
```

```saida
Montante:   R$ 6053.73
Rendimento: R$ 1053.73
No período: 21.07%
```

**Análise.**

- A taxa é informada como a pessoa a conhece (0,8%) e convertida na linha de `fator`. O comentário registra a unidade.
- `capital * fator ** meses`: a potência é calculada antes da multiplicação. O [capítulo de precedência](12-precedencia.html) explica a ordem.
- O resultado confere com a intuição? Juros simples dariam 0,8 × 24 = 19,2%. Compostos precisam dar um pouco mais, e 21,07% é coerente. Esse tipo de verificação pega muitos erros de fórmula.

## Erros comuns {#erros-comuns}

**`=+` no lugar de `+=`.** O código é válido e faz outra coisa:

```python
total = 100
total =+ 20
print(total)
```

```saida
20
```

O Python leu `total = (+20)`: atribuiu 20 positivo. Nenhuma mensagem avisa.

**Usar `x` ou `×` para multiplicar.** O operador é sempre `*`, inclusive em `2 * (a + b)`. Escrever `2(a + b)`, como na matemática, gera `TypeError: 'int' object is not callable`.

**Dividir por zero.** Todo divisor que vem de fora ou de um cálculo pode ser zero. Pergunte-se o que o programa deve fazer nesse caso.

**Misturar texto e número.** `input() * 2` repete o texto digitado. `"15" * 2` é `"1515"`.

## Boas práticas {#boas-praticas}

- Coloque um espaço de cada lado do operador: `a + b`.
- Divida contas longas em etapas com nome.
- Confira o resultado com uma estimativa feita de cabeça.

## Exercícios {#exercicios}

:::exercicio basico Acompanhe a variável
Qual o valor final de `x`?

```python
x = 20
x //= 3
x **= 2
x %= 10
x += 0.5
```

:::solucao
20 // 3 = 6. 6 ** 2 = 36. 36 % 10 = 6. 6 + 0.5 = **6.5**. A última operação transformou o inteiro em `float`.
:::
:::

:::exercicio intermediario Reajuste de aluguel
Um aluguel de R$ 1.800 foi reajustado para R$ 1.926. Calcule o percentual do reajuste. Depois, calcule o novo valor caso o mesmo percentual seja aplicado no ano seguinte.

:::solucao
```python
antes = 1800
depois = 1926

variacao = (depois - antes) / antes * 100
proximo = depois * (1 + variacao / 100)

print(f"Reajuste: {variacao:.1f}%")
print(f"Próximo valor: R$ {proximo:.2f}")
```

```saida
Reajuste: 7.0%
Próximo valor: R$ 2060.82
```

O erro mais frequente é dividir por `depois`. A variação sempre se refere ao valor de partida.
:::
:::

:::exercicio desafiador Distância entre dois pontos
Dados dois pontos no plano, (x1, y1) e (x2, y2), calcule a distância pelo teorema de Pitágoras. Teste com (1, 2) e (4, 6). Depois compare com `math.dist`.

:::solucao
```python
import math

x1, y1 = 1, 2
x2, y2 = 4, 6

distancia = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print(distancia)
print(math.dist((x1, y1), (x2, y2)))
```

```saida
5.0
5.0
```

Os parênteses externos são essenciais: a raiz se aplica à soma inteira, e não só ao segundo termo. O par (3, 4, 5) é o triângulo retângulo clássico, útil como caso de teste porque o resultado é conhecido.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Precedência de operadores](12-precedencia.html)
- [Contadores e acumuladores](22-contadores-e-acumuladores.html): o principal uso de `+=`
- Documentação oficial: [operações aritméticas](https://docs.python.org/pt-br/3/reference/expressions.html#binary-arithmetic-operations) e [atribuição aumentada](https://docs.python.org/pt-br/3/reference/simple_stmts.html#augmented-assignment-statements)

=== modulos/02-fundamentos/11-operadores-relacionais-e-logicos.html | Operadores relacionais e lógicos | Comparar valores e combinar respostas para descrever regras com exatidão.
## Operadores relacionais {#relacionais}

Os operadores **relacionais** comparam dois valores e devolvem um [booleano](08-booleanos.html).

| Operador | Pergunta | Exemplo | Resultado |
|---|---|---|---|
| `==` | É igual a? | `5 == 5.0` | `True` |
| `!=` | É diferente de? | `5 != 3` | `True` |
| `>` | É maior que? | `5 > 5` | `False` |
| `>=` | É maior ou igual a? | `5 >= 5` | `True` |
| `<` | É menor que? | `3 < 5` | `True` |
| `<=` | É menor ou igual a? | `6 <= 5` | `False` |

A ordem dos símbolos é fixa: `=>` e `=<` geram `SyntaxError`.

:::importante `=` atribui, `==` compara
`idade = 18` faz `idade` se referir a 18. `idade == 18` pergunta se `idade` vale 18. Dentro de um `if`, a troca gera erro de sintaxe, com a sugestão de usar `==`.
:::

### Comparar textos {#comparar-textos}

A igualdade exige que todos os caracteres coincidam, inclusive maiúsculas e espaços. As comparações de ordem seguem o número de cada caractere na tabela Unicode, e não a ordem alfabética do português:

```repl
>>> "sim" == "Sim"
False
>>> "abacate" < "banana"
True
>>> "Zebra" < "abelha"
True
>>> "10" < "9"
True
```

As maiúsculas vêm antes das minúsculas, por isso "Zebra" vem antes de "abelha". Na última linha, os valores são textos, e o caractere `"1"` vem antes de `"9"`. Comparar números que ainda estão como texto é um defeito clássico.

Comparar a ordem de texto com número não é permitido: `"5" < 6` gera `TypeError`. Já `"5" == 5` é permitido e resulta em `False`, sem aviso.

### Intervalos {#intervalos}

Python permite encadear comparações, como na matemática:

```python
nota = 7.5
print(0 <= nota <= 10)
print(nota >= 0 and nota <= 10)
```

```saida
True
True
```

As duas linhas são equivalentes. A primeira é mais legível.

### `is` e `==` {#is}

`==` pergunta se os valores são iguais. `is` pergunta se são **o mesmo objeto** na memória. Use `is` apenas com `None`: `if telefone is None:`. O [motivo completo](/modulos/03-estruturas-de-dados/15-referencias.html#is) está no módulo 3.

## Operadores lógicos {#logicos}

Os operadores **lógicos** combinam condições:

| Operador | Resultado verdadeiro quando | Leitura |
|---|---|---|
| `and` | As duas condições são verdadeiras | "e" |
| `or` | Pelo menos uma é verdadeira | "ou" |
| `not` | A condição é falsa | "não" |

### Tabela-verdade {#tabela-verdade}

| A | B | `A and B` | `A or B` | `not A` |
|---|---|---|---|---|
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="and como dois interruptores em série e or como dois interruptores em paralelo">
<text class="forte" x="10" y="22">and: um depois do outro</text><path class="d-linha" d="M10 95H60M150 95H190M280 95H310"/><rect class="d-azul" x="60" y="73" width="90" height="44" rx="6"/><text class="meio" x="105" y="100">A</text><rect class="d-azul" x="190" y="73" width="90" height="44" rx="6"/><text class="meio" x="235" y="100">B</text><circle class="d-aqui" cx="322" cy="95" r="12"/><text class="peq" x="10" y="170">Só acende se os dois permitirem.</text>
<path class="d-guia" d="M360 15V175"/>
<text class="forte" x="390" y="22">or: dois caminhos</text><path class="d-linha" d="M390 95H430V60H470M430 95V130H470M560 60H600V95M560 130H600V95H630"/><rect class="d-azul" x="470" y="38" width="90" height="44" rx="6"/><text class="meio" x="515" y="65">A</text><rect class="d-azul" x="470" y="108" width="90" height="44" rx="6"/><text class="meio" x="515" y="135">B</text><circle class="d-aqui" cx="642" cy="95" r="12"/><text class="peq" x="390" y="170">Acende se qualquer um permitir.</text>
</svg><figcaption>Imagine A e B como interruptores no caminho até uma lâmpada.</figcaption></figure>

O `or` é **inclusivo**: se as duas condições forem verdadeiras, o resultado é verdadeiro. No português, "café ou chá?" costuma significar só um dos dois. Para esse "ou exclusivo", compare dois booleanos com `!=`.

## Traduzir regras para condições {#traduzir}

| Regra em português | Condição |
|---|---|
| Entre 18 e 65 anos | `18 <= idade <= 65` |
| Menor de 12 ou maior de 60 | `idade < 12 or idade > 60` |
| Fim de semana | `dia == "sábado" or dia == "domingo"` |
| Fim de semana, forma mais curta | `dia in ("sábado", "domingo")` |
| Estudante com carteirinha válida | `estudante and carteirinha_valida` |
| Não está vazio | `texto != ""` ou apenas `texto` |

## Negar uma condição composta {#de-morgan}

Ao negar, o `and` vira `or` e vice-versa. São as **leis de De Morgan**:

- `not (A and B)` equivale a `(not A) or (not B)`
- `not (A or B)` equivale a `(not A) and (not B)`

Se a entrada exige "ter ingresso **e** ser maior de idade", a pessoa é barrada quando "não tem ingresso **ou** é menor de idade". O português confirma a regra.

```python
idade = 16
tem_ingresso = True

print(not (idade >= 18 and tem_ingresso))
print(idade < 18 or not tem_ingresso)
```

```saida
True
True
```

## Avaliação em curto-circuito {#curto-circuito}

O Python avalia da esquerda para a direita e **para assim que a resposta está definida**. Em `A and B`, se `A` é falso, `B` nem é avaliado. Isso permite proteger uma operação:

```python
total = 500
quantidade = 0

if quantidade > 0 and total / quantidade > 100:
    print("Média alta")
else:
    print("Sem média alta")
```

```saida
Sem média alta
```

Com as condições invertidas, `total / quantidade > 100 and quantidade > 0`, o programa terminaria com `ZeroDivisionError`. A ordem das condições importa.

### and e or devolvem um dos operandos {#devolvem-operandos}

Tecnicamente, eles não devolvem sempre `True` ou `False`, e sim o último valor avaliado:

```repl
>>> "" or "Visitante"
'Visitante'
>>> "Ana" or "Visitante"
'Ana'
>>> 0 and 10
0
```

A forma `nome or "Visitante"` é um modo comum de definir um valor padrão. Cuidado: ela também substitui um `0` legítimo.

## Exemplo prático: política de frete {#exemplo-pratico}

**Regra:** frete grátis para assinantes, ou para compras a partir de R$ 200 nas regiões Sul e Sudeste. Em nenhum caso para produtos pesados (acima de 30 kg).

```python arquivo="frete_gratis.py"
assinante = False
valor = 230.00
regiao = "Sul"
peso = 12

regiao_atendida = regiao in ("Sul", "Sudeste")
compra_minima = valor >= 200
produto_pesado = peso > 30

frete_gratis = (assinante or (compra_minima and regiao_atendida)) and not produto_pesado

print("Frete grátis:", frete_gratis)
```

```saida
Frete grátis: True
```

**Análise.** Cada parte da frase virou uma variável, e a última expressão reproduz a estrutura do texto. Os parênteses mostram que a restrição de peso vale para os dois casos. Sem o par externo, `assinante or ... and not produto_pesado` daria frete grátis a um assinante com um produto de 80 kg, porque `and` é avaliado antes de `or`.

## Erros comuns {#erros-comuns}

**Não repetir a variável.** O mais frequente deste capítulo:

```python
dia = "segunda"
if dia == "sábado" or "domingo":
    print("Fim de semana")
```

```saida
Fim de semana
```

A condição foi lida como `(dia == "sábado") or ("domingo")`, e um texto não vazio conta como verdadeiro. O `if` **sempre** entra. Escreva `dia == "sábado" or dia == "domingo"`, ou `dia in ("sábado", "domingo")`.

**Incluir ou excluir o limite por engano.** "Acima de 18" é `> 18`. "A partir de 18" é `>= 18`. "Até 18" é `<= 18`. Na dúvida, pergunte o que acontece com exatamente 18.

**Usar `or` ao negar duas opções.** `opcao != "s" or opcao != "n"` é sempre verdadeiro: nenhum texto é igual às duas ao mesmo tempo. O correto é `opcao != "s" and opcao != "n"`, ou `opcao not in ("s", "n")`.

**Condição impossível.** `idade < 12 and idade > 60` nunca é verdadeira.

## Boas práticas {#boas-praticas}

- Use parênteses ao misturar `and` e `or`, mesmo quando não forem obrigatórios.
- Teste os valores nos limites, um abaixo e um acima.
- Coloque primeiro a condição que protege as demais.

## Exercícios {#exercicios}

:::exercicio basico Avalie
Com `a = 5`, `b = 10` e `c = 5`, qual o resultado?

1. `a == c`
2. `a != b and b > c`
3. `a > b or c >= a`
4. `not a == c`
5. `a <= c < b`

:::solucao
1. `True`
2. `True`: as duas condições são verdadeiras.
3. `True`: a primeira é falsa, mas 5 >= 5 é verdadeira.
4. `False`: a comparação é avaliada antes do `not`.
5. `True`: 5 <= 5 e 5 < 10.
:::
:::

:::exercicio intermediario Ano bissexto
Um ano é bissexto se for divisível por 4, exceto os divisíveis por 100, a não ser que também sejam divisíveis por 400. Escreva uma única condição e teste com 2024, 2027, 1900 e 2000.

:::solucao
```python
ano = 1900
bissexto = (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0
print(ano, bissexto)
```

```saida
1900 False
```

Troque o valor de `ano` e confira os outros: 2024 é `True`, 2027 é `False` e 2000 é `True`.

"Exceto" virou `and ... !=`, e "a não ser que" virou `or`. Os quatro anos cobrem os quatro caminhos da regra. Testar só com 2024 e 2027 deixaria passar uma versão errada.
:::
:::

:::exercicio desafiador Simplifique
Reescreva cada condição sem `not` e de forma mais simples:

1. `not (idade < 18)`
2. `not (saldo > 0 and conta_ativa == True)`
3. `not (cor != "azul" and cor != "verde")`

:::solucao
1. `idade >= 18`. O contrário de "menor" é "maior ou igual", e não "maior".
2. `saldo <= 0 or conta_ativa == False`. Na prática, escreve-se `saldo <= 0 or not conta_ativa`.
3. `cor == "azul" or cor == "verde"`, ou ainda `cor in ("azul", "verde")`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Booleanos (bool)](08-booleanos.html)
- [Condicionais: if, elif e else](16-condicionais.html)
- [Precedência de operadores](12-precedencia.html)
- Documentação oficial: [operações booleanas](https://docs.python.org/pt-br/3/library/stdtypes.html#boolean-operations-and-or-not) e [comparações](https://docs.python.org/pt-br/3/library/stdtypes.html#comparisons)

=== modulos/02-fundamentos/12-precedencia.html | Precedência de operadores | Em que ordem o Python calcula uma expressão, e quando os parênteses são obrigatórios, úteis ou dispensáveis.
## O que é {#o-que-e}

A **precedência** define qual operação é realizada primeiro quando há várias na mesma expressão. Como na matemática, a multiplicação vem antes da soma:

```repl
>>> 2 + 3 * 4
14
>>> (2 + 3) * 4
20
```

## Por que existe {#por-que-existe}

Sem uma ordem definida, `2 + 3 * 4` teria dois resultados possíveis. A linguagem adota a convenção matemática e a estende aos operadores que a matemática escolar não tem, como `==` e `and`.

## A ordem {#ordem}

Da maior para a menor prioridade:

| Prioridade | Operadores | Descrição |
|---|---|---|
| 1 | `( )` | Parênteses |
| 2 | `**` | Potência |
| 3 | `-x`, `+x` | Sinal |
| 4 | `*`, `/`, `//`, `%` | Multiplicação, divisões e resto |
| 5 | `+`, `-` | Soma e subtração |
| 6 | `==`, `!=`, `<`, `<=`, `>`, `>=`, `in`, `is` | Comparações |
| 7 | `not` | Negação |
| 8 | `and` | E |
| 9 | `or` | Ou |

O resumo que vale memorizar: **primeiro as contas, depois as comparações, por último a lógica**. É por isso que `idade + 1 >= 18 and ativo` funciona sem parênteses.

### Empates {#empates}

Operadores da mesma prioridade são avaliados **da esquerda para a direita**:

```repl
>>> 100 / 10 * 2
20.0
>>> 10 - 3 - 2
5
```

A exceção é a potência, que vai da direita para a esquerda, como na notação matemática:

```repl
>>> 2 ** 3 ** 2
512
>>> (2 ** 3) ** 2
64
```

## Passo a passo {#passo-a-passo}

<figure class="diagrama"><svg viewBox="0 0 700 250" role="img" aria-label="Redução da expressão 10 + 6 / 2 * 3 maior que 15 and not False, passo a passo">
<text class="mono" x="20" y="34">10 + 6 / 2 * 3 &gt; 15 and not False</text><text class="peq" x="400" y="34">divisão: empata com *, está à esquerda</text>
<text class="mono" x="20" y="74">10 + 3.0 * 3 &gt; 15 and not False</text><text class="peq" x="400" y="74">multiplicação</text>
<text class="mono" x="20" y="114">10 + 9.0 &gt; 15 and not False</text><text class="peq" x="400" y="114">soma</text>
<text class="mono" x="20" y="154">19.0 &gt; 15 and not False</text><text class="peq" x="400" y="154">comparação</text>
<text class="mono" x="20" y="194">True and not False</text><text class="peq" x="400" y="194">not antes de and</text>
<text class="mono" x="20" y="234">True and True</text><text class="peq" x="400" y="234">resultado: True</text>
<path class="d-guia" d="M380 14V240"/>
</svg><figcaption>A cada passo, uma operação é substituída pelo seu resultado. É assim que se confere uma expressão no papel.</figcaption></figure>

## Quando usar parênteses {#parenteses}

| Situação | Exemplo |
|---|---|
| **Obrigatórios**: mudam o resultado | `(nota1 + nota2) / 2` |
| **Úteis**: não mudam, mas evitam dúvida | `(assinante and ativo) or administrador` |
| **Dispensáveis**: só poluem | `(a) + (b)`, `return (total)` |

Se você precisou consultar a tabela para entender uma linha, a próxima pessoa também precisará. Acrescente os parênteses.

## Exemplo prático: três versões de uma média {#exemplo-pratico}

A média de 6, 8 e 10 é 8. Observe o que cada expressão calcula:

```python
a, b, c = 6, 8, 10

print(a + b + c / 3)
print((a + b + c) / 3)
print(a + (b + c) / 3)
```

```saida
17.333333333333332
8.0
12.0
```

Só a segunda está correta, e nenhuma gera erro. Uma regra de verificação simples detecta as outras: a média precisa estar entre o menor e o maior valor.

## Exemplo prático: desconto e imposto {#exemplo-pratico-2}

```python arquivo="nota_fiscal.py"
preco = 80.00
quantidade = 3
desconto = 15.00
IMPOSTO = 0.10

errado = preco * quantidade - desconto * 1 + IMPOSTO
correto = (preco * quantidade - desconto) * (1 + IMPOSTO)

print("Sem parênteses:", errado)
print("Com parênteses:", correto)
```

```saida
Sem parênteses: 225.1
Com parênteses: 247.50000000000003
```

**Análise.** Na versão sem parênteses, o imposto virou uma soma de 10 centavos. O resultado parece plausível, e por isso é perigoso. O valor correto exibe a imprecisão típica do `float`, vista em [Números decimais](06-decimais.html#precisao): formate com `.2f` ou use `Decimal`. Dividir em etapas é ainda melhor:

```python
subtotal = 80.00 * 3
com_desconto = subtotal - 15.00
total = com_desconto * (1 + 0.10)
print(f"{total:.2f}")
```

```saida
247.50
```

## Armadilhas {#armadilhas}

**Sinal negativo e potência.** `-2 ** 2` é `-4`: a potência é calculada antes do sinal. Para elevar o número negativo, `(-2) ** 2`.

**`not` com comparação.** `not a == b` significa `not (a == b)`. É mais claro escrever `a != b`.

**`and` antes de `or`.** `A or B and C` significa `A or (B and C)`.

```python
promocao = True
tem_estoque = False
cliente_vip = True

print(cliente_vip or promocao and tem_estoque)
print((cliente_vip or promocao) and tem_estoque)
```

```saida
True
False
```

Na primeira, um cliente VIP compraria um produto sem estoque.

## Boas práticas {#boas-praticas}

- Prefira variáveis intermediárias a expressões com muitos parênteses.
- Ao misturar `and` e `or`, use parênteses sempre.
- Confira expressões novas com valores fáceis de calcular de cabeça.

## Exercícios {#exercicios}

:::exercicio basico Calcule sem executar
1. `5 + 2 * 3 ** 2`
2. `20 // 3 * 2 + 1`
3. `10 % 4 + 6 / 3`
4. `3 + 4 > 5 and 2 * 2 == 4`

:::solucao
1. 3 ** 2 = 9; 2 * 9 = 18; 5 + 18 = **23**
2. 20 // 3 = 6; 6 * 2 = 12; 12 + 1 = **13**
3. 10 % 4 = 2; 6 / 3 = 2.0; 2 + 2.0 = **4.0**
4. 7 > 5 é `True`; 4 == 4 é `True`; o resultado é **`True`**
:::
:::

:::exercicio intermediario Traduza a fórmula
Escreva em Python e calcule com a = 1, b = -5 e c = 6:

x = (−b + √(b² − 4ac)) / 2a

Atenção: em `/ 2 * a` há uma armadilha.

:::solucao
```python
a, b, c = 1, -5, 6

delta = b ** 2 - 4 * a * c
x1 = (-b + delta ** 0.5) / (2 * a)
x2 = (-b - delta ** 0.5) / (2 * a)

print(x1, x2)
```

```saida
3.0 2.0
```

`/ 2 * a` dividiria por 2 e depois **multiplicaria** por `a`, porque os dois operadores têm a mesma prioridade. Com `a = 1` o erro não apareceria no teste. Teste também com `a = 2, b = -14, c = 24`, cujas raízes são 4 e 3.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Operadores aritméticos e de atribuição](10-operadores-aritmeticos.html)
- [Operadores relacionais e lógicos](11-operadores-relacionais-e-logicos.html)
- Documentação oficial: [tabela completa de precedência](https://docs.python.org/pt-br/3/reference/expressions.html#operator-precedence)

=== modulos/02-fundamentos/13-input.html | Entrada de dados com input() | Pedir informações a quem usa o programa, sabendo exatamente o que a função devolve.
## O que é {#o-que-e}

`input()` é a função que pausa o programa, espera uma linha digitada no terminal e devolve o que foi escrito **como texto**.

```python entrada="Rafael"
nome = input("Qual é o seu nome? ")
print("Olá,", nome)
```

```saida
Qual é o seu nome? Rafael
Olá, Rafael
```

## Por que existe {#por-que-existe}

Com valores fixos no código, cada caso novo exige editar o programa. Com `input`, a mesma versão atende qualquer pessoa.

## Como funciona {#como-funciona}

<figure class="diagrama"><svg viewBox="0 0 700 150" role="img" aria-label="Sequência do input: mostrar a mensagem, esperar, receber o texto e devolver uma string">
<rect class="d-caixa" x="10" y="30" width="150" height="60" rx="6"/><text class="meio" x="85" y="56">mostra a</text><text class="meio" x="85" y="74">mensagem</text><path class="d-seta" d="M160 60H187"/>
<rect class="d-aqui" x="190" y="30" width="150" height="60" rx="6"/><text class="meio" x="265" y="56">pausa e espera</text><text class="meio" x="265" y="74">a tecla Enter</text><path class="d-seta" d="M340 60H367"/>
<rect class="d-caixa" x="370" y="30" width="150" height="60" rx="6"/><text class="meio" x="445" y="56">remove a quebra</text><text class="meio" x="445" y="74">de linha final</text><path class="d-seta" d="M520 60H547"/>
<rect class="d-azul" x="550" y="30" width="140" height="60" rx="6"/><text class="meio" x="620" y="56">devolve</text><text class="meio" x="620" y="74">sempre um str</text>
<text class="meio peq" x="265" y="118">nada mais é executado enquanto isso</text>
</svg><figcaption>O tipo devolvido não depende do que foi digitado. "25" continua sendo texto.</figcaption></figure>

O argumento é a mensagem exibida. Termine-a com um espaço, ou o texto digitado ficará colado nela. Se ninguém guardar o resultado, ele se perde: `input("Nome: ")` sozinho lê e descarta.

## Receber números {#numeros}

Converta o resultado:

```python entrada="25|1.72"
idade = int(input("Idade: "))
altura = float(input("Altura (ex.: 1.75): "))

print("Daqui a 10 anos você terá", idade + 10)
print("Altura em cm:", altura * 100)
```

```saida
Idade: 25
Altura (ex.: 1.75): 1.72
Daqui a 10 anos você terá 35
Altura em cm: 172.0
```

`int(input(...))` é lido de dentro para fora: primeiro `input` devolve `"25"`, depois `int` transforma em `25`.

Sem a conversão, o defeito pode ser silencioso:

```python entrada="4"
numero = input("Número: ")
print("O dobro é", numero * 2)
```

```saida
Número: 4
O dobro é 44
```

Nenhum erro, e o resultado está errado: o texto foi repetido.

## Receber textos {#textos}

Remova espaços acidentais e, se for comparar, padronize as maiúsculas:

```python entrada="  S "
resposta = input("Deseja continuar? (s/n) ").strip().lower()

if resposta == "s":
    print("Continuando")
else:
    print("Encerrando")
```

```saida
Deseja continuar? (s/n)   S 
Continuando
```

## Vários valores em uma linha {#varios-valores}

`split()` separa o texto nos espaços:

```python entrada="15 08 2027"
dia, mes, ano = input("Data (dd mm aaaa): ").split()
print("Dia:", dia)
print("Mês:", mes)
print("Ano:", ano)
```

```saida
Data (dd mm aaaa): 15 08 2027
Dia: 15
Mês: 08
Ano: 2027
```

Para números, `map` aplica a conversão a cada pedaço (o recurso é detalhado no módulo 9):

```python entrada="7,5 8 6,5"
texto = input("Três notas: ").replace(",", ".")
n1, n2, n3 = map(float, texto.split())
print("Média:", (n1 + n2 + n3) / 3)
```

```saida
Três notas: 7,5 8 6,5
Média: 7.333333333333333
```

A quantidade precisa coincidir. Com duas notas, ocorre `ValueError: not enough values to unpack (expected 3, got 2)`.

## Exemplo prático: índice de massa corporal {#exemplo-pratico}

```python arquivo="imc.py" entrada="Lúcia|68,5|1,65"
print("Cálculo de IMC")
print("-" * 30)

nome = input("Nome: ").strip()
peso = float(input("Peso em kg (ex.: 70,5): ").replace(",", "."))
altura = float(input("Altura em metros (ex.: 1,75): ").replace(",", "."))

imc = peso / altura ** 2

print("-" * 30)
print(f"{nome}, seu IMC é {imc:.1f}")
```

```saida
Cálculo de IMC
------------------------------
Nome: Lúcia
Peso em kg (ex.: 70,5): 68,5
Altura em metros (ex.: 1,75): 1,65
------------------------------
Lúcia, seu IMC é 25.2
```

**Análise.**

- Cada mensagem informa a unidade e traz um exemplo. É a forma mais simples de reduzir erros de digitação.
- `.replace(",", ".")` é aplicado ao texto, antes da conversão, e permite digitar no formato brasileiro.
- `altura ** 2` é calculado antes da divisão, pela precedência.
- Se a altura for digitada em centímetros, o resultado será absurdo (0,0), sem erro. Verificar limites plausíveis é assunto de [Validação](23-validacao.html).

O IMC é um indicador estatístico simples e serve aqui como exemplo de cálculo, não como diagnóstico.

## Quando não usar input {#quando-nao-usar}

| Situação | Alternativa |
|---|---|
| Senhas | `getpass.getpass()`, que não mostra o que é digitado |
| Muitos dados | Ler de um arquivo ([módulo 6](/modulos/06-strings-datas-arquivos/06-leitura-de-arquivos.html)) |
| Programas que rodam sozinhos | Argumentos de linha de comando ou configuração (módulos 8 e 11) |
| Páginas web | Formulários (módulo 14) |

`input` pertence a programas de terminal. Os conceitos de receber, converter e validar valem para todos os outros.

## Erros comuns {#erros-comuns}

**Esquecer a conversão**, como visto acima.

**Fechar parênteses de menos.** `int(input("Idade: ")` tem dois abertos e um fechado. O erro de sintaxe pode ser indicado em outra linha.

**Converter cedo demais.** `int(input("CEP: "))` elimina o zero à esquerda.

**O programa "travou".** O cursor parado, sem mensagem, costuma ser um `input()` sem texto esperando por você.

**`EOFError`.** Aparece quando o programa roda em um ambiente sem teclado, como o painel de saída de alguns editores. Execute no terminal.

## Boas práticas {#boas-praticas}

- Diga o que digitar, em que unidade e em que formato.
- Use `.strip()` em toda entrada de texto.
- Converta na mesma linha da leitura, e valide logo em seguida.

## Exercícios {#exercicios}

:::exercicio basico Apresentação
Pergunte o nome, a cidade e o ano de nascimento. Mostre uma frase com os três dados e a idade que a pessoa completa em 2027.

:::solucao
```python entrada="Igor|Belém|1999"
nome = input("Nome: ").strip()
cidade = input("Cidade: ").strip()
ano_nascimento = int(input("Ano de nascimento: "))

idade = 2027 - ano_nascimento
print(f"{nome}, de {cidade}, completa {idade} anos em 2027.")
```

```saida
Nome: Igor
Cidade: Belém
Ano de nascimento: 1999
Igor, de Belém, completa 28 anos em 2027.
```

Escrever 2027 no código faz o programa envelhecer. No [módulo 6](/modulos/06-strings-datas-arquivos/04-date-time-datetime.html) você obterá o ano atual com `datetime`.
:::
:::

:::exercicio intermediario Horas trabalhadas
Leia o horário de entrada e o de saída no formato `08:30` e calcule quanto tempo a pessoa trabalhou, em horas e minutos. Suponha que os dois horários são do mesmo dia.

:::solucao
```python entrada="08:45|17:20"
h1, m1 = input("Entrada (hh:mm): ").split(":")
h2, m2 = input("Saída (hh:mm): ").split(":")

inicio = int(h1) * 60 + int(m1)
fim = int(h2) * 60 + int(m2)
duracao = fim - inicio

print("Trabalhou", duracao // 60, "h e", duracao % 60, "min")
```

```saida
Entrada (hh:mm): 08:45
Saída (hh:mm): 17:20
Trabalhou 8 h e 35 min
```

O segredo é converter tudo para uma única unidade, minutos, fazer a conta e só então separar de novo. Subtrair horas e minutos separadamente daria 9 h e -25 min.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Conversão de tipos](09-conversao-de-tipos.html)
- [Validação de entradas](23-validacao.html)
- Documentação oficial: [`input`](https://docs.python.org/pt-br/3/library/functions.html#input) e [módulo `getpass`](https://docs.python.org/pt-br/3/library/getpass.html)

=== modulos/02-fundamentos/14-print.html | Saída de dados com print() | Mostrar resultados que uma pessoa entenda, e usar o print também como ferramenta de investigação.
## O que é {#o-que-e}

`print()` envia texto para a saída do programa, normalmente o terminal. Você a conheceu no [primeiro programa](/modulos/01-introducao/04-hello-world.html). Este capítulo mostra como ela funciona por completo.

## Sintaxe {#sintaxe}

```texto
print(valor1, valor2, ..., sep=" ", end="\n")
```

| Parte | Função | Padrão |
|---|---|---|
| Valores | O que será exibido, em qualquer quantidade e de qualquer tipo | Nenhum (linha em branco) |
| `sep` | O que vai **entre** os valores | Um espaço |
| `end` | O que vai **depois** do último | Uma quebra de linha |

## Como funciona {#como-funciona}

Para cada valor, `print` faz a conversão para texto, como `str(valor)`. Depois junta tudo com `sep` e acrescenta `end`. É por isso que aceita números sem conversão, ao contrário do operador `+`:

```python
total = 3
print("Itens:", total)
print("Itens: " + str(total))
print(f"Itens: {total}")
```

```saida
Itens: 3
Itens: 3
Itens: 3
```

| Forma | Vantagem | Limitação |
|---|---|---|
| Vírgulas | Simples, aceita qualquer tipo | O espaço entre os valores é automático |
| Concatenação com `+` | Controle total dos espaços | Exige `str()` e fica longa |
| f-string | Legível e com formatação | Nenhuma relevante |

Para mensagens com mais de um valor, prefira a [f-string](15-f-strings.html).

## Controlar separador e final {#sep-end}

```python
print(2027, 3, 9, sep="-")
print("a", "b", "c", sep="")
print("um", "dois", "três", sep="\n")
```

```saida
2027-3-9
abc
um
dois
três
```

`end` permite continuar na mesma linha:

```python
for numero in range(1, 6):
    print(numero, end=" ")
print()
print("Linha nova")
```

```saida
1 2 3 4 5 
Linha nova
```

O `print()` vazio depois da repetição fecha a linha. Sem ele, "Linha nova" apareceria ao lado do 5.

## Montar saídas legíveis {#legibilidade}

```python arquivo="extrato.py"
LARGURA = 34

print("=" * LARGURA)
print("EXTRATO".center(LARGURA))
print("=" * LARGURA)
print("Salário".ljust(20, "."), "3500.00".rjust(13))
print("Aluguel".ljust(20, "."), "-1200.00".rjust(13))
print("Mercado".ljust(20, "."), "-845.30".rjust(13))
print("-" * LARGURA)
print("Saldo".ljust(20), "1454.70".rjust(13))
```

```saida
==================================
             EXTRATO
==================================
Salário.............       3500.00
Aluguel.............      -1200.00
Mercado.............       -845.30
----------------------------------
Saldo                      1454.70
```

**Análise.** `ljust`, `rjust` e `center` completam um texto até a largura indicada, alinhando à esquerda, à direita ou ao centro. O segundo argumento é o caractere de preenchimento. Valores ficam alinhados à direita para que as casas decimais coincidam. A constante `LARGURA` mantém tudo consistente.

## print não é return {#nao-e-return}

`print` **mostra** um valor, mas não o **entrega** ao programa. Ela devolve `None`:

```python
resultado = print("Processando")
print(resultado)
```

```saida
Processando
None
```

A distinção será central no [módulo 4](/modulos/04-funcoes/03-return.html), quando você criar as próprias funções.

## print como ferramenta de investigação {#investigacao}

Para entender por que um cálculo está errado, mostre os valores intermediários. A f-string com `=` exibe a expressão e o valor:

```python
preco = 120
quantidade = 3
desconto = 0.15

subtotal = preco * quantidade
print(f"{subtotal=}")
print(f"{subtotal * desconto=}")
total = subtotal - subtotal * desconto
print(f"{total=}")
```

```saida
subtotal=360
subtotal * desconto=54.0
total=306.0
```

Remova essas linhas ao terminar. Quando os valores a observar são muitos, o [depurador do VS Code](24-desenvolvimento-de-algoritmos.html#depurador) mostra todos sem mudar o código.

## Exemplo prático: barra de progresso {#exemplo-pratico}

O caractere `\r` leva o cursor de volta ao início da linha sem pular para a próxima. O próximo `print` escreve por cima:

```python arquivo="progresso.py" pular="1"
import time

ETAPAS = 20

for feito in range(1, ETAPAS + 1):
    barra = "#" * feito + "." * (ETAPAS - feito)
    percentual = feito * 100 // ETAPAS
    print(f"\r[{barra}] {percentual}%", end="", flush=True)
    time.sleep(0.1)

print("\nConcluído")
```

**Análise.** Execute no terminal para ver a barra avançar. `end=""` impede a quebra de linha, e `flush=True` obriga o texto a aparecer imediatamente. Normalmente, o Python acumula a saída e a envia em blocos, por eficiência. `time.sleep(0.1)` simula um trabalho demorado.

## Erros comuns {#erros-comuns}

**Esquecer a vírgula entre os valores.** `print("Total" total)` gera `SyntaxError`.

**Vírgula dentro das aspas.** `print("Total:, total")` mostra literalmente `Total:, total`.

**Espaço antes da pontuação.** `print("Olá", nome, "!")` mostra `Olá Ana !`. Com f-string: `print(f"Olá {nome}!")`.

**Concatenar número com `+`.** Gera `TypeError`.

## Boas práticas {#boas-praticas}

- Identifique cada valor: rótulo e unidade.
- Alinhe números à direita e textos à esquerda.
- Não use `print` para avisar de erros graves em sistemas. Para isso existem exceções e logs.

## Exercícios {#exercicios}

:::exercicio basico Uma chamada só
Com um único `print` e usando `sep`, produza `ana@exemplo.com` a partir de `"ana"` e `"exemplo.com"`. Com outro, produza `10 > 20 > 30`.

:::solucao
```python
print("ana", "exemplo.com", sep="@")
print(10, 20, 30, sep=" > ")
```

```saida
ana@exemplo.com
10 > 20 > 30
```
:::
:::

:::exercicio intermediario Tabela de preços
Mostre três produtos com nome à esquerda e preço à direita, em colunas alinhadas de 15 e 10 caracteres, usando `ljust` e `rjust`. Acrescente um cabeçalho.

:::solucao
```python
print("Produto".ljust(15) + "Preço".rjust(10))
print("-" * 25)
print("Caderno".ljust(15) + "18.90".rjust(10))
print("Caneta azul".ljust(15) + "2.50".rjust(10))
print("Mochila".ljust(15) + "159.00".rjust(10))
```

```saida
Produto             Preço
-------------------------
Caderno             18.90
Caneta azul          2.50
Mochila            159.00
```

Os preços estão como texto. Se fossem números, `(2.50).rjust` não existiria. O [próximo capítulo](15-f-strings.html) mostra como alinhar e formatar números diretamente.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Formatação de strings e f-strings](15-f-strings.html)
- [Erros de sintaxe e erros de execução](/modulos/01-introducao/12-erros.html#metodo): o `print` no método de correção
- Documentação oficial: [`print`](https://docs.python.org/pt-br/3/library/functions.html#print)

=== modulos/02-fundamentos/15-f-strings.html | Formatação de strings e f-strings | Inserir valores em textos e controlar casas decimais, alinhamento, milhares e porcentagens.
## O que é {#o-que-e}

Uma **f-string** é uma string com a letra `f` antes das aspas. Tudo o que estiver entre chaves é avaliado como código Python, e o resultado é inserido no texto.

```python
produto = "Teclado"
preco = 129.9
print(f"{produto} custa R$ {preco}")
print(f"Com 10% de desconto: R$ {preco * 0.9:.2f}")
```

```saida
Teclado custa R$ 129.9
Com 10% de desconto: R$ 116.91
```

## Por que existe {#por-que-existe}

A concatenação obriga a converter cada número e a abrir e fechar aspas várias vezes. Compare:

```python
nome = "Ana"
pontos = 87
posicao = 3

print("Jogador " + nome + " fez " + str(pontos) + " pontos e ficou em " + str(posicao) + "º")
print(f"Jogador {nome} fez {pontos} pontos e ficou em {posicao}º")
```

```saida
Jogador Ana fez 87 pontos e ficou em 3º
Jogador Ana fez 87 pontos e ficou em 3º
```

Na segunda linha o texto pode ser lido de uma vez, com os valores em seus lugares.

## Sintaxe {#sintaxe}

```texto
f"texto {expressão:formato} texto"
```

A expressão pode ser uma variável, um cálculo ou uma chamada. O **formato**, depois dos dois-pontos, é opcional e descreve a aparência.

<figure class="diagrama"><svg viewBox="0 0 700 175" role="img" aria-label="Partes do formato: maior que alinha à direita, 10 é a largura, vírgula separa milhares, ponto 2 define casas e f indica decimal">
<text class="meio mono" style="font-size:24px" x="350" y="78">{total:&gt;12,.2f}</text>
<path class="d-linha" d="M289 86V108H140V120"/><text class="meio" x="140" y="138">expressão</text>
<path class="d-linha" d="M344 86V96H265V120"/><text class="meio" x="265" y="138">alinhamento</text><text class="meio peq" x="265" y="157">à direita</text>
<path class="d-linha" d="M365 86V120"/><text class="meio" x="365" y="138">largura</text><text class="meio peq" x="365" y="157">12 caracteres</text>
<path class="d-linha" d="M387 50V34"/><text class="meio" x="387" y="24">milhares</text>
<path class="d-linha" d="M409 86V96H470V120"/><text class="meio" x="470" y="138">casas</text><text class="meio peq" x="470" y="157">duas</text>
<path class="d-linha" d="M430 86V90H580V120"/><text class="meio" x="580" y="138">tipo</text><text class="meio peq" x="580" y="157">decimal fixo</text>
</svg><figcaption>O formato é lido da esquerda para a direita. Você usa só as partes de que precisa.</figcaption></figure>

## Formatos mais usados {#formatos}

| Objetivo | Formato | Exemplo | Resultado |
|---|---|---|---|
| Duas casas decimais | `.2f` | `f"{3.14159:.2f}"` | `3.14` |
| Sem casas decimais | `.0f` | `f"{7.8:.0f}"` | `8` |
| Separador de milhares | `,` | `f"{1234567:,}"` | `1,234,567` |
| Milhares e casas | `,.2f` | `f"{1234.5:,.2f}"` | `1,234.50` |
| Porcentagem | `.1%` | `f"{0.256:.1%}"` | `25.6%` |
| Zeros à esquerda | `03d` | `f"{7:03d}"` | `007` |
| Alinhar à direita | `>10` | `f"{'oi':>10}"` | `        oi` |
| Alinhar à esquerda | `<10` | `f"{'oi':<10}"` | `oi        ` |
| Centralizar | `^10` | `f"{'oi':^10}"` | `    oi    ` |
| Preencher | `*^10` | `f"{'oi':*^10}"` | `****oi****` |
| Sinal sempre visível | `+` | `f"{5:+}"` | `+5` |

Detalhes que valem nota:

- `.1%` multiplica por 100 e acrescenta o símbolo. Use com frações (`0.256`), e não com `25.6`.
- O formato muda só a **aparência**. A variável mantém todas as casas.
- `f` arredonda o valor guardado na memória. Com a imprecisão do `float`, um `2.675` aparece como `2.67`.

## Formato brasileiro {#formato-brasileiro}

O formato `,` usa o padrão dos Estados Unidos. Para trocar os separadores, use um caractere temporário:

```python
valor = 1234567.891

americano = f"{valor:,.2f}"
brasileiro = americano.replace(",", "_").replace(".", ",").replace("_", ".")

print(americano)
print("R$", brasileiro)
```

```saida
1,234,567.89
R$ 1.234.567,89
```

Sem o passo intermediário, a segunda troca desfaria a primeira. No módulo 4 você colocará esse trecho em uma [função](/modulos/04-funcoes/03-return.html#exercicios) e o escreverá uma única vez.

## Aspas, chaves e várias linhas {#detalhes}

```python
aluno = "Bia"
print(f"Aluna: {aluno.upper()}")
print(f"Chaves literais: {{exemplo}}")
print(
    f"Texto longo dividido em partes "
    f"para {aluno} ler melhor."
)
```

```saida
Aluna: BIA
Chaves literais: {exemplo}
Texto longo dividido em partes para Bia ler melhor.
```

Chaves dobradas mostram uma chave. A partir do Python 3.12, as aspas internas podem ser iguais às externas, como em `f"{"oi":>5}"`. Em versões anteriores, alterne entre simples e duplas.

## Exemplo prático: nota de venda {#exemplo-pratico}

```python arquivo="nota.py"
cliente = "Padaria Sol Nascente"
numero = 42
itens = [
    ("Farinha 25 kg", 4, 98.5),
    ("Fermento 500 g", 12, 14.9),
    ("Açúcar 10 kg", 3, 39.0),
]
TAXA = 0.06

print(f"Pedido nº {numero:05d} | {cliente}")
print(f"{'Item':<18}{'Qtd':>5}{'Unit.':>10}{'Total':>12}")
print("-" * 45)

subtotal = 0
for descricao, quantidade, unitario in itens:
    total_item = quantidade * unitario
    subtotal += total_item
    print(f"{descricao:<18}{quantidade:>5}{unitario:>10.2f}{total_item:>12.2f}")

imposto = subtotal * TAXA
print("-" * 45)
print(f"{'Subtotal':<33}{subtotal:>12.2f}")
print(f"{f'Imposto ({TAXA:.0%})':<33}{imposto:>12.2f}")
print(f"{'TOTAL':<33}{subtotal + imposto:>12.2f}")
```

```saida
Pedido nº 00042 | Padaria Sol Nascente
Item                Qtd     Unit.       Total
---------------------------------------------
Farinha 25 kg         4     98.50      394.00
Fermento 500 g       12     14.90      178.80
Açúcar 10 kg          3     39.00      117.00
---------------------------------------------
Subtotal                               689.80
Imposto (6%)                            41.39
TOTAL                                  731.19
```

**Análise.**

- O cabeçalho e as linhas usam as mesmas larguras (18, 5, 10 e 12). É isso que forma as colunas.
- `{unitario:>10.2f}` combina alinhamento, largura e casas decimais.
- Na linha do imposto há uma f-string dentro de outra: a interna monta o rótulo, e a externa o alinha. Se ficar difícil de ler, crie uma variável antes.
- A estrutura `for descricao, quantidade, unitario in itens` percorre a lista e será explicada [no módulo 3](/modulos/03-estruturas-de-dados/05-tuplas.html#desempacotamento).

## Formas antigas {#formas-antigas}

Você encontrará em código existente:

```python
nome, nota = "Leo", 8.456
print("%s tirou %.1f" % (nome, nota))
print("{} tirou {:.1f}".format(nome, nota))
print(f"{nome} tirou {nota:.1f}")
```

```saida
Leo tirou 8.5
Leo tirou 8.5
Leo tirou 8.5
```

Saiba reconhecê-las, mas escreva f-strings, disponíveis desde o Python 3.6. O `format` ainda é útil quando o modelo do texto vem de fora do código, como de um arquivo.

## Erros comuns {#erros-comuns}

**Esquecer o `f`.** Não há erro, e as chaves aparecem na tela:

```python
total = 50
print("Total: {total}")
```

```saida
Total: {total}
```

**Formato numérico em texto.**

```repl
>>> f"{'12.5':.2f}"
Traceback (most recent call last):
  ...
ValueError: Unknown format code 'f' for object of type 'str'
```

Converta antes: `f"{float('12.5'):.2f}"`.

**Usar o texto formatado em contas.** `f"{valor:.2f}"` é uma string. Calcule com `valor` e formate só para exibir.

## Boas práticas {#boas-praticas}

- Mantenha as expressões dentro das chaves curtas. Cálculos longos merecem uma variável.
- Guarde larguras em constantes quando a tabela tiver muitas linhas.
- Nunca monte comandos SQL com f-strings. O motivo, a injeção de SQL, está nos módulos 10 e 15.

## Exercícios {#exercicios}

:::exercicio basico Formate
A partir de `valor = 9876.543`, produza: (1) `9876.54`; (2) `9,876.5`; (3) `009877` (seis dígitos, sem casas).

:::solucao
```python
valor = 9876.543

print(f"{valor:.2f}")
print(f"{valor:,.1f}")
print(f"{valor:06.0f}")
```

```saida
9876.54
9,876.5
009877
```

Em `06.0f`, o `0` inicial pede preenchimento com zeros, `6` é a largura total e `.0f` elimina as casas.
:::
:::

:::exercicio intermediario Relatório de metas
Três vendedores têm vendas e metas: Ana, 45200 de 50000; Bruno, 61800 de 60000; Carla, 38750 de 55000. Mostre uma tabela com nome, vendas com separador de milhar e percentual atingido com uma casa.

:::solucao
```python
print(f"{'Nome':<8}{'Vendas':>10}{'Meta':>9}")
print(f"{'Ana':<8}{45200:>10,}{45200 / 50000:>9.1%}")
print(f"{'Bruno':<8}{61800:>10,}{61800 / 60000:>9.1%}")
print(f"{'Carla':<8}{38750:>10,}{38750 / 55000:>9.1%}")
```

```saida
Nome        Vendas     Meta
Ana         45,200    90.4%
Bruno       61,800   103.0%
Carla       38,750    70.5%
```

A divisão resulta em uma fração, como 0,904, e o formato `%` cuida da multiplicação por 100. As larguras iguais em todas as linhas é que alinham as colunas. Com o [`for`](19-for-e-range.html), as três linhas repetidas virarão uma.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Saída de dados com print()](14-print.html)
- [Números decimais (float)](06-decimais.html#arredondar): arredondar e formatar são coisas diferentes
- Documentação oficial: [f-strings](https://docs.python.org/pt-br/3/tutorial/inputoutput.html#formatted-string-literals) e [minilinguagem de formato](https://docs.python.org/pt-br/3/library/string.html#format-specification-mini-language)

=== modulos/02-fundamentos/16-condicionais.html | Condicionais: if, elif e else | Executar um trecho ou outro conforme uma condição. É aqui que os programas começam a reagir aos dados.
## O que é {#o-que-e}

Uma **estrutura condicional** executa um bloco de código somente se uma condição for verdadeira. Em Python, ela é formada por `if` ("se"), `elif` ("senão, se") e `else` ("senão").

## Por que existe {#por-que-existe}

Um programa puramente sequencial faz sempre a mesma coisa. Situações reais têm regras: cobrar frete *se* a compra for pequena, bloquear o acesso *se* a senha estiver errada.

## Sintaxe {#sintaxe}

```texto
if condição_1:
    bloco executado se condição_1 for verdadeira
elif condição_2:
    bloco executado se condição_1 for falsa e condição_2 for verdadeira
else:
    bloco executado se nenhuma for verdadeira
```

- `if` é obrigatório e aparece uma vez.
- `elif` é opcional e pode se repetir quantas vezes for preciso.
- `else` é opcional, aparece no máximo uma vez, no final, e não tem condição.
- Cada linha termina em dois-pontos, e os blocos são [recuados](/modulos/01-introducao/10-estrutura-e-indentacao.html).

## Condicional simples {#simples}

```python
estoque = 3
if estoque < 5:
    print("Repor o produto")
print("Verificação concluída")
```

```saida
Repor o produto
Verificação concluída
```

Se a condição for falsa, o bloco é pulado e o programa segue.

## Duas alternativas: if e else {#else}

```python
saldo = 150
saque = 200

if saque <= saldo:
    saldo = saldo - saque
    print("Saque realizado")
else:
    print("Saldo insuficiente")
print("Saldo:", saldo)
```

```saida
Saldo insuficiente
Saldo: 150
```

Exatamente um dos blocos é executado, nunca os dois.

## Várias alternativas: elif {#elif}

As condições são testadas de cima para baixo. O Python executa o bloco da **primeira** que for verdadeira e ignora as demais:

:::rastreador

```python
media = 7.5
if media >= 9:
    conceito = "Excelente"
elif media >= 7:
    conceito = "Aprovado"
elif media >= 5:
    conceito = "Recuperação"
else:
    conceito = "Reprovado"
print(conceito)
```

```passos
A média é 7.5.
7.5 >= 9 é falso. O bloco é pulado e a próxima condição será testada.
7.5 >= 7 é verdadeiro. Este é o bloco que será executado.
conceito recebe "Aprovado".
A condição media >= 5 também seria verdadeira, mas nem chegou a ser testada. A execução foi direto para depois da estrutura.
```

:::

<figure class="diagrama"><svg viewBox="0 0 700 330" role="img" aria-label="Fluxo do if com dois elif e um else: cada condição falsa leva à próxima">
<path class="d-azul" d="M170 10L280 45L170 80L60 45Z"/><text class="meio mono" x="170" y="50">media &gt;= 9?</text><path class="d-seta" d="M280 45H377"/><text class="peq" x="300" y="37">sim</text><rect class="d-caixa" x="380" y="26" width="160" height="38" rx="6"/><text class="meio" x="460" y="50">Excelente</text>
<path class="d-seta" d="M170 80V97"/><text class="peq" x="178" y="94">não</text>
<path class="d-azul" d="M170 100L280 135L170 170L60 135Z"/><text class="meio mono" x="170" y="140">media &gt;= 7?</text><path class="d-seta" d="M280 135H377"/><text class="peq" x="300" y="127">sim</text><rect class="d-caixa" x="380" y="116" width="160" height="38" rx="6"/><text class="meio" x="460" y="140">Aprovado</text>
<path class="d-seta" d="M170 170V187"/><text class="peq" x="178" y="184">não</text>
<path class="d-azul" d="M170 190L280 225L170 260L60 225Z"/><text class="meio mono" x="170" y="230">media &gt;= 5?</text><path class="d-seta" d="M280 225H377"/><text class="peq" x="300" y="217">sim</text><rect class="d-caixa" x="380" y="206" width="160" height="38" rx="6"/><text class="meio" x="460" y="230">Recuperação</text>
<path class="d-seta" d="M170 260V301H377"/><text class="peq" x="178" y="280">não (else)</text><rect class="d-caixa" x="380" y="282" width="160" height="38" rx="6"/><text class="meio" x="460" y="306">Reprovado</text>
<path class="d-linha" d="M540 45H600V301H540M540 135H600M540 225H600"/><path class="d-seta" d="M600 170H650"/><text class="meio peq" x="668" y="174">segue</text>
</svg><figcaption>Chegar ao segundo teste já significa que o primeiro falhou. Por isso não é preciso escrever media &gt;= 7 and media &lt; 9.</figcaption></figure>

### A ordem importa {#ordem}

Começar pela condição mais ampla torna as outras inalcançáveis:

```python
media = 9.5
if media >= 5:
    print("Recuperação")
elif media >= 7:
    print("Aprovado")
elif media >= 9:
    print("Excelente")
```

```saida
Recuperação
```

Vá da condição **mais restritiva para a menos restritiva**.

### elif ou vários if? {#elif-ou-if}

| Use | Quando | Exemplo |
|---|---|---|
| `if` / `elif` / `else` | As opções se excluem | Faixa de idade, conceito, tipo de cliente |
| `if` independentes | Várias podem valer ao mesmo tempo | Adicionais de um pedido, lista de alertas |

```python
total = 100
embrulho = True
entrega_expressa = True

if embrulho:
    total += 8
if entrega_expressa:
    total += 25
print(total)
```

```saida
133
```

Com `elif` no segundo teste, a entrega expressa não seria cobrada de quem pediu embrulho.

## Condições compostas {#compostas}

Os [operadores lógicos](11-operadores-relacionais-e-logicos.html) combinam testes em uma condição só:

```python
idade = 17
acompanhado = True

if idade >= 18 or (idade >= 16 and acompanhado):
    print("Entrada permitida")
else:
    print("Entrada não permitida")
```

```saida
Entrada permitida
```

## Exemplo prático: conta de água {#exemplo-pratico}

A tarifa é progressiva. Cada faixa de consumo tem um preço, e ele vale apenas para os metros cúbicos **daquela faixa**:

| Faixa | Preço por m³ |
|---|---|
| Até 10 m³ | Tarifa mínima de R$ 40,00 |
| De 11 a 20 m³ | R$ 6,00 por m³ que passar de 10 |
| Acima de 20 m³ | R$ 9,00 por m³ que passar de 20 |

```python arquivo="conta_agua.py" entrada="26"
TARIFA_MINIMA = 40.00
PRECO_FAIXA_2 = 6.00
PRECO_FAIXA_3 = 9.00

consumo = int(input("Consumo em m³: "))

if consumo <= 10:
    valor = TARIFA_MINIMA
elif consumo <= 20:
    valor = TARIFA_MINIMA + (consumo - 10) * PRECO_FAIXA_2
else:
    valor = TARIFA_MINIMA + 10 * PRECO_FAIXA_2 + (consumo - 20) * PRECO_FAIXA_3

print(f"Valor da conta: R$ {valor:.2f}")
```

```saida
Consumo em m³: 26
Valor da conta: R$ 154.00
```

**Análise.** Para 26 m³: 40,00 da mínima, 10 × 6,00 da segunda faixa inteira e 6 × 9,00 da terceira, somando 154,00. O engano mais comum é cobrar todo o consumo pelo preço da última faixa. Quem gastasse 21 m³ pagaria muito mais do que quem gastou 20. O imposto de renda usa a mesma lógica.

**Casos de teste:** 0, 10, 11, 20 e 21. São os limites das faixas, e os valores esperados são 40, 40, 46, 100 e 109.

## Quando a lista de opções é longa {#alternativas}

Muitos `elif` comparando a mesma variável com valores fixos podem ser substituídos por um [dicionário](/modulos/03-estruturas-de-dados/07-dicionarios.html) (módulo 3) ou por `match` (módulo 9). Uma prévia:

```python
operacao = "vendas"
ramais = {"vendas": 201, "suporte": 305, "financeiro": 118}
print(ramais.get(operacao, "setor não encontrado"))
```

```saida
201
```

Para três ou quatro opções, `elif` continua sendo a escolha mais clara.

## Erros comuns {#erros-comuns}

**Esquecer os dois-pontos** ou o recuo. O Python avisa: `expected ':'` ou `expected an indented block`.

**Escrever `else` com condição.** `else media < 5:` é inválido. Se há condição, use `elif`.

**Colocar algo entre os blocos.** Um comando sem recuo entre o `if` e o `else` encerra a estrutura, e o `else` fica solto, gerando `SyntaxError`.

**Repetir a mesma linha em todos os blocos.** Se algo acontece em qualquer caso, coloque fora da estrutura.

**Variável criada só em um dos caminhos:**

```python erro="NameError"
idade = 15
if idade >= 18:
    categoria = "adulto"
print(categoria)
```

Quando a condição é falsa, `categoria` nunca é criada. Acrescente um `else` ou defina um valor antes do `if`.

## Boas práticas {#boas-praticas}

- Trate o caso mais simples ou o inválido primeiro.
- Use `else` para o inesperado: `print("Opção inválida")` evita que um caso não previsto passe em silêncio.
- Se a condição não cabe em uma linha confortável, dê nome às partes.

## Exercícios {#exercicios}

:::exercicio basico Altura mínima
Um brinquedo exige altura de ao menos 1,40 m. Leia a altura e mostre `Pode entrar` ou `Altura insuficiente`. Quem tem exatamente 1,40 m entra.

:::solucao
```python entrada="1.40"
altura = float(input("Altura em metros: "))

if altura >= 1.40:
    print("Pode entrar")
else:
    print("Altura insuficiente")
```

```saida
Altura em metros: 1.40
Pode entrar
```

"Ao menos" inclui o limite, por isso `>=`. Testar com o próprio 1,40 é o que mostra se você escolheu o operador certo.
:::
:::

:::exercicio basico Par ou ímpar
Leia um inteiro e mostre `par` ou `ímpar`. Ele funciona para zero e para negativos?

:::solucao
```python entrada="-7"
numero = int(input("Número inteiro: "))

if numero % 2 == 0:
    print("par")
else:
    print("ímpar")
```

```saida
Número inteiro: -7
ímpar
```

Funciona nos dois casos. Comparar com `== 0` é mais seguro do que com `== 1`, porque vale também nas linguagens em que o resto de um negativo é negativo.
:::
:::

:::exercicio basico Estado da água
Leia a temperatura em graus Celsius e mostre `gelo` abaixo ou igual a 0, `vapor` a partir de 100 e `líquida` entre os dois.

:::solucao
```python entrada="36.5"
temperatura = float(input("Temperatura: "))

if temperatura <= 0:
    print("gelo")
elif temperatura < 100:
    print("líquida")
else:
    print("vapor")
```

```saida
Temperatura: 36.5
líquida
```

O `elif` não precisa repetir `temperatura > 0`. Se o programa chegou até ele, o primeiro teste já falhou. Confira os limites: 0 e 100.
:::
:::

:::exercicio basico Senha com aviso
Guarde uma senha em uma constante e leia a tentativa. Mostre `Acesso liberado` se for igual. Se for diferente, mostre `Senha incorreta` e, **só quando a tentativa estiver vazia**, também `Você não digitou nada`.

:::solucao
```python entrada="abre"
SENHA = "girassol"
tentativa = input("Senha: ")

if tentativa == SENHA:
    print("Acesso liberado")
else:
    print("Senha incorreta")
    if tentativa == "":
        print("Você não digitou nada")
```

```saida
Senha: abre
Senha incorreta
```

O segundo `if` está dentro do `else`, porque só interessa quando a senha está errada. Teste as três situações: certa, errada e vazia.
:::
:::

:::exercicio basico Maior de dois
Leia dois números e informe qual é o maior ou se são iguais.

:::solucao
```python entrada="8|8"
a = float(input("Primeiro: "))
b = float(input("Segundo: "))

if a > b:
    print("O primeiro é maior")
elif b > a:
    print("O segundo é maior")
else:
    print("São iguais")
```

```saida
Primeiro: 8
Segundo: 8
São iguais
```

O caso de igualdade costuma ser esquecido. O `else` só pode significar igualdade, porque as outras duas possibilidades já foram eliminadas.
:::
:::

:::exercicio intermediario Estacionamento em código
Nos [exercícios do módulo 1](/modulos/01-introducao/13-exercicios.html#desafiador), você montou o algoritmo: R$ 8 pela primeira hora, R$ 3 por hora adicional, no máximo R$ 25. Escreva o programa e confira com a tabela de testes que você criou.

:::solucao
```python entrada="7"
horas = int(input("Horas: "))

valor = 8 + (horas - 1) * 3
if valor > 25:
    valor = 25

print("Valor: R$", valor)
```

```saida
Horas: 7
Valor: R$ 25
```

Não há `else`: abaixo do teto, o valor calculado já está certo. Os resultados esperados são 8 para 1 hora, 23 para 6, 25 para 7 e 25 para 24.
:::
:::

:::exercicio intermediario Tipo de triângulo
Leia três lados. Primeiro verifique se formam um triângulo: cada lado deve ser menor que a soma dos outros dois. Se formarem, classifique em equilátero (três iguais), isósceles (dois iguais) ou escaleno (todos diferentes).

:::solucao
```python entrada="5|5|8"
a = float(input("Lado 1: "))
b = float(input("Lado 2: "))
c = float(input("Lado 3: "))

if a >= b + c or b >= a + c or c >= a + b:
    print("Não formam um triângulo")
elif a == b == c:
    print("Equilátero")
elif a == b or a == c or b == c:
    print("Isósceles")
else:
    print("Escaleno")
```

```saida
Lado 1: 5
Lado 2: 5
Lado 3: 8
Isósceles
```

A verificação de validade vem primeiro. O equilátero precisa ser testado antes do isósceles, porque três lados iguais também satisfazem "dois iguais".

Teste também: 3, 3, 3 (equilátero), 3, 4, 5 (escaleno) e 1, 2, 3 (não forma).
:::
:::

:::exercicio desafiador Imposto progressivo
Um imposto fictício tem as faixas: isento até R$ 2.000; 10% sobre o que passar de 2.000 até 4.000; 20% sobre o que passar de 4.000. Leia a renda, calcule o imposto e a **alíquota efetiva** (imposto ÷ renda). Teste com 1.500, 3.000 e 6.000.

:::solucao
```python entrada="6000"
renda = float(input("Renda: "))

if renda <= 2000:
    imposto = 0
elif renda <= 4000:
    imposto = (renda - 2000) * 0.10
else:
    imposto = 2000 * 0.10 + (renda - 4000) * 0.20

print(f"Imposto: {imposto:.2f}, efetiva: {imposto / renda:.1%}")
```

```saida
Renda: 6000
Imposto: 600.00, efetiva: 10.0%
```

Com 1.500, o imposto é 0. Com 3.000, é 100, e a efetiva, 3,3%.

Mesmo na faixa de 20%, a alíquota efetiva é de 10%, porque cada parte da renda é tributada pela própria faixa. Ganhar um real a mais nunca reduz o valor líquido.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Operadores relacionais e lógicos](11-operadores-relacionais-e-logicos.html)
- [Operador ternário](17-operador-ternario.html)
- [Estruturas aninhadas](21-aninhadas.html)
- Documentação oficial: [comando `if`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#if-statements)

=== modulos/02-fundamentos/17-operador-ternario.html | Operador ternário | Escolher entre dois valores em uma única expressão, e reconhecer quando um if comum é melhor.
## O que é {#o-que-e}

O **operador ternário**, chamado oficialmente de *expressão condicional*, produz um de dois valores, conforme uma condição.

```python
idade = 20
situacao = "adulto" if idade >= 18 else "menor"
print(situacao)
```

```saida
adulto
```

O nome "ternário" vem das três partes: o valor se verdadeiro, a condição e o valor se falso.

## Por que existe {#por-que-existe}

Quando o `if` serve só para decidir **qual valor** guardar, a versão tradicional usa quatro linhas e repete o nome da variável:

```python
idade = 20

if idade >= 18:
    situacao = "adulto"
else:
    situacao = "menor"
print(situacao)
```

```saida
adulto
```

O ternário diz o mesmo em uma linha e deixa claro que `situacao` sempre recebe um valor.

## Sintaxe {#sintaxe}

```texto
valor_se_verdadeiro if condição else valor_se_falso
```

A ordem acompanha a fala: "adulto, se tiver 18 ou mais, senão menor". Quem conhece C# ou JavaScript usará o `condição ? a : b`. Em Python a condição fica no meio.

| | `if` tradicional | Ternário |
|---|---|---|
| É | Uma instrução: executa blocos | Uma expressão: produz um valor |
| `else` | Opcional | Obrigatório |
| Pode ser usado dentro de outra expressão | Não | Sim |
| Várias linhas por caso | Sim | Não |

## Como funciona {#como-funciona}

A condição é avaliada primeiro. Depois, **apenas um** dos lados é calculado:

```python
total = 100
pessoas = 0
media = total / pessoas if pessoas > 0 else 0
print(media)
```

```saida
0
```

A divisão por zero não acontece, porque aquele lado nunca é avaliado.

## Exemplos práticos {#exemplos-praticos}

Por ser uma expressão, o ternário cabe dentro de uma f-string ou de uma chamada:

```python
for quantidade in [0, 1, 5]:
    plural = "item" if quantidade == 1 else "itens"
    print(f"Seu carrinho tem {quantidade} {plural}")
```

```saida
Seu carrinho tem 0 itens
Seu carrinho tem 1 item
Seu carrinho tem 5 itens
```

```python
compra = 230
assinante = False

taxa = 0 if assinante or compra >= 200 else 14.90
print(f"Entrega: {'grátis' if taxa == 0 else f'R$ {taxa:.2f}'}")
```

```saida
Entrega: grátis
```

**Análise.** O primeiro ternário escolhe um número, e o segundo escolhe um texto. O segundo está no limite do aceitável: já há uma f-string dentro da outra. Uma variável intermediária melhoraria a leitura.

## Quando não usar {#quando-nao-usar}

É possível encadear ternários, mas não é boa ideia:

```python
media = 6
resultado = "aprovado" if media >= 7 else "recuperação" if media >= 5 else "reprovado"
print(resultado)
```

```saida
recuperação
```

Funciona, mas exige releitura. Com três ou mais alternativas, use `if`, `elif` e `else`. Evite também usar o ternário para **executar ações**, como em `print("a") if x else print("b")`. Ele serve para escolher valores.

## Alternativas sem condição {#alternativas}

Alguns ternários são dispensáveis:

| Em vez de | Escreva |
|---|---|
| `True if x > 5 else False` | `x > 5` |
| `a if a > b else b` | `max(a, b)` |
| `nome if nome else "Visitante"` | `nome or "Visitante"` |

## Erros comuns {#erros-comuns}

**Omitir o `else`.** `x = 1 if ativo` gera `SyntaxError: expected 'else' after 'if' expression`.

**Esquecer a precedência.** O ternário é avaliado por último na expressão:

```python
bonus = True
print(100 + 50 if bonus else 0)
bonus = False
print(100 + 50 if bonus else 0)
print(100 + (50 if bonus else 0))
```

```saida
150
0
100
```

A segunda linha significa `(100 + 50) if bonus else 0`, e por isso resulta em 0. Use parênteses ao combinar.

## Exercícios {#exercicios}

:::exercicio basico Converta
Reescreva com o operador ternário:

```python
temperatura = 31
if temperatura > 30:
    aviso = "calor"
else:
    aviso = "normal"
```

:::solucao
```python
temperatura = 31
aviso = "calor" if temperatura > 30 else "normal"
print(aviso)
```

```saida
calor
```
:::
:::

:::exercicio intermediario Vale a pena?
Diga se cada caso fica melhor com ternário ou com `if`: (1) escolher entre "Sr." e "Sra."; (2) registrar uma venda ou exibir uma mensagem de erro; (3) definir a cor de um semáforo com três estados; (4) usar 0 quando a lista de notas está vazia.

:::solucao
1. **Ternário**: dois valores curtos.
2. **`if`**: são ações, e não valores.
3. **`if` / `elif`**: três alternativas.
4. **Ternário**: `media = sum(notas) / len(notas) if notas else 0`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Condicionais: if, elif e else](16-condicionais.html)
- [Precedência de operadores](12-precedencia.html)
- Documentação oficial: [expressões condicionais](https://docs.python.org/pt-br/3/reference/expressions.html#conditional-expressions)

=== modulos/02-fundamentos/18-while.html | Repetição com while | Repetir enquanto uma condição for verdadeira, inclusive quando não se sabe quantas vezes será necessário.
## O que é {#o-que-e}

`while` ("enquanto") repete um bloco enquanto sua condição for verdadeira. Cada execução do bloco é uma **iteração**, e a estrutura toda é chamada de **laço** ou *loop*.

## Por que existe {#por-que-existe}

Copiar a mesma linha dez vezes funciona para dez casos, e só para dez. Um laço repete quantas vezes for necessário, com o código escrito uma única vez. O `while` é indicado quando **não se sabe de antemão** quantas repetições haverá: até a pessoa digitar "sair", até o saldo acabar, até a senha ser aceita.

## Sintaxe e funcionamento {#sintaxe}

```texto
while condição:
    bloco repetido
```

1. A condição é avaliada.
2. Se for verdadeira, o bloco é executado e volta-se ao passo 1.
3. Se for falsa, o programa segue para depois do laço.

Se a condição já começar falsa, o bloco não é executado nenhuma vez.

:::rastreador

```python
contagem = 3
while contagem > 0:
    print(contagem)
    contagem -= 1
print("Lançar!")
```

```passos
A variável de controle é criada antes do laço.
3 > 0 é verdadeiro. O bloco será executado.
Mostra 3.
contagem diminui para 2. É esta linha que faz o laço terminar um dia.
A execução volta à condição: 2 > 0 é verdadeiro.
Mostra 2.
contagem passa a valer 1.
1 > 0 ainda é verdadeiro.
Mostra 1.
contagem passa a valer 0.
0 > 0 é falso. O laço termina.
O programa continua fora do laço.
```

:::

## As três partes de um laço {#tres-partes}

| Parte | No exemplo | Se faltar |
|---|---|---|
| **Início**: preparar a variável de controle | `contagem = 3` | `NameError` |
| **Condição**: decidir se continua | `contagem > 0` | |
| **Atualização**: aproximar-se do fim | `contagem -= 1` | Laço infinito |

:::atencao Laço infinito
Se nada dentro do bloco altera a condição, o laço nunca termina. O terminal fica preso ou exibe a mesma coisa sem parar. Interrompa com <kbd>Ctrl</kbd> + <kbd>C</kbd>. Ao escrever um `while`, pergunte: qual linha faz a condição ficar falsa?
:::

## Padrão: ler até um valor de parada {#sentinela}

Um valor que encerra a leitura chama-se **sentinela**. Aqui, é o zero:

```python arquivo="soma_compras.py" entrada="12.50|30|7.25|0"
total = 0
quantidade = 0

preco = float(input("Preço (0 para encerrar): "))
while preco != 0:
    total += preco
    quantidade += 1
    preco = float(input("Preço (0 para encerrar): "))

print(f"{quantidade} itens, total R$ {total:.2f}")
```

```saida
Preço (0 para encerrar): 12.50
Preço (0 para encerrar): 30
Preço (0 para encerrar): 7.25
Preço (0 para encerrar): 0
3 itens, total R$ 49.75
```

**Análise.** Há uma leitura antes do laço, para que a condição tenha o que avaliar, e outra no fim do bloco, para a próxima volta. A sentinela não é somada nem contada, porque a condição é verificada logo após a leitura. Escolha uma sentinela que não seja um dado válido: zero não serviria para temperaturas.

## Padrão: repetir até acertar {#ate-acertar}

```python arquivo="senha.py" entrada="1234|abcd|python"
SENHA_CORRETA = "python"
TENTATIVAS_MAXIMAS = 3

tentativas = 0
acesso = False

while not acesso and tentativas < TENTATIVAS_MAXIMAS:
    digitada = input("Senha: ")
    tentativas += 1
    if digitada == SENHA_CORRETA:
        acesso = True
    else:
        print("Incorreta. Restam", TENTATIVAS_MAXIMAS - tentativas)

if acesso:
    print("Bem-vindo")
else:
    print("Conta bloqueada")
```

```saida
Senha: 1234
Incorreta. Restam 2
Senha: abcd
Incorreta. Restam 1
Senha: python
Bem-vindo
```

**Análise.** O laço tem duas razões para parar: sucesso ou tentativas esgotadas. Depois dele, é preciso descobrir qual das duas ocorreu, e é para isso que existe a variável `acesso`. Uma senha nunca fica escrita no código de um sistema real. O armazenamento correto é tema do módulo 15.

## Padrão: while True com break {#while-true}

Quando a decisão de parar fica no meio do bloco, é comum usar um laço sem fim aparente e sair com `break`:

```python entrada="ovos|leite|"
print("Lista de compras. Enter vazio encerra.")
itens = 0
while True:
    item = input("Item: ").strip()
    if item == "":
        break
    itens += 1
print("Itens anotados:", itens)
```

```saida
Lista de compras. Enter vazio encerra.
Item: ovos
Item: leite
Item: 
Itens anotados: 2
```

A vantagem é não duplicar o `input`. O `break` tem um [capítulo próprio](20-break-continue-pass.html).

## Exemplo prático: quanto tempo para quitar? {#exemplo-pratico}

Uma dívida de R$ 2.000 no cartão cobra 10% ao mês, e a pessoa paga R$ 300 mensais. Em quantos meses termina, e qual o custo total?

```python arquivo="divida.py"
divida = 2000.00
JUROS_MENSAIS = 0.10
PAGAMENTO = 300.00

meses = 0
total_pago = 0

if divida * JUROS_MENSAIS >= PAGAMENTO:
    print("O pagamento não cobre os juros: a dívida nunca termina.")
else:
    while divida > 0:
        divida += divida * JUROS_MENSAIS
        parcela = min(PAGAMENTO, divida)
        divida -= parcela
        total_pago += parcela
        meses += 1
    print(f"Quitada em {meses} meses")
    print(f"Total pago: R$ {total_pago:.2f}")
```

```saida
Quitada em 12 meses
Total pago: R$ 3461.57
```

**Análise.**

- A quantidade de meses é justamente o que se quer descobrir. É um caso típico de `while`.
- O `if` inicial evita um laço infinito real: com pagamento de R$ 200, a dívida cresceria R$ 200 e cairia R$ 200, para sempre.
- `min` faz a última parcela ser só o que falta.

## Erros comuns {#erros-comuns}

**Atualização fora do bloco.** Um recuo errado cria um laço infinito:

```texto
contagem = 3
while contagem > 0:
    print(contagem)
contagem -= 1          # nunca é alcançada
```

**Errar por um.** `while i < 5` a partir de 0 executa 5 vezes, e `while i <= 5`, 6 vezes. Teste com números pequenos e conte.

**Comparar `float` com `!=`.** Somando 0.1 repetidamente, o valor pode saltar de 0.9999999999999999 para 1.0999999999999999 sem nunca ser igual a 1.0. Use `<`.

**Esquecer de converter.** `while opcao != 0` com `opcao` em texto nunca termina, porque `"0"` é diferente de `0`.

## Boas práticas {#boas-praticas}

- Se a quantidade de repetições é conhecida, prefira [`for`](19-for-e-range.html). Não há atualização para esquecer.
- Em laços que dependem de fatores externos, como a rede, defina um limite máximo de tentativas.
- Mantenha a condição simples. Com três ou mais critérios, `while True` com `break` costuma ser mais legível.

## Exercícios {#exercicios}

:::exercicio basico Lançamento
Com `while`, mostre a contagem de 5 até 1, um número por linha, e depois `Lançar!`.

:::solucao
```python
contagem = 5
while contagem > 0:
    print(contagem)
    contagem -= 1
print("Lançar!")
```

```saida
5
4
3
2
1
Lançar!
```

As três partes de todo `while`: o valor inicial, a condição e a atualização. Se `Lançar!` apareceu cinco vezes, ele está com recuo, dentro do laço.
:::
:::

:::exercicio basico Quantos copos
Uma jarra tem 1500 ml. Enquanto houver água para encher um copo de 200 ml, encha mais um. Mostre quantos copos foram servidos e quanto sobrou.

:::solucao
```python
agua = 1500
copos = 0

while agua >= 200:
    agua -= 200
    copos += 1

print(copos, "copos e sobram", agua, "ml")
```

```saida
7 copos e sobram 100 ml
```

Duas variáveis mudam a cada volta: uma controla o fim, a outra conta. O resultado pode ser conferido com `1500 // 200` e `1500 % 200`.
:::
:::

:::exercicio basico Somar até o zero
Leia números inteiros até que a pessoa digite 0. No final, mostre a soma.

:::solucao
```python entrada="4|10|-3|0"
soma = 0
numero = int(input("Número (0 encerra): "))

while numero != 0:
    soma += numero
    numero = int(input("Número (0 encerra): "))

print("Soma:", soma)
```

```saida
Número (0 encerra): 4
Número (0 encerra): 10
Número (0 encerra): -3
Número (0 encerra): 0
Soma: 11
```

A leitura aparece duas vezes: uma antes do laço, para haver o que testar, e outra no final do bloco. Sem a segunda, o laço somaria o mesmo número para sempre.
:::
:::

:::exercicio basico Potências de dois
Mostre as potências de 2 menores que 500: 1, 2, 4, 8 e assim por diante.

:::solucao
```python
valor = 1
while valor < 500:
    print(valor, end=" ")
    valor *= 2
print()
```

```saida
1 2 4 8 16 32 64 128 256 
```

A atualização não precisa ser uma soma. O último valor testado foi 512, que tornou a condição falsa.
:::
:::

:::exercicio intermediario Meta de poupança
Uma pessoa guarda R$ 400 por mês, e o saldo rende 0,7% ao mês, antes do depósito. Em quantos meses ela alcança R$ 10.000? Mostre também o saldo final.

:::solucao
```python
META = 10_000
DEPOSITO = 400
RENDIMENTO = 0.007

saldo = 0
meses = 0
while saldo < META:
    saldo = saldo * (1 + RENDIMENTO) + DEPOSITO
    meses += 1

print(f"{meses} meses, saldo R$ {saldo:.2f}")
```

```saida
24 meses, saldo R$ 10413.97
```

Sem rendimento, seriam 25 meses. A diferença de um mês serve de verificação: o resultado precisa ser um pouco menor.
:::
:::

:::exercicio desafiador Sequência de Collatz
A partir de um inteiro positivo: se for par, divida por 2; se for ímpar, multiplique por 3 e some 1. Repita até chegar a 1. Mostre a sequência a partir de 6, a quantidade de passos e o maior valor atingido.

:::solucao
```python
n = 6
passos = 0
maior = n

print(n, end="")
while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 1
    passos += 1
    maior = max(maior, n)
    print(" ->", n, end="")

print()
print("Passos:", passos)
print("Maior valor:", maior)
```

```saida
6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1
Passos: 8
Maior valor: 16
```

Use `//` para manter `n` inteiro. Curiosidade: ninguém provou que a sequência chega a 1 para todo número inicial, embora isso tenha ocorrido em todos os casos já testados.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Repetição com for e range()](19-for-e-range.html)
- [break, continue e pass](20-break-continue-pass.html)
- [Validação de entradas](23-validacao.html): o uso mais frequente de `while`
- Documentação oficial: [`while` na referência da linguagem](https://docs.python.org/pt-br/3/reference/compound_stmts.html#the-while-statement)

=== modulos/02-fundamentos/19-for-e-range.html | Repetição com for e range() | Percorrer uma sequência, item por item, ou repetir um número conhecido de vezes.
## O que é {#o-que-e}

`for` percorre uma sequência e executa o bloco uma vez para cada item. A cada volta, uma variável recebe o próximo item.

```python
for estado in ["Acre", "Bahia", "Ceará"]:
    print("Processando", estado)
```

```saida
Processando Acre
Processando Bahia
Processando Ceará
```

## Por que existe {#por-que-existe}

O `while` exige início, condição e atualização, e cada um pode ser esquecido. No `for`, o Python cuida dos três: começa no primeiro item, avança sozinho e para no último. Não há como criar um laço infinito por esquecimento.

## O mínimo sobre listas {#minimo-listas}

Os exemplos de repetição precisam de vários valores para percorrer. Por isso, usam **listas**: valores entre colchetes, separados por vírgula, em uma ordem que se mantém.

```python
temperaturas = [21, 18, 25]

print(len(temperaturas))
print(temperaturas[0])
print(temperaturas[2])

for temperatura in temperaturas:
    print(temperatura, "graus")
```

```saida
3
21
25
21 graus
18 graus
25 graus
```

| Código | Significado |
|---|---|
| `[21, 18, 25]` | Uma lista com três itens |
| `[]` | Uma lista vazia |
| `len(temperaturas)` | Quantos itens existem |
| `temperaturas[0]` | O **primeiro** item. A contagem começa em 0, como nos [textos](07-strings.html) |

Os itens também podem ser grupos de valores, entre parênteses. Nesse caso, o `for` dá um nome a cada parte:

```python
for cidade, graus in [("Manaus", 33), ("Curitiba", 14)]:
    print(cidade, graus)
```

```saida
Manaus 33
Curitiba 14
```

Isso basta para este módulo. Acrescentar, remover e ordenar itens são assuntos do [módulo 3](/modulos/03-estruturas-de-dados/02-listas.html).

## Sintaxe {#sintaxe}

```texto
for variável in sequência:
    bloco executado para cada item
```

Pode-se percorrer textos, listas, tuplas, dicionários, arquivos e muitos outros. São os chamados **iteráveis**, estudados a fundo no módulo 9.

```python
vogais = 0
for letra in "programação":
    if letra in "aeiouáéíóúâêôãõ":
        vogais += 1
print("Vogais:", vogais)
```

```saida
Vogais: 5
```

## range(): sequências de números {#range}

`range` gera números inteiros. Tem três formas:

| Forma | Gera | Exemplo | Números |
|---|---|---|---|
| `range(fim)` | De 0 até antes de `fim` | `range(5)` | 0, 1, 2, 3, 4 |
| `range(inicio, fim)` | De `inicio` até antes de `fim` | `range(2, 6)` | 2, 3, 4, 5 |
| `range(inicio, fim, passo)` | Pulando de `passo` em `passo` | `range(0, 20, 5)` | 0, 5, 10, 15 |

<figure class="diagrama"><svg viewBox="0 0 700 140" role="img" aria-label="range de 2 a 6 inclui 2, 3, 4 e 5, e exclui o 6">
<path class="d-linha" d="M40 60H660"/>
<circle class="d-caixa" cx="80" cy="60" r="20"/><text class="meio mono" x="80" y="65">0</text><circle class="d-caixa" cx="170" cy="60" r="20"/><text class="meio mono" x="170" y="65">1</text><circle class="d-azul" cx="260" cy="60" r="20"/><text class="meio mono" x="260" y="65">2</text><circle class="d-azul" cx="350" cy="60" r="20"/><text class="meio mono" x="350" y="65">3</text><circle class="d-azul" cx="440" cy="60" r="20"/><text class="meio mono" x="440" y="65">4</text><circle class="d-azul" cx="530" cy="60" r="20"/><text class="meio mono" x="530" y="65">5</text><circle class="d-verm" cx="620" cy="60" r="20"/><text class="meio mono" x="620" y="65">6</text>
<text class="meio peq" x="260" y="105">início: incluído</text><text class="meio peq" x="620" y="105">fim: excluído</text><text class="meio mono" x="395" y="24">range(2, 6)</text>
</svg><figcaption>O fim nunca entra. A quantidade de números é fim menos início: 6 - 2 = 4.</figcaption></figure>

O fim excluído parece estranho no começo, mas tem vantagens: `range(n)` produz exatamente `n` números, e `range(0, 5)` seguido de `range(5, 10)` não repete nem pula nenhum.

Contagem regressiva usa passo negativo:

```python
for segundo in range(3, 0, -1):
    print(segundo, end=" ")
print("Já!")
```

```saida
3 2 1 Já!
```

`range` não guarda todos os números na memória: calcula cada um quando é pedido. `range(1_000_000_000)` ocupa o mesmo espaço que `range(10)`. Para vê-los, converta em lista: `list(range(5))`.

## Passo a passo {#passo-a-passo}

:::rastreador

```python
soma = 0
for n in range(1, 4):
    soma += n
print("Soma:", soma)
```

```passos
O acumulador começa em zero, antes do laço.
Primeira volta: n recebe 1.
soma passa a valer 0 + 1 = 1.
Segunda volta: n recebe 2.
soma passa a valer 1 + 2 = 3.
Terceira volta: n recebe 3. O 4 não fará parte.
soma passa a valer 3 + 3 = 6.
Não há mais números. O laço termina.
O resultado é exibido uma única vez.
```

:::

## for ou while? {#for-ou-while}

| Situação | Use |
|---|---|
| Fazer algo para cada item de uma coleção | `for` |
| Repetir um número conhecido de vezes | `for` com `range` |
| Repetir até que algo aconteça | `while` |
| Pedir um dado até que seja válido | `while` |

O mesmo laço nas duas formas:

```python
for i in range(3):
    print(i, end=" ")
print()

i = 0
while i < 3:
    print(i, end=" ")
    i += 1
print()
```

```saida
0 1 2 
0 1 2 
```

## Posição e item ao mesmo tempo: enumerate {#enumerate}

Para numerar os itens, use `enumerate`. O `start` define o primeiro número:

```python
tarefas = ["Ler o capítulo", "Refazer os exemplos", "Resolver exercícios"]

for numero, tarefa in enumerate(tarefas, start=1):
    print(f"{numero}. {tarefa}")
```

```saida
1. Ler o capítulo
2. Refazer os exemplos
3. Resolver exercícios
```

Quem vem de outras linguagens costuma escrever `for i in range(len(tarefas))` e acessar `tarefas[i]`. Funciona, mas em Python só se usa quando a posição é realmente necessária para outra coisa.

## Exemplo prático: tabela de financiamento {#exemplo-pratico}

No sistema de amortização constante (SAC), a parte da dívida paga por mês é fixa, e os juros incidem sobre o que falta. As parcelas diminuem com o tempo.

```python arquivo="financiamento.py"
valor = 12000.00
parcelas = 6
JUROS = 0.015

amortizacao = valor / parcelas
saldo = valor
total_juros = 0

print(f"{'Mês':>3}{'Juros':>10}{'Parcela':>11}{'Saldo':>12}")
for mes in range(1, parcelas + 1):
    juros = saldo * JUROS
    parcela = amortizacao + juros
    saldo -= amortizacao
    total_juros += juros
    print(f"{mes:>3}{juros:>10.2f}{parcela:>11.2f}{saldo:>12.2f}")

print(f"Total de juros: R$ {total_juros:.2f}")
```

```saida
Mês     Juros    Parcela       Saldo
  1    180.00    2180.00    10000.00
  2    150.00    2150.00     8000.00
  3    120.00    2120.00     6000.00
  4     90.00    2090.00     4000.00
  5     60.00    2060.00     2000.00
  6     30.00    2030.00        0.00
Total de juros: R$ 630.00
```

**Análise.**

- `range(1, parcelas + 1)` numera os meses de 1 a 6. O `+ 1` compensa o fim excluído.
- Os juros são calculados **antes** de reduzir o saldo. Inverter essas linhas daria um resultado menor e errado.
- O saldo final zero é a verificação natural: se não zerar, há um erro.

## Erros comuns {#erros-comuns}

**Esquecer que o fim é excluído.** Para ir de 1 a 10, escreva `range(1, 11)`.

**Passar um `float`.** `range(10 / 2)` gera `TypeError: 'float' object cannot be interpreted as an integer`. Use `//`.

**Percorrer um número.** `for i in 5` gera `TypeError: 'int' object is not iterable`. O correto é `range(5)`.

**Passo na direção errada.** `range(10, 0)` não gera nada e não dá erro. Falta o passo `-1`.

**Alterar a variável do laço.** Não tem o efeito esperado:

```python
for i in range(3):
    print(i, end=" ")
    i = 10
print()
```

```saida
0 1 2 
```

Na volta seguinte, `for` atribui o próximo item, e a sua alteração se perde.

## Boas práticas {#boas-praticas}

- Dê à variável o nome do item, no singular: `for aluno in alunos`.
- Se a variável não for usada, chame-a de `_`: `for _ in range(3)`.
- Percorra os itens diretamente. Use índices só quando precisar da posição.

## Exercícios {#exercicios}

:::exercicio basico Lista de presença
Dada a lista `["Ana", "Davi", "Lia"]`, mostre `Presente: ` seguido de cada nome, um por linha. Depois acrescente um nome à lista, no próprio código, e execute de novo sem mudar mais nada.

:::solucao
```python
alunos = ["Ana", "Davi", "Lia"]

for aluno in alunos:
    print("Presente:", aluno)
```

```saida
Presente: Ana
Presente: Davi
Presente: Lia
```

O laço se adapta ao tamanho da lista. Essa é a diferença em relação a escrever três vezes `print`.
:::
:::

:::exercicio basico Horários do ônibus
Um ônibus passa a cada 15 minutos. Com `range` e um passo, mostre os minutos de uma hora em que ele passa: 0, 15, 30 e 45.

:::solucao
```python
for minuto in range(0, 60, 15):
    print(minuto)
```

```saida
0
15
30
45
```

O 60 não aparece, porque o fim é excluído. E está certo: o minuto 60 já é o minuto 0 da hora seguinte.
:::
:::

:::exercicio basico Escada
Mostre uma escada de quatro degraus, em que a linha 1 tem um `#`, a linha 2 tem dois, e assim por diante.

:::solucao
```python
for degrau in range(1, 5):
    print("#" * degrau)
```

```saida
#
##
###
####
```

A variável do laço participa do cálculo. Para inverter a escada, troque o `range` por `range(4, 0, -1)`.
:::
:::

:::exercicio basico Dobro e quadrado
Para os números de 1 a 5, mostre o número, o dobro e o quadrado, separados por espaço.

:::solucao
```python
for n in range(1, 6):
    print(n, n * 2, n ** 2)
```

```saida
1 2 1
2 4 4
3 6 9
4 8 16
5 10 25
```

Se a última linha foi a do 4, faltou somar 1 ao fim do `range`.
:::
:::

:::exercicio basico Tabuada
Leia um número e mostre a tabuada de 1 a 10, com os resultados alinhados.

:::solucao
```python entrada="7"
numero = int(input("Tabuada de: "))

for i in range(1, 11):
    print(f"{numero} x {i:>2} = {numero * i:>3}")
```

```saida
Tabuada de: 7
7 x  1 =   7
7 x  2 =  14
7 x  3 =  21
7 x  4 =  28
7 x  5 =  35
7 x  6 =  42
7 x  7 =  49
7 x  8 =  56
7 x  9 =  63
7 x 10 =  70
```
:::
:::

:::exercicio intermediario Múltiplos com range
Some todos os números de 1 a 100 que são múltiplos de 3 ou de 5. Depois descubra quantos são.

:::solucao
```python
soma = 0
quantidade = 0
for n in range(1, 101):
    if n % 3 == 0 or n % 5 == 0:
        soma += n
        quantidade += 1

print(soma, quantidade)
```

```saida
2418 47
```

Somar `range(3, 101, 3)` com `range(5, 101, 5)` daria um resultado maior, porque 15, 30, 45 e outros seriam contados duas vezes. O `or` testa cada número uma vez só.
:::
:::

:::exercicio desafiador Número primo
Um número primo é maior que 1 e divisível apenas por 1 e por ele mesmo. Verifique se um número é primo. Depois reduza a quantidade de testes: por que basta procurar divisores até a raiz quadrada?

:::solucao
```python
import math

for numero in [1, 2, 29, 91]:
    primo = numero > 1
    for divisor in range(2, math.isqrt(numero) + 1):
        if numero % divisor == 0:
            primo = False
    print(numero, "é primo" if primo else "não é primo")
```

```saida
1 não é primo
2 é primo
29 é primo
91 não é primo
```

Divisores vêm em pares: em 91, são 7 × 13. Se um deles fosse maior que a raiz, o outro seria menor e já teria sido encontrado. Para um número perto de um milhão, a quantidade de testes cai de um milhão para mil.

O laço ainda continua testando depois de achar um divisor. Parar na hora é o papel do [`break`](20-break-continue-pass.html).
:::
:::

## Conteúdos relacionados {#relacionados}

- [Repetição com while](18-while.html)
- [Contadores e acumuladores](22-contadores-e-acumuladores.html)
- Documentação oficial: [comando `for`](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements), [`range`](https://docs.python.org/pt-br/3/library/stdtypes.html#range) e [`enumerate`](https://docs.python.org/pt-br/3/library/functions.html#enumerate)

=== modulos/02-fundamentos/20-break-continue-pass.html | break, continue e pass | Sair de um laço antes do fim, pular uma volta ou não fazer nada: três comandos parecidos no nome e diferentes no efeito.
## Visão geral {#visao-geral}

| Comando | Efeito | Leitura |
|---|---|---|
| `break` | Encerra o laço imediatamente | "Chega" |
| `continue` | Abandona a volta atual e passa à próxima | "Este não, próximo" |
| `pass` | Não faz nada | "Nada a fazer aqui" |

<figure class="diagrama"><svg viewBox="0 0 700 230" role="img" aria-label="continue volta para o início do laço; break salta para depois dele">
<rect class="d-azul" x="230" y="12" width="240" height="40" rx="6"/><text class="meio mono" x="350" y="37">for item in itens:</text>
<rect class="d-caixa" x="230" y="70" width="240" height="40" rx="6"/><text class="meio" x="350" y="95">primeira parte do bloco</text>
<rect class="d-caixa" x="230" y="128" width="240" height="40" rx="6"/><text class="meio" x="350" y="153">resto do bloco</text>
<rect class="d-verde" x="230" y="186" width="240" height="40" rx="6"/><text class="meio" x="350" y="211">código depois do laço</text>
<path class="d-seta" d="M350 52V67"/><path class="d-seta" d="M350 110V125"/>
<path class="d-seta" d="M230 90H120V32H227"/><text class="meio mono" x="70" y="58">continue</text><text class="meio peq" x="64" y="76">próxima volta</text>
<path class="d-seta" d="M470 90H580V206H473"/><text class="meio mono" x="624" y="144">break</text><text class="meio peq" x="634" y="162">sai do laço</text>
</svg><figcaption>Os dois ignoram o restante do bloco. A diferença está no destino.</figcaption></figure>

## break {#break}

### Por que existe {#break-por-que}

Depois de encontrar o que se procura, continuar repetindo é desperdício. `break` interrompe o laço na hora:

```python
pedidos = [1041, 1042, 1043, 1044, 1045]
procurado = 1043

for pedido in pedidos:
    print("Verificando", pedido)
    if pedido == procurado:
        print("Encontrado!")
        break
```

```saida
Verificando 1041
Verificando 1042
Verificando 1043
Encontrado!
```

Os pedidos 1044 e 1045 nem foram examinados. `break` também é a saída natural de um `while True`, como em [Repetição com while](18-while.html#while-true).

## continue {#continue}

### Por que existe {#continue-por-que}

Serve para descartar logo os itens que não interessam e manter o restante do bloco sem mais um nível de recuo:

```python
valores = [120, -5, 80, 0, 45]
total = 0

for valor in valores:
    if valor <= 0:
        print("Ignorado:", valor)
        continue
    total += valor

print("Total:", total)
```

```saida
Ignorado: -5
Ignorado: 0
Total: 245
```

O mesmo resultado sem `continue` usaria um `else` ou um `if` com a condição invertida. Para blocos curtos, o `if` é mais simples. O `continue` se justifica quando há várias verificações antes do trabalho principal.

## Comparando no mesmo laço {#comparacao}

```python
print("break:   ", end=" ")
for n in range(1, 7):
    if n == 4:
        break
    print(n, end=" ")

print("\ncontinue:", end=" ")
for n in range(1, 7):
    if n == 4:
        continue
    print(n, end=" ")
print()
```

```saida
break:    1 2 3 
continue: 1 2 3 5 6 
```

## pass {#pass}

O Python exige ao menos uma instrução em cada bloco. `pass` ocupa esse lugar sem fazer nada:

```python
usuario = "admin"

if usuario == "admin":
    pass            # TODO: mostrar o painel administrativo
else:
    print("Acesso comum")
print("Fim")
```

```saida
Fim
```

É útil para montar o esqueleto de um programa e preencher depois. Um comentário não basta, porque ele é ignorado e o bloco ficaria vazio, gerando `IndentationError`.

:::atencao pass não interrompe nada
`pass` dentro de um laço não pula a volta nem sai dele. A execução segue normalmente para a linha seguinte.
:::

## O else dos laços {#else-do-laco}

Laços aceitam um `else`, executado **somente se o laço terminar sem `break`**. É útil em buscas:

```python
estoque = ["arroz", "feijão", "café"]

for procurado in ["café", "açúcar"]:
    for produto in estoque:
        if produto == procurado:
            print(procurado, "- em estoque")
            break
    else:
        print(procurado, "- não encontrado")
```

```saida
café - em estoque
açúcar - não encontrado
```

Repare no recuo: o `else` está alinhado com o `for` interno, e não com o `if`. Sem esse recurso, seria preciso uma variável `encontrado = False` antes do laço. As duas formas são aceitas. Como muita gente desconhece o `else` de laços, a variável costuma ser a escolha mais clara em equipe.

## Exemplo prático: processar uma lista de cobranças {#exemplo-pratico}

```python arquivo="cobrancas.py"
cobrancas = [
    ("Ana", 150.00, "pendente"),
    ("Bruno", 90.00, "pago"),
    ("Carla", 0.00, "pendente"),
    ("Diego", 320.00, "pendente"),
    ("Elisa", 75.00, "pendente"),
]
LIMITE_DIARIO = 450.00

enviado = 0
for cliente, valor, situacao in cobrancas:
    if situacao == "pago":
        continue
    if valor <= 0:
        print(f"Aviso: {cliente} com valor inválido")
        continue
    if enviado + valor > LIMITE_DIARIO:
        print(f"Limite diário atingido antes de {cliente}")
        break
    enviado += valor
    print(f"Cobrança enviada: {cliente}, R$ {valor:.2f}")

print(f"Total enviado: R$ {enviado:.2f}")
```

```saida
Cobrança enviada: Ana, R$ 150.00
Aviso: Carla com valor inválido
Limite diário atingido antes de Diego
Total enviado: R$ 150.00
```

**Análise.** As exceções são tratadas no início do bloco, uma a uma, e o caso normal fica no final, sem recuos extras. O `break` traz uma decisão de negócio: ao encontrar Diego, o envio para, embora a cobrança de Elisa coubesse no limite. Se a regra fosse "pular quem não cabe e tentar o próximo", bastaria trocar `break` por `continue`. Uma palavra muda a política inteira.

## Erros comuns {#erros-comuns}

**`continue` antes da atualização, em um `while`.** Causa laço infinito:

```texto
i = 0
while i < 5:
    if i == 2:
        continue       # i nunca passa de 2
    print(i)
    i += 1
```

Atualize a variável antes do `continue`, ou use `for`.

**Achar que `break` sai de todos os laços.** Ele encerra apenas o laço mais interno em que está.

**Código depois de `break` ou `continue` no mesmo bloco.** Nunca é executado.

**Usar fora de um laço.** `SyntaxError: 'break' outside loop`.

## Boas práticas {#boas-praticas}

- Se a condição de parada é simples e está no início, coloque-a no próprio `while`.
- Evite muitos `break` no mesmo laço. Fica difícil saber por que ele terminou.
- Procure por `pass` esquecidos antes de considerar um trabalho concluído.

## Exercícios {#exercicios}

:::exercicio basico Preveja
O que é exibido?

```python
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 7:
        break
    print(n, end=" ")
```

:::solucao
`1 3 5 7`. Os pares são pulados. Quando `n` chega a 9, que é ímpar e maior que 7, o laço termina. O 8 não chega ao segundo teste, porque é par.
:::
:::

:::exercicio intermediario Primeiro múltiplo
Encontre o menor número maior que 1100 que seja múltiplo de 7 e de 11 ao mesmo tempo.

:::solucao
```python
numero = 1101
while True:
    if numero % 7 == 0 and numero % 11 == 0:
        break
    numero += 1
print(numero)
```

```saida
1155
```

Confira: 1155 é 7 × 165 e 11 × 105. Também funciona sem `break`: `while numero % 7 != 0 or numero % 11 != 0:`. Note o `or`, pelas leis de De Morgan. Com `and`, o laço pararia em 1106, que é múltiplo só de 7.
:::
:::

:::exercicio desafiador Menu com opções
Escreva um menu que repita as opções `1 - Saudação`, `2 - Contar até 5` e `0 - Sair`. Opção desconhecida deve mostrar um aviso e voltar ao menu.

:::solucao
```python entrada="1|7|2|0"
while True:
    opcao = input("1-Saudação 2-Contar 0-Sair: ").strip()

    if opcao == "0":
        break
    if opcao == "1":
        print("Olá!")
    elif opcao == "2":
        for n in range(1, 6):
            print(n, end=" ")
        print()
    else:
        print("Opção inválida")

print("Até logo")
```

```saida
1-Saudação 2-Contar 0-Sair: 1
Olá!
1-Saudação 2-Contar 0-Sair: 7
Opção inválida
1-Saudação 2-Contar 0-Sair: 2
1 2 3 4 5 
1-Saudação 2-Contar 0-Sair: 0
Até logo
```

A opção foi mantida como texto. Converter para `int` não traria vantagem e faria o programa falhar se alguém digitasse uma letra. Essa estrutura é a base do [projeto Calculadora](26-projeto-calculadora.html).
:::
:::

## Conteúdos relacionados {#relacionados}

- [Repetição com while](18-while.html) e [Repetição com for e range()](19-for-e-range.html)
- [Estruturas aninhadas](21-aninhadas.html)
- Documentação oficial: [`break`, `continue` e `else` em laços](https://docs.python.org/pt-br/3/tutorial/controlflow.html#break-and-continue-statements)

=== modulos/02-fundamentos/21-aninhadas.html | Estruturas aninhadas | Decisões dentro de decisões e laços dentro de laços: como ler, como escrever e como evitar o excesso.
## O que é {#o-que-e}

Uma estrutura é **aninhada** quando está dentro do bloco de outra. Qualquer combinação é possível: `if` em `if`, `if` em `for`, `for` em `for`.

## Por que existe {#por-que-existe}

Alguns problemas têm mais de uma dimensão. Uma tabela tem linhas *e* colunas. Uma escola tem turmas, e cada turma tem alunos. Uma decisão pode depender do resultado de outra.

## Condicionais aninhadas {#condicionais}

```python
cliente_ativo = True
saldo = 80
compra = 120

if cliente_ativo:
    if compra <= saldo:
        print("Compra aprovada")
    else:
        print("Saldo insuficiente")
else:
    print("Cadastro inativo")
```

```saida
Saldo insuficiente
```

O segundo teste só é feito se o primeiro for verdadeiro. O aninhamento se justifica porque cada caminho dá uma resposta diferente.

### Quando dá para evitar {#evitar}

Se o `if` externo não tem `else` nem outras linhas, os dois podem virar um só, com `and`:

```python
idade = 25
habilitado = True

if idade >= 18:
    if habilitado:
        print("Pode alugar")

if idade >= 18 and habilitado:
    print("Pode alugar")
```

```saida
Pode alugar
Pode alugar
```

Quando há várias verificações, uma sequência com `elif` elimina os níveis. As duas versões abaixo são equivalentes, mas a segunda é lida de cima para baixo:

```python
cliente_ativo, saldo, compra, estoque = True, 500, 120, 0

# Aninhada: três níveis
if cliente_ativo:
    if compra <= saldo:
        if estoque > 0:
            print("Venda realizada")
        else:
            print("Sem estoque")
    else:
        print("Saldo insuficiente")
else:
    print("Cadastro inativo")

# Plana: os problemas primeiro, o sucesso por último
if not cliente_ativo:
    print("Cadastro inativo")
elif compra > saldo:
    print("Saldo insuficiente")
elif estoque == 0:
    print("Sem estoque")
else:
    print("Venda realizada")
```

```saida
Sem estoque
Sem estoque
```

## Laços aninhados {#lacos}

Para **cada** volta do laço externo, o laço interno é executado **por inteiro**:

:::rastreador

```python
for linha in range(1, 3):
    for coluna in range(1, 4):
        print(linha * coluna, end=" ")
    print()
```

```passos
Laço externo: linha recebe 1.
Laço interno começa: coluna recebe 1.
Mostra 1 x 1 = 1, sem pular linha.
coluna recebe 2. A linha continua 1.
Mostra 1 x 2 = 2.
coluna recebe 3.
Mostra 1 x 3 = 3.
O laço interno terminou.
Este print está no bloco externo: fecha a primeira linha da tabela.
Laço externo: linha recebe 2.
O laço interno recomeça do início: coluna volta a ser 1.
Mostra 2 x 1 = 2.
coluna recebe 2.
Mostra 2 x 2 = 4.
coluna recebe 3.
Mostra 2 x 3 = 6.
O laço interno terminou outra vez.
Fecha a segunda linha.
Não há mais linhas. O laço externo termina.
```

:::

:::analogia Comparação: o relógio
O ponteiro dos minutos dá uma volta completa para cada avanço do ponteiro das horas. O laço interno é o dos minutos: rápido, sempre recomeçando. O externo é o das horas.
:::

### Quantas vezes executa? {#quantas-vezes}

Multiplique. Com 2 voltas externas e 3 internas, são 6 execuções. Com 1.000 e 1.000, um milhão. Laços aninhados são a causa mais comum de lentidão em programas que funcionavam bem com poucos dados, e o módulo 9 volta ao tema.

## Desenhar com laços {#desenhos}

Um exercício clássico para dominar o aninhamento. O laço externo controla as linhas, e o interno, o que há em cada uma:

```python
altura = 4
for linha in range(1, altura + 1):
    for _ in range(altura - linha):
        print(" ", end="")
    for _ in range(2 * linha - 1):
        print("*", end="")
    print()
```

```saida
   *
  ***
 *****
*******
```

Para descobrir as fórmulas, monte uma tabela: na linha 1 há 3 espaços e 1 asterisco; na linha 2, 2 e 3; na linha 3, 1 e 5. Os espaços são `altura - linha`, e os asteriscos, `2 * linha - 1`.

Em Python, a repetição de texto dispensa os laços internos: `print(" " * (altura - linha) + "*" * (2 * linha - 1))`. Vale praticar a forma longa, porque nem todo laço interno tem um atalho.

## Exemplo prático: relatório por turma {#exemplo-pratico}

```python arquivo="boletim.py"
turmas = [
    ("1º A", [7.5, 8.0, 4.5]),
    ("1º B", [9.0, 6.5]),
    ("1º C", []),
]

for turma, notas in turmas:
    print("Turma", turma)
    if not notas:
        print("  sem notas lançadas")
        continue

    aprovados = 0
    soma = 0
    for nota in notas:
        soma += nota
        if nota >= 6:
            aprovados += 1

    print(f"  média {soma / len(notas):.2f}, {aprovados} de {len(notas)} aprovados")
```

```saida
Turma 1º A
  média 6.67, 2 de 3 aprovados
Turma 1º B
  média 7.75, 2 de 2 aprovados
Turma 1º C
  sem notas lançadas
```

**Análise.**

- `aprovados` e `soma` são zerados **dentro** do laço externo e **antes** do interno. Cada turma precisa começar do zero.
- `continue` afeta o laço em que está, o externo. A turma sem notas é pulada, evitando uma divisão por zero.
- A linha do resultado fica depois do laço interno, no nível do externo: uma por turma.

## Sair de dois laços {#sair-de-dois}

`break` só encerra o laço mais interno. Para sair de ambos, uma variável de controle resolve:

```python
assentos = [["X", "X", "X"], ["X", "O", "X"], ["O", "X", "X"]]

encontrado = False
for fileira in range(3):
    for poltrona in range(3):
        if assentos[fileira][poltrona] == "O":
            print(f"Lugar livre: fileira {fileira + 1}, poltrona {poltrona + 1}")
            encontrado = True
            break
    if encontrado:
        break
```

```saida
Lugar livre: fileira 2, poltrona 2
```

No módulo 4 surge uma solução mais limpa: [colocar os laços em uma função e usar `return`](/modulos/04-funcoes/03-return.html#sair-de-lacos).

## Erros comuns {#erros-comuns}

**Zerar o acumulador no lugar errado.** Antes do laço externo, os valores de uma turma somam-se aos da outra. Dentro do interno, ele é zerado a cada nota.

**Usar a mesma variável nos dois laços.** `for i` dentro de `for i` faz o interno sobrescrever o externo. Dê nomes diferentes, de preferência com significado.

**Recuo do `print` final.** Um nível a mais ou a menos muda quantas vezes ele aparece.

## Boas práticas {#boas-praticas}

- Até dois níveis de laço é normal. Três pede atenção. Mais do que isso pede uma função.
- Nomeie pelo papel: `linha` e `coluna`, `turma` e `aluno`.
- Para condições, prefira tratar os casos inválidos primeiro.

## Exercícios {#exercicios}

:::exercicio basico Conte as execuções
Quantas vezes `"oi"` é exibido?

```texto
for a in range(4):
    for b in range(1, 6):
        print("oi")
```

:::solucao
20 vezes. O externo dá 4 voltas (0 a 3), e o interno, 5 (1 a 5): 4 × 5 = 20.
:::
:::

:::exercicio intermediario Escada numérica
Produza, para uma altura qualquer:

```texto
1
1 2
1 2 3
1 2 3 4
```

:::solucao
```python
altura = 4
for linha in range(1, altura + 1):
    for n in range(1, linha + 1):
        print(n, end=" ")
    print()
```

```saida
1 
1 2 
1 2 3 
1 2 3 4 
```

O limite do laço interno depende da variável do externo. É isso que faz cada linha ter um tamanho diferente.
:::
:::

:::exercicio desafiador Combinações de compra
Com exatamente R$ 50, quais combinações de cadernos (R$ 12), canetas (R$ 3) e borrachas (R$ 2) usam todo o dinheiro, com pelo menos um item de cada? Mostre as que têm no máximo 10 itens.

:::solucao
```python
TOTAL = 50

for cadernos in range(1, TOTAL // 12 + 1):
    for canetas in range(1, TOTAL // 3 + 1):
        resto = TOTAL - cadernos * 12 - canetas * 3
        if resto <= 0 or resto % 2 != 0:
            continue
        borrachas = resto // 2
        if cadernos + canetas + borrachas <= 10:
            print(cadernos, "cadernos,", canetas, "canetas,", borrachas, "borrachas")
```

```saida
3 cadernos, 2 canetas, 4 borrachas
3 cadernos, 4 canetas, 1 borrachas
```

Um terceiro laço para as borrachas também funcionaria. Mas, depois de escolher cadernos e canetas, a quantidade de borrachas já está determinada pelo dinheiro que resta. Calcular em vez de procurar elimina um nível inteiro. Conferindo: 36 + 6 + 8 = 50 e 36 + 12 + 2 = 50.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Condicionais: if, elif e else](16-condicionais.html)
- [Contadores e acumuladores](22-contadores-e-acumuladores.html)
- [Estrutura de um programa e indentação](/modulos/01-introducao/10-estrutura-e-indentacao.html#aninhados)
- Documentação oficial: [mais ferramentas de controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html)

=== modulos/02-fundamentos/22-contadores-e-acumuladores.html | Contadores e acumuladores | Padrões que resolvem a maior parte dos problemas com repetição: contar, somar, encontrar o maior e sinalizar.
## O que é {#o-que-e}

São variáveis que guardam um resultado parcial enquanto um laço avança.

| Padrão | Guarda | Início | Atualização |
|---|---|---|---|
| **Contador** | Quantas vezes algo ocorreu | `0` | `+= 1` |
| **Acumulador** (soma) | O total até agora | `0` | `+= valor` |
| **Acumulador** (produto) | O produto até agora | `1` | `*= valor` |
| **Maior / menor** | O extremo encontrado | O primeiro item | Troca se for superado |
| **Sinalizador** | Se algo aconteceu | `False` | `= True` |

## Por que existem {#por-que-existem}

Dentro de um laço, a variável do item é substituída a cada volta. Sem outra variável que atravesse as repetições, nada seria lembrado. Todos os padrões têm a mesma estrutura:

```texto
prepara a variável          # antes do laço
para cada item:
    atualiza a variável     # dentro do laço
usa o resultado             # depois do laço
```

## Contador e acumulador {#contador-e-acumulador}

:::rastreador

```python
notas = [8, 5, 9]
soma = 0
aprovados = 0
for nota in notas:
    soma += nota
    if nota >= 7:
        aprovados += 1
print(soma / len(notas), aprovados)
```

```passos
Os dados a processar.
O acumulador começa em 0, o valor que não altera uma soma.
O contador começa em 0: nada foi contado ainda.
Primeira nota: 8.
soma passa a valer 8.
8 >= 7 é verdadeiro.
aprovados passa a valer 1.
Segunda nota: 5.
soma passa a valer 13.
5 >= 7 é falso. O contador não muda.
Terceira nota: 9.
soma passa a valer 22.
9 >= 7 é verdadeiro.
aprovados passa a valer 2.
As notas acabaram.
Média e quantidade de aprovados, calculadas com os resultados acumulados.
```

:::

O valor inicial precisa ser **neutro** para a operação. Zero não muda uma soma, e um não muda uma multiplicação. Um produto que começa em zero termina em zero:

```python
fatorial = 1
for n in range(1, 6):
    fatorial *= n
print("5! =", fatorial)
```

```saida
5! = 120
```

Textos também se acumulam, a partir de `""`:

```python
sigla = ""
for palavra in "Organização das Nações Unidas".split():
    if palavra[0].isupper():
        sigla += palavra[0]
print(sigla)
```

```saida
ONU
```

## Maior e menor {#maior-e-menor}

```python
temperaturas = [-3, -7, -1, -4]

maior = temperaturas[0]
menor = temperaturas[0]
for t in temperaturas:
    if t > maior:
        maior = t
    if t < menor:
        menor = t

print("Maior:", maior)
print("Menor:", menor)
```

```saida
Maior: -1
Menor: -7
```

Comece com o **primeiro item**, e não com zero. Com `maior = 0`, o resultado seria 0, uma temperatura que não está na lista. É um defeito que só aparece quando todos os valores são negativos, e por isso passa despercebido.

## Sinalizador {#sinalizador}

Um **sinalizador** (*flag*) registra se algo ocorreu em algum momento:

```python
entregas = ["ok", "ok", "atrasada", "ok"]

houve_atraso = False
for situacao in entregas:
    if situacao == "atrasada":
        houve_atraso = True
        break

print("Houve atraso?", houve_atraso)
```

```saida
Houve atraso? True
```

O erro típico é acrescentar um `else: houve_atraso = False`. A última entrega, "ok", apagaria o registro do atraso. Um sinalizador só muda em uma direção.

## Funções prontas {#funcoes-prontas}

Para os casos mais comuns, o Python já oferece funções:

```python
notas = [8, 5, 9]

print(sum(notas), len(notas))
print(max(notas), min(notas))
print("atrasada" in ["ok", "atrasada"])
```

```saida
22 3
9 5
True
```

| Use a função pronta | Escreva o laço |
|---|---|
| Uma única informação, direta | Várias informações na mesma passagem |
| Os dados já estão em uma lista | Os dados chegam um a um, pelo teclado ou por um arquivo |
| | A regra tem condições próprias |

Aprenda o padrão mesmo assim. Muitas regras de negócio não têm função pronta, e você precisará reconhecê-lo em código alheio.

## Exemplo prático: resumo de vendas do dia {#exemplo-pratico}

```python arquivo="resumo.py" entrada="150|89.90|420|35.50|0"
total = 0
quantidade = 0
acima_de_100 = 0
maior = None

while True:
    valor = float(input("Venda (0 encerra): "))
    if valor == 0:
        break
    total += valor
    quantidade += 1
    if valor > 100:
        acima_de_100 += 1
    if maior is None or valor > maior:
        maior = valor

print("-" * 30)
if quantidade == 0:
    print("Nenhuma venda registrada")
else:
    print(f"Vendas: {quantidade}")
    print(f"Total: R$ {total:.2f}")
    print(f"Ticket médio: R$ {total / quantidade:.2f}")
    print(f"Maior venda: R$ {maior:.2f}")
    print(f"Acima de R$ 100: {acima_de_100 / quantidade:.0%}")
```

```saida
Venda (0 encerra): 150
Venda (0 encerra): 89.90
Venda (0 encerra): 420
Venda (0 encerra): 35.50
Venda (0 encerra): 0
------------------------------
Vendas: 4
Total: R$ 695.40
Ticket médio: R$ 173.85
Maior venda: R$ 420.00
Acima de R$ 100: 50%
```

**Análise.**

- Quatro resultados são obtidos em uma única passagem, sem guardar as vendas.
- `maior` começa em `None`, porque ainda não há primeiro item. O teste `maior is None or valor > maior` aproveita o [curto-circuito](11-operadores-relacionais-e-logicos.html#curto-circuito): na primeira venda, a comparação com `None`, que daria erro, nem é avaliada.
- O caso "nenhuma venda" é tratado antes da divisão. Programas reais encontram dias vazios.

## Erros comuns {#erros-comuns}

**Inicializar dentro do laço.** O valor é zerado a cada volta:

```python
total = 0
for valor in [10, 20, 30]:
    total = 0          # deveria estar só antes do laço
    total += valor
print(total)
```

```saida
30
```

O resultado é o último item, um sintoma fácil de reconhecer.

**Usar `=` no lugar de `+=`.** O sintoma é o mesmo: sobra só o último valor.

**Dividir por uma contagem que pode ser zero.** Se nenhum item passar pelo filtro, a média gera `ZeroDivisionError`. Teste `if quantidade > 0` antes de dividir.

**Calcular a média dentro do laço.** Funciona, mas repete a divisão sem necessidade. Calcule uma vez, no final.

## Boas práticas {#boas-praticas}

- Use nomes que digam o que se acumula: `total_vendas`, `quantidade_erros`.
- Confira com um exemplo pequeno, calculado à mão.
- Pense no caso vazio antes de escrever a divisão.

## Exercícios {#exercicios}

:::exercicio basico Passos da semana
Com `passos = [4200, 8100, 6500, 3000, 9900]`, some tudo com um laço, sem usar `sum`, e mostre o total e a média.

:::solucao
```python
passos = [4200, 8100, 6500, 3000, 9900]

total = 0
for quantidade in passos:
    total += quantidade

print("Total:", total)
print("Média:", total / len(passos))
```

```saida
Total: 31700
Média: 6340.0
```

O acumulador nasce **antes** do laço e é usado **depois** dele. Confira com `sum(passos)`.
:::
:::

:::exercicio basico Dias de chuva
Com `chuva = [0, 12, 3, 0, 0, 25, 1]`, em milímetros por dia, conte em quantos dias choveu.

:::solucao
```python
chuva = [0, 12, 3, 0, 0, 25, 1]

dias = 0
for milimetros in chuva:
    if milimetros > 0:
        dias += 1

print("Choveu em", dias, "dias")
```

```saida
Choveu em 4 dias
```

Um contador soma sempre 1, e não o valor do item. Trocar `dias += 1` por `dias += milimetros` transformaria o contador em acumulador e daria 41.
:::
:::

:::exercicio basico Salto mais longo
Com `saltos = [5.1, 6.3, 5.8]`, encontre o maior com um laço, sem usar `max`.

:::solucao
```python
saltos = [5.1, 6.3, 5.8]

maior = saltos[0]
for salto in saltos:
    if salto > maior:
        maior = salto

print("Maior salto:", maior)
```

```saida
Maior salto: 6.3
```

Começar com o primeiro item, e não com zero, faz o programa funcionar também quando todos os valores são negativos, como em temperaturas.
:::
:::

:::exercicio basico Alguém com alergia?
Com `respostas = ["não", "não", "sim", "não"]`, use um sinalizador para mostrar `Separar o amendoim` se houver ao menos um "sim", ou `Cardápio liberado`.

:::solucao
```python
respostas = ["não", "não", "sim", "não"]

alergia = False
for resposta in respostas:
    if resposta == "sim":
        alergia = True

if alergia:
    print("Separar o amendoim")
else:
    print("Cardápio liberado")
```

```saida
Separar o amendoim
```

A decisão vem depois do laço, quando todas as respostas já foram vistas. Não há `else` dentro do `for`: ele apagaria o "sim" encontrado antes.
:::
:::

:::exercicio basico Pares e ímpares
Na lista `[4, 7, 10, 3, 8, 5]`, conte os pares, some os ímpares e mostre os dois resultados.

:::solucao
```python
pares = 0
soma_impares = 0
for n in [4, 7, 10, 3, 8, 5]:
    if n % 2 == 0:
        pares += 1
    else:
        soma_impares += n

print("Pares:", pares)
print("Soma dos ímpares:", soma_impares)
```

```saida
Pares: 3
Soma dos ímpares: 15
```
:::
:::

:::exercicio intermediario Painel de vendas
A partir de `vendas = [320, 150, 0, 480, 275]`, com os valores de segunda a sexta, mostre um gráfico de barras em que cada `#` vale R$ 50 (use `//`). Ao final, mostre o total da semana.

:::solucao
```python
vendas = [320, 150, 0, 480, 275]
VALOR_POR_SIMBOLO = 50

total = 0
for venda in vendas:
    print("#" * (venda // VALOR_POR_SIMBOLO), venda)
    total += venda

print("Total:", total)
```

```saida
###### 320
### 150
 0
######### 480
##### 275
Total: 1225
```

`320 // 50` resulta em 6, a quantidade de vezes que 50 cabe inteiro em 320. Compare com o [gráfico do módulo 1](/modulos/01-introducao/13-exercicios.html#desafiador), que precisava de uma linha para cada dia.
:::
:::

:::exercicio intermediario Média sem os extremos
Em algumas competições, a maior e a menor nota são descartadas. Calcule a média restante de `[8.5, 9.0, 7.0, 9.5, 8.0]` com um único laço.

:::solucao
```python
notas = [8.5, 9.0, 7.0, 9.5, 8.0]

soma = 0
maior = menor = notas[0]
for nota in notas:
    soma += nota
    if nota > maior:
        maior = nota
    if nota < menor:
        menor = nota

media = (soma - maior - menor) / (len(notas) - 2)
print(f"{media:.2f}")
```

```saida
8.50
```

Não é preciso remover nada da lista: some tudo e desconte os extremos. Com menos de três notas a conta não faz sentido, e o programa deveria avisar.
:::
:::

:::exercicio desafiador Maior sequência
Na lista de resultados `"VVDVVVDDV"`, em que V é vitória e D é derrota, encontre o tamanho da maior sequência de vitórias seguidas.

:::solucao
```python
resultados = "VVDVVVDDV"

atual = 0
recorde = 0
for resultado in resultados:
    if resultado == "V":
        atual += 1
        recorde = max(recorde, atual)
    else:
        atual = 0

print("Maior sequência:", recorde)
```

```saida
Maior sequência: 3
```

São dois contadores com papéis diferentes: `atual` volta a zero a cada derrota, e `recorde` guarda o melhor. O recorde é atualizado dentro do `if`, a cada vitória. Se fosse atualizado só na derrota, uma sequência no final da lista se perderia.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Repetição com for e range()](19-for-e-range.html)
- [Operadores aritméticos e de atribuição](10-operadores-aritmeticos.html#atribuicao)
- Documentação oficial: [`sum`](https://docs.python.org/pt-br/3/library/functions.html#sum), [`max`](https://docs.python.org/pt-br/3/library/functions.html#max) e [`min`](https://docs.python.org/pt-br/3/library/functions.html#min)

=== modulos/02-fundamentos/23-validacao.html | Validação de entradas | Conferir os dados antes de usá-los, para que um erro de digitação não derrube o programa nem produza um resultado absurdo.
## O que é {#o-que-e}

**Validar** é verificar se um dado atende às condições necessárias antes de utilizá-lo. Há três níveis de verificação:

| Nível | Pergunta | Exemplo de falha |
|---|---|---|
| **Presença** | Algo foi informado? | A pessoa pressionou <kbd>Enter</kbd> sem digitar |
| **Formato** | Pode ser convertido para o tipo esperado? | `"vinte"` no lugar de `20` |
| **Regra** | O valor faz sentido? | Idade `-3`, nota `57`, mês `13` |

Um dado pode passar nos dois primeiros e falhar no terceiro. É o caso mais perigoso, porque nenhuma mensagem de erro aparece sozinha.

## Por que existe {#por-que-existe}

Pessoas se enganam, arquivos vêm incompletos e outros sistemas mudam. O princípio profissional é: **não confie em nenhum dado que venha de fora do programa**. Quanto mais cedo o problema é percebido, mais fácil é explicá-lo a quem pode corrigi-lo.

## Como funciona: o ciclo de validação {#ciclo}

<figure class="diagrama"><svg viewBox="0 0 700 180" role="img" aria-label="Ciclo: pedir, verificar o formato, verificar a regra; em caso de falha, explicar e pedir de novo">
<rect class="d-caixa" x="10" y="30" width="110" height="50" rx="6"/><text class="meio" x="65" y="60">pedir</text><path class="d-seta" d="M120 55H157"/>
<path class="d-azul" d="M235 15L312 55L235 95L160 55Z"/><text class="meio" x="235" y="51">formato</text><text class="meio" x="235" y="68">válido?</text><path class="d-seta" d="M312 55H357"/><text class="peq" x="320" y="47">sim</text>
<path class="d-azul" d="M435 15L512 55L435 95L360 55Z"/><text class="meio" x="435" y="51">regra</text><text class="meio" x="435" y="68">atendida?</text><path class="d-seta" d="M512 55H557"/><text class="peq" x="520" y="47">sim</text>
<rect class="d-verde" x="560" y="30" width="130" height="50" rx="6"/><text class="meio" x="625" y="60">usar o valor</text>
<path class="d-linha" d="M435 95V140H385"/><path class="d-seta" d="M235 95V117"/><text class="peq" x="243" y="110">não</text><text class="peq" x="443" y="112">não</text>
<rect class="d-verm" x="150" y="120" width="235" height="42" rx="6"/><text class="meio" x="267" y="146">explicar o que está errado</text><path class="d-seta" d="M150 141H65V83"/>
</svg><figcaption>O programa só sai do ciclo com um valor que pode ser usado sem medo.</figcaption></figure>

## Validar regras com while {#regras}

Se o formato está garantido, falta verificar o intervalo:

```python entrada="15|-2|8.5"
nota = float(input("Nota (0 a 10): "))
while not 0 <= nota <= 10:
    print("A nota deve estar entre 0 e 10.")
    nota = float(input("Nota (0 a 10): "))
print("Nota registrada:", nota)
```

```saida
Nota (0 a 10): 15
A nota deve estar entre 0 e 10.
Nota (0 a 10): -2
A nota deve estar entre 0 e 10.
Nota (0 a 10): 8.5
Nota registrada: 8.5
```

Funciona até alguém digitar `oito`. Nesse caso, `float` falha antes de o `while` ter chance de verificar.

## Validar o formato com try e except {#try-except}

`float("oito")` lança uma exceção, e a exceção encerra o programa. A estrutura `try`/`except` permite reagir em vez de parar:

```python entrada="oito"
try:
    nota = float(input("Nota: "))
    print("Convertida:", nota)
except ValueError:
    print("Isso não é um número.")
print("O programa continua")
```

```saida
Nota: oito
Isso não é um número.
O programa continua
```

**Como ler:** *tente* executar o bloco. Se ocorrer um `ValueError`, abandone o bloco e execute o `except`. Se não ocorrer, ignore o `except`. A linha `print("Convertida:"...)` foi pulada porque veio depois do ponto da falha.

O [módulo 7](/modulos/07-excecoes/01-o-que-voce-ja-sabe.html) é inteiro sobre exceções. Por ora, bastam duas regras:

1. Coloque no `try` apenas o que pode falhar.
2. Informe **qual** exceção espera (`ValueError`). Um `except:` sozinho esconde qualquer defeito, inclusive os seus.

## O padrão completo {#padrao-completo}

Juntando laço, `try` e regra:

```python arquivo="ler_nota.py" entrada="oito||12|8,5"
while True:
    texto = input("Nota (0 a 10): ").strip().replace(",", ".")
    try:
        nota = float(texto)
    except ValueError:
        print("Digite um número, como 7,5.")
        continue
    if 0 <= nota <= 10:
        break
    print("A nota deve estar entre 0 e 10.")

print("Nota registrada:", nota)
```

```saida
Nota (0 a 10): oito
Digite um número, como 7,5.
Nota (0 a 10): 
Digite um número, como 7,5.
Nota (0 a 10): 12
A nota deve estar entre 0 e 10.
Nota (0 a 10): 8,5
Nota registrada: 8.5
```

**Análise.**

- Cada problema tem uma mensagem própria, que diz **como corrigir**. "Entrada inválida" não ajuda ninguém.
- `continue` volta ao início quando o formato está errado, pois não há número para testar.
- `break` só é alcançado com um valor convertido e dentro do intervalo. Depois do laço, `nota` é confiável.
- `nan` também é barrado: qualquer comparação com `nan` é falsa.

Memorize essa estrutura. Ela aparece em praticamente todo programa interativo, e no módulo 4 vira uma [função reutilizável](/modulos/04-funcoes/03-return.html#exemplo-pratico).

## Alternativa: testar o texto antes {#isdecimal}

Strings têm métodos que verificam o conteúdo:

```python
for texto in ["42", "-5", "3.5", "", "²"]:
    print(repr(texto), texto.isdecimal(), texto.isdigit())
```

```saida
'42' True True
'-5' False False
'3.5' False False
'' False False
'²' False True
```

`isdecimal` é verdadeiro quando há pelo menos um caractere e todos são algarismos. Serve para inteiros sem sinal. Muitos tutoriais usam `isdigit`, que aceita o expoente `²`, e então `int("²")` falha mesmo assim.

| Abordagem | Quando usar |
|---|---|
| `try` e `except` | Números em geral: cobre negativos, decimais e casos não previstos |
| `isdecimal` | Códigos formados só por algarismos, mantidos como texto: CEP, matrícula |
| `in` com as opções | Escolhas fechadas: menus, sim ou não |

Em Python é comum preferir tentar e tratar a falha. O argumento é simples: quem melhor sabe se um texto pode virar número é a própria função que converte.

## Validar escolhas e textos {#textos}

```python entrada="talvez|SIM"
resposta = input("Confirmar? (sim/não) ").strip().lower()
while resposta not in ("sim", "não", "nao", "s", "n"):
    resposta = input("Responda sim ou não: ").strip().lower()

confirmado = resposta.startswith("s")
print("Confirmado:", confirmado)
```

```saida
Confirmar? (sim/não) talvez
Responda sim ou não: SIM
Confirmado: True
```

Aceitar variações razoáveis ("SIM", "s", "nao" sem acento) é melhor do que recusar. O programa deve se adaptar às pessoas, desde que não haja dúvida sobre o que quiseram dizer.

## Exemplo prático: cadastro de produto {#exemplo-pratico}

```python arquivo="cadastro_produto.py" entrada="ab|Café 500g|grátis|0|18,90|-3|40"
PRECO_MAXIMO = 10_000

# Nome: presença e tamanho
nome = input("Nome: ").strip()
while len(nome) < 3:
    print("O nome precisa ter ao menos 3 caracteres.")
    nome = input("Nome: ").strip()

# Preço: formato e regra
while True:
    texto = input("Preço (ex.: 18,90): ").strip().replace(",", ".")
    try:
        preco = float(texto)
    except ValueError:
        print("Digite apenas o número, sem R$.")
        continue
    if 0 < preco <= PRECO_MAXIMO:
        break
    print(f"O preço deve ser maior que zero e até {PRECO_MAXIMO}.")

# Quantidade: inteiro não negativo
while True:
    texto = input("Quantidade: ").strip()
    if texto.isdecimal():
        quantidade = int(texto)
        break
    print("Digite um número inteiro, zero ou maior.")

print("-" * 30)
print(f"{nome}: {quantidade} un. a R$ {preco:.2f}")
```

```saida
Nome: ab
O nome precisa ter ao menos 3 caracteres.
Nome: Café 500g
Preço (ex.: 18,90): grátis
Digite apenas o número, sem R$.
Preço (ex.: 18,90): 0
O preço deve ser maior que zero e até 10000.
Preço (ex.: 18,90): 18,90
Quantidade: -3
Digite um número inteiro, zero ou maior.
Quantidade: 40
------------------------------
Café 500g: 40 un. a R$ 18.90
```

**Análise.** Três dados, três técnicas, escolhidas conforme o tipo. O preço máximo parece exagero, mas pega um erro comum: esquecer a vírgula e digitar `189000`. A quantidade zero é aceita, e o preço zero não. São decisões de negócio, e por isso devem estar explícitas no código.

## Erros comuns {#erros-comuns}

**Validar depois de usar.** A verificação precisa vir antes da divisão ou do cálculo.

**Usar `if` no lugar de `while`.** Com `if`, a pessoa tem só uma segunda chance. O segundo valor não é verificado.

**`except` genérico.** `except:` ou `except Exception:` sem critério transforma um erro de digitação *seu* em "número inválido", e você perde a pista.

**Mensagens que culpam.** Prefira "Digite um número entre 1 e 12" a "Você errou".

**Validar só o caso que você imaginou.** Teste vazio, espaços, letras, negativo, zero, valor enorme e os limites.

## Boas práticas {#boas-praticas}

- Diga na pergunta o que é aceito. A melhor validação é a que não precisa acontecer.
- Valide na entrada. O restante do programa pode então confiar nos dados.
- Guarde os limites em constantes, e use-as também nas mensagens.
- Limite as tentativas quando houver risco de abuso, como em senhas.

## Exercícios {#exercicios}

:::exercicio basico Mês válido
Peça um mês de 1 a 12 e repita até receber um válido. Suponha que a pessoa digita sempre um inteiro.

:::solucao
```python entrada="0|13|7"
mes = int(input("Mês (1 a 12): "))
while mes < 1 or mes > 12:
    mes = int(input("Inválido. Mês (1 a 12): "))
print("Mês escolhido:", mes)
```

```saida
Mês (1 a 12): 0
Inválido. Mês (1 a 12): 13
Inválido. Mês (1 a 12): 7
Mês escolhido: 7
```

Com `and` no lugar de `or`, a condição seria impossível e nada seria recusado.
:::
:::

:::exercicio intermediario Divisor protegido
Peça dois números e mostre a divisão. Trate textos que não são números e o divisor zero, repetindo apenas a pergunta que falhou.

:::solucao
```python entrada="dez|10|0|4"
while True:
    try:
        dividendo = float(input("Dividendo: "))
        break
    except ValueError:
        print("Digite um número.")

while True:
    try:
        divisor = float(input("Divisor: "))
    except ValueError:
        print("Digite um número.")
        continue
    if divisor != 0:
        break
    print("O divisor não pode ser zero.")

print("Resultado:", dividendo / divisor)
```

```saida
Dividendo: dez
Digite um número.
Dividendo: 10
Divisor: 0
O divisor não pode ser zero.
Divisor: 4
Resultado: 2.5
```

Cada pergunta tem o próprio laço. Com um laço só, um erro no divisor obrigaria a digitar o dividendo outra vez. No primeiro laço, o `break` pode ficar dentro do `try`: ele só é alcançado se a conversão der certo.
:::
:::

:::exercicio desafiador Data plausível
Leia dia, mês e ano e diga se a data existe, considerando meses de 30 e 31 dias e anos bissextos. Teste com 31/4/2027, 29/2/2028 e 29/2/2027.

:::solucao
```python
for dia, mes, ano in [(31, 4, 2027), (29, 2, 2028), (29, 2, 2027), (15, 13, 2027)]:
    bissexto = (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0

    if mes == 2:
        dias_no_mes = 29 if bissexto else 28
    elif mes in (4, 6, 9, 11):
        dias_no_mes = 30
    else:
        dias_no_mes = 31

    valida = 1 <= mes <= 12 and 1 <= dia <= dias_no_mes
    print(f"{dia:02d}/{mes:02d}/{ano}:", "existe" if valida else "não existe")
```

```saida
31/04/2027: não existe
29/02/2028: existe
29/02/2027: não existe
15/13/2027: não existe
```

O mês é conferido junto com o dia, porque o mês 13 cairia no `else` e receberia 31 dias. Em um projeto real, use o módulo `datetime` ([módulo 6](/modulos/06-strings-datas-arquivos/04-date-time-datetime.html)), que já conhece essas regras. Escrever à mão uma vez ajuda a entender o que ele faz.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Entrada de dados com input()](13-input.html) e [Conversão de tipos](09-conversao-de-tipos.html)
- [Repetição com while](18-while.html)
- [Erros de sintaxe e erros de execução](/modulos/01-introducao/12-erros.html)
- Documentação oficial: [tratamento de exceções](https://docs.python.org/pt-br/3/tutorial/errors.html#handling-exceptions) e [`str.isdecimal`](https://docs.python.org/pt-br/3/library/stdtypes.html#str.isdecimal)

=== modulos/02-fundamentos/24-desenvolvimento-de-algoritmos.html | Desenvolvimento de algoritmos em Python | Do enunciado ao programa testado: um método aplicado do começo ao fim em três problemas de dificuldade crescente.
## O que muda agora {#o-que-muda}

No módulo 1 você conheceu [algoritmos](/modulos/01-introducao/07-algoritmos-e-logica.html) no papel. Agora tem as ferramentas para executá-los: variáveis, operadores, decisões e repetições. A dificuldade deixa de ser o comando e passa a ser a pergunta "por onde eu começo?". Este capítulo responde com um método.

## O método em seis passos {#metodo}

| Passo | Pergunta | Produto |
|---|---|---|
| 1. Entender | O que entra, o que sai, quais são as regras? | Tabela ou lista |
| 2. Exemplificar | Qual o resultado para um caso simples, à mão? | Casos de teste |
| 3. Esboçar | Quais são os grandes passos? | Comentários ou pseudocódigo |
| 4. Implementar | Qual é a menor versão que funciona? | Código executável |
| 5. Testar | Funciona nos casos-limite? | Correções |
| 6. Melhorar | Está claro? Há repetição? | Versão final |

A ordem não é burocracia. Quem pula o passo 2 não tem como saber se o programa está certo.

## Reconhecer padrões {#padroes}

A maioria dos problemas iniciais é uma combinação de poucos padrões. Procure pistas no enunciado:

| O enunciado diz | Padrão provável | Capítulo |
|---|---|---|
| "quantos", "quantas vezes" | Contador | [22](22-contadores-e-acumuladores.html) |
| "total", "soma", "média" | Acumulador | [22](22-contadores-e-acumuladores.html) |
| "o maior", "o mais barato" | Extremo | [22](22-contadores-e-acumuladores.html#maior-e-menor) |
| "existe algum", "verifique se" | Busca com sinalizador | [22](22-contadores-e-acumuladores.html#sinalizador) |
| "até que", "enquanto" | `while` | [18](18-while.html) |
| "para cada" | `for` | [19](19-for-e-range.html) |
| "se", "caso", "exceto" | Condicional | [16](16-condicionais.html) |
| "divisível", "a cada", "agrupar" | `%` e `//` | [05](05-inteiros.html#divisao-e-resto) |

## Problema 1: adivinhar o número {#problema-1}

> O programa sorteia um número de 1 a 100. A pessoa tenta adivinhar, recebendo dicas de "maior" ou "menor". No final, mostre a quantidade de tentativas.

**Entender.** Entra: palpites. Sai: dica a cada palpite e total de tentativas. Regra: termina quando acertar.

**Reconhecer.** "Até acertar" pede `while`. "Quantidade de tentativas" pede um contador.

**Esboçar** com comentários, que depois viram código:

```texto
sortear o número
enquanto não acertar:
    ler o palpite
    contar a tentativa
    comparar e dar a dica
mostrar as tentativas
```

**Implementar.** Para testar, comece com um número fixo no lugar do sorteio. Um resultado que muda a cada execução é difícil de conferir.

```python arquivo="adivinhar.py" entrada="50|25|37|42"
secreto = 42                 # trocar por random.randint(1, 100)
tentativas = 0
palpite = None

while palpite != secreto:
    palpite = int(input("Palpite: "))
    tentativas += 1
    if palpite < secreto:
        print("O número é maior")
    elif palpite > secreto:
        print("O número é menor")

print(f"Acertou em {tentativas} tentativas")
```

```saida
Palpite: 50
O número é menor
Palpite: 25
O número é maior
Palpite: 37
O número é maior
Palpite: 42
Acertou em 4 tentativas
```

**Análise.** `palpite` começa em `None` para que a primeira comparação seja verdadeira. Funcionando com o valor fixo, acrescente `import random` no topo e troque a primeira linha por `secreto = random.randint(1, 100)`.

**Uma observação sobre estratégia.** Se cada palpite estiver no meio do intervalo restante, bastam no máximo 7 tentativas para qualquer número de 1 a 100, porque cada dica elimina metade das opções, e 2⁷ = 128. Essa ideia se chama **busca binária** e é um dos algoritmos mais importantes da computação.

## Problema 2: validar um CPF {#problema-2}

> Verifique se os dois últimos dígitos de um CPF são coerentes com os nove primeiros.

**Entender.** O problema exige conhecer a regra. Para o primeiro dígito verificador: multiplique os 9 primeiros algarismos por 10, 9, 8... até 2 e some. Calcule soma × 10 e tome o resto da divisão por 11. Se o resto for 10, o dígito é 0. Para o segundo, repita com os 10 primeiros algarismos e pesos de 11 a 2.

**Exemplificar.** Para `529.982.247-25`, os primeiros nove são 529982247:

5×10 + 2×9 + 9×8 + 9×7 + 8×6 + 2×5 + 2×4 + 4×3 + 7×2 = 295. Depois, 2950 % 11 = 2. O primeiro dígito é 2, como esperado.

**Implementar uma parte por vez.** Primeiro, só o primeiro dígito, com um valor conhecido:

```python
cpf = "52998224725"

soma = 0
for i in range(9):
    soma += int(cpf[i]) * (10 - i)
digito = soma * 10 % 11 % 10
print(soma, digito)
```

```saida
295 2
```

O `% 10` final transforma o caso especial 10 em 0 e mantém os demais. Batendo com a conta à mão, é seguro prosseguir.

**Generalizar.** O segundo dígito usa o mesmo cálculo com um algarismo a mais. Em vez de copiar o bloco, perceba o que muda: a quantidade, 9 ou 10. Isso pede um laço externo:

```python arquivo="cpf.py"
for entrada in ["529.982.247-25", "529.982.247-26", "111.111.111-11", "123"]:
    cpf = entrada.replace(".", "").replace("-", "")

    if len(cpf) != 11 or not cpf.isdecimal() or cpf == cpf[0] * 11:
        print(entrada, "inválido")
        continue

    valido = True
    for quantidade in (9, 10):
        soma = 0
        for i in range(quantidade):
            soma += int(cpf[i]) * (quantidade + 1 - i)
        digito = soma * 10 % 11 % 10
        if digito != int(cpf[quantidade]):
            valido = False

    print(entrada, "válido" if valido else "inválido")
```

```saida
529.982.247-25 válido
529.982.247-26 inválido
111.111.111-11 inválido
123 inválido
```

**Análise.**

- A validação do formato vem primeiro. Sem ela, `"123"` causaria um `IndexError`.
- `cpf == cpf[0] * 11` barra as sequências repetidas. Elas passam no cálculo, mas não são CPFs reais. Só se descobre isso pesquisando a regra ou testando.
- O programa verifica a coerência dos dígitos, e não se o CPF existe ou a quem pertence.
- O mesmo processo de "acerte uma parte, depois generalize" serve para CNPJ, cartões e códigos de barras.

## Problema 3: simulador de caixa eletrônico {#problema-3}

> Mostre um menu com saldo, depósito, saque e sair. O saque só é permitido até o saldo e até R$ 1.000 por operação. No final, mostre a quantidade de operações.

**Entender.** São várias funcionalidades. Divida e construa uma por vez, testando a cada passo:

1. O menu que repete e encerra.
2. A opção de saldo.
3. O depósito, com validação.
4. O saque, com as duas regras.
5. A contagem.

```python arquivo="caixa_eletronico.py" entrada="2|500|3|1200|3|800|3|abc|3|150|1|9|0"
LIMITE_SAQUE = 1000

saldo = 200.0
operacoes = 0

while True:
    print("\n1-Saldo  2-Depósito  3-Saque  0-Sair")
    opcao = input("Opção: ").strip()

    if opcao == "0":
        break

    if opcao == "1":
        print(f"Saldo: R$ {saldo:.2f}")
        continue

    if opcao not in ("2", "3"):
        print("Opção inexistente")
        continue

    # Depósito e saque precisam de um valor positivo
    try:
        valor = float(input("Valor: ").replace(",", "."))
    except ValueError:
        print("Valor inválido")
        continue
    if not 0 < valor < 1_000_000:
        print("Valor fora do permitido")
        continue

    if opcao == "2":
        saldo += valor
    elif valor > LIMITE_SAQUE:
        print(f"O limite por saque é R$ {LIMITE_SAQUE}")
        continue
    elif valor > saldo:
        print("Saldo insuficiente")
        continue
    else:
        saldo -= valor

    operacoes += 1
    print("Operação realizada")

print(f"\nOperações: {operacoes}. Saldo final: R$ {saldo:.2f}")
```

```saida

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 2
Valor: 500
Operação realizada

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 3
Valor: 1200
O limite por saque é R$ 1000

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 3
Valor: 800
Saldo insuficiente

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 3
Valor: abc
Valor inválido

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 3
Valor: 150
Operação realizada

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 1
Saldo: R$ 550.00

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 9
Opção inexistente

1-Saldo  2-Depósito  3-Saque  0-Sair
Opção: 0

Operações: 2. Saldo final: R$ 550.00
```

**Análise.**

- Cada situação inválida é tratada com uma mensagem e um `continue`. Quem chega às duas últimas linhas do laço realizou a operação.
- A leitura e a validação do valor são comuns a depósito e saque, e por isso aparecem uma vez só.
- Os testes cobrem sucesso, limite, saldo, texto inválido e opção inexistente. Foram planejados antes da execução.
- O programa tem 45 linhas e já começa a ficar longo. A sensação de que ele "pede" uma divisão em partes é o ponto de partida do [módulo 4](/modulos/04-funcoes/01-o-que-sao-funcoes.html).

## Quando travar {#quando-travar}

1. **Reduza o problema.** Resolva para um item, depois para três, depois para qualquer quantidade.
2. **Faça à mão, devagar,** e narre cada passo. A narração é o algoritmo.
3. **Mostre os valores.** Um `print(f"{variavel=}")` dentro do laço costuma revelar o engano. Para ver tudo de uma vez, use o [depurador](#depurador).
4. **Volte à última versão que funcionava** e avance em passos menores.
5. **Explique em voz alta** para alguém ou para um objeto sobre a mesa. O hábito é tão comum que tem nome: *rubber duck debugging*, a depuração do pato de borracha.

## Depurar com o VS Code {#depurador}

O **depurador** executa o programa parando onde você mandar e mostra o valor de cada variável naquele instante. Faz o mesmo que os rastreadores deste curso, com o seu próprio código.

Este programa deveria contar os dias com menos de 15 graus. São dois, e ele mostra um:

```python arquivo="frio.py"
temperaturas = [12, 18, 9, 21]

frios = 0
for temperatura in temperaturas:
    if temperatura < 15:
        frios =+ 1

print("Dias frios:", frios)
```

```saida
Dias frios: 1
```

1. Clique na margem à esquerda do número da linha 5. Surge um ponto vermelho, o **ponto de parada** (*breakpoint*).
2. Na seta ao lado do botão ▷, escolha **Python Debugger: Debug Python File**.
3. O programa para **antes** de executar a linha 5. O painel da esquerda mostra, em **Variáveis**, `frios` igual a 0 e `temperatura` igual a 12.
4. Pressione <kbd>F10</kbd> para executar uma linha por vez e acompanhe `frios`.

Na primeira temperatura fria, `frios` passa a 1. Na segunda, continua em 1. A linha 6 não está somando: `=+ 1` atribui "mais um", ou seja, 1. O certo é `+= 1`.

| Tecla | Efeito |
|---|---|
| <kbd>F9</kbd> | Põe ou tira o ponto de parada da linha atual |
| <kbd>F5</kbd> | Continua até o próximo ponto de parada |
| <kbd>F10</kbd> | Executa a linha atual |
| <kbd>F11</kbd> | Entra na função chamada na linha, útil a partir do módulo 4 |
| <kbd>Shift</kbd> + <kbd>F5</kbd> | Encerra a depuração |

Use `print(f"{variavel=}")` para uma dúvida rápida e o depurador quando não souber para qual variável olhar. O módulo 12 mostra recursos como paradas condicionais.

## Erros comuns {#erros-comuns}

- **Escrever tudo e executar só no fim.** Com cinquenta linhas novas, há cinquenta suspeitos.
- **Corrigir por tentativa.** Trocar `<` por `<=` "para ver se funciona" sem entender a causa esconde o defeito.
- **Otimizar cedo demais.** Primeiro correto, depois claro, e rápido só se for necessário.
- **Generalizar antes de ter um caso funcionando.** Um programa "para qualquer quantidade de notas" que nunca funcionou com três não dá pistas de onde está o erro.

## Exercícios {#exercicios}

:::exercicio basico Identifique os padrões
Diga quais padrões cada enunciado exige, sem programar: (1) "Mostre a média das temperaturas acima de 30 °C"; (2) "Verifique se algum aluno faltou mais de 10 vezes"; (3) "Descubra em quantos anos uma população dobra crescendo 2% ao ano".

:::solucao
1. Um `for` com condicional, um acumulador e um contador, os dois dentro do `if`. Atenção ao caso em que nenhuma temperatura passa de 30.
2. Busca com sinalizador e `break`.
3. `while`, porque a quantidade de voltas é desconhecida, e um contador de anos. A resposta é 36.
:::
:::

:::exercicio intermediario Sequência de Fibonacci
Mostre os 10 primeiros termos da sequência em que cada número é a soma dos dois anteriores, começando em 0 e 1. Depois, a soma dos termos pares entre eles.

:::solucao
```python
anterior, atual = 0, 1
soma_pares = 0

for _ in range(10):
    print(anterior, end=" ")
    if anterior % 2 == 0:
        soma_pares += anterior
    anterior, atual = atual, anterior + atual

print("\nSoma dos pares:", soma_pares)
```

```saida
0 1 1 2 3 5 8 13 21 34 
Soma dos pares: 44
```

A atribuição múltipla calcula os dois lados direitos antes de alterar qualquer variável. Em duas linhas separadas, `anterior = atual` destruiria o valor necessário para a soma.
:::
:::

:::exercicio desafiador Cifra de César
Na cifra de César, cada letra é trocada pela que está 3 posições à frente no alfabeto, e o fim volta ao início (x vira a). Cifre `"python facil"`, mantendo os espaços. Dica: use o texto `"abcdefghijklmnopqrstuvwxyz"`, `find` e `%`.

:::solucao
```python
ALFABETO = "abcdefghijklmnopqrstuvwxyz"
DESLOCAMENTO = 3

mensagem = "python facil"
cifrada = ""
for letra in mensagem:
    posicao = ALFABETO.find(letra)
    if posicao == -1:
        cifrada += letra
    else:
        cifrada += ALFABETO[(posicao + DESLOCAMENTO) % 26]
print(cifrada)
```

```saida
sbwkrq idflo
```

O `% 26` faz a volta: x está na posição 23, e (23 + 3) % 26 é 0, a posição do a. Caracteres fora do alfabeto são copiados sem mudança. Para decifrar, basta usar `-3`, porque o `%` do Python funciona bem com negativos. A cifra é apenas um exercício: ela é quebrada em segundos e nunca deve proteger dados reais.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Algoritmos e lógica de programação](/modulos/01-introducao/07-algoritmos-e-logica.html)
- [Validação de entradas](23-validacao.html)
- [Projeto 1: Calculadora](26-projeto-calculadora.html)
- Documentação oficial: [módulo `random`](https://docs.python.org/pt-br/3/library/random.html) e [depuração no VS Code](https://code.visualstudio.com/docs/python/debugging)

=== modulos/02-fundamentos/25-exercicios.html | Exercícios do módulo 2 | Dezoito problemas de lógica em três níveis, para consolidar variáveis, operadores, decisões e repetições.
## Como aproveitar {#como-aproveitar}

- Aplique o [método em seis passos](24-desenvolvimento-de-algoritmos.html#metodo): entenda, calcule um exemplo à mão e só então programe.
- Resolva os básicos em sequência. Se dois seguidos parecerem difíceis, revise o capítulo antes de continuar.
- Depois de resolver, teste os limites: zero, negativo, vazio, valores iguais.
- Sua solução não precisa ser idêntica à apresentada. Precisa dar os resultados certos, e você precisa saber explicá-la.

Nos exercícios que pedem leitura, valide as entradas quando já se sentir à vontade com o [capítulo 23](23-validacao.html). As resoluções mostram a validação só quando ela é o assunto.

## Básico {#basico}

:::exercicio basico 1. Antecessor, sucessor e quadrado
Leia um inteiro e mostre o antecessor, o sucessor e o quadrado.

:::solucao
```python entrada="7"
n = int(input("Número: "))
print(f"Antecessor: {n - 1}, sucessor: {n + 1}, quadrado: {n ** 2}")
```

```saida
Número: 7
Antecessor: 6, sucessor: 8, quadrado: 49
```
:::
:::

:::exercicio basico 2. Dias em anos, meses e dias
Converta uma quantidade de dias em anos, meses e dias, considerando anos de 365 e meses de 30 dias. Para 800, o resultado é 2 anos, 2 meses e 10 dias.

:::solucao
```python entrada="800"
total = int(input("Dias: "))

anos = total // 365
resto = total % 365
meses = resto // 30
dias = resto % 30

print(f"{anos} anos, {meses} meses e {dias} dias")
```

```saida
Dias: 800
2 anos, 2 meses e 10 dias
```

O padrão é sempre o mesmo: `//` para extrair a unidade maior e `%` para continuar com o que sobrou.
:::
:::

:::exercicio basico 3. Aumento por faixa
Quem ganha até R$ 2.500 recebe 10% de aumento. Os demais recebem 6%. Mostre o novo salário com duas casas.

:::solucao
```python entrada="2500"
salario = float(input("Salário: "))

percentual = 10 if salario <= 2500 else 6
novo = salario * (1 + percentual / 100)

print(f"Aumento de {percentual}%: R$ {novo:.2f}")
```

```saida
Salário: 2500
Aumento de 10%: R$ 2750.00
```

Repare em um efeito da regra: quem ganha 2.500 passa a 2.750, e quem ganhava 2.550 passa a 2.703. Regras por faixa podem inverter posições, e vale apontar isso a quem fez o pedido.
:::
:::

:::exercicio basico 4. Contagem de vogais
Leia uma palavra e informe quantas vogais ela tem, sem diferenciar maiúsculas. Ignore acentos.

:::solucao
```python entrada="Eucalipto"
palavra = input("Palavra: ").lower()

vogais = 0
for letra in palavra:
    if letra in "aeiou":
        vogais += 1
print("Vogais:", vogais)
```

```saida
Palavra: Eucalipto
Vogais: 5
```
:::
:::

:::exercicio basico 5. Soma de um intervalo
Leia dois inteiros e some todos os números entre eles, incluindo os dois. Deve funcionar mesmo que o primeiro seja maior que o segundo.

:::solucao
```python entrada="8|5"
a = int(input("Primeiro: "))
b = int(input("Segundo: "))

if a > b:
    a, b = b, a

soma = 0
for n in range(a, b + 1):
    soma += n
print("Soma:", soma)
```

```saida
Primeiro: 8
Segundo: 5
Soma: 26
```

Colocar os valores em ordem no início evita escrever dois laços. O resultado é 5 + 6 + 7 + 8.
:::
:::

:::exercicio basico 6. Média com quantidade informada
Pergunte quantas notas serão digitadas, leia cada uma e mostre a média com uma casa decimal.

:::solucao
```python entrada="3|7|8.5|6"
quantidade = int(input("Quantas notas? "))

soma = 0
for i in range(1, quantidade + 1):
    soma += float(input(f"Nota {i}: "))

if quantidade > 0:
    print(f"Média: {soma / quantidade:.1f}")
else:
    print("Nenhuma nota informada")
```

```saida
Quantas notas? 3
Nota 1: 7
Nota 2: 8.5
Nota 3: 6
Média: 7.2
```

A média exata é 7,1666..., exibida como 7.2. A quantidade é conhecida antes do laço, então `for` é a escolha natural.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 7. Jokenpô
Leia as jogadas de duas pessoas (pedra, papel ou tesoura) e informe quem venceu ou se houve empate.

:::solucao
```python entrada="Papel|pedra"
um = input("Jogador 1: ").strip().lower()
dois = input("Jogador 2: ").strip().lower()

if um == dois:
    print("Empate")
elif (
    (um == "pedra" and dois == "tesoura")
    or (um == "papel" and dois == "pedra")
    or (um == "tesoura" and dois == "papel")
):
    print("Jogador 1 venceu")
else:
    print("Jogador 2 venceu")
```

```saida
Jogador 1: Papel
Jogador 2: pedra
Jogador 1 venceu
```

São nove combinações possíveis. Tratar o empate primeiro elimina três, e listar as três vitórias do jogador 1 deixa o restante para o `else`. O ponto fraco: se alguém digitar "lagarto", o jogador 2 vence. Uma versão completa validaria as jogadas.
:::
:::

:::exercicio intermediario 8. Caixa de supermercado
Leia preços até que seja digitado 0. Mostre a quantidade de itens, o total e o desconto: 5% a partir de R$ 100 e 10% a partir de R$ 300.

:::solucao
```python entrada="120|95.50|99.50|0"
total = 0
itens = 0

while True:
    preco = float(input("Preço: "))
    if preco == 0:
        break
    total += preco
    itens += 1

if total >= 300:
    taxa = 0.10
elif total >= 100:
    taxa = 0.05
else:
    taxa = 0

desconto = total * taxa
print(f"{itens} itens, total R$ {total:.2f}")
print(f"Desconto de {taxa:.0%}: R$ {desconto:.2f}")
print(f"A pagar: R$ {total - desconto:.2f}")
```

```saida
Preço: 120
Preço: 95.50
Preço: 99.50
Preço: 0
3 itens, total R$ 315.00
Desconto de 10%: R$ 31.50
A pagar: R$ 283.50
```

A faixa mais alta é testada primeiro. Quem gasta R$ 299 paga R$ 284,05, mais do que quem gasta R$ 315. É outra consequência da regra, e não um defeito do programa.
:::
:::

:::exercicio intermediario 9. FizzBuzz
Para os números de 1 a 15, mostre "Fizz" se for múltiplo de 3, "Buzz" se for de 5, "FizzBuzz" se for dos dois e o próprio número nos demais casos. É um exercício tradicional em entrevistas.

:::solucao
```python
for n in range(1, 16):
    if n % 15 == 0:
        print("FizzBuzz", end=" ")
    elif n % 3 == 0:
        print("Fizz", end=" ")
    elif n % 5 == 0:
        print("Buzz", end=" ")
    else:
        print(n, end=" ")
print()
```

```saida
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz 
```

O teste dos dois múltiplos precisa vir primeiro. Se `n % 3 == 0` viesse antes, o 15 mostraria apenas "Fizz". O avaliador observa exatamente isso.
:::
:::

:::exercicio intermediario 10. Inverter um número
Dado um inteiro positivo, produza o número com os dígitos invertidos, sem converter para texto. Para 3728, o resultado é 8273.

:::solucao
```python
numero = 3728
invertido = 0

while numero > 0:
    ultimo = numero % 10
    invertido = invertido * 10 + ultimo
    numero //= 10

print(invertido)
```

```saida
8273
```

A cada volta, o último dígito sai de um número e entra no final do outro. Multiplicar por 10 abre espaço para ele. Com 1200, o resultado é 21, porque zeros à esquerda não existem em um inteiro.
:::
:::

:::exercicio intermediario 11. Análise de senha
Leia uma senha e verifique se tem ao menos 8 caracteres, uma letra maiúscula, uma minúscula e um número. Informe **tudo** o que falta, e não apenas o primeiro problema.

:::solucao
```python entrada="python3"
senha = input("Senha: ")

tem_maiuscula = tem_minuscula = tem_numero = False
for c in senha:
    if c.isupper():
        tem_maiuscula = True
    elif c.islower():
        tem_minuscula = True
    elif c.isdecimal():
        tem_numero = True

valida = True
if len(senha) < 8:
    print("- mínimo de 8 caracteres")
    valida = False
if not tem_maiuscula:
    print("- falta letra maiúscula")
    valida = False
if not tem_minuscula:
    print("- falta letra minúscula")
    valida = False
if not tem_numero:
    print("- falta número")
    valida = False

print("Senha aceita" if valida else "Senha recusada")
```

```saida
Senha: python3
- mínimo de 8 caracteres
- falta letra maiúscula
Senha recusada
```

Os `if` são independentes, porque vários problemas podem ocorrer juntos. Com `elif`, a pessoa corrigiria um e descobriria outro na tentativa seguinte. As recomendações atuais de segurança valorizam o comprimento mais do que a mistura de tipos, tema do módulo 15.
:::
:::

:::exercicio intermediario 12. Tabela de conversão
Mostre uma tabela de Celsius para Fahrenheit, de -10 a 40, de 10 em 10, com colunas alinhadas e uma casa decimal.

:::solucao
```python
print(f"{'°C':>6}{'°F':>8}")
for celsius in range(-10, 41, 10):
    print(f"{celsius:>6}{celsius * 9 / 5 + 32:>8.1f}")
```

```saida
    °C      °F
   -10    14.0
     0    32.0
    10    50.0
    20    68.0
    30    86.0
    40   104.0
```

O fim é 41 porque `range` o exclui. Com 40, a última linha não apareceria.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 13. Máximo divisor comum
Calcule o MDC de dois números pelo algoritmo de Euclides: enquanto o segundo não for zero, troque o par (a, b) por (b, resto de a por b). Quando b chegar a zero, a resposta é a. Teste com 252 e 105. Depois calcule o MMC, sabendo que MDC × MMC = a × b.

:::solucao
```python
a, b = 252, 105
produto = a * b

while b != 0:
    print(f"({a}, {b})", end=" ")
    a, b = b, a % b

print("\nMDC:", a)
print("MMC:", produto // a)
```

```saida
(252, 105) (105, 42) (42, 21) 
MDC: 21
MMC: 1260
```

O produto é guardado antes, porque o laço altera `a` e `b`. Procurar o divisor testando todos os números até 105 também daria certo, com dezenas de testes no lugar de três. O algoritmo tem mais de dois mil anos.
:::
:::

:::exercicio desafiador 14. Raiz quadrada sem `**` nem `math`
Pelo método de Newton, um chute `x` para a raiz de `n` melhora ao ser trocado por `(x + n / x) / 2`. Comece com `x = n` e pare quando `x * x` diferir de `n` em menos de 0,000001. Mostre cada aproximação da raiz de 20.

:::solucao
```python
n = 20
x = n
voltas = 0

while abs(x * x - n) >= 0.000001:
    x = (x + n / x) / 2
    voltas += 1
    print(f"{voltas}: {x:.8f}")
```

```saida
1: 10.50000000
2: 6.20238095
3: 4.71347455
4: 4.47831445
5: 4.47214022
6: 4.47213596
```

A condição de parada usa uma **tolerância**, porque um `float` talvez nunca atinja a igualdade exata. A partir da terceira volta, a quantidade de casas corretas quase dobra a cada passo.
:::
:::

:::exercicio desafiador 15. Calendário do mês
Dados a quantidade de dias do mês e o dia da semana em que ele começa (0 para domingo), desenhe o calendário. Teste com 31 dias começando em 5 (sexta-feira), como janeiro de 2027.

:::solucao
```python
dias = 31
inicio = 5

print("Do Se Te Qu Qu Se Sa")
print("   " * inicio, end="")
for dia in range(1, dias + 1):
    print(f"{dia:>2}", end=" ")
    if (inicio + dia) % 7 == 0:
        print()
print()
```

```saida
Do Se Te Qu Qu Se Sa
                1  2 
 3  4  5  6  7  8  9 
10 11 12 13 14 15 16 
17 18 19 20 21 22 23 
24 25 26 27 28 29 30 
31 
```

Cada dia ocupa três colunas, então os espaços iniciais são três por dia vazio. `(inicio + dia) % 7 == 0` identifica os sábados, quando a linha termina. O caso-limite: se o mês acabar em um sábado, o último `print()` cria uma linha em branco a mais.
:::
:::

:::exercicio desafiador 16. Comparador de empréstimos
Uma pessoa precisa de R$ 10.000. O banco A cobra 2% ao mês e aceita parcelas de R$ 600. O banco B cobra 1,5% ao mês, com parcelas de R$ 450. Simule mês a mês e informe, para cada um, o número de parcelas e o total pago. Qual escolher?

:::solucao
```python
for banco, juros, parcela in [("A", 0.02, 600), ("B", 0.015, 450)]:
    saldo = 10_000.0
    meses = 0
    pago = 0.0
    while saldo > 0:
        saldo *= 1 + juros
        valor = min(parcela, saldo)
        saldo -= valor
        pago += valor
        meses += 1
    print(f"Banco {banco}: {meses} meses, total R$ {pago:.2f}, juros R$ {pago - 10_000:.2f}")
```

```saida
Banco A: 21 meses, total R$ 12286.67, juros R$ 2286.67
Banco B: 28 meses, total R$ 12255.56, juros R$ 2255.56
```

A resposta depende do critério. O total é quase igual: a taxa menor do banco B é compensada pelo prazo mais longo. Quem quer terminar logo escolhe A. Quem precisa de uma parcela menor escolhe B. O programa fornece os números, e a decisão continua sendo da pessoa.
:::
:::

:::exercicio desafiador 17. Compressão simples
Comprima um texto trocando sequências repetidas pela letra e a quantidade: `"aaabbc"` vira `"a3b2c1"`.

:::solucao
```python
texto = "aaabbcaaaa"

resultado = ""
atual = texto[0]
quantidade = 1
for letra in texto[1:]:
    if letra == atual:
        quantidade += 1
    else:
        resultado += atual + str(quantidade)
        atual = letra
        quantidade = 1
resultado += atual + str(quantidade)

print(resultado)
```

```saida
a3b2c1a4
```

A linha depois do laço é a mais esquecida: a última sequência não é seguida de uma letra diferente, então ninguém a registraria. Com um texto vazio, `texto[0]` gera `IndexError`, um caso a validar.
:::
:::

:::exercicio desafiador 18. Encontre os defeitos
O programa deveria mostrar a média das vendas maiores que zero e a menor delas. Para `[120, 0, 80, -5, 100]`, espera-se média 100.0 e menor 80. Há três erros de lógica e nenhuma mensagem de erro.

```python
vendas = [120, 0, 80, -5, 100]
soma = 0
quantidade = 0
menor = 0
for venda in vendas:
    if venda >= 0:
        soma += venda
        quantidade += 1
    if venda < menor:
        menor = venda
print(soma / quantidade, menor)
```

```saida
75.0 -5
```

:::solucao
1. `venda >= 0` inclui o zero. A regra diz "maiores que zero": `venda > 0`.
2. O teste do menor está fora do `if` da validade, e por isso o -5 participou.
3. `menor = 0` nunca seria superado por vendas positivas. Comece com `None`.

```python
vendas = [120, 0, 80, -5, 100]
soma = 0
quantidade = 0
menor = None
for venda in vendas:
    if venda <= 0:
        continue
    soma += venda
    quantidade += 1
    if menor is None or venda < menor:
        menor = venda

if quantidade > 0:
    print(soma / quantidade, menor)
else:
    print("Nenhuma venda válida")
```

```saida
100.0 80
```

Corrigir só os dois primeiros defeitos mostraria menor igual a 0, o que revelaria o terceiro. Os defeitos se escondem uns atrás dos outros, por isso teste de novo após cada correção.
:::
:::

## O que você já deve saber {#autoavaliacao}

- Escolher o tipo adequado para cada dado e converter com segurança.
- Prever o resultado de uma expressão com vários operadores.
- Traduzir uma regra em português para uma condição, inclusive nos limites.
- Decidir entre `for` e `while` e justificar.
- Usar contadores, acumuladores e sinalizadores sem consultar exemplos.
- Impedir que uma entrada inválida interrompa o programa.

Se esses pontos estão firmes, siga para o [projeto Calculadora](26-projeto-calculadora.html), que reúne tudo em um programa só.

## Conteúdos relacionados {#relacionados}

- [Desenvolvimento de algoritmos em Python](24-desenvolvimento-de-algoritmos.html)
- [Trilha de estudos](/trilha.html#etapa-2)

=== modulos/02-fundamentos/26-projeto-calculadora.html | Projeto 1: Calculadora | Seu primeiro programa completo: menu, validação, cálculo e repetição, construído em seis etapas testáveis.
## Objetivo {#objetivo}

Construir uma calculadora de terminal que funcione com **qualquer** coisa que a pessoa digite. O cálculo em si ocupa quatro linhas. O trabalho está em tudo que existe em volta dele, como acontece em programas reais.

**Você vai praticar:** [entrada](13-input.html), [conversão](09-conversao-de-tipos.html), [condicionais](16-condicionais.html), [while](18-while.html), [validação](23-validacao.html) e [f-strings](15-f-strings.html).

## Requisitos {#requisitos}

1. Mostrar um menu com as quatro operações e a opção de sair.
2. Ler dois números, aceitando vírgula ou ponto como separador decimal.
3. Mostrar a conta completa e o resultado, sem casas decimais desnecessárias: `8`, e não `8.0`.
4. Recusar opção inexistente, explicando o problema.
5. Recusar texto onde se espera número e pedir **só aquele** número outra vez.
6. Não permitir divisão por zero.
7. Encerrar somente quando a pessoa pedir, informando quantos cálculos foram feitos.

### Exemplo de uso {#exemplo-de-uso}

```texto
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
Operação: 0
Cálculos realizados: 1. Até logo!
```

## Planejamento {#planejamento}

Antes de abrir o editor, responda no papel: o que entra, o que sai e quais regras existem. Compare com o fluxo:

<figure class="diagrama"><svg viewBox="0 0 700 430" role="img" aria-label="Fluxo da calculadora: menu, verificação da opção, leitura dos números, cálculo, exibição e retorno ao menu">
<rect class="d-caixa" x="230" y="10" width="240" height="42" rx="6"/><text class="meio" x="350" y="36">mostrar o menu e ler a opção</text><path class="d-seta" d="M350 52V75"/>
<path class="d-azul" d="M350 78L450 112L350 146L250 112Z"/><text class="meio" x="350" y="117">é zero?</text><path class="d-seta" d="M450 112H527"/><text class="peq" x="470" y="104">sim</text><rect class="d-verde" x="530" y="91" width="160" height="42" rx="21"/><text class="meio" x="610" y="117">despedida e fim</text>
<path class="d-seta" d="M350 146V169"/><text class="peq" x="358" y="162">não</text>
<path class="d-azul" d="M350 172L450 206L350 240L250 206Z"/><text class="meio" x="350" y="211">opção existe?</text><path class="d-seta" d="M450 206H527"/><text class="peq" x="470" y="198">não</text><rect class="d-verm" x="530" y="185" width="160" height="42" rx="6"/><text class="meio" x="610" y="211">avisar</text>
<path class="d-seta" d="M350 240V263"/><text class="peq" x="358" y="256">sim</text>
<rect class="d-caixa" x="230" y="266" width="240" height="56" rx="6"/><text class="meio" x="350" y="290">ler e validar os dois números</text><text class="meio peq" x="350" y="310">repete até que sejam válidos</text><path class="d-seta" d="M350 322V345"/>
<rect class="d-caixa" x="230" y="348" width="240" height="56" rx="6"/><text class="meio" x="350" y="372">calcular, mostrar e contar</text><text class="meio peq" x="350" y="392">mais um cálculo realizado</text>
<path class="d-seta" d="M230 376H90V31H227"/><text class="peq" x="100" y="200">volta ao menu</text><path class="d-linha" d="M610 227V420H90V376"/>
</svg><figcaption>Há um laço principal, o menu, e laços menores dentro dele, um para cada número.</figcaption></figure>

Uma decisão a tomar: quando a divisão por zero é percebida? Verificar **ao ler** o segundo número, e não na hora de calcular, permite pedir só aquele dado de novo. A ordem das leituras ajuda: como a operação é escolhida primeiro, o programa já sabe se o zero é aceitável.

## Construção em etapas {#etapas}

Faça uma etapa por vez, execute e só avance quando ela funcionar. Tente antes de abrir cada solução parcial.

### Etapa 1: uma conta fixa {#etapa-1}

Some dois números definidos no próprio código e mostre a conta completa. Parece trivial, mas confirma que o ambiente funciona e define o formato da saída.

:::solucao Ver uma solução para a etapa 1
```python
a = 7.5
b = 2
resultado = a + b
print(f"{a} + {b} = {resultado}")
```

```saida
7.5 + 2 = 9.5
```
:::

### Etapa 2: escolher a operação {#etapa-2}

Acrescente uma variável `opcao` com o texto `"1"`, `"2"`, `"3"` ou `"4"` e use `if`/`elif` para calcular. Além do resultado, guarde o símbolo da operação. Teste as quatro opções, mudando o valor no código.

:::solucao Ver uma solução para a etapa 2
```python
opcao = "4"
a = 7.5
b = 2

if opcao == "1":
    simbolo = "+"
    resultado = a + b
elif opcao == "2":
    simbolo = "-"
    resultado = a - b
elif opcao == "3":
    simbolo = "×"
    resultado = a * b
else:
    simbolo = "÷"
    resultado = a / b

print(f"{a} {simbolo} {b} = {resultado}")
```

```saida
7.5 ÷ 2 = 3.75
```

Guardar o símbolo evita repetir o `print` em cada caminho.
:::

### Etapa 3: ler os dados {#etapa-3}

Troque os valores fixos por `input`. Aceite vírgula decimal. Ainda não se preocupe com entradas inválidas.

:::solucao Ver uma solução para a etapa 3
Só as três primeiras linhas mudam:

```python entrada="3|2,5|4"
opcao = input("Operação: ").strip()
a = float(input("Primeiro número: ").replace(",", "."))
b = float(input("Segundo número: ").replace(",", "."))
print(opcao, a, b)
```

```saida
Operação: 3
Primeiro número: 2,5
Segundo número: 4
3 2.5 4.0
```

A opção continua sendo texto. Ela é um código a comparar, e não um número com que se calcula.
:::

### Etapa 4: repetir até sair {#etapa-4}

Coloque tudo dentro de um `while True`. Mostre o menu, encerre com `break` quando a opção for `"0"` e avise quando ela não existir. Acrescente um contador de cálculos.

**Dica:** trate a saída e a opção inválida logo no início do bloco, com `break` e `continue`.

:::solucao Ver uma solução para a etapa 4
O esqueleto do laço, com o cálculo resumido em um comentário:

```python entrada="8|1|0"
calculos = 0

while True:
    opcao = input("Operação (1 a 4, 0 sai): ").strip()
    if opcao == "0":
        break
    if opcao not in ("1", "2", "3", "4"):
        print("Opção inexistente. Escolha de 0 a 4.")
        continue

    # aqui entram a leitura dos números e o cálculo
    calculos += 1

print(f"Cálculos realizados: {calculos}. Até logo!")
```

```saida
Operação (1 a 4, 0 sai): 8
Opção inexistente. Escolha de 0 a 4.
Operação (1 a 4, 0 sai): 1
Operação (1 a 4, 0 sai): 0
Cálculos realizados: 1. Até logo!
```
:::

### Etapa 5: validar os números {#etapa-5}

Cada número precisa de um laço próprio, que só termina com um valor válido. No segundo, acrescente a regra da divisão. Use o [padrão completo de validação](23-validacao.html#padrao-completo).

**Um caso que passa despercebido:** `float` aceita os textos `nan` e `inf`. Use `math.isfinite(numero)`, que é falso para os dois.

:::solucao Ver uma solução para a etapa 5
O laço do segundo número, com a opção fixa em divisão para testar:

```python entrada="zero|inf|0|2"
import math

opcao = "4"

while True:
    texto = input("Segundo número: ").strip().replace(",", ".")
    try:
        b = float(texto)
    except ValueError:
        print("Digite apenas o número, como 12 ou 3,5.")
        continue
    if not math.isfinite(b):
        print("Digite apenas o número, como 12 ou 3,5.")
        continue
    if opcao == "4" and b == 0:
        print("Não é possível dividir por zero.")
        continue
    break

print("Aceito:", b)
```

```saida
Segundo número: zero
Digite apenas o número, como 12 ou 3,5.
Segundo número: inf
Digite apenas o número, como 12 ou 3,5.
Segundo número: 0
Não é possível dividir por zero.
Segundo número: 2
Aceito: 2.0
```
:::

### Etapa 6: acabamento {#etapa-6}

Falta exibir `8` no lugar de `8.0` e usar vírgula decimal. O formato `.12g` resolve a primeira parte: mostra até 12 algarismos significativos e elimina zeros inúteis. De quebra, esconde a imprecisão do `float`.

```python
for valor in [8.0, 3.75, 0.1 + 0.2, 1234567.5, 10 / 3]:
    print(f"{valor:.12g}".replace(".", ","))
```

```saida
8
3,75
0,3
1234567,5
3,33333333333
```

Números com mais de 12 algarismos na parte inteira aparecem em notação científica, como `1e+15`. É uma limitação aceitável para este projeto, e agora você sabe que ela existe.

## Solução completa {#solucao}

Junte as etapas e teste com a tabela da próxima seção **antes** de abrir a resolução.

:::solucao Ver o programa completo comentado
```python arquivo="calculadora.py" entrada="4|7,5|zero|0|2|9|1|0,1|0.2|0"
"""Calculadora de terminal com as quatro operações."""

import math

MENU = "1 Somar   2 Subtrair   3 Multiplicar   4 Dividir   0 Sair"
AVISO_NUMERO = "Digite apenas o número, como 12 ou 3,5."

calculos = 0
print("=== CALCULADORA ===")

while True:
    # 1. Menu: a saída e a opção inválida são resolvidas primeiro
    print(MENU)
    opcao = input("Operação: ").strip()
    if opcao == "0":
        break
    if opcao not in ("1", "2", "3", "4"):
        print("Opção inexistente. Escolha de 0 a 4.\n")
        continue

    # 2. Primeiro número: qualquer valor finito
    while True:
        texto = input("Primeiro número: ").strip().replace(",", ".")
        try:
            a = float(texto)
        except ValueError:
            print(AVISO_NUMERO)
            continue
        if math.isfinite(a):
            break
        print(AVISO_NUMERO)

    # 3. Segundo número: além disso, não pode ser zero na divisão
    while True:
        texto = input("Segundo número: ").strip().replace(",", ".")
        try:
            b = float(texto)
        except ValueError:
            print(AVISO_NUMERO)
            continue
        if not math.isfinite(b):
            print(AVISO_NUMERO)
            continue
        if opcao == "4" and b == 0:
            print("Não é possível dividir por zero.")
            continue
        break

    # 4. Cálculo: aqui os dados já são confiáveis
    if opcao == "1":
        simbolo = "+"
        resultado = a + b
    elif opcao == "2":
        simbolo = "-"
        resultado = a - b
    elif opcao == "3":
        simbolo = "×"
        resultado = a * b
    else:
        simbolo = "÷"
        resultado = a / b
    calculos += 1

    # 5. Saída no formato brasileiro
    conta = f"{a:.12g} {simbolo} {b:.12g} = {resultado:.12g}"
    print(conta.replace(".", ",") + "\n")

print(f"Cálculos realizados: {calculos}. Até logo!")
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

**Análise das decisões**

- **As partes estão na ordem entrada, processamento e saída.** O bloco 4 não verifica nada, porque os blocos 2 e 3 garantem os dados. Essa confiança é o que torna o cálculo simples.
- **O `else` da divisão é seguro** só porque o menu já recusou qualquer opção fora de 1 a 4. Se alguém remover aquela verificação, uma opção desconhecida viraria divisão.
- **`break` e `continue` atuam no laço em que estão.** O `continue` do menu volta ao menu. O `continue` da leitura volta à leitura. É a parte que mais confunde: acompanhe com o dedo, se preciso.
- **O contador aumenta depois do cálculo**, e por isso opções inválidas não contam.
- **Constantes para os textos repetidos.** `AVISO_NUMERO` é usado quatro vezes, e mudar a mensagem exige alterar uma linha.

**O que incomoda nesta solução:** os blocos 2 e 3 são quase iguais. Com o que foi estudado até aqui, a repetição é difícil de evitar. No módulo 4, os dois virarão [uma função `ler_numero()`](/modulos/04-funcoes/13-organizacao.html#exemplo-pratico), escrita uma única vez. Perceber a repetição já é metade do caminho.
:::

## Testes {#testes}

Execute cada linha e marque as que passaram. Um projeto só está pronto quando todas passam.

| Operação | Primeiro | Segundo | Esperado | O que verifica |
|---|---|---|---|---|
| 1 | `2` | `3` | `5` | caso simples, sem `.0` |
| 2 | `3` | `10` | `-7` | resultado negativo |
| 3 | `2,5` | `4` | `10` | vírgula decimal |
| 4 | `1` | `3` | `0,333333333333` | dízima |
| 4 | `0` | `5` | `0` | zero é aceito no dividendo |
| 4 | `5` | `0` | aviso e nova pergunta | divisão por zero |
| 1 | `5` | `0` | `5` | zero é aceito em outras operações |
| 1 | `abc` | | aviso e nova pergunta | texto |
| 1 | (vazio) | | aviso e nova pergunta | entrada vazia |
| 1 | `nan` | | aviso e nova pergunta | valor especial |
| `5` | | | aviso e volta ao menu | opção inexistente |
| ` 1 ` | `2` | `2` | `4` | espaços acidentais |

## Erros comuns neste projeto {#erros-comuns}

- **O programa volta ao menu depois de um número inválido.** Falta o laço interno: o `continue` está agindo no laço do menu.
- **O programa pede o número para sempre.** Falta o `break` depois da validação.
- **A soma de 2 e 3 dá 23.** Falta converter para `float`.
- **Dividir por zero só é recusado uma vez.** Foi usado `if` em vez de laço.

## Desafios extras {#desafios}

:::exercicio basico Mais operações
Acrescente potência (`5`) e porcentagem (`6`, "quanto é a% de b"). Quais partes do programa precisam mudar?

:::solucao
São quatro pontos: o texto do menu, a tupla de opções válidas, a mensagem "de 0 a 4" e o bloco de cálculo.

```python
opcao, a, b = "6", 15.0, 80.0

if opcao == "5":
    simbolo = "^"
    resultado = a ** b
elif opcao == "6":
    simbolo = "% de"
    resultado = a / 100 * b
print(f"{a:.12g} {simbolo} {b:.12g} = {resultado:.12g}")
```

```saida
15 % de 80 = 12
```

A potência traz casos novos: `0 ** -1` gera `ZeroDivisionError`, `9999 ** 9999` com `float` gera `OverflowError`, e `(-4) ** 0.5` resulta em um número complexo. Cada operação nova precisa das próprias regras de validação.

Mudar quatro lugares para acrescentar uma opção é um sinal de que o projeto pode melhorar. Com dicionários e funções, será um lugar só.
:::
:::

:::exercicio intermediario Continuar a partir do resultado
Permita que, no primeiro número, a pessoa pressione <kbd>Enter</kbd> para usar o último resultado. Se ainda não houver nenhum, avise.

:::solucao
Guarde o resultado em uma variável criada antes do laço principal, com `None`:

```python entrada="||12"
ultimo = None      # antes do laço; depois de cada cálculo: ultimo = resultado

while True:
    texto = input("Primeiro número (Enter usa o anterior): ").strip()
    if texto == "":
        if ultimo is None:
            print("Ainda não há resultado anterior.")
            continue
        a = ultimo
        break
    a = float(texto.replace(",", "."))
    break
print("Valor:", a)
```

```saida
Primeiro número (Enter usa o anterior): 
Ainda não há resultado anterior.
Primeiro número (Enter usa o anterior): 
Ainda não há resultado anterior.
Primeiro número (Enter usa o anterior): 12
Valor: 12.0
```

Use `None`, e não `0`, para "não há resultado": zero é um resultado legítimo. No programa completo, mantenha também o `try` da conversão.
:::
:::

:::exercicio desafiador Conta em uma linha
Faça uma versão em que a pessoa digita a conta inteira, como `12,5 * 4`, com espaços entre as partes, e `sair` para encerrar. Trate conta incompleta, operador desconhecido, número inválido e divisão por zero.

:::solucao
```python arquivo="calculadora_linha.py" entrada="12,5 * 4|10 / 0|7 +|2 x 3|a + 1|9 - 12|sair"
while True:
    linha = input("> ").strip().lower().replace(",", ".")
    if linha == "sair":
        break

    partes = linha.split()
    if len(partes) != 3:
        print("Use o formato: número operador número")
        continue

    texto_a, operador, texto_b = partes
    try:
        a = float(texto_a)
        b = float(texto_b)
    except ValueError:
        print("Número inválido")
        continue

    if operador == "+":
        resultado = a + b
    elif operador == "-":
        resultado = a - b
    elif operador == "*":
        resultado = a * b
    elif operador == "/" and b != 0:
        resultado = a / b
    elif operador == "/":
        print("Não é possível dividir por zero")
        continue
    else:
        print("Operador desconhecido. Use + - * /")
        continue

    print(f"{resultado:.12g}".replace(".", ","))
```

```saida
> 12,5 * 4
50
> 10 / 0
Não é possível dividir por zero
> 7 +
Use o formato: número operador número
> 2 x 3
Operador desconhecido. Use + - * /
> a + 1
Número inválido
> 9 - 12
-3
> sair
```

Você encontrará na internet uma versão de uma linha, com `eval(input())`. **Não use.** `eval` executa qualquer código Python que for digitado, inclusive comandos que apagam arquivos. Separar e validar as partes dá mais trabalho e é a forma correta.
:::
:::

## Lista de conclusão {#conclusao}

- Todos os testes da tabela passam.
- Nenhuma entrada consegue encerrar o programa com um traceback.
- Os nomes das variáveis dizem o que elas guardam.
- Você consegue explicar para outra pessoa por que existem três laços.

Guarde o arquivo. Ele será [reescrito com funções](/modulos/04-funcoes/13-organizacao.html#exemplo-pratico) no módulo 4 e ganhará testes automatizados no módulo 12. Comparar as versões mostrará o quanto você avançou.

## Conteúdos relacionados {#relacionados}

- [Desenvolvimento de algoritmos em Python](24-desenvolvimento-de-algoritmos.html)
- [Todos os projetos](/projetos.html)
- Documentação oficial: [`math.isfinite`](https://docs.python.org/pt-br/3/library/math.html#math.isfinite) e [`eval`](https://docs.python.org/pt-br/3/library/functions.html#eval)
