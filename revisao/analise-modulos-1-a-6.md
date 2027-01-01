# Análise dos módulos 1 a 6

> **Situação:** os 24 apontamentos foram tratados em 01/01/2027. Veja o que mudou, e o que ficou de fora, na [seção 11](#11-o-que-foi-corrigido). Os números de linha citados abaixo são os da versão analisada e não valem para as fontes atuais.

Revisão de conteúdo feita em 01/01/2027, no papel de desenvolvedor Python sênior. As referências `M2 l.1123` significam linha 1123 de `fontes/02-fundamentos.md`. Os arquivos são, na ordem, `00-site.md`, `01-introducao.md`, `02-fundamentos.md`, `03-estruturas-de-dados.md`, `04-funcoes.md`, `05-poo.md` e `06-strings-datas-arquivos.md`.

## 1. Veredito

O conteúdo cumpre a promessa de profundidade e de tom sério, e é tecnicamente confiável: em cerca de 39 mil linhas de fonte, encontrei poucos erros, todos localizados. As explicações são a parte forte, sobretudo nos módulos 3, 5 e 6.

O maior problema é a **prática**. O curso explica muito e pede pouco: fora da página final, menos da metade dos exercícios básicos pede que se escreva código, e os conceitos centrais (`while`, `for`, `def`, dicionários, `__init__`) têm um único básico cada. Ao mesmo tempo, alguns exercícios cobram o que ainda não foi ensinado, e os projetos 2 a 4 pedem até 80 linhas por etapa depois de um parágrafo de enunciado, sem nenhuma dica no caminho.

Para quem já programa, o material está quase pronto. Para quem nunca programou, que é o público declarado, o risco é entender tudo ao ler e não conseguir escrever sozinho. Isso se corrige acrescentando exercícios e degraus, sem reescrever os capítulos.

## 2. Notas por módulo

| Módulo | Didática | Complexidade adequada | Completude | Correção | Justificativa |
|---|---|---|---|---|---|
| 1. Introdução | 3 | 3 | 4 | 4 | Ensina bem a ler erros, mas são cinco capítulos de teoria antes de instalar o Python, e os dois desafios finais cobram laço e acumulador. |
| 2. Fundamentos | 4 | 3 | 4 | 5 | Validação e método de resolução são muito bons; há exercícios fora de ordem, e as listas são usadas sem apresentação. |
| 3. Estruturas de dados | 5 | 4 | 4 | 4 | A melhor explicação de mutabilidade e referências que se pode esperar neste nível; falta um projeto, e há uma orientação incompleta sobre arredondamento. |
| 4. Funções | 4 | 3 | 5 | 4 | Contratos, escopo e camadas bem ensinados; pouca escrita de funções nos capítulos e um salto grande no projeto 2. |
| 5. POO | 4 | 3 | 5 | 5 | Ensina a decidir, e não só a sintaxe; é o módulo mais longo, e mistura o essencial com o que um iniciante pode adiar. |
| 6. Strings, datas e arquivos | 5 | 4 | 5 | 4 | O mais próximo do trabalho real; regex está comprimida, e a importação de CSV promete uma validação que não faz. |

## 3. Apontamentos

Resumo: 2 críticos, 10 importantes, 11 melhorias.

### Críticos

#### A1. Exercícios que cobram o que ainda não foi ensinado

**Classificação:** Crítico.

**Não podem ser resolvidos só com o que foi explicado até ali:**

| Onde | O que pede | Onde é ensinado |
|---|---|---|
| M2 l.1123, "Par ou ímpar", **básico** do capítulo 5 | Mostrar `par` ou `ímpar`, o que exige `if`/`else` | Capítulo 16, M2 l.3729 |
| M1 l.2894, "Estacionamento" | Programar o valor máximo (`if`) e conferir cinco casos (`for`, na solução) | M2 l.3729 e l.4550 |
| M1 l.2930, "Painel de vendas" | `for` sobre lista, acumulador e `//` | M2 l.4550, l.5453 e l.929 |
| M4 l.2099, "Limitador de tentativas" | Escrever uma closure com `nonlocal` | O próprio capítulo diz, na l.1962: "As closures são retomadas no módulo 9. Por enquanto, basta reconhecê-las." |
| M4 l.2394, "Encadear transformações" | Escrever outra função que devolve função | Mesmo caso |
| M5 l.2845, "Siga a busca" | Prever o efeito de um método sobrescrito, com `super()` | A sobrescrita é definida no capítulo seguinte, M5 l.2890 |
| M6 l.975, "Hashtags e menções" | Excluir e-mails; a solução (l.985) usa `(?<!\w)` | Não está nas tabelas do capítulo; só é explicado depois, na própria solução (l.998) |

**Podem ser resolvidos, mas a solução oficial usa o que não foi ensinado:** M2 l.1442 (soma com `for` e `range` no capítulo 6), M2 l.2745 (`for` sobre lista no capítulo 11) e M2 l.3700 (lista de tuplas com desempacotamento no capítulo 15, assunto do módulo 3).

**Por que prejudica.** Quem nunca programou não sabe que falta uma peça: conclui que não leva jeito. O primeiro caso é o pior, porque tem o rótulo "básico". A M1 l.2724 reconhece a situação ("Alguns enunciados pedem recursos do módulo 2 já vistos em exemplos... adapte"), mas ver um `if` em um exemplo de indentação não é aprender `if`.

**Sugestão.**

- M2 l.1123: trocar por "mostre o resto da divisão por 2 de três números e diga o que ele informa", e levar "Par ou ímpar" para o capítulo 16, que tem só um básico.
- M1 l.2894: pedir só o algoritmo e a tabela de testes, que já são o melhor do exercício. M1 l.2930: levar para o capítulo 22 do módulo 2. Depois, apagar a ressalva da l.2724.
- M4 l.2099 e l.2394: decidir. Ou a l.1962 passa a dizer "escreva uma seguindo o modelo acima", ou os dois exercícios vão para o módulo 9.
- M5 l.2845: mover para o capítulo de sobrescrita.
- M6 l.975: retirar a exigência sobre e-mails ou ensinar `(?<!...)` na tabela de posições (l.728 em diante).
- M2 l.1442, l.2745 e l.3700: reescrever as soluções com o que já se conhece.

#### A2. O texto promete uma validação que o código não faz

**Classificação:** Crítico pelo caso do módulo 6, que ensina algo falso sobre o próprio código. O do módulo 4, sozinho, seria Importante.

**M6 l.3353:** "`Venda` só existe se for válida. Depois da importação, nenhuma outra parte do programa precisa desconfiar dos dados." Executei `importar` (l.3285 a 3337) com linhas que eu mesmo escrevi:

| Linha do CSV | Resultado |
|---|---|
| `2026-03-05,Café,-2,18.90` | Aceita, `quantidade=-2` |
| `2026-03-05,Café,0,18.90` | Aceita, `quantidade=0` |
| `2026-03-05,Café,1,-5` | Aceita, `centavos=-500` |
| `2026-03-05,Café,1,inf` | `OverflowError: cannot convert float infinity to integer`, não tratado: derruba a importação inteira |

**M4 l.4792:** o requisito 3 diz "O nome tem ao menos 2 letras". `problema_nome` (l.4936, repetida na l.5278) testa `len(nome) >= 2`. Executei `incluir` com os nomes `"12"` e `"--"`: os dois foram aceitos. `testes.py` não cobre o caso.

**Por que prejudica.** A lição é ótima (valide na entrada e confie depois), mas o exemplo só verifica **tipos**, e não **regras**. Quem copiar o padrão aprenderá a não desconfiar de uma venda de -2 unidades, que entra na soma e diminui o faturamento em silêncio.

**Sugestão.** Em `de_registro`, converter primeiro e recusar quantidade menor que 1 e preço menor ou igual a zero com `ValueError`. Converter o preço sem `float` (veja A22) elimina o `inf`. Acrescentar duas linhas ruins ao `loja.csv` para a recusa aparecer na saída. No módulo 4, usar `sum(c.isalpha() for c in nome) >= 2` ou mudar o requisito para "2 caracteres", e incluir o caso em `testes.py`.

### Importantes

#### A3. Pouca prática de escrita de código nos capítulos

**Evidência.** Contei os exercícios básicos de capítulo cuja solução contém código. É uma medida indireta, mas consistente com a leitura:

| Módulo | Básicos de capítulo | Com código na solução |
|---|---|---|
| 1 | 13 | 2 |
| 2 | 26 | 13 |
| 3 | 18 | 10 |
| 4 | 13 | 5 (só 4 pedem escrever uma função: l.474, 1321, 1654, 2962) |
| 5 | 20 | 7 (os que pedem escrever uma classe: l.932, 1246, 2213, 3110, 3413, 5084, 5506) |
| 6 | 15 | 7 |
| **Total** | **105** | **44** |

Quase todos os capítulos seguem o padrão de um básico, um intermediário e um desafiador, seja o assunto `pass` ou `for`. Há um só básico para `while` (M2 l.4463, seguido de uma meta de poupança e da sequência de Collatz), um para `for` (M2 l.4769, seguido de número primo), um para dicionários (M3 l.2132).

**Por que prejudica.** Classificar, prever e escolher são bons exercícios, mas exercitam leitura. Sintaxe se fixa escrevendo várias vezes coisas parecidas. O salto de "tabuada" para "número primo" em três exercícios deixa de fora justamente quem nunca programou.

**Sugestão.** Abandonar o 1/1/1 fixo. Nos capítulos centrais (M2: 16, 18, 19, 22; M3: 2, 7, 9, 10; M4: 2, 3, 5; M5: 4, 5, 10), acrescentar de três a cinco básicos de escrita com até dez linhas de solução, variando um detalhe por vez. Os capítulos conceituais podem ficar como estão.

#### A4. Teoria demais antes do primeiro programa

**Evidência.** São cinco capítulos, cerca de 6.750 palavras, antes de "Instalar o Python" (M1 l.1014), e cerca de 10.100 antes do Hello World, no capítulo 9 (M1 l.1543). Enquanto isso:

- o site manda digitar e alterar os exemplos desde o começo (`00-site.md` l.44);
- o capítulo 2 diz "Você pode ver valores em binário pelo próprio Python" (M1 l.239) e "Execute quantas vezes quiser" (M1 l.279), quatro capítulos antes da instalação;
- o capítulo 4 mostra bytecode com `dis` (M1 l.708 a 730) a quem ainda não escreveu `print`;
- o capítulo 5 traz `defaultdict`, `sorted` sobre `items()` e `max(totais, key=totais.get)` (M1 l.947 a 976).

**Por que prejudica.** Quem começa precisa de um resultado cedo para continuar, e aqui ele só vem depois de cerca de uma hora de leitura.

**Sugestão.** Levar os capítulos 6, 7 e 9 para logo depois do capítulo 1. Não é preciso reescrever nada: só renumerar e ajustar as ligações. Como alternativa barata, incluir no fim do capítulo 1 um quadro "Instale agora e execute isto", com três linhas de código, apontando para o capítulo 6. Mover `dis` para um bloco opcional.

#### A5. Projetos 2 a 4: salto grande e etapas sem degrau intermediário

**Evidência.** O programa completo passa de 68 linhas (Calculadora) para 258 (Cadastro), cerca de 317 (Estoque) e cerca de 430 (Financeiro). O primeiro salto é de quase quatro vezes, e coincide com a primeira vez em que funções, módulos e anotações aparecem juntos. Medi as etapas:

| Projeto | Enunciado de cada etapa | Solução de cada etapa |
|---|---|---|
| 1. Calculadora | 16 a 86 palavras, uma com dica (M2 l.7151) | 4 a 20 linhas |
| 2. Cadastro | 26 a 41 palavras | 15 a 71 linhas |
| 3. Estoque | 19 a 37 palavras | 35 a 67 linhas |
| 4. Financeiro | 11 a 39 palavras | 8 a 83 linhas |

Nos projetos 2 a 4 não há nenhuma dica: entre o parágrafo e a solução completa não existe nada. O projeto 2 ainda acrescenta, de uma vez, `TypedDict`, `Callable`, `Any`, `unicodedata` com a categoria `Mn` (M4 l.5021, dois módulos antes da explicação em M6, capítulo 1), `lambda` como adaptadora e uma função que recebe duas funções (`ler_campo`, M4 l.5103).

Além disso, nenhum projeto explica **onde fica a conferência de cada etapa**. O M5 (l.7876) e o M6 (l.6140) mandam acrescentar código "ao arquivo de conferência" sem dizer que ele precisa importar o programa. Montei o arquivo seguindo o texto do projeto 3 ao pé da letra e o resultado foi `NameError: name 'limpar' is not defined`. Com `from estoque import *` no topo, tudo passou. O primeiro `import` do projeto só aparece em `testes.py` (M5 l.8723).

**Por que prejudica.** Quem trava em uma etapa de 70 linhas só tem uma saída: abrir a solução inteira. A etapa vira leitura. O projeto é o lugar em que o curso deveria garantir que a pessoa escreve sozinha.

**Sugestão.**

- Antes de cada solução, um bloco "Travou?" com a assinatura das funções e uma dica por função. Nas etapas acima de 40 linhas, dividir em duas.
- Na etapa 1 do projeto 2, explicar em três linhas: crie `conferencia.py` na mesma pasta, comece com `from cadastro import *`, cole ali cada bloco e execute. Repetir a linha de `import` nos projetos 3 e 4.
- Tirar `TypedDict` e `Callable` da versão principal do projeto 2 e oferecê-los como etapa extra.

#### A6. O módulo 3 não tem projeto, e o projeto 2 chega tarde

**Evidência.** `conteudo.js` vai da página de exercícios do módulo 3 direto ao módulo 4. São 17 capítulos de listas, tuplas, conjuntos e dicionários, mais 13 de funções, entre a Calculadora e o Cadastro.

**Por que prejudica.** É o que causa o salto do A5: a pessoa passa 30 capítulos sem montar um programa do começo ao fim, e então recebe um de 258 linhas.

**Sugestão.** Um projeto intermediário no fim do módulo 3, sem funções, com 80 a 120 linhas: por exemplo, uma lista de compras ou um diário de notas com menu, dicionário e relatório. O módulo 4 pode então refatorá-lo, como já faz muito bem com a Calculadora (M4 l.3846).

#### A7. Listas usadas em todo o começo e nunca apresentadas

**Evidência.** A primeira lista aparece em M1 l.100 (`compras = [120.00, 200.00, 350.50]`). São mais de cinquenta linhas de código com listas até o fim do módulo 2, com uso além do simples percurso: `enumerate` (M2 l.4681), lista de tuplas (l.4997), matriz `assentos[i][j]` (l.5341), `notas[0]` e `len(notas)` (l.5727 a 5740, em exercício). Procurei em todo o texto dos módulos 1 e 2: não há uma frase que diga o que são os colchetes. Só há a promessa da l.765 ("são o assunto do módulo 3"). A apresentação está em M3 l.226.

**Por que prejudica.** O curso é cuidadoso em explicar cada símbolo, e este, o mais frequente depois do `=`, passa em branco. Não impede de avançar, porque dá para imitar, mas exige um ato de fé no capítulo de laços.

**Sugestão.** No capítulo 19 do módulo 2, antes do primeiro `for`, uma seção "O mínimo sobre listas": criar, `len`, acessar por posição, percorrer, e o aviso de que o resto vem no módulo 3. Meia página resolve. No exemplo de M1 l.100, uma frase: "os colchetes guardam vários valores em ordem".

#### A8. Promessas que o mapa do curso não cumpre

**Evidência.** Comparei as promessas com todos os títulos de `assets/js/conteudo.js`:

| Promessa | Onde | No mapa |
|---|---|---|
| `itertools.batched`, `collections.deque`, `namedtuple`, `Counter`, `defaultdict` e `heapq` "no módulo 9" | M3 l.714, 1051, 1459, 2112, 2394 e 5179 a 5187 | Nenhum título do módulo 9 trata deles. O mais próximo é "Biblioteca padrão do Python", no módulo 8 |
| "Você entenderá cada linha até o fim do módulo 4" | M1 l.976, sobre um exemplo com `defaultdict` | Não se cumpre: a M3 l.2394 remete o próprio `defaultdict` ao módulo 9 |
| Argumentos de linha de comando "módulos 8 e 11" | M2 l.3152 | Nenhum título |

**Por que prejudica.** São ferramentas de uso comum, e `Counter` e `defaultdict` aparecem em qualquer código que ele vá ler. Hoje elas estão prometidas seis vezes e planejadas nenhuma.

**Sugestão.** Criar no módulo 8 um capítulo "collections, itertools e functools" e outro "Argumentos de linha de comando", e corrigir o número do módulo nas linhas acima. Em M1 l.947, trocar `defaultdict` por um dicionário comum com `get`.

#### A9. Regex: uma linguagem inteira em um capítulo, sem escrita guiada

**Evidência.** O capítulo 3 do módulo 6 (l.673) apresenta três tabelas seguidas, com 20 símbolos (l.703 a 736), sem exemplo entre elas. O básico pede para **ler** um padrão (l.967). O seguinte já usa na solução um recurso não ensinado (l.985, veja A1), e o desafiador pede uma função de troca (l.1002). Na página final, nenhum básico pede uma regex: a primeira é a do CPF, em um intermediário (l.5385), seguida de uma com grupos opcionais aninhados (l.5485).

**Por que prejudica.** É o assunto em que mais gente decora sem entender, e falta o degrau em que se escreve um padrão simples.

**Sugestão.** Intercalar cada tabela com dois exemplos executados. Acrescentar três básicos de escrita: CEP, placa e horário, com uma lista do que deve e do que não deve casar.

#### A10. O módulo 5 não separa o essencial do opcional

**Evidência.** São 21 capítulos antes dos exercícios, e é o módulo mais longo do curso (38 mil palavras contando o código), antes de a pessoa saber gravar um arquivo. Estão no mesmo nível de destaque do essencial: name mangling (l.1685), herança múltipla e mixins (l.2749), que aparecem **antes** da sobrescrita (l.2887), `@override` (l.3011), `hash` e os cinco princípios SOLID (l.5943). O exemplo prático de abstração (l.2436) depende de `iter` e `next`, do módulo 9, e de injetar um relógio na classe. No princípio mais difícil, o de Liskov, o exemplo usa `__setattr__` (l.6101), nunca ensinado e explicado em meia frase depois do código (l.6120).

**Por que prejudica.** Um júnior precisa de `__init__`, métodos, composição, dataclasses e herança simples. Quem está cansado no capítulo 10 não sabe o que pode pular.

**Sugestão.** Marcar com "Opcional na primeira leitura" name mangling, mixins, `@override`, SOLID (menos o primeiro princípio) e a parte de `hash`. Mover a herança múltipla para depois da sobrescrita. Reescrever o `Quadrado` com property, que já foi ensinada (l.1962). Trocar o cronômetro por um exemplo sem iteradores.

#### A11. Os módulos 7 e 9 estão previstos para ensinar o que já foi ensinado

**Evidência.**

| Previsto em `conteudo.js` | Já ensinado |
|---|---|
| M7: "try e except", "raise", "else e finally", "Hierarquia de exceções" | M2 l.5855 a 5920, M5 l.815 a 860, M6 l.2507 e M6 l.4885 a 4918 |
| M9: "Context managers personalizados" | M6 l.2556 a 2699, com duas classes completas |
| M9: "Protocol e TypedDict" | M5 l.5643 a 5942 e M4 l.3474 a 3500 |
| M9: "Closures", "Funções de ordem superior", "any e all" | M4 l.1925 a 1962 e l.2138 a 2430; M3 l.3062 a 3072 |
| M9: "Referências, identidade e memória" | M3, capítulos 14 a 16 |

Em compensação, não há nos módulos 1 a 6 nenhuma exceção própria nem `raise ... from`.

**Por que prejudica.** Sem ajuste, o módulo 7 abre com cinco capítulos de revisão e o curso passa a impressão de andar em círculos.

**Sugestão.** Começar o módulo 7 com um capítulo de diagnóstico ("o que você já sabe") e concentrar o resto no que é novo: exceções próprias, encadeamento, onde capturar, `else`, o que nunca capturar, e a refatoração do projeto 4. No módulo 9, fundir ou retirar os capítulos da tabela e usar o espaço para o A8.

#### A12. Ferramentas de trabalho chegam tarde demais

**Evidência.**

- **Git.** `00-site.md` l.58 manda usar Git "já na etapa 3", mas ele só é ensinado no módulo 13, ainda não escrito. Não há uma linha de instrução.
- **Depurador.** Está no módulo 12. Até lá, são quatro projetos e mais de mil linhas depuradas com `print` (M2 l.3350). O VS Code já foi instalado no módulo 1.
- **Testes.** M4 l.4126 pede "Teste cada função isoladamente", mas `assert` só é apresentado dentro do projeto (M4 l.4875).

**Por que prejudica.** São hábitos, e hábitos se formam com repetição ao longo do curso. Aprender Git com nove projetos já prontos é aprender sem uso.

**Sugestão.** Três inserções curtas, que os módulos 12 e 13 aprofundam depois: "Depurar com o VS Code" no fim do módulo 2 (ponto de parada, avançar, ver variáveis); `assert` no capítulo 3 do módulo 4; "Git em quatro comandos" antes do projeto 2. Se não for agora, ao menos corrigir a l.58.

### Melhorias

#### A13. Arredondamento: o conselho não resolve o caso mostrado

**Classificação:** Melhoria, com correção imediata recomendada por ser uma frase.

M3 l.3296: "18,90 × 1,05 é exatamente 19,845, mas o resultado foi 19.84, e não 19.85. Para dinheiro de verdade, use `Decimal`." A causa apontada é real: o `float` vale 19,844999... Mas executei a mesma conta com `Decimal` e `round`, e o resultado também foi `19.84`, porque o arredondamento padrão é para o par mais próximo. Quem seguir o conselho continuará sem ver 19,85. O módulo 2 já ensina a solução (M2 l.1336 a 1351, com `ROUND_HALF_UP`). **Sugestão:** "use `Decimal` e escolha a regra de arredondamento, como no módulo 2", com o link.

#### A14. Recursos usados sem explicação, ou antes dela

- Operador morsa `:=`: uma frase e um link para a documentação (M6 l.802), depois usado nas l.906, 3320 e 5011. Merece um exemplo de quatro linhas.
- Expressão geradora em M2 l.5596 e M3 l.1380, explicada em M3 l.3072.
- `timeit` com `lambda` em M3 l.1700 a 1707; `lambda` é do módulo 4.
- `dict.fromkeys` em M3 l.1753, antes do capítulo de dicionários.
- `str.partition` só em soluções (M3 l.5511 e 5547; M4 l.4948), ensinado em M6 l.451.
- `hasattr` (M5 l.7273) e `setattr` (M5 l.8769) sem explicação.
- `pip install mypy` (M4 l.3393) antes de `pip` e ambientes virtuais, do módulo 8.

**Sugestão:** uma linha de explicação no lugar, ou trocar pela forma já conhecida.

#### A15. Exercícios repetidos, e com nível que diminui

- Palíndromo: desafiador em M2 l.1779, básico em M3 l.758.
- Cifra de César: desafiador em M2 l.6427, básico em M6 l.257.
- Preencher um modelo com marcas: dois desafiadores quase iguais no mesmo módulo, M6 l.1002 e l.3086.

Repetir pode ser bom, se for declarado ("refaça com o que aprendeu e compare"). Sem aviso, parece descuido.

#### A16. Exercícios que não testam o que anunciam

- "Primeiro múltiplo" (M2 l.5077): a resposta é 1001, o primeiro número testado. O laço não gira nem uma vez, e um programa com o incremento errado também acerta. Trocar o limite para 1100 (resposta: 1155).
- "Números primos com crivo" (M3 l.3199): a solução é divisão por tentativa (l.3209), e não um crivo. Mudar o nome ou a solução.
- "Preveja a saída" (M5 l.6730), marcado como básico, depende de `alunos or []` criar outra lista quando a recebida está vazia. É uma ótima armadilha de nível intermediário.

#### A17. Domínios repetitivos

Quase tudo no módulo 2 é dinheiro: investimento (l.2386), quitação (l.4402), financiamento (l.4695), imposto (l.4032), empréstimos (l.6890). No módulo 5, `Conta` é redefinida nas l.12, 222, 1098, 1628, 2078 e 3148, `Produto` tem 18 definições e `Funcionario`, oito. É em parte questão de gosto, mas cansa e estreita o público. Jogos, texto, esportes, música e saúde cabem nos mesmos exercícios.

#### A18. Erros comuns sem explicação

"**Comparar com `==`.**" (M2 l.1410), "**Dividir por uma contagem que pode ser zero.**" (M2 l.5686), "**Generalizar antes de ter um caso funcionando.**" (M2 l.6387) e "**Estudar por material de Python 2.**" (M1 l.986) são títulos sem texto. Os itens vizinhos trazem uma ou duas frases. Completar.

#### A19. `consertar` falha com a codificação que o capítulo diz ser a mais comum

M6 l.211 só desfaz a leitura em Latin-1. Executei com UTF-8 lido como cp1252, a codificação que a tabela da l.62 atribui ao Windows: "José" volta correto, mas "ÉDSON", "ÚRSULA" e "Ângela" continuam corrompidos, sem aviso. **Sugestão:** tentar cp1252 primeiro, ou dizer o limite no enunciado.

#### A20. Comparações com Java e C# para quem nunca programou

M5 l.1553, 1683, 1993, 3098 e 3299. Não ajudam o público declarado e custam atenção. Mover para uma nota "Se você vem de outra linguagem".

#### A21. Sessão de terminal diferente da real

M1 l.1461 a 1465 mostra `Traceback (most recent call last):` em um `SyntaxError` digitado no interpretador. No 3.15, esse cabeçalho não aparece para erros de sintaxe (confirmei com `python -i`). Em um capítulo que ensina a reconhecer a tela, vale corrigir.

#### A22. Dinheiro com `float` depois de ensinar a evitá-lo

O projeto 3 diz que "`para_centavos` nunca passa por `float`" (M5 l.7971), e o projeto 4, que "Nenhum `float` participa" (M6 l.6561). Entre os dois, o capítulo de CSV usa `round(float(...) * 100)` (M6 l.3249 e 3313). Reaproveitar `para_centavos` deixaria a linha de estudo contínua e eliminaria o `inf` do A2.

#### A23. Detalhes dos projetos e da gravação segura

- `ler_campo` é genérica, mas sua mensagem é fixa: "Digite um número inteiro." (M4 l.5103, repetida na l.5371). Se a pessoa reaproveitá-la para outro tipo, a mensagem estará errada. Usar o texto da exceção ou um parâmetro.
- O projeto 4 trata um arquivo de versão **mais nova** como ilegível e o renomeia (M6 l.6484), embora o capítulo 12 ensine a dar uma mensagem específica (M6 l.3962). Os dados são preservados, mas a orientação à pessoa é pior.
- A gravação segura é apresentada como proteção contra queda de energia (M6 l.2261 a 2286). Sem `flush` e `os.fsync`, a garantia é contra a interrupção do **programa**. Basta ajustar a frase.

## 4. Problemas que atravessam os módulos

**Ritmo.** Começa lento, com cinco capítulos teóricos, fica adequado no meio do módulo 2, acelera nos desafios de cada capítulo e salta no projeto 2. A dificuldade dos textos cresce de modo suave. A dos exercícios e projetos, não.

**Repetição.** A repetição de conceitos é boa e parece planejada: mutabilidade volta em parâmetros padrão (M4 l.1158), em atributos de classe (M5 l.1448) e em cópias defensivas (M5 l.1707). A que incomoda é a de cenários (A17), a de exercícios não declarada (A15) e a prevista para os módulos 7 e 9 (A11).

**Estilo.** Sóbrio, direto e uniforme, sem infantilizar. A seção "Análise" depois dos exemplos é uma boa marca do curso. O custo é a densidade: frases curtas e carregadas, com várias ideias por parágrafo. Nos pontos difíceis (closures, regex, SOLID), caberia um segundo exemplo no lugar de mais uma frase.

**Revisão espaçada.** Não existe como prática. Há ligações para trás e páginas finais, mas nenhuma lista mistura assuntos de módulos anteriores. Um bloco de três exercícios de revisão no início de cada módulo resolveria a baixo custo.

**Progressão dos projetos.** O encadeamento é muito bom: a Calculadora é refatorada no módulo 4 (executei as duas versões em seis roteiros, com saída idêntica), o fim do Cadastro prepara as classes, e o Estoque prepara o histórico do Financeiro. O problema é o degrau entre eles e dentro das etapas (A5 e A6). Os projetos 2, 3 e 4 também são o mesmo tipo de programa: menu no terminal com cadastro. Um dos próximos poderia ser diferente, como um processador de arquivos sem menu.

## 5. O que falta para o nível júnior

**Já previsto nos módulos 7 a 15.** Exceções próprias e encadeadas; pacotes, `pip`, `venv` e `.env`; iteradores, generators e decorators; enums e `match`; SQL, `sqlite3` e transações; arquitetura em camadas e logs; `pytest`, mocks, cobertura, depurador, Black e Ruff; Git, GitHub, README e leitura de código alheio; HTTP, consumo de APIs, Flask e FastAPI; hashing de senhas e segurança. É um mapa completo e bem escolhido. Três itens deveriam ter uma amostra antes: Git, depurador e testes (A12).

**Sem título no mapa:**

| Assunto | Necessidade para júnior | Onde caberia |
|---|---|---|
| `collections`, `itertools`, `functools` | Alta, e já prometido (A8) | Módulo 8 |
| Argumentos de linha de comando (`sys.argv`, `argparse`) | Alta, e já prometido (A8) | Módulo 8 |
| Publicar uma aplicação e integração contínua básica | Média a alta: o projeto 8 é uma API, e a trilha fala em projetos "publicados" | Módulos 13 e 14 |
| `pyproject.toml` e ferramentas atuais de dependências | Média: aparece em quase todo projeto novo | Módulo 8 |
| Noção de ORM | Média: comum em vagas de back-end | Módulo 10, como leitura introdutória |
| Docker | Baixa a média: basta saber o que é e executar uma imagem | Módulo 14, opcional |

Baseio-me nos títulos. Um assunto pode estar planejado dentro de um capítulo com outro nome.

## 6. O que cortar, adiar ou marcar como opcional

| Ação | O quê |
|---|---|
| Cortar | `http.server` como exemplo prático (M1 l.1447); `math.floor(... * 100) / 100` no capítulo de indentação (M1 l.2018 a 2020); um dos dois "modelos com marcas" (M6 l.1002 ou l.3086) |
| Adiar | "Par ou ímpar" para o capítulo de condicionais; "Painel de vendas" para o de acumuladores; `mypy` para depois do módulo 8; `TypedDict` e `Callable` para o fim do projeto 2 |
| Marcar como opcional | Bytecode e `dis` (M1 l.708); name mangling, mixins, `@override`, `hash` e SOLID, menos o primeiro princípio (A10); `Callable` e `TypedDict` no capítulo de anotações (M4 l.3457 a 3500); busca em largura, exercício 16 do módulo 3 (M3 l.5796) |
| Retirar dos módulos futuros | Os capítulos dos módulos 7 e 9 listados em A11 |

## 7. O que funciona e deve ser preservado

- **Ler erros como habilidade.** Leitura do traceback de baixo para cima (M1 l.2485 a 2524), caça aos erros, teste de mesa (M1 l.2837).
- **Rastreador passo a passo** nos pontos em que a intuição falha: parâmetro padrão mutável (M4 l.1158), referências (M3 l.4559 e 4851), remover durante o laço (M3 l.934), `__init__` e `self` (M5 l.743).
- **Validação em níveis** (M2 l.5860) e o método em seis passos (M2, capítulo 24).
- **Ensinar quando não usar:** `get` que esconde defeitos (M3 l.1999), quando o `if` é melhor que polimorfismo (M5 l.3393 e 3468), quando não usar classes (M5 l.132), quando não definir igualdade (M5 l.4933). É o que mais distingue este curso.
- **Três versões do mesmo problema** comparadas (M3 l.5104) e **separação entre entrada, regras e saída** (M4 l.3723).
- **Estudo de caso do estacionamento** (M5 l.6360 a 6719): mostra classes descartadas, a descoberta de `Permanencia` e a diferença entre fato histórico e valor calculado.
- **Quantidade derivada do histórico** no projeto 3 (M5 l.7837): a melhor decisão didática do curso.
- **Problemas reais do módulo 6:** pasta de trabalho e pasta do programa (l.1896), plano separado da execução (l.4648 a 4723), "Nunca esconda a falha" (l.4962), injeção de fórmula em CSV (l.3363), `hoje` como parâmetro (l.1135).
- **Conferência por `assert`** em cada etapa dos projetos 2 a 4, e o uso de mensagens reais do Python 3.15.

## 8. Plano de ação

**Antes de escrever o módulo 7**

1. Corrigir os textos e códigos errados ou incompletos: A2, A13, A16 e A21. São poucas linhas.
2. Trocar ou mover os exercícios do A1.
3. Acrescentar "O mínimo sobre listas" (A7).
4. Ajustar o mapa: capítulos de `collections`/`itertools` e de linha de comando no módulo 8 (A8), e o enxugamento dos módulos 7 e 9 (A11). Decidir agora evita reescrever depois.
5. Explicar o arquivo de conferência nos três projetos (A5).
6. Corrigir `00-site.md` l.58 ou escrever "Git em quatro comandos" (A12).

**Em seguida, antes de divulgar para iniciantes**

7. Acrescentar os básicos de escrita nos capítulos centrais (A3). É o trabalho de maior retorno.
8. Blocos "Travou?" nas etapas dos projetos (A5) e o projeto do módulo 3 (A6).
9. Antecipar instalação e Hello World (A4).
10. Regex com exercícios de escrita (A9) e marcação de opcionais no módulo 5 (A10).

**Pode esperar a revisão final**

A14, A15, A17, A18, A19, A20, A22 e A23.

**O que os próximos módulos devem fazer diferente**

- Definir a quantidade de básicos pelo peso do assunto, e exigir que a maioria peça código.
- Antes de publicar um exercício, listar as construções da solução e conferir se cada uma já foi ensinada.
- Para cada frase como "só existe se for válida" ou requisito numerado, escrever um teste que tente violá-la. O `verificar.py` garante que o exemplo roda, e não que a prosa é verdadeira.
- Abrir cada módulo com três exercícios de revisão dos anteriores.
- Dar uma dica antes da solução em todo exercício desafiador e em toda etapa de projeto.
- Variar o formato dos projetos.

## 9. Como a análise foi feita

**Lido por inteiro, na ordem:** as sete fontes, com 459, 2.986, 7.524, 5.928, 5.779, 8.975 e 7.608 linhas, inclusive soluções, páginas de exercícios e os quatro projetos. Os títulos dos 15 módulos em `assets/js/conteudo.js` foram usados para conferir as promessas.

**Exercícios resolvidos antes de ver a solução** (páginas finais): módulo 3, exercícios 2, 7, 11, 12, 13, 16 e 17; módulo 4, 2, 6, 7, 9, 13, 14 e 15; módulo 5, 1, 5, 8, 13, 16 e 18; módulo 6, 1, 2, 7, 9, 12, 17 e 18. Parte foi resolvida com código e parte no papel. Todos podem ser resolvidos com o que foi ensinado até a página final, e as soluções do curso estão corretas. Nos módulos 1 e 2, li as soluções junto com os enunciados, sem resolver antes.

**Executado no Python 3.15.2, fora da pasta do projeto:** importação de CSV com valores inválidos; `incluir` do Cadastro com nomes sem letras; as duas versões da Calculadora em seis roteiros; conferência do Estoque com e sem `import`; arredondamento com `float` e `Decimal`; `consertar` com Latin-1 e cp1252; mensagens de erro e comportamentos do 3.15 citados no curso (`re.prefixmatch`, `strptime` sem ano, sugestões de atributo), que estavam corretos. Também medi palavras, linhas de código, exercícios por nível e etapas dos projetos. A contagem do A3 usa a presença de código na solução como aproximação.

**Não verificado:**

- "O instalador `.exe` tradicional foi descontinuado" (M1 l.1036): depende do site oficial, e a análise foi feita sem acesso externo. Vale conferir, porque afeta a instalação.
- A proteção da gravação segura em uma queda de energia real (A23): a observação vem do conhecimento sobre o sistema de arquivos, e não de teste.
- Instalação no macOS e no Linux, aparência das páginas, rastreadores no navegador e links externos.
- A execução de todos os exemplos, já coberta por `ferramentas/verificar.py`.
- A reação de alunos reais. As afirmações sobre dificuldade e abandono são julgamento profissional. Pedir a uma ou duas pessoas que nunca programaram que façam os módulos 1 e 2 vale mais do que esta revisão.

## 10. Conferência dos apontamentos

Seção acrescentada depois da análise, por quem escreveu o conteúdo.

**Cobertura.** O registro das leituras do revisor contém todas as linhas das sete fontes com mais de 45 caracteres. As mais curtas se repetem demais para a comparação. Nenhum arquivo do curso foi alterado durante a análise.

**Confirmados por execução ou contagem:**

- A2: a importação aceita quantidade -2 e 0 e preço -5, e `inf` a derruba com `OverflowError`. `problema_nome` aceita `"12"` e `"--"`.
- A3: 44 de 105 básicos têm código na solução. Dos 102 capítulos de conteúdo, 97 têm exatamente um básico.
- A5: as conferências do projeto 3 falham com `NameError` sem o `import` e passam com ele. Nenhum bloco de conferência importa o programa. A maior etapa do projeto 4 tem 72 linhas sem contar as vazias (83 com elas).
- A8: `collections`, `itertools`, `heapq` e linha de comando não aparecem no mapa.
- A13: `round(Decimal("19.845"), 2)` resulta em 19.84.
- A19: com cp1252, `ÉDSON`, `ÚRSULA` e `Ângela` não são recuperados.
- A21: o Python 3.15 não mostra o cabeçalho `Traceback` em um `SyntaxError` no interpretador.

**Confirmados por amostra:** parte dos trechos citados em A1, A4, A7, A9, A12 e A16. Os demais foram relidos durante a correção.

**Ressalva sobre o A1.** "Par ou ímpar" é crítico: está marcado como básico e é impossível com o que foi ensinado. Os demais são menos graves, porque aparecem como intermediários ou desafiadores, e alguns vêm logo depois de um exemplo do mesmo recurso.

**A24. O instalador `.exe` ainda existe (Importante).** Era o ponto que o revisor não verificou. M1 l.1036 diz que ele "foi descontinuado". A documentação oficial diz outra coisa: está obsoleto desde o Python 3.14 e deixará de ser produzido a partir do 3.16. Para o 3.15, ainda é oferecido. Quem encontrar o `.exe` no site oficial pode achar que está no lugar errado. Sugestão: "está obsoleto e deixará de ser oferecido a partir do Python 3.16". Fonte: https://docs.python.org/3/using/windows.html

**Dependem de uma decisão do dono do projeto:** a nova ordem do módulo 1 (A4), o projeto extra no módulo 3, que passaria de nove para dez (A6), e o ajuste do mapa dos módulos 7 a 9 (A8 e A11).

## 11. O que foi corrigido

| Apontamento | O que mudou |
|---|---|
| A1. Exercícios fora de ordem | "Par ou ímpar" foi para o capítulo de condicionais, "Painel de vendas" para o de acumuladores, e "Siga a busca" para o de sobrescrita. O módulo 4 agora ensina a escrever uma closure, com um básico guiado. `(?<!\w)` entrou na tabela de regex. As soluções dos capítulos 6, 9, 11, 15 e 16 do módulo 2 usam só o que já foi visto |
| A2. Validação prometida | A importação de vendas recusa quantidade menor que 1, preço zero ou negativo e `inf`, com as recusas visíveis na saída. O Cadastro conta letras, e `testes.py` cobre `"12"` e `"--"` |
| A3. Pouca prática | De 105 para 182 básicos de capítulo, e de 44 para 121 com código na solução |
| A4. Teoria antes do primeiro programa | Nova ordem no módulo 1: a instalação é o capítulo 2, e o primeiro programa, o 4. O progresso já marcado no navegador é mantido |
| A5. Projetos 2 a 4 | Como montar `conferencia.py`, uma dica por função antes de cada solução e anotações marcadas como opcionais. O verificador passou a testar as etapas |
| A6. Módulo 3 sem projeto | Novo projeto de prática, Campeonato, com seis etapas e sem funções |
| A7. Listas nunca apresentadas | Seção "O mínimo sobre listas" no módulo 2, e uma explicação no primeiro uso |
| A8. Promessas sem capítulo | O módulo 8 ganhou capítulos de `collections` e `heapq`, `itertools` e `functools`, e linha de comando. As referências foram corrigidas |
| A9. Regex | Exemplos executados depois de cada tabela e três básicos de escrita |
| A10. Opcionais no módulo 5 | Cinco partes marcadas, `Quadrado` sem `__setattr__` e cronômetro sem iteradores |
| A11. Repetição nos módulos 7 e 9 | Mapa refeito: o 7 começa por um diagnóstico e se concentra no que é novo, e o 9 passou de 21 para 16 capítulos |
| A12. Ferramentas tarde demais | Depurador no módulo 2, `assert` no capítulo 3 do módulo 4 e Git antes do projeto 2 |
| A13 a A16 | Regra de arredondamento, recursos explicados no lugar, repetições declaradas e exercícios que testam o que anunciam |
| A18 a A24 | Erros comuns completos, `consertar` com cp1252, comparações com outras linguagens em notas, sessão real do terminal, CSV sem `float`, limites da gravação segura, mensagem para arquivo de outra versão e situação do instalador `.exe` |
| Revisão espaçada (seção 4) | Três exercícios do módulo anterior na abertura dos módulos 3, 4, 5 e 6 |
| Lacunas para júnior (seção 5) | `pyproject.toml`, noções de ORM, integração contínua, publicação e Docker entraram no mapa |

**Feito de modo diferente do sugerido:**

- **A5.** As etapas com mais de 40 linhas não foram divididas. Receberam uma dica por função e a orientação de escrever e executar uma parte por vez. `TypedDict` e `Callable` continuam nas soluções do projeto 2, com a instrução de como deixá-los de fora.
- **A10.** A herança múltipla continua no capítulo de herança, marcada como opcional.
- **A17.** Os exercícios novos variam os cenários. Os antigos, com muito dinheiro e muitas contas, foram mantidos.

**Continua em aberto:**

- 62 dos 102 capítulos de conteúdo têm no máximo um básico. São, na maioria, os conceituais, mas vale rever depois de ver alguém estudar.
- Nenhuma pessoa que esteja começando testou o material. É a verificação que mais falta.
- A instalação no macOS e no Linux não foi testada.
