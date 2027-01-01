=== modulos/01-introducao/01-o-que-e-programacao.html | O que é programação | Programar é descrever a solução de um problema com precisão suficiente para que uma máquina a execute.
## O que é {#o-que-e}

**Programação** é a atividade de escrever instruções que um computador consegue executar. O conjunto dessas instruções é um **programa**, e o texto em que elas são escritas é o **código-fonte**.

A definição é curta, mas esconde duas habilidades diferentes:

1. **Resolver o problema**: entender o que se quer, dividir em partes e decidir os passos.
2. **Expressar a solução**: escrever esses passos seguindo as regras de uma linguagem de programação.

Iniciantes costumam concentrar a atenção na segunda, porque é nela que aparecem as mensagens de erro. Na prática profissional, a primeira ocupa a maior parte do tempo. Quem sabe resolver o problema aprende uma linguagem nova em semanas. Quem só decorou comandos fica parado diante de uma tela em branco.

## Por que existe {#por-que-existe}

Um computador executa operações simples em velocidade enorme e sem se cansar, mas não tem intenção própria. Ele não sabe o que é uma folha de pagamento, um pedido ou uma foto. Programar é a ponte entre uma necessidade humana ("quero saber quais clientes estão com pagamento atrasado") e as operações que a máquina faz.

Vale a pena automatizar uma tarefa quando ela tem ao menos uma destas características:

| Característica | Exemplo |
|---|---|
| É repetitiva | Renomear 3.000 arquivos segundo um padrão |
| Exige exatidão | Calcular impostos de todas as notas do mês |
| Lida com muito volume | Procurar um registro entre milhões |
| Precisa acontecer sempre | Enviar um aviso todos os dias às 8h |
| Precisa ser igual para todos | Aplicar a mesma regra de desconto em todas as lojas |

## Como funciona {#como-funciona}

Quase todo programa pode ser visto como uma transformação: recebe dados, processa e devolve um resultado.

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="Fluxo: entrada, processamento e saída, com o exemplo do cálculo de uma média">
<rect class="d-caixa" x="10" y="20" width="190" height="70" rx="6"/><text class="meio forte" x="105" y="50">Entrada</text><text class="meio peq" x="105" y="72">dados que chegam</text>
<path class="d-seta" d="M200 55H252"/>
<rect class="d-azul" x="255" y="20" width="190" height="70" rx="6"/><text class="meio forte" x="350" y="50">Processamento</text><text class="meio peq" x="350" y="72">instruções executadas</text>
<path class="d-seta" d="M445 55H497"/>
<rect class="d-caixa" x="500" y="20" width="190" height="70" rx="6"/><text class="meio forte" x="595" y="50">Saída</text><text class="meio peq" x="595" y="72">resultado produzido</text>
<text class="meio mono" x="105" y="135">notas 7 e 9</text><text class="meio mono" x="350" y="135">(7 + 9) / 2</text><text class="meio mono" x="595" y="135">média 8.0</text>
<text class="meio peq" x="350" y="172">O mesmo modelo serve para um botão, um relatório ou uma página da web.</text>
</svg><figcaption>O modelo entrada, processamento e saída. Mude as entradas e o mesmo programa produz outro resultado.</figcaption></figure>

Um buscador recebe um texto, consulta um índice e devolve uma lista. Um aplicativo de banco recebe um valor e uma chave, verifica o saldo e registra a transferência. Um jogo repete o ciclo dezenas de vezes por segundo.

:::analogia Comparação: a receita
Uma receita também recebe entradas (ingredientes), descreve um processamento (modo de preparo) e tem uma saída (o prato). A diferença está em quem executa. Um cozinheiro entende "tempere a gosto" porque completa a lacuna com experiência. O computador não completa lacunas: ele precisa de "acrescente 5 gramas de sal". Boa parte de aprender a programar é perceber as lacunas que normalmente deixamos para o bom senso do outro.
:::

## Linguagem de programação {#linguagem}

Uma **linguagem de programação** é uma linguagem artificial com regras rígidas, criada para que o texto tenha um único significado. O português permite ambiguidade: em "vi o menino com o telescópio", quem está com o telescópio? Uma linguagem de programação elimina esse tipo de dúvida.

Toda linguagem tem dois conjuntos de regras:

- **Sintaxe**: como escrever. Em Python, um texto fica entre aspas e um `if` termina com dois-pontos.
- **Semântica**: o que o código escrito significa. Em Python, `"2" + "3"` junta textos e resulta em `"23"`, enquanto `2 + 3` soma números e resulta em `5`.

Um programa pode estar correto na sintaxe e errado na semântica. O computador só reclama do primeiro caso com certeza. O segundo exige que *você* confira o resultado.

## Exemplo básico {#exemplo-basico}

Este é um programa completo em Python. Não se preocupe em memorizar os comandos, pois todos serão estudados adiante. Tente apenas ler. No próximo capítulo você instala o Python, e a partir daí pode executar cada exemplo.

```python
nota1 = 7
nota2 = 9
media = (nota1 + nota2) / 2
print("Média:", media)
```

```saida
Média: 8.0
```

**Análise.** As duas primeiras linhas guardam valores com um nome. A terceira usa esses nomes em um cálculo e guarda o resultado. A quarta mostra o resultado na tela. As instruções são executadas de cima para baixo, uma de cada vez.

Avance passo a passo e observe a memória mudar:

:::rastreador

```python
nota1 = 7
nota2 = 9
media = (nota1 + nota2) / 2
print("Média:", media)
```

```passos
O nome nota1 passa a existir e se refere ao valor 7.
O nome nota2 passa a existir e se refere ao valor 9.
O lado direito é calculado primeiro: (7 + 9) / 2 dá 8.0. Só depois o resultado recebe o nome media.
print escreve o texto e o valor de media na saída.
```

:::

## Exemplo prático {#exemplo-pratico}

Uma pequena loja dá 10% de desconto em compras a partir de R$ 200. Fazer a conta à mão funciona para uma venda, mas é cansativo e sujeito a erro em cinquenta.

```python
compras = [120.00, 200.00, 350.50]

for valor in compras:
    if valor >= 200:
        desconto = valor * 0.10
    else:
        desconto = 0
    total = valor - desconto
    print(f"Compra de R$ {valor:.2f} -> total a pagar R$ {total:.2f}")
```

```saida
Compra de R$ 120.00 -> total a pagar R$ 120.00
Compra de R$ 200.00 -> total a pagar R$ 180.00
Compra de R$ 350.50 -> total a pagar R$ 315.45
```

**Análise.** Os colchetes da primeira linha guardam vários valores em ordem. Esse conjunto se chama **lista**, e o `for` entrega um valor da lista por vez, com o nome `valor`.

Três ideias que sustentam quase todo programa aparecem aqui:

| Ideia | No código | Significado |
|---|---|---|
| Sequência | as linhas, de cima para baixo | uma instrução depois da outra |
| Decisão | `if` e `else` | fazer uma coisa ou outra, conforme uma condição |
| Repetição | `for` | fazer o mesmo para cada item |

Repare também na precisão exigida pela regra. "A partir de R$ 200" inclui o próprio 200, por isso o código usa `>=` (maior ou igual). Com `>` a segunda compra ficaria sem desconto, e nenhuma mensagem de erro avisaria.

## O que um programador faz no dia a dia {#dia-a-dia}

Escrever código novo é só uma parte do trabalho. Um desenvolvedor júnior também:

- conversa com outras pessoas para entender o que precisa ser feito;
- lê código escrito por colegas, em geral mais do que escreve;
- investiga por que algo não funciona;
- testa o que fez e corrige o que quebrou;
- consulta documentação, todos os dias, em qualquer nível de experiência.

## Erros comuns {#erros-comuns}

- **Tentar decorar comandos.** O que se memoriza com o uso fica, e o resto se consulta. Invista em entender para que serve cada recurso.
- **Só ler, sem digitar.** Ler código dá a sensação de ter entendido. Escrever revela o que faltou.
- **Achar que erro é sinal de incapacidade.** Mensagens de erro são parte normal do trabalho de qualquer programador.
- **Copiar uma solução sem saber explicá-la.** Se você não consegue dizer o que cada linha faz, ainda não aprendeu com aquele código.

## Boas práticas {#boas-praticas}

- Antes de programar, escreva em uma frase o que o programa recebe e o que devolve.
- Execute o código a cada pequena mudança. Fica muito mais fácil saber o que quebrou.
- Altere os exemplos: troque valores, remova linhas, preveja o resultado e confira.

## Exercícios {#exercicios}

:::exercicio basico Entrada, processamento e saída
Para cada situação, identifique a entrada, o processamento e a saída:

1. Um caixa eletrônico realizando um saque.
2. Um corretor ortográfico.
3. Um aplicativo que informa a rota mais rápida.

:::solucao
| Situação | Entrada | Processamento | Saída |
|---|---|---|---|
| Saque | cartão, senha e valor | verificar a senha e o saldo, descontar o valor e registrar a operação | cédulas, comprovante e saldo atualizado |
| Corretor | texto digitado | comparar cada palavra com um dicionário e procurar parecidas | palavras marcadas e sugestões |
| Rota | origem, destino e trânsito atual | calcular o tempo de vários caminhos e comparar | rota escolhida e tempo estimado |

Observe que a entrada nem sempre vem do usuário. O trânsito atual chega de outro sistema.
:::
:::

:::exercicio intermediario Encontre as lacunas
Um colega descreveu uma regra assim: "Se o cliente comprar bastante, dê um desconto bom, menos quando estiver em promoção". Liste as perguntas que você precisaria fazer antes de programar essa regra.

:::solucao
Algumas perguntas necessárias:

- "Bastante" se refere ao valor da compra, à quantidade de itens ou ao histórico do cliente? A partir de quanto?
- O valor limite está incluído na regra?
- "Desconto bom" é de quanto? É percentual ou valor fixo?
- Quem está em promoção: o produto ou a loja toda?
- Se só um dos itens está em promoção, o desconto vale para os demais?
- Existe um desconto máximo?

Não há uma lista única correta. O importante é perceber que cada palavra vaga vira uma decisão no código. Se você não perguntar, vai decidir sozinho, e talvez errado.
:::
:::

## Conteúdos relacionados {#relacionados}

