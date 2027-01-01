=== index.html | Documentação de Python em português | Da lógica de programação ao nível júnior: 15 módulos com explicações, exemplos testados, exercícios resolvidos e projetos. | largo
<div class="abertura">
<div>
<h1>Aprenda Python entendendo o que cada linha faz</h1>
<p class="resumo">Uma documentação para estudar do primeiro programa ao nível de desenvolvedor júnior, e para consultar depois. Nenhum conhecimento prévio é necessário.</p>
<div class="acoes"><a class="botao principal" id="continuar" href="/modulos/01-introducao/01-o-que-e-programacao.html">Começar pelo capítulo 1</a><a class="botao" href="/trilha.html">Ver a trilha de estudos</a></div>
</div>

:::rastreador

```python
horas = 0
for semana in range(1, 4):
    horas = horas + 5
    print("Semana", semana, "-", horas, "horas")
print("Continue praticando!")
```

```passos
A variável horas é criada com o valor 0.
A repetição começa: semana recebe 1.
Python calcula 0 + 5 e guarda 5 em horas.
O texto da semana 1 aparece na saída.
A repetição volta ao início: semana passa a valer 2.
Agora o cálculo é 5 + 5.
O texto da semana 2 aparece na saída.
Última volta: semana passa a valer 3.
Agora o cálculo é 10 + 5.
O texto da semana 3 aparece na saída.
Não há mais semanas, então a repetição termina.
A linha sem recuo está fora da repetição e executa uma única vez.
```

:::

</div>

## Módulos {#modulos}

<ol class="lista-modulos" id="lista-modulos"><li><noscript>Ative o JavaScript para ver a lista de módulos e o menu.</noscript></li></ol>

## Seu progresso {#progresso}

<div id="progresso-geral"><noscript>Ative o JavaScript para ver o seu progresso.</noscript></div>

## Como usar esta documentação {#como-usar}

**Para aprender do zero**, siga os capítulos na ordem do menu. Cada um depende dos anteriores. Digite os exemplos em vez de só copiá-los, mude valores e tente prever o resultado antes de executar.

**Para consultar**, use a pesquisa: pressione <kbd>/</kbd> ou <kbd>Ctrl</kbd> + <kbd>K</kbd> em qualquer página. Os resultados levam direto à seção que trata do assunto.

**Para fixar**, tente cada exercício por conta própria antes de abrir a resolução. Errar, ler a mensagem e corrigir é a parte do estudo que mais se parece com o trabalho real.