- Próximo passo: [Instalar o Python](02-instalar-python.html), para executar os exemplos a partir de agora
- A parte de resolver problemas: [Algoritmos e lógica de programação](07-algoritmos-e-logica.html)
- Documentação oficial: [Abrindo seu apetite](https://docs.python.org/pt-br/3/tutorial/appetite.html), introdução do tutorial do Python

=== modulos/01-introducao/02-instalar-python.html | Instalar o Python | Instalação no Windows, no macOS e no Linux, com a verificação de que tudo funciona e a solução dos problemas mais comuns.
## O que será instalado {#o-que}

**Python** é o nome de duas coisas: a linguagem em que os programas deste curso são escritos e o programa que os executa. Instalar o Python coloca no computador:

- o **interpretador**, que executa os programas;
- a **biblioteca padrão**;
- o **pip**, que instala pacotes de terceiros;
- a **IDLE**, um editor simples (opcional em alguns sistemas).

A origem e os usos da linguagem são o assunto de [O que é Python](09-o-que-e-python.html).

## Antes de instalar {#antes}

Verifique se já existe uma versão. Abra o terminal (no Windows, tecla <kbd>Windows</kbd>, digite "Terminal" e pressione <kbd>Enter</kbd>) e execute:

```terminal
python --version
```

Se aparecer `Python 3.13` ou superior, você pode continuar com ela. No macOS e no Linux, teste também `python3 --version`.

## Windows {#windows}

A forma recomendada é o **gerenciador de instalação do Python** (*Python install manager*). Ele instala, atualiza e mantém várias versões lado a lado. O instalador `.exe` tradicional, em que se marca "Add Python to PATH", ainda existe, mas está obsoleto e deixará de ser produzido a partir do Python 3.16. Se você já instalou por ele, não precisa refazer nada.

1. Acesse [python.org/downloads](https://www.python.org/downloads/) e baixe o Python install manager, ou instale-o pela Microsoft Store. As duas opções são idênticas.
2. Abra o arquivo baixado e clique em **Install** (Instalar).
3. Feche os terminais abertos e abra um novo.
4. Instale a versão mais recente do Python:

```terminal
py install default
```

Na primeira instalação, o gerenciador pode oferecer a inclusão de uma pasta no `PATH`. Aceitar é opcional, e só é necessário se você quiser comandos com número de versão, como `python3.15`.

Comandos úteis do gerenciador:

| Comando | Efeito |
|---|---|
| `py list` | Mostra as versões instaladas |
| `py list --online` | Mostra as versões disponíveis para instalar |
| `py install 3.14` | Instala uma versão específica |
| `py install --update` | Atualiza as versões instaladas por ele |
| `py -V:3.14 programa.py` | Executa com uma versão específica |

## macOS {#macos}

1. Em [python.org/downloads](https://www.python.org/downloads/), baixe o instalador `.pkg` da versão estável.
2. Abra o arquivo e siga as etapas.
3. Ao final, abra a pasta **Aplicativos**, entre na pasta do Python e execute **Install Certificates.command**. Isso permite que programas Python acessem sites seguros.
4. No terminal, use sempre `python3`.

## Linux {#linux}

A maioria das distribuições já inclui o Python, porque partes do sistema dependem dele. Em Debian e Ubuntu, complete com o pip e o suporte a ambientes virtuais:

```terminal
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

:::atencao Não remova nem substitua o Python do sistema
No Linux, ferramentas do próprio sistema usam o Python instalado. Se precisar de uma versão mais nova, instale-a ao lado da existente.
:::

## Verificar a instalação {#verificar}

Em um terminal novo:

```terminal
python --version
python -m pip --version
python -c "print('Funcionou!')"
```

O primeiro comando mostra a versão do Python; o segundo, a do pip; o terceiro executa um programa de uma linha. Se os três responderem sem erro, está pronto. No macOS e no Linux, troque `python` por `python3`.

:::nota `python`, `python3` ou `py`?
Esta documentação escreve `python`. Use o comando que funciona no seu sistema: em geral `python` ou `py` no Windows e `python3` no macOS e no Linux. Dentro de um [ambiente virtual](/modulos/08-modulos-pacotes/10-ambientes-virtuais.html), do módulo 8, `python` funciona em todos.
:::

## Como funciona: o que é o PATH {#path}

Quando você digita `python`, o terminal não procura no computador inteiro. Ele consulta o **PATH**, uma lista de pastas, e executa o primeiro programa com aquele nome que encontrar.

<figure class="diagrama"><svg viewBox="0 0 700 215" role="img" aria-label="O terminal procura o comando python em cada pasta do PATH, na ordem">
<rect class="d-azul" x="10" y="75" width="150" height="60" rx="6"/><text class="meio peq" x="85" y="98">você digita</text><text class="meio mono" x="85" y="120">python</text>
<path class="d-seta" d="M160 105H217"/>
<rect class="d-caixa" x="220" y="15" width="300" height="50" rx="6"/><text x="236" y="45">1ª pasta do PATH</text><text class="peq" x="400" y="45">não encontrado</text>
<path class="d-seta" d="M370 65V82"/>
<rect class="d-aqui" x="220" y="85" width="300" height="50" rx="6"/><text x="236" y="115">2ª pasta do PATH</text><text class="peq" x="400" y="115">encontrado</text>
<rect class="d-caixa" x="220" y="155" width="300" height="50" rx="6"/><text x="236" y="185">3ª pasta do PATH</text><text class="peq" x="400" y="185">nem é consultada</text>
<path class="d-seta" d="M520 110H567"/><rect class="d-verde" x="570" y="80" width="120" height="60" rx="6"/><text class="meio" x="630" y="106">programa</text><text class="meio" x="630" y="124">iniciado</text>
</svg><figcaption>A ordem importa: com dois Pythons instalados, vale o da pasta que aparece primeiro.</figcaption></figure>

Para descobrir qual Python está sendo usado, pergunte a ele:

```python pular="1"
import sys

print(sys.version)
print(sys.executable)
```

`sys.version` traz a versão completa e `sys.executable` o caminho do interpretador em execução. Guarde essa dica: quando um pacote "está instalado, mas não é encontrado", quase sempre há dois Pythons envolvidos, e `sys.executable` revela qual está ativo.

## Problemas comuns {#problemas}

| Sintoma | Causa provável | Solução |
|---|---|---|
| `python` não é reconhecido como comando | O Python não está instalado ou o terminal foi aberto antes da instalação | Abra um terminal novo. Se persistir, refaça a instalação |
| Digitar `python` abre a Microsoft Store | O Windows tem um atalho para a loja quando não há Python instalado | Instale o gerenciador. Se já instalou, confira os atalhos em Configurações, "Aliases de execução do aplicativo" |
| Aparece uma versão antiga | Há mais de uma instalação, e a antiga vem antes no `PATH` | Execute `py list` e desinstale a que não usa |
| `pip` não é reconhecido | A pasta de scripts não está no `PATH` | Use `python -m pip`, que sempre funciona |
| `command not found: python` no macOS | O comando se chama `python3` | Use `python3` |

## Boas práticas {#boas-praticas}

- Baixe o Python somente de python.org, da Microsoft Store ou do gerenciador de pacotes do sistema.
- Prefira `python -m pip` a `pip`: assim você tem certeza de que o pacote vai para aquele Python.
- Não instale versões alfa, beta ou *release candidate* para estudar. Elas servem para testes.

## Exercícios {#exercicios}

:::exercicio basico Confirme o ambiente
Descubra e anote: a versão do seu Python, a versão do pip e o caminho do interpretador.

:::solucao
```terminal
python --version
python -m pip --version
python -c "import sys; print(sys.executable)"
```

Se o último caminho não for o que você esperava, há outra instalação no computador. Não é necessariamente um problema, mas é bom saber.
:::
:::

:::exercicio intermediario Diagnóstico
Uma pessoa instalou o Python e, na mesma janela de terminal que já estava aberta, digitou `python --version`. O comando não foi reconhecido. Ela concluiu que a instalação falhou. O que você sugeriria primeiro, e por quê?

:::solucao
Fechar o terminal e abrir outro. Cada terminal recebe uma cópia do `PATH` no momento em que é aberto, e mudanças posteriores não chegam às janelas antigas. Só depois disso faz sentido suspeitar da instalação. No Windows, `py list` ajuda a confirmar o que foi instalado.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Instalar e configurar o VS Code](03-vscode.html)
- [Interpretador, terminal e execução de arquivos](05-interpretador-e-terminal.html)
- Documentação oficial: [Python no Windows](https://docs.python.org/pt-br/3/using/windows.html), [no macOS](https://docs.python.org/pt-br/3/using/mac.html) e [em Unix](https://docs.python.org/pt-br/3/using/unix.html)

=== modulos/01-introducao/03-vscode.html | Instalar e configurar o VS Code | Preparar um editor que aponta erros, completa código e executa programas com um clique.
## O que é {#o-que-e}

O **Visual Studio Code** (VS Code) é um editor de código gratuito da Microsoft, disponível para Windows, macOS e Linux. Sozinho ele é um editor de texto avançado. Com **extensões**, passa a entender linguagens específicas.

:::importante O editor não é o Python
São dois programas independentes. O VS Code ajuda a *escrever*. Quem *executa* é o interpretador instalado no [capítulo anterior](02-instalar-python.html). Quando você clica em executar, o editor apenas chama o Python por você.
:::

## Por que não usar o Bloco de Notas {#por-que}

É possível, pois um programa Python é só um arquivo de texto. Um editor de código, porém, acrescenta recursos que evitam erros:

| Recurso | O que faz por você |
|---|---|
| Realce de sintaxe | Cores diferentes para textos, números e comandos |
| Preenchimento automático | Sugere nomes e mostra os parâmetros das funções |
| Diagnóstico enquanto digita | Sublinha problemas antes da execução |
| Recuo automático | Acrescenta os espaços corretos depois de `:` |
| Terminal integrado | Executa sem trocar de janela |
| Depurador | Pausa o programa e mostra as variáveis ([módulo 2](/modulos/02-fundamentos/24-desenvolvimento-de-algoritmos.html#depurador)) |

## Instalação {#instalacao}

1. Baixe o instalador em [code.visualstudio.com](https://code.visualstudio.com/) e execute-o.
2. No Windows, mantenha marcada a opção de adicionar ao PATH.
3. Abra o VS Code e acesse **Extensões** (<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>X</kbd>).
4. Procure por **Python** e instale a extensão publicada pela **Microsoft**. Ela traz junto o Pylance, que analisa o código, e o depurador.
5. Se quiser os menus em português, instale também o **Portuguese (Brazil) Language Pack**.

No macOS, troque <kbd>Ctrl</kbd> por <kbd>Cmd</kbd> na maior parte dos atalhos.

:::atencao Confira quem publicou a extensão
Extensões executam código no seu computador. Antes de instalar, verifique o nome do editor e o número de instalações. Cópias com nomes parecidos existem.
:::

## Organizar uma pasta de estudos {#pasta}

O VS Code trabalha melhor com pastas do que com arquivos soltos.

1. Crie uma pasta, por exemplo `C:\estudos` ou `~/estudos`. Evite acentos e espaços no nome.
2. No VS Code, use **Arquivo > Abrir Pasta** e selecione-a.
3. No painel à esquerda, crie um arquivo chamado `ola.py`. A extensão `.py` é o que faz o editor reconhecer a linguagem.

```texto
estudos/
├── modulo01/
│   ├── ola.py
│   └── exercicios.py
└── modulo02/
    └── calculadora.py
```

## Escolher o interpretador {#interpretador}

Se houver mais de um Python no computador, o editor precisa saber qual usar:

1. Pressione <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd> para abrir a **Paleta de Comandos**.
2. Digite `Python: Select Interpreter` (ou "Python: Selecionar Interpretador").
3. Escolha a versão desejada.

Com um arquivo `.py` aberto, a versão ativa aparece no canto inferior direito da janela.

## Executar um programa {#executar}

Escreva em `ola.py`:

```python arquivo="ola.py"
print("Meu ambiente está funcionando!")
```

```saida
Meu ambiente está funcionando!
```

Salve com <kbd>Ctrl</kbd> + <kbd>S</kbd> e clique no botão ▷ no canto superior direito. Pronto: esse é um programa seu em execução. O terminal integrado abre e mostra o resultado. Repare no comando que aparece antes dele: o editor escreveu o caminho do Python e o do seu arquivo. É o mesmo que você digitaria.

## Configurações recomendadas {#configuracoes}

Abra as configurações com <kbd>Ctrl</kbd> + <kbd>,</kbd> e pesquise pelo nome. Se preferir editar o arquivo, use na Paleta de Comandos **Preferences: Open User Settings (JSON)**:

```json
{
  "files.autoSave": "afterDelay",
  "editor.fontSize": 15,
  "editor.rulers": [88],
  "files.trimTrailingWhitespace": true,
  "[python]": {
    "editor.tabSize": 4,
    "editor.insertSpaces": true
  }
}
```

| Configuração | Motivo |
|---|---|
| `files.autoSave` | Evita executar uma versão antiga do arquivo |
| `editor.rulers` | Linha vertical que lembra de quebrar linhas longas |
| `files.trimTrailingWhitespace` | Remove espaços inúteis no fim das linhas |
| `editor.tabSize` e `insertSpaces` | A tecla <kbd>Tab</kbd> insere 4 espaços, o padrão do Python |

## Atalhos que valem a pena {#atalhos}

| Atalho | Ação |
|---|---|
| <kbd>Ctrl</kbd> + <kbd>S</kbd> | Salvar |
| <kbd>Ctrl</kbd> + <kbd>/</kbd> | Comentar ou descomentar as linhas selecionadas |
| <kbd>Alt</kbd> + <kbd>↑</kbd> ou <kbd>↓</kbd> | Mover a linha |
| <kbd>Tab</kbd> e <kbd>Shift</kbd> + <kbd>Tab</kbd> | Aumentar ou diminuir o recuo da seleção |
| <kbd>Ctrl</kbd> + <kbd>D</kbd> | Selecionar a próxima ocorrência da palavra |
| <kbd>F2</kbd> | Renomear uma variável em todos os lugares |
| <kbd>Ctrl</kbd> + <kbd>P</kbd> | Abrir um arquivo pelo nome |
| <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd> | Paleta de Comandos |

Atalhos com símbolos podem mudar conforme o teclado. A Paleta de Comandos mostra o atalho válido ao lado de cada comando.

## Erros comuns {#erros-comuns}

- **Dar ao arquivo o nome de um módulo.** Um arquivo `random.py` ou `calendar.py` na sua pasta será importado no lugar do original e causará erros estranhos.
- **Salvar como `ola.py.txt`.** O Windows pode esconder a extensão. No VS Code, o nome completo aparece na aba.
- **Abrir só o arquivo, sem a pasta.** O terminal começa em outro lugar, e programas que leem arquivos não os encontram.
- **Instalar dezenas de extensões no primeiro dia.** Comece com a de Python e acrescente quando sentir falta de algo.

## Boas práticas {#boas-praticas}

- Leia os avisos sublinhados antes de executar. Passe o mouse sobre eles para ver a explicação.
- Use nomes de arquivo em minúsculas, com palavras separadas por sublinhado: `controle_estoque.py`.

:::nota Assistentes de inteligência artificial
O VS Code oferece assistentes que escrevem código. Durante os primeiros módulos, considere desativar as sugestões automáticas. Elas entregam a resposta antes do raciocínio, e é o raciocínio que você está treinando. Usá-las para *explicar* um erro ajuda. Usá-las para resolver os exercícios anula o exercício.
:::

## Exercícios {#exercicios}

:::exercicio basico Primeiro diagnóstico
Digite `print("teste"` sem o parêntese final e não execute. O que o editor mostra? Corrija e execute.

:::solucao
O editor sublinha o trecho e, ao passar o mouse, informa que o parêntese não foi fechado. O painel **Problemas** (<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>M</kbd>) lista todos os avisos. A análise acontece sem executar o programa, porque erros de sintaxe podem ser detectados só pela leitura.
:::
:::

:::exercicio intermediario Um nome perigoso
Crie um arquivo chamado `random.py` com o código abaixo e execute. O que acontece, e como resolver?

```python arquivo="random.py" erro="AttributeError"
import random
print(random.randint(1, 6))
```

:::solucao
O programa termina com um `AttributeError`. A linha `import random` encontrou o *seu* arquivo antes do módulo da biblioteca padrão, e ele não tem `randint`. As versões recentes do Python chegam a sugerir essa causa na própria mensagem.

A solução é renomear o arquivo, por exemplo para `sorteio.py`, e apagar a pasta `__pycache__`, se ela tiver sido criada.
:::
:::

## Conteúdos relacionados {#relacionados}

- Próximo passo: [Primeiro programa: Hello World](04-hello-world.html)
- [Instalar o Python](02-instalar-python.html)
- Documentação oficial: [Python no VS Code](https://code.visualstudio.com/docs/languages/python)

=== modulos/01-introducao/04-hello-world.html | Primeiro programa: Hello World | Uma única linha de código, examinada por inteiro: função, argumento, texto e chamada.
## O programa {#o-programa}

Crie o arquivo `ola_mundo.py`, escreva a linha abaixo, salve e execute com o botão ▷, como no [capítulo anterior](03-vscode.html#executar):

```python arquivo="ola_mundo.py"
print("Olá, mundo!")
```

```saida
Olá, mundo!
```

## Por que começar por aqui {#por-que}

Exibir "Hello, World!" é tradição desde a década de 1970, quando a frase apareceu em materiais sobre a linguagem C. O valor é prático: se essa linha funciona, o Python está instalado, o editor grava no lugar certo e você sabe executar um arquivo. Qualquer erro daqui em diante estará no código, e não no ambiente.

## Anatomia da linha {#anatomia}

<figure class="diagrama"><svg viewBox="0 0 700 190" role="img" aria-label="Partes da instrução print: nome da função, parênteses e argumento de texto entre aspas">
<rect class="d-azul" x="120" y="60" width="105" height="50" rx="4"/><rect class="d-caixa" x="225" y="60" width="35" height="50" rx="4"/><rect class="d-aqui" x="260" y="60" width="275" height="50" rx="4"/><rect class="d-caixa" x="535" y="60" width="35" height="50" rx="4"/>
<text class="meio mono" style="font-size:22px" x="172" y="92">print</text><text class="meio mono" style="font-size:22px" x="242" y="92">(</text><text class="meio mono" style="font-size:22px" x="397" y="92">"Olá, mundo!"</text><text class="meio mono" style="font-size:22px" x="552" y="92">)</text>
<path class="d-linha" d="M172 60V38"/><text class="meio" x="172" y="28">nome da função</text>
<path class="d-linha" d="M397 60V38"/><text class="meio" x="397" y="28">argumento: um texto (string)</text>
<path class="d-linha" d="M242 110V138H552V110"/><text class="meio" x="397" y="162">os parênteses fazem a chamada: "execute agora, com isto"</text>
</svg><figcaption>Toda chamada de função em Python tem esta forma: nome, parênteses e, dentro deles, os argumentos.</figcaption></figure>

- **`print`** é uma **função**: um trecho de código pronto, com nome, que realiza uma tarefa. Ela já vem disponível no Python.
- **Os parênteses** fazem a **chamada** da função. Sem eles, a função não é executada.
- **`"Olá, mundo!"`** é o **argumento**, o valor entregue à função.
- **As aspas** delimitam um texto, chamado de **string**. Elas indicam onde ele começa e termina, e não aparecem na saída.

:::nota Print não imprime em papel
O nome vem da época em que a saída dos computadores era uma impressora. Hoje, `print` envia o texto para a **saída padrão**, que normalmente é o terminal.
:::

## Variações de print {#variacoes}

### Vários argumentos {#varios-argumentos}

Separe por vírgulas. O `print` coloca um espaço entre eles e aceita tipos diferentes:

```python
print("Total:", 3, "itens")
print("Dobro de 21:", 21 * 2)
print()
print("A linha acima ficou em branco.")
```

```saida
Total: 3 itens
Dobro de 21: 42

A linha acima ficou em branco.
```

O cálculo `21 * 2` é resolvido antes, e o `print` recebe o resultado, `42`.

### Aspas simples ou duplas {#aspas}

As duas funcionam da mesma forma, desde que abram e fechem iguais. Ter as duas ajuda quando o texto contém aspas:

```python
print("copo d'água")
print('Ela disse "bom dia"')
print("Aspas com barra: \"assim\"")
```

```saida
copo d'água
Ela disse "bom dia"
Aspas com barra: "assim"
```

Na última linha, a barra invertida avisa que a aspa seguinte faz parte do texto.

### Quebras de linha {#quebras}

`\n` representa uma quebra de linha. Três aspas permitem escrever um texto em várias linhas:

```python
print("Primeira\nSegunda")
print("""Menu
1 - Cadastrar
2 - Sair""")
```

```saida
Primeira
Segunda
Menu
1 - Cadastrar
2 - Sair
```

### Separador e final {#sep-end}

Os parâmetros `sep` e `end` mudam o que vai entre os argumentos e o que vai ao final. O padrão é um espaço e uma quebra de linha:

```python
print("31", "12", "2026", sep="/")
print("Carregando", end="...")
print(" pronto")
```

```saida
31/12/2026
Carregando... pronto
```

## Exemplo prático: um recibo {#exemplo-pratico}

```python arquivo="recibo.py"
loja = "Papelaria Central"
produto = "Caderno"
quantidade = 3
preco = 12.5
total = quantidade * preco

print("=" * 32)
print(loja)
print("=" * 32)
print("Produto:   ", produto)
print("Quantidade:", quantidade)
print("Unitário:   R$", preco)
print("-" * 32)
print("TOTAL:      R$", total)
```

```saida
================================
Papelaria Central
================================
Produto:    Caderno
Quantidade: 3
Unitário:   R$ 12.5
--------------------------------
TOTAL:      R$ 37.5
```

**Análise.**

- `"=" * 32` repete o texto 32 vezes. O mesmo `*` que multiplica números repete textos.
- Os dados ficam no início e a apresentação no fim. Para emitir outro recibo, basta mudar os valores.
- Preços costumam aparecer com duas casas decimais (`12.50`). Isso se resolve com [f-strings](/modulos/02-fundamentos/15-f-strings.html), no módulo 2.

## Erros comuns {#erros-comuns}

**Letra maiúscula.** Python diferencia maiúsculas de minúsculas:

```python erro="NameError"
Print("Olá")
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 1, in <module>
    Print("Olá")
    ^^^^^
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

A mensagem sugere a correção. Leia sempre a última linha.

**Esquecer as aspas.** Sem aspas, o Python entende a palavra como nome de variável:

```python erro="NameError"
print(Brasil)
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 1, in <module>
    print(Brasil)
          ^^^^^^
NameError: name 'Brasil' is not defined
```

**Não fechar as aspas.**

```python erro="SyntaxError"
print("Olá)
```

```saida
  File "C:\estudos\programa.py", line 1
    print("Olá)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

**Aspas "bonitas".** Ao copiar de um editor de texto ou de um PDF, as aspas podem vir curvas (“ ”). O Python só reconhece as retas (`"` e `'`).

**Esquecer os parênteses.** `print` sozinho não gera erro nem saída, porque apenas menciona a função sem chamá-la.

## Boas práticas {#boas-praticas}

- Escolha um tipo de aspas e mantenha o padrão no arquivo. Esta documentação usa aspas duplas.
- Escreva mensagens que façam sentido para quem lê: `Total: R$ 37.5` informa, `37.5` sozinho não.

## Exercícios {#exercicios}

:::exercicio basico Cartão de visita
Exiba seu nome, sua cidade e o que quer construir com Python, um por linha. Depois, faça o mesmo com um único `print`.

:::solucao
```python
print("Marina Souza")
print("Recife")
print("Um sistema para a biblioteca do bairro")

print("Marina Souza\nRecife\nUm sistema para a biblioteca do bairro")
```

```saida
Marina Souza
Recife
Um sistema para a biblioteca do bairro
Marina Souza
Recife
Um sistema para a biblioteca do bairro
```

O resultado é o mesmo. Várias chamadas costumam ser mais fáceis de ler e de alterar.
:::
:::

:::exercicio intermediario Caça aos erros
Há quatro problemas neste código. Encontre todos sem executar.

```python erro="SyntaxError"
Print("Bem-vindo")
print("Idade: 30)
print('Curso de Python")
print("Total:" 10)
```

:::solucao
1. `Print` deve ser `print`, em minúsculas.
2. Falta fechar as aspas depois de `30`.
3. O texto abre com aspa simples e fecha com dupla.
4. Falta a vírgula entre os argumentos `"Total:"` e `10`.

```python
print("Bem-vindo")
print("Idade: 30")
print("Curso de Python")
print("Total:", 10)
```

```saida
Bem-vindo
Idade: 30
Curso de Python
Total: 10
```

Ao executar a versão original, o Python informa só o primeiro erro de sintaxe, o da linha 2. O `Print` da linha 1 só seria acusado depois que os erros de sintaxe fossem corrigidos.
:::
:::

:::exercicio desafiador Moldura
Usando repetição de texto (`*`) e apenas `print`, produza esta saída. A largura deve vir de uma variável, de forma que mudar um único número redimensione a moldura inteira.

```texto
+------------------+
|                  |
|                  |
+------------------+
```

:::solucao
```python
largura = 18

borda = "+" + "-" * largura + "+"
meio = "|" + " " * largura + "|"

print(borda)
print(meio)
print(meio)
print(borda)
```

```saida
+------------------+
|                  |
|                  |
+------------------+
```

O `+` entre textos os une. Guardar `borda` e `meio` evita repetir a mesma expressão e reduz a chance de uma linha ficar diferente da outra.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Estrutura de um programa e indentação](10-estrutura-e-indentacao.html)
- [Erros de sintaxe e erros de execução](12-erros.html)
- Documentação oficial: [`print`](https://docs.python.org/pt-br/3/library/functions.html#print)

=== modulos/01-introducao/05-interpretador-e-terminal.html | Interpretador, terminal e execução de arquivos | As duas formas de usar o Python: conversar com ele uma linha por vez ou executar um arquivo inteiro.
## Três coisas que costumam ser confundidas {#tres-coisas}

| O que é | Papel | Como reconhecer |
|---|---|---|
| **Terminal** | Janela que recebe comandos do *sistema* | O prompt termina em `>` ou `$`, geralmente com o nome da pasta |
| **Interpretador Python** | Programa que executa código *Python* | No modo interativo, o prompt é `>>>` |
| **Editor** | Programa para escrever arquivos | Tem menus, abas e numeração de linhas |

Comandos do sistema não funcionam no `>>>`, e código Python não funciona direto no terminal. Olhar o prompt antes de digitar evita boa parte dos erros da primeira semana.

## O terminal {#terminal}

O terminal está sempre "dentro" de uma pasta, chamada de **diretório atual**. Os comandos agem em relação a ela.

| Ação | Windows (PowerShell) | macOS e Linux |
|---|---|---|
| Mostrar a pasta atual | `pwd` | `pwd` |
| Listar o conteúdo | `ls` ou `dir` | `ls` |
| Entrar em uma pasta | `cd estudos` | `cd estudos` |
| Voltar uma pasta | `cd ..` | `cd ..` |
| Criar uma pasta | `mkdir modulo01` | `mkdir modulo01` |
| Limpar a tela | `cls` | `clear` |
| Interromper o programa | <kbd>Ctrl</kbd> + <kbd>C</kbd> | <kbd>Ctrl</kbd> + <kbd>C</kbd> |

Dois hábitos economizam tempo: a tecla <kbd>Tab</kbd> completa nomes de pastas e arquivos, e a seta <kbd>↑</kbd> repete comandos anteriores. Nomes com espaço precisam de aspas: `cd "Meus Projetos"`.

No VS Code, o terminal integrado abre pelo menu **Terminal > Novo Terminal**, já na pasta do projeto.

## O modo interativo (REPL) {#repl}

Digite `python` no terminal, sem mais nada. O prompt muda para `>>>`:

```repl
>>> 2 + 3
5
>>> nome = "Ana"
>>> nome
'Ana'
>>> print(nome)
Ana
>>> len(nome)
3
```

O interpretador repete um ciclo: lê (*read*), executa (*evaluate*), mostra (*print*) e volta ao início (*loop*). Daí a sigla **REPL**.

:::importante O modo interativo mostra resultados sem `print`
Ao digitar `nome`, o REPL exibiu `'Ana'`, com aspas, porque mostra a *representação* do valor. Com `print(nome)` sai o texto, sem aspas. Em um arquivo, uma linha só com `nome` não exibe nada. Essa diferença surpreende quem copia código do REPL para um arquivo.
:::

### Recursos úteis {#recursos-repl}

- `_` guarda o último resultado: depois de `2 + 3`, digitar `_ * 10` resulta em `50`.
- `help(print)` mostra a documentação de uma função. Para sair da tela de ajuda, pressione <kbd>q</kbd>.
- Blocos recuados mostram `...` no lugar de `>>>`. Uma linha vazia encerra o bloco.
- Para sair, digite `exit()` ou `quit()`. A partir do Python 3.13, `exit` sem parênteses também funciona.

```repl
>>> for numero in range(3):
...     print(numero)
...
0
1
2
```

## Executar um arquivo {#arquivo}

O modo interativo não guarda o que você digitou. Programas de verdade ficam em arquivos. Crie `saudacao.py`:

```python arquivo="saudacao.py"
nome = "Ana"
print("Olá,", nome)
print("Seu nome tem", len(nome), "letras")
```

```saida
Olá, Ana
Seu nome tem 3 letras
```

No terminal, entre na pasta do arquivo e execute:

```terminal
cd C:\estudos\modulo01
python saudacao.py
```

O Python lê o arquivo do início ao fim, executa e termina, devolvendo o controle ao terminal.

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Comparação entre o modo interativo, que repete um ciclo, e a execução de arquivo, que vai do início ao fim">
<text class="forte" x="10" y="22">Modo interativo</text>
<rect class="d-caixa" x="10" y="40" width="110" height="44" rx="6"/><text class="meio" x="65" y="67">lê uma linha</text><path class="d-seta" d="M120 62H167"/><rect class="d-azul" x="170" y="40" width="110" height="44" rx="6"/><text class="meio" x="225" y="67">executa</text><path class="d-seta" d="M280 62H327"/><rect class="d-caixa" x="330" y="40" width="130" height="44" rx="6"/><text class="meio" x="395" y="67">mostra o valor</text><path class="d-seta" d="M395 84V108H65V87"/><text class="peq" x="180" y="126">espera a próxima linha</text>
<text class="forte" x="10" y="160">Execução de arquivo</text>
<rect class="d-caixa" x="10" y="176" width="110" height="44" rx="6"/><text class="meio" x="65" y="203">lê o arquivo</text><path class="d-seta" d="M120 198H167"/><rect class="d-azul" x="170" y="176" width="290" height="44" rx="6"/><text class="meio" x="315" y="203">executa todas as linhas, em ordem</text><path class="d-seta" d="M460 198H507"/><rect class="d-verde" x="510" y="176" width="110" height="44" rx="6"/><text class="meio" x="565" y="203">encerra</text>
</svg><figcaption>O modo interativo serve para experimentar. O arquivo serve para guardar e repetir.</figcaption></figure>

## Quando usar cada um {#quando-usar}

| Situação | Melhor opção |
|---|---|
| Testar o que uma função devolve | Modo interativo |
| Fazer uma conta rápida | Modo interativo |
| Escrever algo que será executado de novo | Arquivo |
| Resolver um exercício com mais de três linhas | Arquivo |

## Outras formas de chamar o Python {#opcoes}

| Comando | Efeito |
|---|---|
| `python arquivo.py` | Executa o arquivo |
| `python -c "print(2 ** 10)"` | Executa o texto entre aspas |
| `python -i arquivo.py` | Executa e, ao final, abre o modo interativo com as variáveis disponíveis |
| `python -m modulo` | Executa um módulo instalado, como em `python -m pip` |

A opção `-i` é ótima para investigar: o programa roda e você continua a conversa com os dados já carregados.

## Erros comuns {#erros-comuns}

**Digitar um comando do terminal dentro do Python.**

```repl pular="1"
>>> python saudacao.py
  File "<python-input-0>", line 1
    python saudacao.py
           ^^^^^^^^
SyntaxError: invalid syntax
```

O `>>>` mostra que você já está no interpretador. Saia com `exit()` e repita o comando no terminal.

**Executar de outra pasta.** A mensagem `can't open file ... No such file or directory` significa que não existe um arquivo com esse nome na pasta atual. Use `ls` para conferir e `cd` para chegar à pasta certa.

**Copiar os sinais `>>>` para o arquivo.** Eles são o prompt, e não parte do código. O botão "Copiar" desta documentação já os remove.

**Programa que não termina.** Uma repetição infinita prende o terminal. <kbd>Ctrl</kbd> + <kbd>C</kbd> interrompe a execução e mostra `KeyboardInterrupt`.

## Boas práticas {#boas-praticas}

- Mantenha um terminal interativo aberto enquanto estuda. Teste uma dúvida em segundos em vez de supor.
- Quando um teste interativo passar de poucas linhas, leve-o para um arquivo.
- Aprenda a executar pelo terminal, mesmo que o botão do editor seja mais rápido. Servidores e ferramentas de automação não têm botão.

## Exercícios {#exercicios}

:::exercicio basico Calculadora interativa
No modo interativo, calcule quantos segundos há em um dia. Depois, usando `_`, descubra quantos há em uma semana.

:::solucao
```repl pular="1"
>>> 24 * 60 * 60
86400
>>> _ * 7
604800
```

O `_` só tem esse significado no modo interativo. Em um arquivo, guarde o valor em uma variável com nome.
:::
:::

:::exercicio basico Por que nada aparece?
Uma pessoa criou o arquivo abaixo, executou e o terminal não mostrou nada. Não houve erro. Explique e corrija.

```python
preco = 50
preco * 2
```

:::solucao
A segunda linha calcula 100, mas ninguém pede para exibir ou guardar o resultado, então ele é descartado. No modo interativo o valor apareceria. Em um arquivo, é preciso usar `print`:

```python
preco = 50
print(preco * 2)
```

```saida
100
```
:::
:::

:::exercicio intermediario Navegação
A partir da sua pasta de usuário, escreva a sequência de comandos para criar a pasta `estudos`, dentro dela `modulo01`, entrar nesta última e executar um arquivo `teste.py` que esteja lá.

:::solucao
```terminal
mkdir estudos
cd estudos
mkdir modulo01
cd modulo01
python teste.py
```

Também seria possível executar sem entrar na pasta, informando o caminho: `python estudos/modulo01/teste.py`. Nesse caso o diretório atual continua sendo a pasta de usuário, o que faz diferença quando o programa lê ou grava arquivos.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Como o computador executa instruções](06-como-o-computador-executa.html)
- [Instalar o Python](02-instalar-python.html#path): o que é o PATH
- Documentação oficial: [usando o interpretador](https://docs.python.org/pt-br/3/tutorial/interpreter.html) e [opções de linha de comando](https://docs.python.org/pt-br/3/using/cmdline.html)

=== modulos/01-introducao/06-como-o-computador-executa.html | Como o computador executa instruções | O que acontece entre o arquivo que você escreve e o resultado na tela: processador, memória, disco e sistema operacional.
## O que é {#o-que-e}

Executar um programa significa que o **processador** (CPU) lê instruções da **memória** e as realiza, uma após a outra. Cada instrução é elementar: copiar um valor, somar dois números, comparar, pular para outro ponto do programa. Tudo o que um computador faz, de vídeos a planilhas, é composto por enormes quantidades dessas operações.

## Por que saber isso {#por-que}

É possível programar em Python sem conhecer hardware. Ainda assim, um modelo mental simples responde perguntas que aparecem logo no início:

- Por que o programa "esquece" tudo quando fecha?
- Por que preciso salvar o arquivo antes de executar?
- Por que ler um arquivo é muito mais lento do que fazer uma conta?

## Os componentes envolvidos {#componentes}

<figure class="diagrama"><svg viewBox="0 0 700 270" role="img" aria-label="Disco, memória RAM e processador, com o caminho dos dados entre eles">
<rect class="d-caixa" x="10" y="30" width="180" height="150" rx="6"/><text class="meio forte" x="100" y="58">Disco (SSD ou HD)</text><text class="meio mono" x="100" y="92">programa.py</text><text class="meio mono" x="100" y="114">fotos, documentos</text><text class="meio peq" x="100" y="160">permanente e lento</text>
<path class="d-seta" d="M190 85H257"/><text class="meio peq" x="223" y="74">carrega</text><path class="d-seta" d="M260 135H193"/><text class="meio peq" x="225" y="155">salva</text>
<rect class="d-aqui" x="260" y="30" width="180" height="150" rx="6"/><text class="meio forte" x="350" y="58">Memória RAM</text><text class="meio mono" x="350" y="92">instruções</text><text class="meio mono" x="350" y="114">nota1 = 7</text><text class="meio peq" x="350" y="160">temporária e rápida</text>
<path class="d-seta" d="M440 85H507"/><text class="meio peq" x="474" y="74">busca</text><path class="d-seta" d="M510 135H443"/><text class="meio peq" x="476" y="155">grava</text>
<rect class="d-azul" x="510" y="30" width="180" height="150" rx="6"/><text class="meio forte" x="600" y="58">Processador (CPU)</text><text class="meio mono" x="600" y="92">somar</text><text class="meio mono" x="600" y="114">comparar</text><text class="meio peq" x="600" y="160">executa instruções</text>
<rect class="d-caixa" x="10" y="212" width="680" height="44" rx="6"/><text class="meio" x="350" y="239">Sistema operacional: organiza o acesso de todos os programas a esses recursos</text>
</svg><figcaption>O programa fica guardado no disco, mas só executa depois de carregado na memória.</figcaption></figure>

| Componente | Papel | Mantém os dados sem energia? |
|---|---|---|
| **Processador (CPU)** | Executa as instruções | Não |
| **Memória RAM** | Guarda o programa em execução e seus dados | Não |
| **Disco (SSD ou HD)** | Guarda arquivos | Sim |
| **Entrada e saída** | Teclado, tela, rede: troca de dados com o mundo externo | Não se aplica |
| **Sistema operacional** | Windows, Linux ou macOS: inicia programas e controla o acesso ao hardware | É, ele próprio, um programa guardado no disco |

:::analogia Comparação: a mesa de trabalho
O disco é o arquivo de aço, com muito espaço e acesso demorado. A memória é a mesa, menor e ao alcance da mão. O processador é a pessoa que trabalha. Ela pega uma pasta do arquivo, abre sobre a mesa e trabalha ali. No fim do expediente a mesa é limpa, e o que não voltou para o arquivo se perde. A comparação só falha na escala: o processador executa bilhões de operações por segundo.
:::

## Como funciona: o ciclo de instrução {#ciclo}

O processador repete continuamente três passos:

1. **Buscar** a próxima instrução na memória.
2. **Decodificar**: identificar que operação ela representa.
3. **Executar**: realizar a operação e, se for o caso, guardar o resultado.

As instruções que o processador entende são números, chamados de **código de máquina**, e variam conforme o modelo. Um processador de celular (arquitetura ARM) e um de PC (arquitetura x86-64) usam conjuntos de instruções diferentes. Os números são representados em **binário**, com apenas dois símbolos, 0 e 1, porque é simples e confiável construir circuitos que distinguem dois estados elétricos.

Você pode ver valores em binário pelo próprio Python, no [modo interativo](05-interpretador-e-terminal.html#repl):

```repl
>>> bin(5)
'0b101'
>>> bin(10)
'0b1010'
>>> ord("A")
65
>>> bin(65)
'0b1000001'
```

`bin` mostra um número em binário (`0b` é só um prefixo que avisa a base). `ord` revela que a letra `A` é representada pelo número 65. Textos, imagens e sons também são números, interpretados segundo convenções.

## Do clique ao resultado {#do-clique-ao-resultado}

Quando você executa `python programa.py`, acontece o seguinte:

1. O terminal pede ao sistema operacional que inicie o programa `python`.
2. O sistema reserva uma área de memória e carrega o interpretador, criando um **processo** (um programa em execução).
3. O interpretador lê o texto de `programa.py` no disco.
4. O texto é verificado e traduzido para instruções internas.
5. Essas instruções são executadas uma a uma. As variáveis vivem na memória do processo.
6. Quando o programa termina, o sistema recupera a memória e as variáveis deixam de existir.

O passo 4 é detalhado em [Linguagens compiladas e interpretadas](08-compiladas-e-interpretadas.html).

## Exemplo básico: a memória é temporária {#exemplo-basico}

```python
contador = 0
contador = contador + 1
print("Este programa já executou", contador, "vez")
```

```saida
Este programa já executou 1 vez
```

Execute quantas vezes quiser: o resultado será sempre `1`. Cada execução cria um processo novo, com memória nova, e `contador` recomeça do zero.

## Exemplo prático: guardando no disco {#exemplo-pratico}

Para o valor sobreviver, é preciso gravá-lo em um arquivo. O código usa recursos do [módulo 6](/modulos/06-strings-datas-arquivos/13-pathlib.html), então leia apenas a ideia geral:

```python
from pathlib import Path

arquivo = Path("contador.txt")

if arquivo.exists():
    contador = int(arquivo.read_text())   # do disco para a memória
else:
    contador = 0

contador = contador + 1                   # alteração na memória
arquivo.write_text(str(contador))         # da memória para o disco

print("Este programa já executou", contador, "vez(es)")
```

```saida
Este programa já executou 1 vez(es)
```

**Análise.** Na segunda execução o arquivo já existe, o valor `1` é lido e o programa mostra `2`. É exatamente o que um editor faz quando você salva: copia o conteúdo da memória para o disco. Toda aplicação que "lembra" de algo, de um jogo a um banco, usa alguma versão dessa ideia.

## Diferenças de velocidade {#velocidade}

Os números exatos dependem do equipamento, mas a ordem de grandeza se mantém:

| Operação | Tempo aproximado |
|---|---|
| Uma operação simples no processador | menos de 1 nanossegundo |
| Ler um valor na memória RAM | cerca de 100 nanossegundos |
| Ler um dado em um SSD | dezenas a centenas de microssegundos |
| Pedir algo a um servidor pela internet | dezenas a centenas de milissegundos |

Um milissegundo equivale a um milhão de nanossegundos. Por isso, programas lentos quase sempre estão esperando o disco ou a rede, e não fazendo contas. Essa constatação será o ponto de partida da programação assíncrona, no módulo 9.

## Erros comuns {#erros-comuns}

- **Executar sem salvar.** O interpretador lê o arquivo do disco. O que está só na memória do editor não existe para ele. Se a mudança "não fez efeito", verifique se salvou.
- **Confundir memória com armazenamento.** "Meu computador tem 512 GB de memória" quase sempre se refere ao disco.
- **Achar que o computador interpreta intenções.** Ele executa o que está escrito, inclusive quando não é o que você quis dizer.

## Boas práticas {#boas-praticas}

- Ative o salvamento automático no editor. Veja [Instalar e configurar o VS Code](03-vscode.html).
- Ao planejar um programa, separe os dados que podem desaparecer dos que precisam ser guardados.

## Exercícios {#exercicios}

:::exercicio basico Onde está o dado?
Diga se cada dado está na memória, no disco ou nos dois:

1. Um texto digitado há dez segundos e ainda não salvo.
2. Uma foto que você não abriu hoje.
3. Uma planilha aberta, salva e sem alterações desde então.

:::solucao
1. Só na memória. Se faltar energia, ele se perde (a não ser que o editor salve cópias automáticas).
2. Só no disco.
3. Nos dois. O disco tem o arquivo e a memória tem a cópia com que o programa trabalha. No instante em que você altera uma célula, as duas versões passam a ser diferentes.
:::
:::

:::exercicio intermediario Explique o comportamento
Uma pessoa altera uma linha do programa no editor, executa pelo terminal e o resultado antigo aparece. Ela executa mais três vezes e nada muda. Qual é a causa mais provável? Como você confirmaria?

:::solucao
A causa mais provável é que o arquivo não foi salvo: o terminal executa a versão do disco. Para confirmar, procure no editor o sinal de alteração pendente (no VS Code, um círculo no lugar do "X" da aba) e salve com <kbd>Ctrl</kbd> + <kbd>S</kbd>.

A segunda hipótese é estar executando *outro* arquivo, com o mesmo nome em outra pasta. Para testar, acrescente um `print("versão nova")` no início. Se a mensagem não aparecer, o arquivo executado não é o que você está editando.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Linguagens compiladas e interpretadas](08-compiladas-e-interpretadas.html): quem traduz o seu código
- [Interpretador, terminal e execução de arquivos](05-interpretador-e-terminal.html): a prática deste capítulo
- Documentação oficial: funções [`bin`](https://docs.python.org/pt-br/3/library/functions.html#bin) e [`ord`](https://docs.python.org/pt-br/3/library/functions.html#ord)

=== modulos/01-introducao/07-algoritmos-e-logica.html | Algoritmos e lógica de programação | Como sair de um problema em português e chegar a uma sequência de passos que qualquer linguagem consegue executar.
## O que é um algoritmo {#o-que-e}

Um **algoritmo** é uma sequência finita de passos bem definidos que resolve um problema ou realiza uma tarefa. Três partes da definição merecem atenção:

- **Finita**: em algum momento termina.
- **Bem definidos**: cada passo tem um único significado.
- **Resolve um problema**: produz o resultado esperado para todas as entradas válidas, e não só para o exemplo que você testou.

O algoritmo existe antes do código. O mesmo algoritmo pode ser escrito em Python, em C# ou em um guardanapo.

## O que é lógica de programação {#logica}

**Lógica de programação** é a forma de raciocinar usada para construir algoritmos: decompor o problema, ordenar os passos, decidir com base em condições e repetir o que for necessário. Não é talento. É uma habilidade que se desenvolve com prática, como a escrita.

Três estruturas são suficientes para expressar qualquer algoritmo:

<figure class="diagrama"><svg viewBox="0 0 700 330" role="img" aria-label="As três estruturas básicas: sequência, decisão e repetição">
<text class="meio forte" x="100" y="22">Sequência</text><text class="meio forte" x="345" y="22">Decisão</text><text class="meio forte" x="595" y="22">Repetição</text>
<rect class="d-caixa" x="40" y="45" width="120" height="44" rx="6"/><text class="meio" x="100" y="72">passo 1</text><path class="d-seta" d="M100 89V127"/>
<rect class="d-caixa" x="40" y="130" width="120" height="44" rx="6"/><text class="meio" x="100" y="157">passo 2</text><path class="d-seta" d="M100 174V212"/>
<rect class="d-caixa" x="40" y="215" width="120" height="44" rx="6"/><text class="meio" x="100" y="242">passo 3</text>
<path class="d-azul" d="M345 40L415 85L345 130L275 85Z"/><text class="meio" x="345" y="90">condição?</text>
<path class="d-seta" d="M275 85H245V167"/><text class="peq" x="222" y="78">sim</text><path class="d-seta" d="M415 85H445V167"/><text class="peq" x="447" y="78">não</text>
<rect class="d-caixa" x="195" y="170" width="100" height="44" rx="6"/><text class="meio" x="245" y="197">passo A</text><rect class="d-caixa" x="395" y="170" width="100" height="44" rx="6"/><text class="meio" x="445" y="197">passo B</text>
<path class="d-linha" d="M245 214V255H445V214"/><path class="d-seta" d="M345 255V292"/>
<path class="d-azul" d="M595 40L665 85L595 130L525 85Z"/><text class="meio" x="595" y="90">continua?</text>
<path class="d-seta" d="M595 130V167"/><text class="peq" x="602" y="153">sim</text><rect class="d-caixa" x="545" y="170" width="100" height="44" rx="6"/><text class="meio" x="595" y="197">passo</text>
<path class="d-seta" d="M545 192H512V85H523"/><path class="d-seta" d="M665 85H685V292"/><text class="peq" x="655" y="70">não</text>
</svg><figcaption>Sequência, decisão e repetição. Programas grandes são combinações e encaixes dessas três formas.</figcaption></figure>

## Por que pensar antes de escrever código {#por-que}

Quando se tenta resolver o problema e lembrar da sintaxe ao mesmo tempo, as duas tarefas competem pela atenção. Separá-las torna cada uma mais simples: primeiro decida *o que* fazer, depois traduza.

## Como representar um algoritmo {#representacoes}

### Descrição em português {#descricao}

Problema: descobrir o maior entre três números.

1. Receber os três números.
2. Considerar que o primeiro é o maior.
3. Se o segundo for maior que o maior atual, ele passa a ser o maior.
4. Se o terceiro for maior que o maior atual, ele passa a ser o maior.
5. Informar o maior.

### Pseudocódigo {#pseudocodigo}

O **pseudocódigo** tem a organização de um programa, sem se prender à sintaxe de uma linguagem:

```texto
leia a, b, c
maior = a
se b > maior então maior = b
se c > maior então maior = c
escreva maior
```

### Fluxograma {#fluxograma}

O **fluxograma** mostra visualmente os caminhos possíveis. Losangos são decisões, retângulos são ações e formas arredondadas marcam o início e o fim.

<figure class="diagrama"><svg viewBox="0 0 700 500" role="img" aria-label="Fluxograma para encontrar o maior entre três números">
<rect class="d-verde" x="270" y="8" width="160" height="38" rx="19"/><text class="meio" x="350" y="32">Início</text><path class="d-seta" d="M350 46V71"/>
<rect class="d-caixa" x="250" y="74" width="200" height="46" rx="4"/><text class="meio" x="350" y="102">ler a, b, c; maior = a</text><path class="d-seta" d="M350 120V145"/>
<path class="d-azul" d="M350 148L460 193L350 238L240 193Z"/><text class="meio mono" x="350" y="198">b &gt; maior?</text>
<path class="d-seta" d="M460 193H527"/><text class="peq" x="478" y="185">sim</text><rect class="d-caixa" x="530" y="170" width="130" height="46" rx="4"/><text class="meio mono" x="595" y="198">maior = b</text>
<path class="d-seta" d="M350 238V287"/><text class="peq" x="358" y="258">não</text><path class="d-seta" d="M595 216V270H354"/>
<path class="d-azul" d="M350 290L460 335L350 380L240 335Z"/><text class="meio mono" x="350" y="340">c &gt; maior?</text>
<path class="d-seta" d="M460 335H527"/><text class="peq" x="478" y="327">sim</text><rect class="d-caixa" x="530" y="312" width="130" height="46" rx="4"/><text class="meio mono" x="595" y="340">maior = c</text>
<path class="d-seta" d="M350 380V427"/><text class="peq" x="358" y="399">não</text><path class="d-seta" d="M595 358V411H354"/>
<rect class="d-verde" x="250" y="430" width="200" height="46" rx="23"/><text class="meio" x="350" y="458">mostrar maior; fim</text>
</svg><figcaption>Os dois caminhos de cada decisão voltam a se encontrar. A segunda pergunta é sempre feita, qualquer que seja a resposta da primeira.</figcaption></figure>

### Código {#codigo}

```python
a = 12
b = 30
c = 21

maior = a
if b > maior:
    maior = b
if c > maior:
    maior = c

print("O maior é", maior)
```

```saida
O maior é 30
```

A tradução é quase linha a linha. Essa é a recompensa por ter pensado antes.

## Um método para resolver problemas {#metodo}

1. **Entender.** Escreva o que entra, o que sai e as regras. Se não consegue explicar o problema, ainda não pode resolvê-lo.
2. **Fazer à mão.** Resolva um exemplo pequeno no papel e observe os passos que *você* seguiu.
3. **Generalizar.** Troque os valores do exemplo por nomes.
4. **Procurar os casos especiais.** Valores iguais, zero, negativos, vazios, limites.
5. **Traduzir** para código, uma parte de cada vez.
6. **Testar** com o exemplo feito à mão e com os casos especiais.

## Exemplo prático: cálculo de frete {#exemplo-pratico}

**Pedido do cliente:** "O frete custa R$ 15 até 5 kg. Acima disso, cobramos R$ 2 por quilo que passar. Compras a partir de R$ 300 têm frete grátis."

**Entender.** Entradas: peso e valor da compra. Saída: valor do frete.

**Fazer à mão.** Compra de R$ 100 com 8 kg: passaram 3 kg, então 15 + 3 × 2 = R$ 21.

**Ordenar as regras.** O frete grátis vale para qualquer peso, então deve ser verificado primeiro.

**Traduzir.**

```python
peso = 8
valor_compra = 100

if valor_compra >= 300:
    frete = 0
elif peso <= 5:
    frete = 15
else:
    excedente = peso - 5
    frete = 15 + excedente * 2

print("Frete: R$", frete)
```

```saida
Frete: R$ 21
```

**Testar os limites.** Escolha valores nas fronteiras das regras, porque é nelas que os erros se escondem:

| Peso | Compra | Frete esperado | O que verifica |
|---|---|---|---|
| 5 | 100 | 15 | limite exato do peso |
| 6 | 100 | 17 | primeiro quilo excedente |
| 50 | 300 | 0 | limite exato da compra, com peso alto |
| 50 | 299 | 105 | logo abaixo do limite |

## Teste de mesa {#teste-de-mesa}

O **teste de mesa** consiste em executar o algoritmo no papel, anotando o valor de cada variável a cada passo. É a técnica mais barata para encontrar erros de lógica. O painel abaixo faz isso para você, mas vale a pena preencher a tabela à mão antes de conferir.

:::rastreador

```python
a = 12
b = 30
c = 21
maior = a
if b > maior:
    maior = b
if c > maior:
    maior = c
print("O maior é", maior)
```

```passos
a recebe 12.
b recebe 30.
c recebe 21.
Suposição inicial: o maior é o valor de a.
30 > 12 é verdadeiro, então a linha recuada será executada.
maior passa a ser 30.
21 > 30 é falso, então a linha 8 é pulada.
O resultado é exibido.
```

:::

## Mais de uma solução {#alternativas}

O mesmo problema pode ser resolvido de outras formas:

```python
a, b, c = 12, 30, 21

# Alternativa 1: comparar todos com todos
if a >= b and a >= c:
    print(a)
elif b >= c:
    print(b)
else:
    print(c)

# Alternativa 2: usar uma função pronta do Python
print(max(a, b, c))
```

```saida
30
30
```

| Solução | Vantagem | Limitação |
|---|---|---|
| Atualizar `maior` | Funciona para qualquer quantidade de valores, com uma repetição | Exige acompanhar uma variável que muda |
| Comparar todos com todos | Deixa as condições explícitas | Fica inviável com muitos valores |
| `max` | Curta, clara e testada | Esconde o raciocínio de quem ainda está aprendendo |

Em um projeto real, use `max`. Enquanto estuda, implemente ao menos uma vez à mão, porque problemas que não têm função pronta exigem o mesmo raciocínio.

## Erros comuns {#erros-comuns}

- **Começar pelo código.** Quando travar, volte ao papel. A dificuldade costuma estar no problema, e não na linguagem.
- **Testar só o caso feliz.** Um exemplo que funciona não prova que o algoritmo está certo.
- **Trocar a ordem das regras.** No frete, verificar o peso antes do valor da compra cobraria de quem tem direito à gratuidade.
- **Esquecer a condição de parada.** Uma repetição que nunca termina deixa de ser um algoritmo.

## Boas práticas {#boas-praticas}

- Escreva os casos de teste antes de programar.
- Comece por uma versão simples que funciona e melhore depois.
- Dê aos valores nomes que expliquem o que são: `excedente` é melhor que `x`.

## Exercícios {#exercicios}

:::exercicio basico Ordene os passos
Coloque em ordem os passos para calcular quanto cada pessoa paga em uma conta com 10% de serviço: (a) dividir o total pelo número de pessoas; (b) ler o valor da conta e o número de pessoas; (c) mostrar o valor por pessoa; (d) somar 10% ao valor da conta.

:::solucao
A ordem é **b, d, a, c**. Também é possível calcular os 10% depois de dividir (b, a, d, c), pois o resultado matemático é o mesmo. Já ler os dados depois de calcular não faz sentido: um passo só pode usar valores que já existem.
:::
:::

:::exercicio intermediario Classificação por idade
Escreva um algoritmo em português ou pseudocódigo que receba uma idade e informe "criança" (até 11), "adolescente" (de 12 a 17) ou "adulto" (18 ou mais). Depois, liste as idades que você usaria para testar.

:::solucao
```texto
leia idade
se idade <= 11 então escreva "criança"
senão, se idade <= 17 então escreva "adolescente"
senão escreva "adulto"
```

A segunda condição não precisa verificar `idade >= 12`. Se chegou até ali, a primeira condição foi falsa, então a idade já é 12 ou mais.

Testes úteis: 0, 11, 12, 17 e 18, que são os limites de cada faixa. Uma idade negativa também merece uma decisão: o algoritmo acima responderia "criança" para -5.
:::
:::

:::exercicio desafiador Troco com o mínimo de cédulas
Um caixa tem cédulas de 100, 50, 20, 10, 5 e 2 e moedas de 1. Descreva um algoritmo que receba um troco inteiro e informe quantas unidades de cada valor entregar, usando a menor quantidade possível. Faça à mão para R$ 188.

:::solucao
Ideia: comece pelo maior valor, entregue quantas unidades couberem e continue com o que restou.

```texto
leia troco
para cada valor em 100, 50, 20, 10, 5, 2, 1:
    quantidade = quantas vezes valor cabe em troco
    se quantidade > 0 então escreva quantidade, valor
    troco = o que sobrou
```

Para 188: uma de 100 (restam 88), uma de 50 (restam 38), uma de 20 (restam 18), uma de 10 (restam 8), uma de 5 (restam 3), uma de 2 (resta 1) e uma moeda de 1. São sete unidades.

Em Python, com `//` (divisão inteira) e `%` (resto), estudados no módulo 2:

```python
troco = 188
for valor in [100, 50, 20, 10, 5, 2, 1]:
    quantidade = troco // valor
    if quantidade > 0:
        print(quantidade, "x R$", valor)
    troco = troco % valor
```

```saida
1 x R$ 100
1 x R$ 50
1 x R$ 20
1 x R$ 10
1 x R$ 5
1 x R$ 2
1 x R$ 1
```

Esse tipo de estratégia se chama **algoritmo guloso**: a cada passo, faz a melhor escolha imediata. Ela funciona com esses valores, mas não com quaisquer valores. Se as cédulas fossem 4, 3 e 1, para um troco de 6 o guloso entregaria 4 + 1 + 1 (três unidades), quando 3 + 3 resolve com duas.
:::
:::

## Conteúdos relacionados {#relacionados}

- [O que é programação](01-o-que-e-programacao.html)
- [Estrutura de um programa e indentação](10-estrutura-e-indentacao.html): como a decisão e a repetição são escritas em Python
- Documentação oficial: [`max`](https://docs.python.org/pt-br/3/library/functions.html#max)

=== modulos/01-introducao/08-compiladas-e-interpretadas.html | Linguagens compiladas e interpretadas | Como o texto que você escreve vira algo executável, e por que dizer apenas que "Python é interpretado" conta metade da história.
## O problema: o processador não lê Python {#problema}

O processador só executa código de máquina. O código-fonte é texto. Alguma coisa precisa transformar um no outro, e há duas estratégias básicas para isso.

## Compilação {#compilacao}

Um **compilador** traduz o programa inteiro *antes* da execução e gera um arquivo executável. Depois disso, o compilador não é mais necessário. C, C++, Rust e Go costumam funcionar assim.

## Interpretação {#interpretacao}

Um **interpretador** é um programa que lê o código e realiza as ações correspondentes *durante* a execução. Ele precisa estar presente toda vez que o programa roda.

<figure class="diagrama"><svg viewBox="0 0 700 300" role="img" aria-label="Comparação entre compilação antecipada, interpretação e o modelo do CPython">
<text class="forte" x="10" y="22">Compilação antecipada (por exemplo, C)</text>
<rect class="d-caixa" x="10" y="34" width="130" height="44" rx="6"/><text class="meio" x="75" y="61">código-fonte</text><path class="d-seta" d="M140 56H187"/><rect class="d-azul" x="190" y="34" width="120" height="44" rx="6"/><text class="meio" x="250" y="61">compilador</text><path class="d-seta" d="M310 56H357"/><rect class="d-caixa" x="360" y="34" width="150" height="44" rx="6"/><text class="meio" x="435" y="61">código de máquina</text><path class="d-seta" d="M510 56H557"/><rect class="d-verde" x="560" y="34" width="130" height="44" rx="6"/><text class="meio" x="625" y="61">processador</text>
<text class="forte" x="10" y="122">Interpretação pura</text>
<rect class="d-caixa" x="10" y="134" width="130" height="44" rx="6"/><text class="meio" x="75" y="161">código-fonte</text><path class="d-seta" d="M140 156H187"/><rect class="d-azul" x="190" y="134" width="320" height="44" rx="6"/><text class="meio" x="350" y="161">interpretador lê e age, trecho a trecho</text><path class="d-seta" d="M510 156H557"/><rect class="d-verde" x="560" y="134" width="130" height="44" rx="6"/><text class="meio" x="625" y="161">processador</text>
<text class="forte" x="10" y="222">Python (CPython)</text>
<rect class="d-caixa" x="10" y="234" width="130" height="44" rx="6"/><text class="meio" x="75" y="261">programa.py</text><path class="d-seta" d="M140 256H187"/><rect class="d-azul" x="190" y="234" width="120" height="44" rx="6"/><text class="meio" x="250" y="261">compilador</text><path class="d-seta" d="M310 256H337"/><rect class="d-aqui" x="340" y="234" width="80" height="44" rx="6"/><text class="meio" x="380" y="261">bytecode</text><path class="d-seta" d="M420 256H447"/><rect class="d-azul" x="450" y="234" width="80" height="44" rx="6"/><text class="meio" x="490" y="254">máquina</text><text class="meio" x="490" y="270">virtual</text><path class="d-seta" d="M530 256H557"/><rect class="d-verde" x="560" y="234" width="130" height="44" rx="6"/><text class="meio" x="625" y="261">processador</text>
</svg><figcaption>O CPython combina as duas estratégias: compila para uma forma intermediária e interpreta essa forma.</figcaption></figure>

:::analogia Comparação: tradutor e intérprete
Compilar é traduzir um livro: dá trabalho uma vez, e depois qualquer pessoa lê sem o tradutor. Interpretar é ter um intérprete ao seu lado durante a conversa: começa na hora, mas ele precisa estar presente sempre.
:::

## Como o Python funciona {#como-funciona}

O interpretador que se baixa em python.org chama-se **CPython**. Ele trabalha em duas etapas:

1. **Compila** o arquivo inteiro para **bytecode**, um conjunto de instruções simples que não pertence a nenhum processador real.
2. **Executa** o bytecode em sua **máquina virtual**, um programa que percorre essas instruções e realiza cada uma.

Isso explica um comportamento importante. Se houver um erro de sintaxe em qualquer ponto do arquivo, *nada* é executado, nem as linhas corretas anteriores, porque a falha acontece na etapa 1:

```python arquivo="programa.py" erro="SyntaxError"
print("Primeira linha")
print("Segunda linha"
```

```saida
  File "C:\estudos\programa.py", line 2
    print("Segunda linha"
         ^
SyntaxError: '(' was never closed
```

A mensagem "Primeira linha" não aparece. Já um erro que só se manifesta ao executar, como uma divisão por zero, permite que as linhas anteriores rodem. Veja [Erros de sintaxe e erros de execução](12-erros.html).

### Vendo o bytecode {#bytecode}

:::nota Opcional na primeira leitura
Esta parte satisfaz a curiosidade e não é pré-requisito de nenhum capítulo. Se preferir, siga direto para a [comparação](#comparacao).
:::

O módulo `dis` mostra as instruções geradas:

```python
import dis

codigo = compile("total = preco * 3", "exemplo", "exec")
dis.dis(codigo)
```

```saida
  0           RESUME                   0

  1           LOAD_NAME                0 (preco)
              LOAD_SMALL_INT           3
              BINARY_OP                5 (*)
              STORE_NAME               1 (total)
              LOAD_COMMON_CONSTANT     7 (None)
              RETURN_VALUE
```

**Análise.** Leia de cima para baixo: carregue o valor de `preco`, carregue o número 3, multiplique, guarde o resultado em `total`. Uma única linha de Python virou várias instruções menores. As duas últimas encerram o trecho. Os nomes exatos são detalhes internos e mudam entre versões do Python, portanto não precisam ser decorados.

### A pasta `__pycache__` {#pycache}

Quando um arquivo Python é *importado* por outro, o bytecode é guardado em uma pasta `__pycache__`, em arquivos `.pyc`. Na próxima execução, se o arquivo original não mudou, a compilação é dispensada. Você pode apagar essa pasta sem medo, pois ela é recriada. Não a inclua no Git.

## Comparação {#comparacao}

| Aspecto | Compilação antecipada | Python (CPython) |
|---|---|---|
| Para executar em outra máquina | Basta o executável, compatível com aquele sistema | É preciso ter o Python instalado |
| Mesmo código em vários sistemas | Costuma exigir compilar para cada um | Em geral, o mesmo `.py` funciona |
| Ciclo de desenvolvimento | Alterar, compilar, executar | Alterar, executar |
| Velocidade em cálculo intenso | Normalmente maior | Normalmente menor |
| Erros de tipo | Muitos aparecem na compilação | Aparecem ao executar a linha, ou antes, com ferramentas de análise |

Compilado ou interpretado é uma característica da **implementação**, e não da linguagem. O **PyPy**, por exemplo, é outra implementação de Python, que compila para código de máquina durante a execução (técnica chamada **JIT**, *just-in-time*). C# e Java também usam uma forma intermediária combinada com JIT.

## Isso torna o Python lento? {#desempenho}

Para cálculo puro, sim, em comparação com C ou Rust. Na prática, três fatores reduzem o problema:

- Muitos programas passam a maior parte do tempo esperando rede, disco ou banco de dados, e ali a linguagem pouco influencia.
- Bibliotecas como NumPy fazem o trabalho pesado em código compilado e são apenas *comandadas* pelo Python.
- O tempo de desenvolvimento também custa, e costuma ser menor em Python.

O capítulo de performance, no módulo 9, mostra como medir antes de concluir que algo é lento.

## Exemplo prático {#exemplo-pratico}

Imagine que você precise entregar um programa a um cliente. A diferença entre os modelos deixa de ser teórica:

| Situação | Consequência com Python |
|---|---|
| Script interno, equipe técnica | Cada pessoa instala o Python e executa o `.py` |
| Aplicação web | Só o servidor precisa do Python, e o cliente usa o navegador |
| Programa de desktop para leigos | Usa-se uma ferramenta que empacota o programa com o interpretador, como o PyInstaller |

## Erros comuns {#erros-comuns}

- **"Python executa linha por linha, então o erro da linha 50 só aparece quando chegar lá."** Vale para erros de execução. Erros de sintaxe aparecem antes de tudo.
- **"O arquivo `.pyc` protege meu código."** Bytecode pode ser convertido de volta para algo legível. Não guarde segredos nele.
- **"Linguagem interpretada é inferior."** São escolhas com vantagens e custos diferentes.

## Boas práticas {#boas-praticas}

- Escolha a linguagem pelo problema, pela equipe e pelas bibliotecas disponíveis, e não pelo rótulo.
- Não otimize por suposição. Meça primeiro.

## Exercícios {#exercicios}

:::exercicio basico O que será exibido?
Sem executar, diga o que cada programa mostra antes do erro.

```python erro="ZeroDivisionError"
print("A")
print(10 / 0)
print("B")
```

```python erro="SyntaxError"
print("A")
print("B"
print("C")
```

:::solucao
O **primeiro** mostra `A` e depois `ZeroDivisionError`. A sintaxe está correta, então o programa começa a executar e só falha na linha 2. O `B` nunca aparece.

O **segundo** não mostra nada além do `SyntaxError`. Falta fechar um parêntese, o arquivo não pode ser compilado e nenhuma linha executa.
:::
:::

:::exercicio intermediario Explique com suas palavras
Um colega afirma: "Python não tem compilador". Em até quatro frases, corrija a afirmação.

:::solucao
Uma resposta possível: o CPython tem um compilador, que traduz o código-fonte para bytecode sempre que um programa é executado. O que ele não faz, por padrão, é gerar um executável em código de máquina antes da execução. O bytecode é interpretado pela máquina virtual do Python. Por isso é mais preciso dizer que o Python compila para bytecode e interpreta o bytecode.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Como o computador executa instruções](06-como-o-computador-executa.html)
- [Erros de sintaxe e erros de execução](12-erros.html)
- Documentação oficial: [módulo `dis`](https://docs.python.org/pt-br/3/library/dis.html) e o verbete [bytecode](https://docs.python.org/pt-br/3/glossary.html#term-bytecode)

=== modulos/01-introducao/09-o-que-e-python.html | O que é Python | Origem, características e usos da linguagem, com seus pontos fortes e também com o que ela não faz bem.
## O que é {#o-que-e}

**Python** é uma linguagem de programação de alto nível, de propósito geral, com sintaxe voltada à legibilidade. Vale entender cada termo:

- **Alto nível**: você trabalha com conceitos como textos e listas, sem administrar endereços de memória.
- **Propósito geral**: não foi criada para um único tipo de aplicação.
- **Legibilidade**: a linguagem favorece código que outra pessoa entende.

Python também é o nome do programa que executa essa linguagem. É software livre, gratuito inclusive para uso comercial, e seu desenvolvimento é apoiado pela Python Software Foundation.

## História {#historia}

| Ano | Acontecimento |
|---|---|
| 1989 | Guido van Rossum começa o projeto no CWI, instituto de pesquisa em Amsterdã |
| 1991 | Primeira versão pública, a 0.9.0 |
| 2000 | Python 2.0, com list comprehensions e coletor de lixo para ciclos |
| 2008 | Python 3.0, que corrige decisões antigas e quebra a compatibilidade com o Python 2 |
| 2020 | Fim do suporte ao Python 2 |
| Desde 2019 | Uma nova versão 3.x por ano, normalmente em outubro |

O nome vem do grupo de humor britânico *Monty Python*, não da serpente, embora o logotipo tenha adotado as cobras.

:::atencao Python 2 e Python 3
Materiais antigos podem usar Python 2. O sinal mais visível é `print "texto"`, sem parênteses. Esse código não funciona no Python 3. Ao encontrá-lo, procure uma fonte atualizada.
:::

### Como ler um número de versão {#versoes}

Em **3.15.2**, o 3 é a versão principal, o 15 traz novos recursos a cada ano e o 2 indica correções. Cada versão anual recebe atualizações por cerca de cinco anos. Para estudar, use a versão estável mais recente. Em uma empresa, use a versão definida pelo projeto.

## Características {#caracteristicas}

### Sintaxe enxuta {#sintaxe-enxuta}

O recuo das linhas define a estrutura, sem chaves nem ponto e vírgula. Compare o mesmo trecho em C# e em Python:

```texto
// C#
if (idade >= 18)
{
    Console.WriteLine("Maior de idade");
}
```

```python
idade = 20
if idade >= 18:
    print("Maior de idade")
```

```saida
Maior de idade
```

### Tipagem dinâmica e forte {#tipagem}

**Dinâmica**: o tipo pertence ao valor, e você não o declara ao criar a variável. **Forte**: a linguagem não mistura tipos incompatíveis em silêncio.

```repl
>>> x = 10
>>> type(x)
<class 'int'>
>>> x = "dez"
>>> type(x)
<class 'str'>
>>> "10" + 5
Traceback (most recent call last):
  ...
TypeError: can only concatenate str (not "int") to str
```

O mesmo nome `x` se referiu a um número e depois a um texto, o que ilustra a tipagem dinâmica. Já a soma de texto com número foi recusada, por causa da tipagem forte. Outras linguagens converteriam por conta própria e produziriam `"105"`, um erro difícil de perceber.

### Biblioteca padrão ampla {#biblioteca-padrao}

Uma instalação comum já inclui módulos para datas, arquivos, bancos SQLite, JSON, e-mail, testes e muito mais. Sem instalar nada:

```python
import calendar
import statistics

notas = [7.5, 8.0, 6.5, 9.0]
print("Média:", statistics.mean(notas))
print("Mediana:", statistics.median(notas))
print("2028 é bissexto?", calendar.isleap(2028))
```

```saida
Média: 7.75
Mediana: 7.75
2028 é bissexto? True
```

### Ecossistema {#ecossistema}

Além da biblioteca padrão, o repositório [PyPI](https://pypi.org/) reúne centenas de milhares de pacotes feitos pela comunidade. Você aprenderá a instalá-los com segurança no [módulo 8](/modulos/08-modulos-pacotes/09-pip-pypi.html).

### Vários estilos {#paradigmas}

Python aceita programação procedural (sequência de passos e funções), orientada a objetos ([módulo 5](/modulos/05-poo/01-o-que-e-poo.html)) e elementos de programação funcional (módulo 9). Projetos reais costumam misturar os três.

## Onde é utilizado {#mercado}

| Área | O que se faz | Bibliotecas comuns |
|---|---|---|
| Desenvolvimento web | Sites, APIs e sistemas internos | Django, Flask, FastAPI |
| Automação | Planilhas, relatórios e tarefas repetitivas | openpyxl, Playwright |
| Análise de dados | Limpeza, estatística e gráficos | pandas, Matplotlib |
| Inteligência artificial | Treino e uso de modelos | scikit-learn, PyTorch |
| Ciência e engenharia | Simulação e cálculo numérico | NumPy, SciPy |
| Infraestrutura | Administração de servidores e nuvem | Ansible, boto3 |
| Testes de software | Testes automatizados de sistemas | pytest, Selenium |

Esta documentação prepara para o desenvolvimento de aplicações: sistemas, APIs e automações. Essa base é também o pré-requisito das outras áreas.

### Quando outra linguagem é mais indicada {#limites}

- **Interface de sites no navegador**: JavaScript ou TypeScript.
- **Aplicativos nativos de celular**: Kotlin para Android, Swift para iOS.
- **Jogos de grande porte**: C++ e C#.
- **Sistemas embarcados com pouquíssima memória e tempo crítico**: C ou Rust.

Conhecer os limites de uma ferramenta faz parte de saber usá-la.

## Exemplo prático {#exemplo-pratico}

Um exemplo do tipo de automação que torna o Python popular. A partir dos registros de vendas, o programa calcula o total por vendedor e destaca o melhor:

```python
vendas = [
    ("Ana", 1200.0),
    ("Bruno", 850.0),
    ("Ana", 430.0),
    ("Carla", 1990.0),
    ("Bruno", 700.0),
]

totais = {}                          # vai guardar o total de cada nome
for vendedor, valor in vendas:
    totais[vendedor] = totais.get(vendedor, 0) + valor

for vendedor in sorted(totais):
    print(f"{vendedor:<8} R$ {totais[vendedor]:>8.2f}")

melhor = max(totais, key=totais.get)
print("Destaque:", melhor)
```

```saida
Ana      R$  1630.00
Bruno    R$  1550.00
Carla    R$  1990.00
Destaque: Carla
```

**Análise.** O programa percorre as vendas, acumula os valores por nome, ordena e formata em colunas. Os dados poderiam vir de uma planilha com milhares de linhas sem que a lógica mudasse. Você entenderá cada linha até o fim do módulo 4.

## O Zen do Python {#zen}

A comunidade mantém uma lista de princípios de projeto, escrita por Tim Peters e registrada na [PEP 20](https://peps.python.org/pep-0020/). Para lê-la, digite `import this` no interpretador. As ideias centrais, em resumo: prefira o explícito ao implícito, o simples ao complexo, e lembre-se de que legibilidade conta. Elas ajudam a decidir entre duas soluções que funcionam.

## Erros comuns {#erros-comuns}

- **Aprender muitas linguagens ao mesmo tempo.** Aprofunde uma. Os conceitos se transferem para as próximas.
- **Pular para inteligência artificial ou frameworks web na primeira semana.** Sem a base, qualquer erro vira um beco sem saída.
- **Estudar por material de Python 2.** O `print` sem parênteses é só a diferença mais visível. Divisões e textos também se comportam de outro modo, e os exemplos falham sem que você saiba o motivo.

## Exercícios {#exercicios}

:::exercicio basico Dinâmica e forte
Explique por que `idade = "20"` seguido de `idade + 1` causa um erro, e diga qual das duas características, dinâmica ou forte, é a responsável.

:::solucao
As aspas fazem de `"20"` um texto. Somar texto com número não tem significado definido em Python, e a linguagem se recusa a adivinhar: isso é a **tipagem forte**. A tipagem dinâmica é o que permitiu escrever `idade = "20"` sem declarar um tipo. A correção é converter o texto: `int(idade) + 1` resulta em `21`.
:::
:::

:::exercicio intermediario Escolha da ferramenta
Para cada projeto, diga se Python é uma boa escolha principal e justifique: (1) ler 500 planilhas e gerar um resumo; (2) animações dentro de uma página web; (3) uma API para um aplicativo de entregas.

:::solucao
1. **Sim.** Automação com arquivos é um ponto forte, com bibliotecas maduras e código curto.
2. **Não.** O navegador executa JavaScript. O Python poderia fornecer os dados à página, mas não a animação.
3. **Sim.** Frameworks como FastAPI atendem bem, e o gargalo costuma ser o banco de dados e a rede. O aplicativo de celular em si seria feito com outra tecnologia.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Linguagens compiladas e interpretadas](08-compiladas-e-interpretadas.html)
- [Estrutura de um programa e indentação](10-estrutura-e-indentacao.html)
- Documentação oficial: [perguntas frequentes sobre o Python](https://docs.python.org/pt-br/3/faq/general.html)

=== modulos/01-introducao/10-estrutura-e-indentacao.html | Estrutura de um programa e indentação | Como um arquivo Python é organizado e por que os espaços no início da linha fazem parte da linguagem.
## A ordem de execução {#ordem}

Um programa Python é executado **de cima para baixo**, uma instrução de cada vez. Normalmente cada linha contém uma instrução, sem ponto e vírgula no final.

A consequência imediata: um nome só pode ser usado depois de ter sido criado.

```python erro="NameError"
print(cidade)
cidade = "Natal"
```

```saida
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 1, in <module>
    print(cidade)
          ^^^^^^
NameError: name 'cidade' is not defined
```

## O que é indentação {#o-que-e}

**Indentação** é o recuo no início da linha. Em muitas linguagens ela só deixa o código bonito. Em Python ela tem significado: linhas com o mesmo recuo formam um **bloco**, e o bloco pertence à linha anterior terminada em dois-pontos.

## Por que existe {#por-que}

Toda linguagem precisa de um jeito de dizer "estas linhas pertencem a esta condição". Muitas usam chaves `{ }`, e os programadores acrescentam o recuo para facilitar a leitura. Surgem então duas informações sobre a mesma coisa, que podem se contradizer. Python usa só o recuo: o que você vê é o que o programa faz.

## Sintaxe {#sintaxe}

```texto
instrução que abre um bloco:
    linha dentro do bloco
    outra linha dentro do bloco
linha fora do bloco
```

São duas regras:

1. A linha que abre o bloco termina em **dois-pontos** (`:`).
2. As linhas do bloco têm **o mesmo recuo**, maior que o da linha que o abriu. O padrão é de **4 espaços** por nível.

`if`, `else`, `for`, `while`, `def` e `class` são exemplos de palavras que abrem blocos. Você as estudará nos próximos módulos.

## Exemplo básico {#exemplo-basico}

```python
temperatura = 38.5

if temperatura > 37.8:
    print("Temperatura elevada")
    print("Procure orientação médica")
print("Medição registrada")
```

```saida
Temperatura elevada
Procure orientação médica
Medição registrada
```

Mude `temperatura` para `36.5` e só a última mensagem aparece. As duas linhas recuadas dependem da condição. A última não.

<figure class="diagrama"><svg viewBox="0 0 700 195" role="img" aria-label="Níveis de recuo: o bloco do if tem um nível a mais e a última linha volta ao nível zero">
<path class="d-guia" d="M26 15V182"/>
<rect class="d-aqui" x="70" y="78" width="370" height="66" rx="4"/>
<text class="mono" x="34" y="30">temperatura = 38.5</text><text class="mono" x="34" y="66">if temperatura &gt; 37.8:</text><text class="mono" x="82" y="102">print("Temperatura elevada")</text><text class="mono" x="82" y="132">print("Procure orientação médica")</text><text class="mono" x="34" y="172">print("Medição registrada")</text>
<path class="d-linha" d="M440 111H470"/><text x="478" y="107">bloco do if (nível 1)</text><text class="peq" x="478" y="126">só se a condição for verdadeira</text>
<path class="d-linha" d="M270 167H470"/><text class="peq" x="478" y="172">fora do bloco (nível 0): sempre</text>
</svg><figcaption>Quando o recuo volta ao nível anterior, o bloco terminou. Não existe um comando "fim".</figcaption></figure>

## Mudar o recuo muda o programa {#recuo-muda}

Os dois programas abaixo têm as mesmas palavras, na mesma ordem. Só o recuo da última linha é diferente.

```python
for item in ["caderno", "caneta", "lápis"]:
    print("Embalando", item)
    print("Pedido pronto")
```

```saida
Embalando caderno
Pedido pronto
Embalando caneta
Pedido pronto
Embalando lápis
Pedido pronto
```

```python
for item in ["caderno", "caneta", "lápis"]:
    print("Embalando", item)
print("Pedido pronto")
```

```saida
Embalando caderno
Embalando caneta
Embalando lápis
Pedido pronto
```

O primeiro não gera erro nenhum, mas avisa que o pedido está pronto três vezes. É um **erro de lógica**, e o Python não tem como saber que a intenção era outra.

## Blocos dentro de blocos {#aninhados}

Cada nível acrescenta 4 espaços:

:::rastreador

```python
saldo = 80
for compra in [50, 40]:
    if compra <= saldo:
        saldo = saldo - compra
        print("Aprovada:", compra)
    else:
        print("Recusada:", compra)
print("Saldo final:", saldo)
```

```passos
saldo começa com 80.
Primeira volta: compra vale 50.
50 <= 80 é verdadeiro. O bloco do if será executado.
Nível 2 de recuo: o saldo cai para 30.
A compra é aprovada. O else é ignorado.
De volta ao for: compra passa a valer 40.
40 <= 30 é falso. O bloco do if é pulado.
Executa o bloco do else: a compra é recusada e o saldo não muda.
Acabaram as compras, então a repetição termina.
Nível 0 de recuo: executa uma única vez, no final.
```

:::

## Linhas longas {#linhas-longas}

A recomendação da PEP 8 é de até 79 caracteres por linha (muitos projetos adotam 88). Dentro de parênteses, colchetes ou chaves, você pode quebrar a linha livremente:

```python
preco_produto = 100
frete = 20
imposto = 15
desconto = 10

total = (
    preco_produto
    + frete
    + imposto
    - desconto
)
print(total)
```

```saida
125
```

Essas quebras não criam um bloco, pois os parênteses mostram que a instrução ainda não acabou.

## Organização de um arquivo {#organizacao}

Por convenção, um programa segue esta ordem:

```python arquivo="pintura.py"
"""Calcula quantas latas de tinta comprar."""           # 1. descrição

import math                                            # 2. importações

METROS_POR_LATA = 40                                   # 3. constantes


def calcular_latas(area):                              # 4. funções
    return math.ceil(area / METROS_POR_LATA)


parede = 130                                           # 5. programa principal
print("Latas necessárias:", calcular_latas(parede))
```

```saida
Latas necessárias: 4
```

**Análise.** Não se preocupe com `def` e `import`, que têm módulos próprios. Observe a organização: quem abre o arquivo encontra primeiro o propósito, depois as dependências, os valores fixos, as peças e, por fim, o que é executado. As linhas em branco separam ideias e não alteram a execução.

A conta dá 3,25 latas. Como ninguém compra um quarto de lata, `math.ceil` arredonda para cima.

## Erros comuns {#erros-comuns}

**Faltou o recuo depois dos dois-pontos.**

```python erro="IndentationError"
if True:
print("Olá")
```

```saida
  File "C:\estudos\programa.py", line 2
    print("Olá")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 1
```

**Recuo sem motivo.** Uma linha recuada sem que a anterior abra um bloco gera `IndentationError: unexpected indent`.

**Recuo que não corresponde a nenhum nível.** Usar 4 espaços em uma linha e 3 na seguinte gera `unindent does not match any outer indentation level`.

**Faltaram os dois-pontos.**

```python erro="SyntaxError"
if 5 > 3
    print("Maior")
```

```saida
  File "C:\estudos\programa.py", line 1
    if 5 > 3
            ^
SyntaxError: expected ':'
```

**Misturar tabulações e espaços.** Na tela parecem iguais, mas são caracteres diferentes. O Python recusa combinações ambíguas com `TabError`. Configure o editor para inserir espaços, como mostrado em [Instalar e configurar o VS Code](03-vscode.html#configuracoes).

## Boas práticas {#boas-praticas}

- Use sempre 4 espaços. É o padrão da [PEP 8](https://peps.python.org/pep-0008/#indentation) e de praticamente todos os projetos.
- Selecione linhas e use <kbd>Tab</kbd> ou <kbd>Shift</kbd> + <kbd>Tab</kbd> para ajustar o recuo de várias de uma vez.
- Se o código passa de três ou quatro níveis de recuo, provavelmente dá para simplificá-lo. O [módulo 4](/modulos/04-funcoes/13-organizacao.html) mostra como fazer isso com funções.

## Exercícios {#exercicios}

:::exercicio basico Preveja a saída
O que é exibido? Responda antes de executar.

```python
idade = 15
if idade >= 18:
    print("A")
    print("B")
print("C")
```

:::solucao
Só `C`. A condição é falsa, então as duas linhas do bloco são puladas. `print("C")` não tem recuo, está fora do bloco e executa sempre.
:::
:::

:::exercicio intermediario Corrija o recuo
O programa deveria mostrar cada nota e, no final, uma única vez, a soma. Há dois problemas de recuo.

```python erro="IndentationError"
soma = 0
for nota in [7, 8, 9]:
print("Nota:", nota)
    soma = soma + nota
    print("Soma:", soma)
```

:::solucao
O primeiro `print` precisa estar dentro do `for`, e o último, fora:

```python
soma = 0
for nota in [7, 8, 9]:
    print("Nota:", nota)
    soma = soma + nota
print("Soma:", soma)
```

```saida
Nota: 7
Nota: 8
Nota: 9
Soma: 24
```

O primeiro problema impede o programa de executar, e o Python avisa. O segundo é um erro de lógica: o programa rodaria, mostrando somas parciais, e só quem conhece o objetivo perceberia.
:::
:::

:::exercicio desafiador Três versões
Usando apenas as linhas abaixo, sem mudar as palavras nem a ordem, encontre recuos que façam a palavra `fim` aparecer: (a) quatro vezes; (b) duas vezes; (c) uma vez.

```texto
for i in [1, 2]:
for j in [1, 2]:
print(i, j)
print("fim")
```

:::solucao
O segundo `for` e o `print(i, j)` precisam estar aninhados. O que muda é o recuo da última linha.

```python
# (a) dentro do segundo for: 2 x 2 = 4 vezes
for i in [1, 2]:
    for j in [1, 2]:
        print(i, j)
        print("fim")
```

```python
# (b) dentro só do primeiro for: 2 vezes
for i in [1, 2]:
    for j in [1, 2]:
        print(i, j)
    print("fim")
```

```python
# (c) fora dos dois: 1 vez
for i in [1, 2]:
    for j in [1, 2]:
        print(i, j)
print("fim")
```
:::
:::

## Conteúdos relacionados {#relacionados}

- [Algoritmos e lógica de programação](07-algoritmos-e-logica.html): decisão e repetição
- [Comentários](11-comentarios.html)
- Documentação oficial: [indentação na referência da linguagem](https://docs.python.org/pt-br/3/reference/lexical_analysis.html#indentation)

=== modulos/01-introducao/11-comentarios.html | Comentários | Texto para pessoas dentro do código: quando ajuda, quando atrapalha e como escrever comentários que continuam úteis.
## O que são {#o-que-e}

Um **comentário** é um trecho do arquivo que o Python ignora. Começa com `#` e vai até o fim da linha.

```python
# Este é um comentário de linha inteira
print("Olá")  # este fica ao lado do código
print("O # dentro de aspas faz parte do texto")
```

```saida
Olá
O # dentro de aspas faz parte do texto
```

## Por que existem {#por-que}

O código diz *o que* o programa faz. Nem sempre consegue dizer *por que* foi feito assim. Uma regra de negócio, uma limitação de outro sistema ou uma decisão que parece estranha precisam de explicação para a próxima pessoa que abrir o arquivo. Com frequência, essa pessoa é você, seis meses depois.

## Explique o motivo, não a linha {#motivo}

Compare:

```python
idade = 17
total = 200.0

# Ruim: repete o que o código já diz
idade = idade + 1  # soma 1 à idade

# Bom: traz informação que não está no código
# A operadora cobra R$ 0,30 por transação, já incluídos no repasse (contrato de 2026).
total = total - 0.30
print(total)
```

```saida
199.7
```

O primeiro comentário só dá trabalho para ler. O segundo responde à pergunta que alguém certamente faria: de onde veio esse 0,30?

### Antes de comentar, tente melhorar o nome {#nomes}

Muitas vezes o comentário compensa um nome ruim:

```python
# Versão 1: precisa de comentário
d = 5  # dias de atraso
m = d * 2.5  # multa

# Versão 2: o código se explica
dias_de_atraso = 5
MULTA_POR_DIA = 2.5
multa = dias_de_atraso * MULTA_POR_DIA
print(multa)
```

```saida
12.5
```

## Quando comentar {#quando}

| Situação | Exemplo |
|---|---|
| Regra que vem de fora do código | `# Isenção definida pela diretoria: clientes com mais de 65 anos` |
| Decisão que parece errada, mas não é | `# Começa em 1 porque a API numera as páginas a partir de 1` |
| Aviso de consequência | `# Não mudar a ordem: o banco exige o cliente antes do pedido` |
| Pendência | `# TODO: tratar pedidos sem endereço` |
| Fórmula ou algoritmo conhecido | `# Fórmula de Haversine: distância entre dois pontos do globo` |

`TODO` ("a fazer") é uma convenção que muitos editores conseguem localizar. Use com moderação e sempre dizendo o que falta.

## Comentários de várias linhas {#varias-linhas}

Python não tem um símbolo próprio para isso. Coloque `#` em cada linha. No VS Code, selecione e pressione <kbd>Ctrl</kbd> + <kbd>/</kbd>.

```python
# O desconto é aplicado antes do frete porque a transportadora
# calcula o seguro sobre o valor final dos produtos.
valor_produtos = 180
print("Valor segurado:", valor_produtos)
```

```saida
Valor segurado: 180
```

### E as três aspas? {#docstrings}

Você verá textos entre três aspas usados como comentário. Tecnicamente eles são **strings**. Quando estão no início de um arquivo, função ou classe, viram uma **docstring**: documentação que ferramentas e a função `help` conseguem ler.

```python
def area_retangulo(base, altura):
    """Devolve a área de um retângulo, na unidade de medida ao quadrado."""
    return base * altura


print(area_retangulo(3, 4))
print(area_retangulo.__doc__)
```

```saida
12
Devolve a área de um retângulo, na unidade de medida ao quadrado.
```

| | Comentário (`#`) | Docstring (`"""`) |
|---|---|---|
| Para quem | Quem altera o código | Quem usa a função ou o módulo |
| Responde | Por que foi feito assim? | O que faz e como se usa? |
| Disponível ao executar | Não | Sim, pela `help` |

As docstrings têm um [capítulo próprio](/modulos/04-funcoes/11-docstrings.html) no módulo 4.

## Desativar código temporariamente {#desativar}

Colocar `#` na frente de uma linha a desativa, o que é útil para testar uma hipótese:

```python
preco = 100
# preco = preco * 0.9
print(preco)
```

```saida
100
```

Faça isso durante uma investigação e apague ao terminar. Código comentado que fica no arquivo gera dúvida: foi esquecido? Vai voltar? Para recuperar versões antigas existe o Git.

## Exemplo prático {#exemplo-pratico}

```python arquivo="frete.py"
"""Calcula o frete dos pedidos da loja."""

FRETE_BASE = 15.0
VALOR_POR_KG_EXTRA = 2.0
PESO_INCLUIDO = 5

# Campanha aprovada até dezembro de 2027. Depois disso, confirmar com o comercial.
MINIMO_FRETE_GRATIS = 300.0

peso = 8
valor_compra = 250.0

# O frete grátis vem primeiro porque vale para qualquer peso.
if valor_compra >= MINIMO_FRETE_GRATIS:
    frete = 0.0
elif peso <= PESO_INCLUIDO:
    frete = FRETE_BASE
else:
    frete = FRETE_BASE + (peso - PESO_INCLUIDO) * VALOR_POR_KG_EXTRA

print("Frete: R$", frete)
```

```saida
Frete: R$ 21.0
```

**Análise.** São vinte linhas e só dois comentários, porque os nomes fazem o resto. Os dois trazem o que o código não conseguiria mostrar: o prazo da campanha e o motivo da ordem das condições.

## Erros comuns {#erros-comuns}

- **Comentário desatualizado.** Um comentário errado é pior que nenhum, porque engana. Ao mudar o código, releia os comentários próximos.
- **Comentar cada linha.** Durante o estudo pode ajudar a fixar. Em um projeto, esconde o que importa.
- **Guardar senhas em comentários.** O arquivo é compartilhado e o histórico do Git não esquece.

## Boas práticas {#boas-praticas}

Seguindo a [PEP 8](https://peps.python.org/pep-0008/#comments):

- Coloque um espaço depois do `#` e escreva frases completas.
- Ao lado do código, deixe pelo menos dois espaços antes do `#`.
- Mantenha o comentário no mesmo recuo do código a que ele se refere.

## Exercícios {#exercicios}

:::exercicio basico Útil ou dispensável?
Classifique cada comentário e justifique:

```python
estoque = 40
# imprime o estoque
print(estoque)
# O fornecedor só entrega às terças, por isso a margem de 7 dias
estoque_minimo = 7 * 4
contador = 0  # contador começa em zero
```

```saida
40
```

:::solucao
- `# imprime o estoque`: **dispensável**, repete o código.
- `# O fornecedor só entrega às terças...`: **útil**, explica a origem do número 7. Poderia melhorar informando o que é o 4 (a venda média por dia, por exemplo) ou dando um nome a ele.
- `# contador começa em zero`: **dispensável**.
:::
:::

:::exercicio intermediario Troque comentários por nomes
Reescreva para que nenhum comentário seja necessário.

```python
x = 1200  # salário
y = 0.08  # percentual do FGTS
z = x * y  # valor do depósito
print(z)
```

```saida
96.0
```

:::solucao
```python
salario = 1200
PERCENTUAL_FGTS = 0.08

deposito_fgts = salario * PERCENTUAL_FGTS
print(deposito_fgts)
```

```saida
96.0
```

O nome em maiúsculas é a convenção para valores que não mudam durante a execução, tema do módulo 2.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Estrutura de um programa e indentação](10-estrutura-e-indentacao.html)
- [Primeiro programa: Hello World](04-hello-world.html)
- Documentação oficial: [PEP 8, comentários](https://peps.python.org/pep-0008/#comments) e [PEP 257, docstrings](https://peps.python.org/pep-0257/)

=== modulos/01-introducao/12-erros.html | Erros de sintaxe e erros de execução | Como ler uma mensagem de erro, descobrir de que tipo ela é e chegar à causa com método.
## Três tipos de erro {#tipos}

| Tipo | Quando aparece | O Python avisa? | Exemplo |
|---|---|---|---|
| **Sintaxe** | Antes da execução | Sim | Falta um parêntese |
| **Execução** (exceção) | Durante a execução | Sim | Dividir por zero |
| **Lógica** | Nunca, por si só | Não | Usar `>` onde deveria ser `>=` |

Os dois primeiros interrompem o programa, o que é bom: você sabe que há um problema e onde ele está. O terceiro é o mais perigoso, porque o programa termina normalmente com um resultado errado.

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Em que etapa cada tipo de erro aparece">
<rect class="d-caixa" x="10" y="40" width="130" height="50" rx="6"/><text class="meio" x="75" y="70">programa.py</text><path class="d-seta" d="M140 65H177"/>
<rect class="d-azul" x="180" y="40" width="140" height="50" rx="6"/><text class="meio" x="250" y="62">verificar</text><text class="meio" x="250" y="80">a sintaxe</text><path class="d-seta" d="M320 65H357"/>
<rect class="d-azul" x="360" y="40" width="140" height="50" rx="6"/><text class="meio" x="430" y="62">executar</text><text class="meio" x="430" y="80">as linhas</text><path class="d-seta" d="M500 65H537"/>
<rect class="d-azul" x="540" y="40" width="150" height="50" rx="6"/><text class="meio" x="615" y="70">resultado</text>
<path class="d-seta" d="M250 90V147"/><path class="d-seta" d="M430 90V147"/><path class="d-seta" d="M615 90V147"/>
<rect class="d-verm" x="170" y="150" width="160" height="62" rx="6"/><text class="meio forte" x="250" y="176">erro de sintaxe</text><text class="meio peq" x="250" y="197">nada é executado</text>
<rect class="d-verm" x="345" y="150" width="170" height="62" rx="6"/><text class="meio forte" x="430" y="176">erro de execução</text><text class="meio peq" x="430" y="197">para na linha que falhou</text>
<rect class="d-verm" x="530" y="150" width="165" height="62" rx="6"/><text class="meio forte" x="612" y="176">erro de lógica</text><text class="meio peq" x="612" y="197">termina com valor errado</text>
</svg><figcaption>Quanto mais à direita o erro aparece, mais caro costuma ser encontrá-lo.</figcaption></figure>

## Erros de sintaxe {#sintaxe}

Acontecem quando o texto não segue as regras de escrita da linguagem. O arquivo não pode ser compilado para bytecode, então nenhuma linha é executada.

```python erro="SyntaxError"
print("Início")
nota = 8
if nota = 8:
    print("Oito")
```

```saida
  File "C:\estudos\programa.py", line 3
    if nota = 8:
       ^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

**Análise.** "Início" não apareceu. A mensagem traz o arquivo, a linha 3, a linha em si, o ponto exato marcado com `^` e uma sugestão. Para *comparar* usa-se `==`. Um único `=` *atribui* um valor.

:::atencao A linha apontada pode não ser a do erro
O Python indica onde *percebeu* o problema. Quando a linha indicada parecer correta, olhe a anterior. Um parêntese ou colchete aberto antes é a causa mais comum.
:::

`IndentationError` e `TabError` também são erros de sintaxe, específicos do recuo.

## Erros de execução {#execucao}

A sintaxe está correta, mas a operação não pode ser realizada. O Python lança uma **exceção**. Se ninguém a trata, o programa termina e mostra um relatório chamado **traceback**.

```python erro="ZeroDivisionError"
print("Início")
total = 100
pessoas = 0
print(total / pessoas)
print("Fim")
```

```saida
Início
Traceback (most recent call last):
  File "C:\estudos\programa.py", line 4, in <module>
    print(total / pessoas)
          ~~~~~~^~~~~~~~~
ZeroDivisionError: division by zero
```

"Início" apareceu e "Fim" não. As linhas anteriores à falha foram executadas.

## Como ler um traceback {#traceback}

**Comece pela última linha.** Ela tem o tipo do erro e a explicação. Depois suba até encontrar a última linha que pertence ao *seu* código.

```python erro="TypeError" arquivo="notas.py"
def calcular_media(notas):
    return sum(notas) / len(notas)


def mostrar_boletim(aluno, notas):
    media = calcular_media(notas)
    print(aluno, media)


mostrar_boletim("Ana", [8, 9])
mostrar_boletim("Bruno", [7, "10"])
```

```saida
Ana 8.5
Traceback (most recent call last):
  File "C:\estudos\notas.py", line 11, in <module>
    mostrar_boletim("Bruno", [7, "10"])
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "C:\estudos\notas.py", line 6, in mostrar_boletim
    media = calcular_media(notas)
  File "C:\estudos\notas.py", line 2, in calcular_media
    return sum(notas) / len(notas)
           ~~~^^^^^^^
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

**Análise, de baixo para cima:**

1. `TypeError: unsupported operand type(s) for +: 'int' and 'str'`: alguém tentou somar um número com um texto.
2. Aconteceu na linha 2, em `sum(notas)`.
3. Essa função foi chamada pela linha 6, dentro de `mostrar_boletim`.
4. Que foi chamada pela linha 11, com a lista `[7, "10"]`.

O erro *aparece* na linha 2, mas a *causa* está na linha 11: a nota `"10"` está entre aspas. A linha 2 está correta. O traceback conta a história completa, do início do programa (em cima) até o ponto da falha (embaixo).

## Exceções que você mais verá {#excecoes-comuns}

| Exceção | Significado | Causa típica |
|---|---|---|
| `NameError` | Nome desconhecido | Erro de digitação, falta de aspas ou uso antes da criação |
| `TypeError` | Operação incompatível com o tipo | Somar texto com número |
| `ValueError` | Tipo certo, valor inadequado | `int("abc")` |
| `ZeroDivisionError` | Divisão por zero | Divisor vindo de um cálculo ou de uma entrada |
| `IndexError` | Posição inexistente em uma lista | Pedir o quarto item de uma lista com três |
| `KeyError` | Chave inexistente em um dicionário | Nome da chave digitado errado |
| `AttributeError` | O objeto não tem aquele recurso | Método com nome errado |
| `ModuleNotFoundError` | Módulo não encontrado | Pacote não instalado naquele Python |
| `FileNotFoundError` | Arquivo não encontrado | Caminho errado ou outra pasta atual |

Veja algumas no modo interativo:

```repl
>>> int("abc")
Traceback (most recent call last):
  ...
ValueError: invalid literal for int() with base 10: 'abc'
>>> [10, 20, 30][3]
Traceback (most recent call last):
  ...
IndexError: list index out of range
>>> "python".maiuscula()
Traceback (most recent call last):
  ...
AttributeError: 'str' object has no attribute 'maiuscula'
```

## Erros de lógica {#logica}

```python
nota1 = 6
nota2 = 10
media = nota1 + nota2 / 2
print("Média:", media)
```

```saida
Média: 11.0
```

Nenhuma mensagem, mas a média de 6 e 10 não pode ser 11. A divisão é calculada antes da soma, então o Python fez 6 + (10 / 2). A correção é usar parênteses: `(nota1 + nota2) / 2`, que resulta em `8.0`.

Só foi possível perceber porque sabíamos que o resultado precisava estar entre 6 e 10. **Ter uma expectativa antes de executar** é a principal defesa contra erros de lógica. No módulo 12, essa expectativa vira teste automatizado.

## Um método para corrigir erros {#metodo}

1. **Leia a mensagem inteira**, começando pela última linha.
2. **Localize** o arquivo e a linha.
3. **Reproduza**: descubra com quais dados o erro acontece sempre.
4. **Formule uma hipótese**: "acho que `notas` contém um texto".
5. **Verifique** com um `print` antes da linha que falha.
6. **Corrija a causa**, e não o sintoma.
7. **Execute de novo** e remova os `print` de investigação.

### Exemplo prático {#exemplo-pratico}

Este programa deveria somar os itens de um pedido e falha:

```python erro="TypeError"
precos = [19.90, "5.50", 12.00]
total = 0
for preco in precos:
    total = total + preco
print("Total:", total)
```

A mensagem é `TypeError: unsupported operand type(s) for +: 'float' and 'str'`. Hipótese: um dos preços é texto. Para verificar, mostre o valor e o tipo dentro da repetição:

```python
precos = [19.90, "5.50", 12.00]
for preco in precos:
    print(repr(preco), type(preco))
```

```saida
19.9 <class 'float'>
'5.50' <class 'str'>
12.0 <class 'float'>
```

Hipótese confirmada. `repr` mostra as aspas, que `print` sozinho esconderia: sem ele, `5.50` pareceria um número. Agora a correção:

```python
precos = [19.90, "5.50", 12.00]
total = 0
for preco in precos:
    total = total + float(preco)
print(f"Total: {total:.2f}")
```

```saida
Total: 37.40
```

Em um sistema real, a pergunta seguinte seria: por que chegou um texto na lista? Converter resolve aqui, mas talvez a origem dos dados também precise de correção.

## Como pesquisar um erro {#pesquisar}

- Pesquise o tipo e a mensagem, sem partes específicas do seu programa, como caminhos e nomes de variáveis.
- Acrescente a palavra `python` e, se for o caso, o nome da biblioteca.
- Prefira a documentação oficial e respostas recentes.
- Antes de pedir ajuda, reduza o código ao menor trecho que ainda causa o erro. É comum encontrar a resposta nesse processo.

## Erros comuns ao lidar com erros {#erros-comuns}

- **Fechar a mensagem sem ler.** Ela normalmente contém a resposta.
- **Mudar várias coisas de uma vez.** Mesmo que funcione, você não saberá o motivo.
- **Culpar o Python.** Quase sempre a causa está no próprio código.
- **Esconder o erro.** No [módulo 7](/modulos/07-excecoes/01-o-que-voce-ja-sabe.html) você aprenderá a tratar exceções. Tratar é decidir o que fazer, e não fingir que nada aconteceu.

## Exercícios {#exercicios}

:::exercicio basico Classifique
Sem executar, diga se cada trecho tem erro de sintaxe, de execução ou de lógica.

1. `print("Total: " + 10)`
2. `for x in [1, 2, 3] print(x)`
3. Para calcular a área de um triângulo: `area = base * altura`
4. `valor = int("12,5")`

:::solucao
1. **Execução**: `TypeError`. A escrita é válida, mas não se une texto a número. Use vírgula ou converta com `str(10)`.
2. **Sintaxe**: faltam os dois-pontos depois da lista.
3. **Lógica**: falta dividir por 2. O programa roda e dá o dobro do valor correto.
4. **Execução**: `ValueError`. O texto não representa um inteiro. Além disso, o Python usa ponto como separador decimal, então `float("12.5")` funcionaria e `float("12,5")` não.
:::
:::

:::exercicio intermediario Leia o traceback
Com base apenas no relatório, responda: qual é o erro, em que linha ele aparece e onde está a causa provável?

```texto
Traceback (most recent call last):
  File "C:\estudos\loja.py", line 9, in <module>
    exibir_preco("Caneta")
    ~~~~~~~~~~~~^^^^^^^^^^
  File "C:\estudos\loja.py", line 5, in exibir_preco
    print(precos[produto])
          ~~~~~~^^^^^^^^^
KeyError: 'Caneta'
```

:::solucao
O erro é um `KeyError`: a chave `'Caneta'` não existe no dicionário `precos`. Ele aparece na linha 5, mas a causa está na linha 9, que pediu "Caneta", ou no próprio dicionário, que deveria ter esse produto. Uma hipótese forte é diferença de maiúsculas: a chave pode estar cadastrada como `"caneta"`. Para verificar, basta exibir `precos` antes da linha 5.
:::
:::

:::exercicio desafiador Três defeitos em um programa
O programa deveria mostrar `Média: 8.0`. Ele tem um erro de cada tipo. Corrija um por vez, executando a cada mudança, e anote em que ordem eles se revelam.

```python erro="SyntaxError"
notas = [7, 8, "9"]
soma = 0
for nota in notas
    soma = soma + nota
media = soma / 2
print("Média:", media)
```

:::solucao
**1. Sintaxe.** O Python nem começa: `expected ':'` na linha 3. Acrescente os dois-pontos.

**2. Execução.** Agora o programa roda e para com `TypeError`, porque `"9"` é texto. Remova as aspas do dado (melhor, se você controla a origem) ou converta com `int(nota)`.

**3. Lógica.** Sem mensagens, aparece `Média: 12.0`. Uma média maior que todas as notas é impossível. O divisor está fixo em 2, mas são três notas. Use `len(notas)`, que se adapta a qualquer quantidade.

```python
notas = [7, 8, 9]
soma = 0
for nota in notas:
    soma = soma + nota
media = soma / len(notas)
print("Média:", media)
```

```saida
Média: 8.0
```

A ordem não é coincidência: cada tipo de erro só pode aparecer depois que o anterior foi resolvido.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Linguagens compiladas e interpretadas](08-compiladas-e-interpretadas.html): por que a sintaxe é verificada antes
- [Estrutura de um programa e indentação](10-estrutura-e-indentacao.html#erros-comuns): erros de recuo
- Documentação oficial: [erros e exceções](https://docs.python.org/pt-br/3/tutorial/errors.html) e [exceções embutidas](https://docs.python.org/pt-br/3/library/exceptions.html)

=== modulos/01-introducao/13-exercicios.html | Exercícios do módulo 1 | Prática que combina os assuntos do módulo. Tente resolver antes de abrir cada resolução.
## Como aproveitar {#como-aproveitar}

Crie uma pasta `modulo01` e um arquivo por exercício. Trabalhe em cada um por pelo menos quinze minutos antes de abrir a resolução. Se a sua solução for diferente e funcionar, compare as duas: entender por que ambas funcionam vale mais do que ter a mesma resposta.

Todos os problemas usam só o que este módulo ensinou: `print`, nomes que guardam valores, contas e leitura de erros. Decisões e repetições vêm no módulo 2.

## Básico {#basico}

:::exercicio basico 1. Ficha técnica
Crie variáveis com o título, o autor e o número de páginas de um livro e mostre os dados neste formato:

```texto
Livro: Dom Casmurro
Autor: Machado de Assis
Páginas: 256
```

:::solucao
```python
titulo = "Dom Casmurro"
autor = "Machado de Assis"
paginas = 256

print("Livro:", titulo)
print("Autor:", autor)
print("Páginas:", paginas)
```

```saida
Livro: Dom Casmurro
Autor: Machado de Assis
Páginas: 256
```

`paginas` está sem aspas porque é um número com o qual se pode calcular.
:::
:::

:::exercicio basico 2. Conversor de tempo
Guarde em uma variável a quantidade de horas de estudo da semana e mostre o equivalente em minutos e em segundos.

**Exemplo:** para 6 horas, `360 minutos` e `21600 segundos`.

:::solucao
```python
horas = 6
minutos = horas * 60
segundos = minutos * 60

print(minutos, "minutos")
print(segundos, "segundos")
```

```saida
360 minutos
21600 segundos
```

`segundos` aproveita o resultado anterior. Também seria correto escrever `horas * 3600`, mas a versão em etapas deixa a conta mais fácil de conferir.
:::
:::

:::exercicio basico 3. Verdadeiro ou falso
Julgue e justifique cada afirmação:

1. Um erro de sintaxe na última linha impede a execução da primeira.
2. O conteúdo das variáveis fica salvo quando o programa termina.
3. Comentários deixam o programa mais lento.
4. `Print` e `print` são equivalentes.
5. Um programa que termina sem mensagens de erro está correto.

:::solucao
1. **Verdadeiro.** O arquivo inteiro é compilado antes de executar.
2. **Falso.** As variáveis ficam na memória do processo, liberada no final. Para guardar, é preciso gravar em disco.
3. **Falso.** Eles são descartados na compilação e não fazem parte do bytecode.
4. **Falso.** Python diferencia maiúsculas de minúsculas.
5. **Falso.** Pode haver um erro de lógica.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 4. Divisão da conta
Um grupo quer dividir a conta de um restaurante com 10% de serviço. A partir do valor e do número de pessoas, mostre o serviço, o total e a parte de cada um. Antes de programar, escreva o algoritmo em português e calcule à mão o resultado para R$ 180 e 4 pessoas.

:::solucao
À mão: serviço 18, total 198, por pessoa 49,50.

1. Receber o valor da conta e o número de pessoas.
2. Calcular 10% do valor.
3. Somar ao valor da conta.
4. Dividir pelo número de pessoas.
5. Mostrar os três resultados.

```python
conta = 180.0
pessoas = 4

servico = conta * 0.10
total = conta + servico
por_pessoa = total / pessoas

print("Serviço: R$", servico)
print("Total: R$", total)
print("Por pessoa: R$", por_pessoa)
```

```saida
Serviço: R$ 18.0
Total: R$ 198.0
Por pessoa: R$ 49.5
```

Caso especial a considerar: com `pessoas = 0`, ocorre `ZeroDivisionError`. No módulo 2 você aprenderá a [validar o valor](/modulos/02-fundamentos/23-validacao.html) antes de usá-lo.
:::
:::

:::exercicio intermediario 5. Teste de mesa
Preencha em uma tabela os valores de `a`, `b` e `c` depois de cada linha. Só então execute.

```python
a = 5
b = a + 3
a = 10
c = a + b
b = c - a
print(a, b, c)
```

```saida
10 8 18
```

:::solucao
| Linha | a | b | c |
|---|---|---|---|
| `a = 5` | 5 | | |
| `b = a + 3` | 5 | 8 | |
| `a = 10` | 10 | 8 | |
| `c = a + b` | 10 | 8 | 18 |
| `b = c - a` | 10 | 8 | 18 |

O ponto importante está na terceira linha. Mudar `a` para 10 **não** altera `b`. A linha `b = a + 3` calculou um valor naquele momento e guardou o resultado, 8. Ela não criou uma ligação permanente, como acontece em uma fórmula de planilha.
:::
:::

:::exercicio intermediario 6. Detetive de erros
Cada trecho gera um erro diferente. Preveja o tipo de cada um, execute para conferir e corrija.

```python erro="NameError"
mensagem = "Bem-vindo"
print(mensagen)
```

```python erro="TypeError"
idade = 30
print("Idade: " + idade)
```

```python erro="IndentationError"
for n in [1, 2]:
    print(n)
      print(n * 2)
```

:::solucao
1. `NameError`: o nome foi digitado como `mensagen`. Corrija para `mensagem`.
2. `TypeError`: `+` não une texto e número. Use `print("Idade:", idade)` ou `print("Idade: " + str(idade))`.
3. `IndentationError: unexpected indent`: a terceira linha tem recuo maior sem que a anterior abra um bloco. Alinhe os dois `print`.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 7. Estacionamento
Um estacionamento cobra R$ 8 pela primeira hora e R$ 3 por hora adicional, com valor máximo de R$ 25 por dia. Considere horas inteiras, de 1 a 24. Sem programar, escreva o algoritmo em português e monte uma tabela com pelo menos cinco testes, escolhidos para revelar erros.

:::solucao
**Algoritmo.** Calcule 8 mais 3 para cada hora além da primeira. Se o resultado passar de 25, cobre 25.

**Observação.** A fórmula `8 + (horas - 1) * 3` já funciona para 1 hora, pois o segundo termo vira zero. Não é preciso tratar esse caso à parte.

| Horas | Cálculo | Esperado | O que verifica |
|---|---|---|---|
| 1 | 8 | 8 | mínimo |
| 2 | 8 + 3 | 11 | primeira hora adicional |
| 6 | 8 + 15 | 23 | último valor abaixo do teto |
| 7 | 8 + 18 = 26 | 25 | primeiro valor acima do teto |
| 24 | 8 + 69 = 77 | 25 | extremo |

Os testes 6 e 7 são os mais úteis, porque ficam dos dois lados da regra do teto. Guarde a tabela: no capítulo de [condicionais](/modulos/02-fundamentos/16-condicionais.html#exercicios), você transforma o algoritmo em programa e a usa para conferir.
:::
:::

:::exercicio desafiador 8. Gráfico de estudos
Três variáveis guardam as horas estudadas: segunda, 3; terça, 5; quarta, 2. Mostre um gráfico em que cada hora vale `##`, e depois o total. O gráfico deve mudar sozinho quando os valores mudarem. Dica: `*` também repete textos.

**Saída esperada:**

```texto
seg ###### 3
ter ########## 5
qua #### 2
Total: 10 horas
```

:::solucao
```python
segunda = 3
terca = 5
quarta = 2

print("seg", "##" * segunda, segunda)
print("ter", "##" * terca, terca)
print("qua", "##" * quarta, quarta)
print("Total:", segunda + terca + quarta, "horas")
```

```saida
seg ###### 3
ter ########## 5
qua #### 2
Total: 10 horas
```

Quem escreveu `print("seg ###### 3")` obteve a mesma tela, mas precisaria contar os símbolos de novo a cada mudança. Aqui, basta trocar os valores do início. As três linhas quase iguais incomodam, e com trinta dias seriam trinta. Eliminar essa repetição é o papel do `for`, no módulo 2.
:::
:::

## O que você já deve saber {#autoavaliacao}

Antes de seguir, confira se consegue fazer estas ações sem consultar os capítulos:

- explicar a diferença entre memória e disco;
- escrever um algoritmo em português e testar casos limite;
- criar, salvar e executar um arquivo pelo terminal;
- dizer quais linhas pertencem a um bloco;
- ler um traceback de baixo para cima e apontar a causa.

Se algum item gerou dúvida, volte ao capítulo correspondente. O [módulo 2](/modulos/02-fundamentos/01-entrada-processamento-saida.html) aprofunda variáveis, tipos, operadores, decisões e repetições, e parte do princípio de que essa base está firme.

## Conteúdos relacionados {#relacionados}

- [Trilha de estudos](/trilha.html#etapa-1): o que se espera ao final da etapa 1
- [Glossário](/glossario.html): termos usados no módulo