:::nota Versão utilizada
Os exemplos foram executados no Python 3.15. Quando um recurso depende de versão, o capítulo informa a partir de qual ele existe. O progresso fica salvo apenas neste navegador. Para não perdê-lo ou levá-lo a outro computador, baixe uma cópia em [Seu progresso](#progresso).
:::

=== trilha.html | Trilha de estudos | Dez etapas, da primeira linha de código ao nível júnior, com o que você deve saber fazer ao final de cada uma.
A ordem abaixo é a recomendada. Avance quando conseguir fazer o que está em "Ao final, você consegue" sem consultar a resposta. Esse critério vale mais do que qualquer prazo: algumas etapas levam dias, outras levam semanas.

:::pratica Um ritmo que funciona
Estude em sessões curtas e frequentes. Em cada sessão, leia um capítulo, reescreva os exemplos de memória e resolva ao menos um exercício. A partir do [projeto 2](/modulos/04-funcoes/15-projeto-cadastro.html#git), que ensina os quatro comandos necessários, guarde seus projetos com Git: seu histórico de estudos vira portfólio. O módulo 13 aprofunda o assunto.
:::

<div class="etapa atual">

## Etapa 1: Fundamentos da programação {#etapa-1}

**Estude:** [módulo 1](/modulos/01-introducao/01-o-que-e-programacao.html) completo e o início do [módulo 2](/modulos/02-fundamentos/01-entrada-processamento-saida.html), até formatação de strings.

**Ao final, você consegue:**

- explicar o que é um algoritmo e escrever um em português antes de programar;
- instalar o Python, criar um arquivo e executá-lo pelo terminal;
- guardar valores em variáveis, fazer cálculos, ler dados e mostrar resultados;
- ler uma mensagem de erro e localizar a linha do problema.

</div>

<div class="etapa">

## Etapa 2: Domínio da sintaxe Python {#etapa-2}

**Estude:** restante do módulo 2, a partir de [condicionais](/modulos/02-fundamentos/16-condicionais.html). **Projeto:** [Calculadora](/modulos/02-fundamentos/26-projeto-calculadora.html).

**Ao final, você consegue:**

- escrever decisões com `if`, `elif` e `else`, inclusive com várias condições;
- escolher entre `while` e `for` e explicar o motivo;
- usar contadores e acumuladores;
- impedir que uma entrada inválida interrompa o programa.

</div>

<div class="etapa">

## Etapa 3: Estruturas de dados e funções {#etapa-3}

**Estude:** [módulo 3](/modulos/03-estruturas-de-dados/01-visao-geral.html) e [módulo 4](/modulos/04-funcoes/01-o-que-sao-funcoes.html). **Projetos:** [Campeonato](/projetos.html#pratica-campeonato), de prática, e [Cadastro de usuários](/projetos.html#projeto-2).

**Ao final, você consegue:**

- escolher entre lista, tupla, conjunto e dicionário para cada problema;
- prever quando alterar uma variável afeta outra, porque entende referências;
- dividir um programa em funções pequenas, com parâmetros, retorno e type hints;
- reutilizar código sem copiar e colar.

</div>

<div class="etapa">

## Etapa 4: Programação orientada a objetos {#etapa-4}

**Estude:** [módulo 5](/modulos/05-poo/01-o-que-e-poo.html). **Projeto:** [Controle de estoque](/projetos.html#projeto-3).

**Ao final, você consegue:**

- modelar um problema em classes com responsabilidades claras;
- decidir entre herança e composição;
- proteger o estado de um objeto com properties;
- ler e desenhar um diagrama de classes simples.

</div>

<div class="etapa">

## Etapa 5: Arquivos, módulos e exceções {#etapa-5}

**Estude:** [módulo 6](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html), [módulo 7](/modulos/07-excecoes/01-o-que-voce-ja-sabe.html) e [módulo 8](/modulos/08-modulos-pacotes/01-o-que-sao-modulos.html). **Projetos:** [Gerenciamento financeiro](/projetos.html#projeto-4) e [Sistema de biblioteca](/projetos.html#projeto-5).

**Ao final, você consegue:**

- salvar e carregar dados em TXT, CSV e JSON;
- tratar falhas previsíveis sem esconder defeitos;
- dividir um programa em módulos e pacotes;
- escrever um programa usado por comandos, com ajuda e código de saída;
- criar um ambiente virtual e registrar as dependências do projeto.

</div>

<div class="etapa">

## Etapa 6: Python intermediário {#etapa-6}

**Estude:** módulo 9. **Projeto:** [Gerenciador de tarefas](/projetos.html#projeto-6).

**Ao final, você consegue:**

- processar grandes volumes de dados com generators;
- entender e escrever decorators;
- tipar funções e classes de modo que o editor encontre erros por você;
- dizer quando threads, processos ou `async` ajudam, e quando não ajudam.

</div>

<div class="etapa">

## Etapa 7: Banco de dados {#etapa-7}

**Estude:** módulo 10. **Projeto:** [Vendas com banco de dados](/projetos.html#projeto-7).

**Ao final, você consegue:**

- modelar tabelas com chaves e relacionamentos;
- escrever consultas com filtros, ordenação e `JOIN`;
- implementar um CRUD com `sqlite3` usando consultas parametrizadas;
- proteger operações em conjunto com transações.

</div>

<div class="etapa">

## Etapa 8: Desenvolvimento de aplicações {#etapa-8}

**Estude:** módulos 11 e 14. **Projeto:** [API de produtos](/projetos.html#projeto-8).

**Ao final, você consegue:**

- transformar um pedido vago em requisitos e funcionalidades;
- separar interface, regras de negócio e persistência;
- construir e consumir uma API REST;
- refatorar um programa que cresceu sem planejamento.

</div>

<div class="etapa">

## Etapa 9: Testes e qualidade {#etapa-9}

**Estude:** módulo 12. Volte aos projetos anteriores e escreva testes para eles.

**Ao final, você consegue:**

- escrever testes unitários e de integração com pytest;
- encontrar um defeito com o debugger em vez de tentativa e erro;
- manter o código formatado e verificado automaticamente.

</div>

<div class="etapa">

## Etapa 10: Preparação para o nível júnior {#etapa-10}

**Estude:** módulos 13 e 15. **Projeto final:** [Sistema completo de gerenciamento](/projetos.html#projeto-9).

**Ao final, você consegue:**

- trabalhar com branches, pull requests e revisão de código;
- entrar em um projeto que você não escreveu e fazer uma alteração segura;
- reconhecer as falhas de segurança mais comuns e evitá-las;
- apresentar um portfólio com projetos documentados, testados e publicados.

</div>

=== projetos.html | Projetos práticos | Nove projetos em ordem crescente de complexidade, e um de prática entre os dois primeiros. Cada um exige o que foi estudado até ali.
Os projetos são o lugar em que os capítulos se encontram. O roteiro completo de cada um (requisitos detalhados, etapas, exemplos de uso e resolução comentada) fica no módulo em que ele aparece e é publicado junto com esse módulo.

| Projeto | Módulo | O que há de novo nele |
|---|---|---|
| [1. Calculadora](#projeto-1) | 2 | Decisões, repetição e validação |
| [Prática: Campeonato](#pratica-campeonato) | 3 | Dicionários, conjuntos e tuplas juntos |
| [2. Cadastro de usuários](#projeto-2) | 4 | Listas, dicionários e funções |
| [3. Controle de estoque](#projeto-3) | 5 | Classes e relações entre objetos |
| [4. Gerenciamento financeiro](#projeto-4) | 6 | Datas e arquivos |
| [5. Sistema de biblioteca](#projeto-5) | 8 | Exceções, pacotes e organização |
| [6. Gerenciador de tarefas](#projeto-6) | 9 | Recursos intermediários da linguagem |
| [7. Vendas com banco de dados](#projeto-7) | 10 | SQL e transações |
| [8. API de produtos](#projeto-8) | 14 | HTTP, REST e validação |
| [9. Sistema completo](#projeto-9) | 15 | Tudo, com qualidade profissional |

## 1. Calculadora {#projeto-1}

Uma calculadora no terminal que mostra um menu, lê dois números e a operação, exibe o resultado e pergunta se a pessoa quer continuar.

**Requisitos centrais:** quatro operações, recusa de divisão por zero, recusa de texto onde se espera número e encerramento apenas quando a pessoa pedir.

**Roteiro completo:** [Projeto 1: Calculadora](/modulos/02-fundamentos/26-projeto-calculadora.html), com seis etapas, tabela de testes, resolução comentada e desafios extras.

## Prática: Campeonato {#pratica-campeonato}

Um programa que lê resultados de jogos, recusa os inválidos e monta a classificação. É menor que os projetos numerados e serve de degrau entre a Calculadora e o Cadastro.

**Requisitos centrais:** nenhum jogo repetido, pontos e saldo corretos para os dois times, classificação com quatro critérios de desempate e lista dos jogos que faltam.

**Roteiro completo:** [Projeto de prática: Campeonato](/modulos/03-estruturas-de-dados/19-projeto-campeonato.html), com seis etapas, dicas, tabela de testes, resolução comentada e desafios extras.

## 2. Cadastro de usuários {#projeto-2}

Um cadastro em memória com inclusão, listagem, busca, alteração e exclusão.

**Requisitos centrais:** nenhum e-mail repetido, busca por parte do nome, uma função por operação e nenhuma função com mais de uma responsabilidade.

**Roteiro completo:** [Projeto 2: Cadastro de usuários](/modulos/04-funcoes/15-projeto-cadastro.html), com sete etapas, testes prontos, resolução comentada e desafios extras.

## 3. Controle de estoque {#projeto-3}

Produtos, categorias e movimentações modelados como classes.

**Requisitos centrais:** estoque nunca negativo, histórico de entradas e saídas, alerta de estoque mínimo e cálculo do valor total armazenado.

**Roteiro completo:** [Projeto 3: Controle de estoque](/modulos/05-poo/23-projeto-estoque.html), com seis etapas conferidas por testes, diagrama de classes, resolução comentada e desafios extras.

## 4. Gerenciamento financeiro {#projeto-4}

Controle de receitas e despesas pessoais que continua existindo depois que o programa fecha.

**Requisitos centrais:** lançamentos com data e categoria, saldo por período, gravação em JSON e exportação para CSV.

**Roteiro completo:** [Projeto 4: Gerenciamento financeiro](/modulos/06-strings-datas-arquivos/17-projeto-financeiro.html), com sete etapas conferidas por testes, diagrama do caminho dos dados, resolução comentada e desafios extras.

**Continuação:** o módulo 7 volta a este programa em uma [refatoração guiada](/modulos/07-excecoes/09-refatoracao-financeiro.html) do tratamento de erros, em seis etapas.

## 5. Sistema de biblioteca {#projeto-5}

Livros, leitores e empréstimos em um projeto dividido em pacotes.

**Requisitos centrais:** prazo de devolução, cálculo de multa, limite de empréstimos por leitor e exceções próprias para cada regra violada.

**Roteiro completo:** [Projeto 5: Sistema de biblioteca](/modulos/08-modulos-pacotes/15-projeto-biblioteca.html), com oito etapas conferidas por testes, diagramas dos módulos e das regras, resolução comentada e desafios extras.

## 6. Gerenciador de tarefas {#projeto-6}

Um programa de linha de comando com prioridades, prazos e filtros.

**Requisitos centrais:** estados representados por enums, código totalmente tipado, filtros combináveis e carregamento sob demanda.

## 7. Vendas com banco de dados {#projeto-7}

Clientes, produtos, pedidos e itens guardados em SQLite.

**Requisitos centrais:** venda registrada por inteiro ou não registrada, baixa de estoque na mesma transação, relatórios com `JOIN` e somente consultas parametrizadas.

## 8. API de produtos {#projeto-8}

Uma API REST com FastAPI que outros programas possam usar.

**Requisitos centrais:** CRUD, paginação, códigos HTTP corretos, validação de entrada, autenticação simples e testes.

## 9. Sistema completo de gerenciamento {#projeto-9}

O projeto de conclusão: um sistema de gestão com classes, banco de dados, API, testes e documentação.

**Requisitos centrais:** requisitos escritos por você, arquitetura em camadas, cobertura de testes nas regras de negócio, registro de eventos em log e repositório pronto para o portfólio.

=== glossario.html | Glossário | Termos usados na documentação, em definições curtas. Cresce a cada módulo.
| Termo | Significado |
|---|---|
| **Abstração** | Separar o que algo faz de como faz, para usá-lo sem conhecer os detalhes. Veja [O que são funções](/modulos/04-funcoes/01-o-que-sao-funcoes.html#contrato). |
| **Acumulador** | Variável que guarda um total parcial enquanto um laço avança. Veja [Contadores e acumuladores](/modulos/02-fundamentos/22-contadores-e-acumuladores.html). |
| **Algoritmo** | Sequência finita de passos claros que resolve um problema. Veja [Algoritmos e lógica](/modulos/01-introducao/07-algoritmos-e-logica.html). |
| **Ambiente virtual** | Pasta com um Python e pacotes próprios de um projeto. Veja [Ambientes virtuais](/modulos/08-modulos-pacotes/10-ambientes-virtuais.html). |
| **Aninhamento** | Uma estrutura dentro do bloco de outra, como um laço dentro de outro. Veja [Estruturas aninhadas](/modulos/02-fundamentos/21-aninhadas.html). |
| **Argumento** | Valor entregue a uma função na chamada. Em `print("Olá")`, o argumento é `"Olá"`. Veja [Parâmetro e argumento](/modulos/04-funcoes/02-def-e-parametros.html#parametro-e-argumento). |
| **Argumento de linha de comando** | Informação escrita depois do nome do programa, no próprio comando. Veja [Argumentos de linha de comando](/modulos/08-modulos-pacotes/08-linha-de-comando.html). |
| **assert** | Instrução que interrompe o programa se uma condição for falsa. Serve para conferir o próprio código. Veja [return](/modulos/04-funcoes/03-return.html#assert). |
| **Assinatura** | A primeira linha de uma função: nome, parâmetros e tipos. Veja [Definição com def](/modulos/04-funcoes/02-def-e-parametros.html). |
| **Atribuição** | Fazer um nome se referir a um valor, com o sinal `=`. Veja [Variáveis](/modulos/02-fundamentos/02-variaveis.html). |
| **Atributo** | Dado que pertence a um objeto ou a uma classe, lido com ponto, como `conta.titular`. Veja [Atributos de instância e de classe](/modulos/05-poo/06-atributos-de-classe.html). |
| **Biblioteca padrão** | Conjunto de módulos que acompanha o Python. Veja [Biblioteca padrão](/modulos/08-modulos-pacotes/05-biblioteca-padrao.html). |
| **Bloco** | Grupo de linhas com o mesmo recuo, subordinado a uma linha terminada em dois-pontos. Veja [Estrutura e indentação](/modulos/01-introducao/10-estrutura-e-indentacao.html). |
| **BOM** | Marca invisível no início de alguns arquivos UTF-8, comum em programas da Microsoft. Veja [Arquivos TXT](/modulos/06-strings-datas-arquivos/09-arquivos-txt.html#bom). |
| **Booleano** | Valor lógico: `True` ou `False`. Veja [Booleanos](/modulos/02-fundamentos/08-booleanos.html). |
| **Bug** | Defeito no código que faz o programa se comportar de forma diferente da esperada. |
| **Bytecode** | Instruções intermediárias que o Python gera a partir do código-fonte e que sua máquina virtual executa. Veja [Compiladas e interpretadas](/modulos/01-introducao/08-compiladas-e-interpretadas.html). |
| **Bytes** | Números de 0 a 255, a forma em que todo dado é guardado ou transmitido. Veja [De texto para bytes](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html#bytes). |
| **Caminho** | Localização de um arquivo ou pasta. O absoluto parte da raiz do disco, e o relativo, da pasta de trabalho. Veja [Caminhos com pathlib](/modulos/06-strings-datas-arquivos/13-pathlib.html). |
| **Caso base** | Em uma função recursiva, a situação resolvida sem nova chamada. É o que encerra a recursão. Veja [Funções recursivas](/modulos/04-funcoes/10-recursao.html#partes). |
| **Caso-limite** | Entrada na fronteira de uma regra, como zero, vazio ou o valor máximo. É onde os defeitos mais aparecem. |
| **Chave** | Em um dicionário, o que identifica cada valor. É única e precisa ser *hashable*. |
| **Classe** | Modelo que define os dados e as operações de um tipo de objeto. Veja [Classes, objetos e instâncias](/modulos/05-poo/03-classes-e-objetos.html). |
| **Classe abstrata** | Classe que não gera objetos e declara métodos que as subclasses precisam implementar. Veja [Classes abstratas](/modulos/05-poo/14-classes-abstratas.html). |
| **Closure** | Função que conserva acesso às variáveis da função em que foi criada. Veja [Escopo](/modulos/04-funcoes/07-escopo.html#nonlocal). |
| **Codificação** | Regra que converte caracteres em bytes e bytes em caracteres, como UTF-8. Veja [De texto para bytes](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html#bytes). |
| **Código de saída** | Número que um programa entrega ao terminar. Zero significa sucesso. Veja [Avisar quem chamou o programa](/modulos/07-excecoes/07-capturar-ou-propagar.html#codigo-de-saida). |
| **Código-fonte** | Texto do programa escrito por pessoas em uma linguagem de programação. |
| **Coesão** | Qualidade de um módulo ou de uma classe cujas partes tratam do mesmo assunto. Veja [Como dividir](/modulos/08-modulos-pacotes/03-modulos-proprios.html#dividir). |
| **Coleção** | Objeto que reúne vários valores, como lista, tupla, conjunto ou dicionário. Veja [Visão geral](/modulos/03-estruturas-de-dados/01-visao-geral.html). |
| **Commit** | Versão de um projeto gravada pelo Git, com uma mensagem que diz o que mudou. Veja [Projeto 2](/modulos/04-funcoes/15-projeto-cadastro.html#git). |
| **Compilador** | Programa que traduz código de uma linguagem para outra, normalmente antes da execução. |
| **Composição** | Formar um objeto a partir de outros, em uma relação do tipo "tem um". Veja [Composição](/modulos/05-poo/15-composicao.html). |
| **Concatenar** | Unir textos, como em `"a" + "b"`. |
| **Condicional** | Estrutura que executa um bloco só quando uma condição é verdadeira. Veja [Condicionais](/modulos/02-fundamentos/16-condicionais.html). |
| **Conjunto** | Coleção sem repetição e sem ordem definida (`set`). Veja [Conjuntos](/modulos/03-estruturas-de-dados/06-conjuntos.html). |
| **Constante** | Valor que não deve mudar durante a execução. Em Python, é uma convenção escrita em maiúsculas. Veja [Constantes](/modulos/02-fundamentos/03-constantes-e-nomes.html). |
| **Construtor** | Operação que cria e prepara um objeto. Em Python, a preparação é feita por `__init__`. Veja [Construtores](/modulos/05-poo/04-init-e-self.html). |
| **Contador** | Variável que registra quantas vezes algo ocorreu. |
| **Context manager** | Objeto que prepara e finaliza um recurso em torno de um bloco `with`. Veja [with e context managers](/modulos/06-strings-datas-arquivos/08-with-e-context-managers.html). |
| **Cópia profunda** | Cópia que duplica também os itens internos, em todos os níveis. Veja [Cópias](/modulos/03-estruturas-de-dados/16-copias.html). |
| **Cópia rasa** | Cópia só da camada externa. Os itens internos continuam compartilhados. Veja [Cópias](/modulos/03-estruturas-de-dados/16-copias.html). |
| **CPU** | Processador: o componente que busca e executa instruções. |
| **CPython** | Implementação de referência do Python, a que se instala a partir de python.org. |
| **CRUD** | Criar, consultar, alterar e excluir: as quatro operações básicas sobre registros. |
| **CSV** | Formato de texto para tabelas, com os campos separados por vírgula ou ponto e vírgula. Veja [Arquivos CSV](/modulos/06-strings-datas-arquivos/10-csv.html). |
| **Curto-circuito** | Interrupção da avaliação de `and` ou `or` assim que o resultado está definido. Veja [Operadores lógicos](/modulos/02-fundamentos/11-operadores-relacionais-e-logicos.html#curto-circuito). |
| **Dataclass** | Classe de dados em que o Python gera o construtor, a exibição e a comparação. Veja [Dataclasses](/modulos/05-poo/18-dataclasses.html). |
| **Decorador** | Marca iniciada por `@`, escrita acima de uma função ou classe, que muda ou registra o modo como ela funciona. Veja exemplos em [Properties](/modulos/05-poo/08-properties.html). |
| **Dependência** | Pacote de que um programa precisa para funcionar. Veja [Dependências](/modulos/08-modulos-pacotes/11-dependencias.html). |
| **Depurar** | Investigar o comportamento de um programa para encontrar e corrigir um defeito. |
| **Desempacotamento** | Distribuir os itens de uma sequência em várias variáveis de uma vez. Veja [Tuplas](/modulos/03-estruturas-de-dados/05-tuplas.html#desempacotamento). |
| **Dicionário** | Coleção de pares de chave e valor (`dict`). Veja [Dicionários](/modulos/03-estruturas-de-dados/07-dicionarios.html). |
| **Diretório** | Pasta: recipiente para arquivos e outras pastas. Veja [Manipulação de diretórios](/modulos/06-strings-datas-arquivos/14-diretorios.html). |
| **Docstring** | Texto na primeira linha do corpo de uma função, módulo ou classe que explica como usá-lo. Veja [Docstrings](/modulos/04-funcoes/11-docstrings.html). |
| **Duck typing** | Aceitar qualquer objeto que tenha os métodos necessários, sem exigir uma classe. Veja [Duck typing e protocolos](/modulos/05-poo/19-duck-typing.html). |
| **Efeito colateral** | Mudança que uma função causa fora dela, como alterar uma lista recebida ou uma variável global. Veja [Escopo](/modulos/04-funcoes/07-escopo.html#global). |
| **Encadeamento de exceções** | Ligação entre uma exceção e a que a causou, feita com `raise ... from`. Veja [raise e encadeamento](/modulos/07-excecoes/05-raise-e-encadeamento.html#from). |
| **Encapsulamento** | Deixar o objeto responsável pelo próprio estado e separar o que é público do que é interno. Veja [Encapsulamento](/modulos/05-poo/07-encapsulamento.html). |
| **Escopo** | Região do programa em que um nome pode ser usado. Veja [Escopo local e global](/modulos/04-funcoes/07-escopo.html). |
| **Espaço de nomes** | Conjunto de nomes que não se confunde com outros, como os de um módulo. Veja [O que são módulos](/modulos/08-modulos-pacotes/01-o-que-sao-modulos.html). |
| **Exceção** | Sinal de que algo deu errado durante a execução. Se não for tratada, encerra o programa. Veja [O que você já sabe](/modulos/07-excecoes/01-o-que-voce-ja-sabe.html). |
| **Expressão** | Trecho de código que produz um valor, como `2 + 3`. |
| **Expressão regular** | Texto que descreve um padrão a ser procurado em outros textos. Veja [Expressões regulares](/modulos/06-strings-datas-arquivos/03-expressoes-regulares.html). |
| **f-string** | String iniciada por `f`, que insere e formata valores entre chaves. Veja [f-strings](/modulos/02-fundamentos/15-f-strings.html). |
| **Fila de prioridade** | Estrutura em que o próximo a sair é sempre o de maior prioridade. Em Python, feita com `heapq`. Veja [heapq](/modulos/08-modulos-pacotes/06-collections-heapq.html#heapq). |
| **Função** | Trecho de código com nome que executa uma tarefa quando é chamado. |
| **Função de ordem superior** | Função que recebe ou devolve outra, como `sorted` com `key`. Veja [Objetos de primeira classe](/modulos/04-funcoes/08-primeira-classe.html). |
| **Função pura** | Função que só depende dos parâmetros e não altera nada fora dela. Veja [return](/modulos/04-funcoes/03-return.html#separar). |
| **Fuso horário** | Diferença entre o horário local e o de referência mundial, o UTC. Veja [date, time e datetime](/modulos/06-strings-datas-arquivos/04-date-time-datetime.html#fusos). |
| **Git** | Programa que registra as versões de um projeto e permite voltar a qualquer uma. Veja [Projeto 2](/modulos/04-funcoes/15-projeto-cadastro.html#git). |
| **Hash** | Número calculado a partir do conteúdo de um objeto, usado por dicionários e conjuntos para localizar itens rapidamente. |
| **Hashable** | Que tem um hash que nunca muda. Na prática, os valores imutáveis até o último nível. Veja [Conjuntos](/modulos/03-estruturas-de-dados/06-conjuntos.html#hashable). |
| **Herança** | Criar uma classe a partir de outra, em uma relação do tipo "é um". Veja [Herança e super()](/modulos/05-poo/10-heranca.html). |
| **IDE / editor** | Programa usado para escrever código. Nesta documentação, o VS Code. |
| **Idempotência** | Propriedade de uma operação que pode ser repetida sem mudar o resultado. Veja [Manipulação de diretórios](/modulos/06-strings-datas-arquivos/14-diretorios.html#exemplo-pratico). |
| **Importação circular** | Situação em que dois módulos precisam um do outro para terminar de carregar. Veja [Quando dois módulos se importam](/modulos/08-modulos-pacotes/03-modulos-proprios.html#circular). |
| **Imutável** | Que não pode ser alterado depois de criado, como números e strings. |
| **Indentação** | Recuo no início da linha. Em Python ele define a estrutura do programa. |
| **Índice** | Posição de um item em uma sequência, contada a partir de zero. |
| **Injeção de dependência** | Entregar a um objeto aquilo de que ele precisa, em vez de deixá-lo criar. Veja [Princípios SOLID](/modulos/05-poo/20-solid.html#d). |
| **Instância** | Objeto criado a partir de uma classe. Veja [Classes, objetos e instâncias](/modulos/05-poo/03-classes-e-objetos.html). |
| **Instrução** | Linha ou construção que manda o programa fazer algo, como `import` ou `if`. |
| **Interface** | Conjunto de operações que um objeto oferece a quem o usa. Veja [Abstração](/modulos/05-poo/09-abstracao.html). |
| **Interpretador** | Programa que lê código e o executa. O comando `python` inicia o interpretador. |
| **Invariante** | Condição que precisa ser sempre verdadeira, como "o saldo nunca é negativo". Veja [Encapsulamento](/modulos/05-poo/07-encapsulamento.html#por-que-existe). |
| **ISO 8601** | Padrão internacional de datas, como `2026-12-31`, em que a ordem alfabética é a cronológica. Veja [date, time e datetime](/modulos/06-strings-datas-arquivos/04-date-time-datetime.html#iso). |
| **Iteração** | Cada execução do bloco de um laço. |
| **Iterável** | Objeto que pode ser percorrido por um `for`. |
| **JSON** | Formato de texto para dados com níveis, feito de objetos, listas e valores simples. Veja [Arquivos JSON](/modulos/06-strings-datas-arquivos/11-json.html). |
| **Laço** | Estrutura de repetição, também chamada de *loop*. Veja [while](/modulos/02-fundamentos/18-while.html) e [for](/modulos/02-fundamentos/19-for-e-range.html). |
| **Lambda** | Função sem nome, formada por uma única expressão. Veja [Funções lambda](/modulos/04-funcoes/09-lambda.html). |
| **List comprehension** | Expressão que cria uma lista a partir de outra sequência. Veja [List comprehension](/modulos/03-estruturas-de-dados/10-list-comprehension.html). |
| **Lista** | Sequência ordenada e alterável de valores (`list`). Veja [Listas](/modulos/03-estruturas-de-dados/02-listas.html). |
| **Matriz** | Dados em linhas e colunas, representados em Python por uma lista de listas. Veja [Estruturas aninhadas](/modulos/03-estruturas-de-dados/12-estruturas-aninhadas.html#matrizes). |
| **Memoização** | Guardar resultados já calculados para não repetir o trabalho. Veja [Funções recursivas](/modulos/04-funcoes/10-recursao.html#custo). |
| **Memória RAM** | Onde ficam os dados e o programa enquanto ele executa. O conteúdo se perde ao desligar. |
| **Método** | Função que pertence a um valor e é chamada com ponto, como `texto.upper()`. |
| **Método especial** | Método com dois sublinhados de cada lado, chamado pelo próprio Python, como `__len__`. Veja [Métodos especiais](/modulos/05-poo/16-str-e-repr.html#metodos-especiais). |
| **Módulo** | Arquivo `.py` cujo conteúdo pode ser usado por outros arquivos. Veja [O que são módulos](/modulos/08-modulos-pacotes/01-o-que-sao-modulos.html). |
| **MRO** | *Method resolution order*: a ordem das classes em que o Python procura um atributo ou método. Veja [Herança](/modulos/05-poo/10-heranca.html#como-funciona). |
| **Mutável** | Que pode ser alterado depois de criado, como listas e dicionários. Veja [Mutabilidade](/modulos/03-estruturas-de-dados/14-mutabilidade.html). |
| **Número mágico** | Valor escrito no meio do código sem um nome que explique o que significa. |
| **Objeto** | Valor que reúne dados e operações. Em Python, todo valor é um objeto. Veja [O que é POO](/modulos/05-poo/01-o-que-e-poo.html). |
| **Operador** | Símbolo ou palavra que realiza uma operação, como `+` ou `and`. Os valores envolvidos são os operandos. |
| **Pacote** | Pasta de módulos com um `__init__.py`. Também é o nome do que o pip instala. Veja [Pacotes](/modulos/08-modulos-pacotes/04-pacotes.html). |
| **Parâmetro** | Nome, na definição de uma função, que receberá o valor enviado na chamada. Veja [Parâmetro e argumento](/modulos/04-funcoes/02-def-e-parametros.html#parametro-e-argumento). |
| **Pasta de trabalho** | Pasta em que o terminal está ao executar o programa, e da qual partem os caminhos relativos. Veja [Leitura de arquivos](/modulos/06-strings-datas-arquivos/06-leitura-de-arquivos.html#onde). |
| **PATH** | Lista de pastas em que o sistema procura os comandos digitados no terminal. |
| **PEP** | *Python Enhancement Proposal*: documento que propõe ou descreve uma decisão sobre a linguagem. |
| **Pilha** | Coleção em que o último item a entrar é o primeiro a sair. |
| **pip** | Programa que baixa e instala pacotes do PyPI. Veja [pip e PyPI](/modulos/08-modulos-pacotes/09-pip-pypi.html). |
| **Polimorfismo** | Usar objetos de tipos diferentes do mesmo modo, com cada um respondendo a seu modo. Veja [Polimorfismo](/modulos/05-poo/12-polimorfismo.html). |
| **Ponto de código** | Número que identifica um caractere no Unicode. Veja [Manipulação avançada de strings](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html#por-que-existe). |
| **Ponto de parada** | Linha marcada no editor em que o depurador pausa o programa, para que se vejam as variáveis. Veja [Depurar com o VS Code](/modulos/02-fundamentos/24-desenvolvimento-de-algoritmos.html#depurador). |
| **Ponto flutuante** | Forma de representar números com parte fracionária e precisão limitada, usada pelo tipo `float`. Veja [Decimais](/modulos/02-fundamentos/06-decimais.html). |
| **Precedência** | Ordem em que os operadores de uma expressão são avaliados. Veja [Precedência](/modulos/02-fundamentos/12-precedencia.html). |
| **Prompt** | Texto que indica que o terminal ou o interpretador espera um comando, como `>>>`. |
| **Propagação** | Caminho de uma exceção, de cada função para a que a chamou, até ser capturada ou encerrar o programa. Veja [Quando capturar e quando propagar](/modulos/07-excecoes/07-capturar-ou-propagar.html). |
| **Property** | Método acessado como se fosse um atributo, sem parênteses. Veja [Properties](/modulos/05-poo/08-properties.html). |
| **Protocolo** | Descrição dos métodos que um objeto precisa ter, sem exigir herança. Veja [Duck typing e protocolos](/modulos/05-poo/19-duck-typing.html#protocolos). |
| **PyPI** | *Python Package Index*: o repositório público de pacotes de Python. Veja [pip e PyPI](/modulos/08-modulos-pacotes/09-pip-pypi.html). |
| **pyproject.toml** | Arquivo que descreve um projeto: nome, versão, dependências e configurações. Veja [pyproject.toml](/modulos/08-modulos-pacotes/11-dependencias.html#pyproject). |
| **Recursão** | Técnica em que uma função chama a si mesma para resolver uma versão menor do problema. Veja [Funções recursivas](/modulos/04-funcoes/10-recursao.html). |
| **Refatorar** | Melhorar a estrutura do código sem mudar o que ele faz. Veja [Organização de funções](/modulos/04-funcoes/13-organizacao.html#exemplo-pratico). |
| **Referência** | Ligação entre um nome e um objeto na memória. Veja [Referências de objetos](/modulos/03-estruturas-de-dados/15-referencias.html). |
| **REPL** | Modo interativo que lê uma instrução, executa, mostra o resultado e repete. |
| **Script** | Programa em um arquivo, executado diretamente do começo ao fim. |
| **self** | Nome do primeiro parâmetro dos métodos, que se refere ao objeto em que foram chamados. Veja [Construtores e self](/modulos/05-poo/04-init-e-self.html). |
| **Sentinela** | Valor especial que indica o fim de uma sequência de leituras. |
| **Serialização** | Conversão de um objeto em uma sequência que pode ser gravada ou transmitida. O inverso é a desserialização. Veja [Serialização e desserialização](/modulos/06-strings-datas-arquivos/12-serializacao.html). |
| **Sinalizador** | Variável booleana que registra se algo aconteceu. Também chamada de *flag*. |
| **Sintaxe** | Regras de escrita de uma linguagem. |
| **Slicing** | Extração de parte de uma sequência, como em `texto[0:3]`. |
| **Sobrescrita** | Definir, na subclasse, a própria versão de um método herdado. Veja [Sobrescrita de métodos](/modulos/05-poo/11-sobrescrita.html). |
| **String** | Valor de texto, escrito entre aspas. |
| **Subclasse** | Classe que herda de outra, chamada de superclasse. Veja [Herança e super()](/modulos/05-poo/10-heranca.html). |
| **Terminal** | Janela em que se controla o computador digitando comandos. |
| **timedelta** | Tipo que representa uma duração, resultado da subtração de duas datas. Veja [timedelta e cálculos com datas](/modulos/06-strings-datas-arquivos/05-timedelta.html). |
| **Tipo** | Classificação de um valor, que define o que ele representa e quais operações aceita. Veja [Tipos de dados](/modulos/02-fundamentos/04-tipos-de-dados.html). |
| **TOML** | Formato de texto para configurações, com seções, tipos e comentários. Veja [TOML](/modulos/08-modulos-pacotes/11-dependencias.html#toml). |
| **Traceback** | Relatório de erro do Python, com o caminho até a linha que falhou. Veja [Erros](/modulos/01-introducao/12-erros.html). |
| **Tupla** | Sequência ordenada e imutável de valores (`tuple`). Veja [Tuplas](/modulos/03-estruturas-de-dados/05-tuplas.html). |
| **Type hint** | Anotação que informa o tipo esperado de um parâmetro, resultado ou variável. Não é verificada na execução. Veja [Type hints](/modulos/04-funcoes/12-type-hints.html). |
| **Unicode** | Tabela que atribui um número a cada caractere de quase todas as escritas. Veja [Manipulação avançada de strings](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html#por-que-existe). |
| **UTF-8** | Codificação padrão da atualidade, que representa todo o Unicode com 1 a 4 bytes por caractere. Veja [De texto para bytes](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html#bytes). |
| **Validação** | Verificação de que um dado atende às condições necessárias antes do uso. Veja [Validação](/modulos/02-fundamentos/23-validacao.html). |
| **Variável** | Nome que se refere a um valor na memória. |
| **Variável de ambiente** | Par de nome e texto que o sistema operacional entrega a um programa quando ele começa. Veja [Variáveis de ambiente](/modulos/08-modulos-pacotes/13-variaveis-de-ambiente.html). |
| **Variável global** | Variável criada fora de todas as funções. Veja [Escopo local e global](/modulos/04-funcoes/07-escopo.html). |
| **Variável local** | Variável criada dentro de uma função, que existe só durante a chamada. Veja [Escopo local e global](/modulos/04-funcoes/07-escopo.html). |
| **Versionamento semântico** | Convenção em que cada número da versão diz o tipo da mudança: maior, menor ou correção. Veja [Versões](/modulos/08-modulos-pacotes/09-pip-pypi.html#versoes). |

=== referencias.html | Referências técnicas | Fontes oficiais usadas nesta documentação e em que momento consultar cada uma.
Aprender a ler documentação oficial faz parte do nível júnior. No começo ela parece densa. Use esta documentação para entender o conceito e a oficial para confirmar detalhes.

## Python {#python}

| Fonte | Quando consultar |
|---|---|
| [Documentação do Python em português](https://docs.python.org/pt-br/3/) | Ponto de partida para qualquer dúvida sobre a linguagem |
| [Tutorial oficial](https://docs.python.org/pt-br/3/tutorial/index.html) | Segunda explicação para os fundamentos |
| [Funções embutidas](https://docs.python.org/pt-br/3/library/functions.html) | Parâmetros exatos de `print`, `input`, `len` e outras |
| [Biblioteca padrão](https://docs.python.org/pt-br/3/library/index.html) | Saber se já existe um módulo para o que você precisa |
| [Referência da linguagem](https://docs.python.org/pt-br/3/reference/index.html) | Regras formais, quando a dúvida é sobre um caso raro |
| [Glossário oficial](https://docs.python.org/pt-br/3/glossary.html) | Definições precisas de termos |
| [Novidades por versão](https://docs.python.org/pt-br/3/whatsnew/index.html) | Descobrir quando um recurso surgiu |

## Estilo e convenções {#estilo}

- [PEP 8](https://peps.python.org/pep-0008/): guia de estilo do código Python.
- [PEP 257](https://peps.python.org/pep-0257/): convenções para docstrings.
- [PEP 20](https://peps.python.org/pep-0020/): os princípios de projeto da linguagem.

## Ferramentas {#ferramentas}

- [Python no VS Code](https://code.visualstudio.com/docs/languages/python): edição, execução e depuração.
- [pytest](https://docs.pytest.org/en/stable/): testes automatizados.
- [Git](https://git-scm.com/doc): referência e livro oficial.
- [Guia de empacotamento](https://packaging.python.org/pt-br/latest/): pip, ambientes virtuais e distribuição.

## Banco de dados e web {#dados-e-web}

- [SQLite](https://www.sqlite.org/docs.html): SQL aceito pelo banco e seus limites.
- [Módulo sqlite3](https://docs.python.org/pt-br/3/library/sqlite3.html): uso do SQLite em Python.
- [FastAPI](https://fastapi.tiangolo.com/pt/): tutorial e referência.
- [Flask](https://flask.palletsprojects.com/en/stable/): guia do usuário e API.
- [HTTP no MDN](https://developer.mozilla.org/pt-BR/docs/Web/HTTP): métodos, cabeçalhos e códigos de status.

## Referência didática {#referencia-didatica}

A organização do conteúdo é inspirada na [documentação de C# do Microsoft Learn](https://learn.microsoft.com/pt-br/dotnet/csharp/). Os textos, exemplos e diagramas deste site são próprios.
