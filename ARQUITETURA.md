# Arquitetura do projeto

Site estático: HTML, CSS e JavaScript puros. Abre direto do disco (`index.html`), sem servidor nem dependências.

## Arquivos

| Caminho | Conteúdo | Editar? |
|---|---|---|
| `index.html`, `trilha.html`, `projetos.html`, `glossario.html`, `referencias.html` | Páginas gerais | Não: geradas de `fontes/00-site.md` |
| `modulos/<módulo>/*.html` | Um arquivo por capítulo | Não: gerados de `fontes/<módulo>.md` |
| `fontes/*.md` | Texto de todas as páginas | **Sim** |
| `assets/js/conteudo.js` | Mapa do site: módulos, capítulos e ordem | **Sim** |
| `assets/css/estilo.css` | Cores, tipografia, layout e diagramas | **Sim** |
| `assets/js/app.js` | Menu, índice da página, busca, capítulos e exercícios marcados, cópia do progresso, blocos de código e rastreador | Sim |
| `assets/js/destaque.js` | Realce de sintaxe | Sim |
| `assets/js/indice-busca.js` | Índice de busca | Não: gerado |
| `ferramentas/construir.py` | Gera páginas e índice | |
| `ferramentas/verificar.py` | Testa exemplos, etapas dos projetos, links, âncoras e mapa. Com `--externos`, também os links para outros sites | |
| `revisao/` | Análises do conteúdo e o que foi feito a respeito | Não faz parte do site |

## Acrescentar ou alterar um capítulo

1. Escreva em `fontes/`. Cada página começa com `=== caminho.html | Título | Resumo`.
2. Em `conteudo.js`, acrescente `"arquivo": "nome.html"` ao capítulo. Sem isso ele aparece como previsto.
3. Execute:

```
python ferramentas/construir.py
python ferramentas/verificar.py
```

## Formato das fontes

Markdown básico (títulos `##` a `####` com `{#id}` opcional, listas de um nível, tabelas, `código`, **negrito**, links). Links iniciados por `/` partem da raiz do site. HTML e SVG são aceitos em blocos sem linhas vazias no meio.

| Marcação | Resultado |
|---|---|
| `:::nota Título` … `:::` | Caixa. Tipos: `nota`, `atencao`, `pratica`, `importante`, `analogia` |
| `:::exercicio basico Título` … `:::` | Exercício. Níveis: `basico`, `intermediario`, `desafiador` |
| `:::solucao` … `:::` | Resolução recolhida. Aceita um título próprio: `:::solucao Travou? Uma dica` |
| `:::rastreador` + bloco `python` + bloco `passos` + `:::` | Execução passo a passo. Escreva só uma explicação por linha: valores e saída são obtidos executando o código. As variáveis de uma função aparecem como `funcao: nome` e, em recursões, como `funcao (2ª): nome`. Objetos sem `__repr__` próprio aparecem numerados, como `Produto #1 (nome='Café')`, e o corpo de uma classe conta como um só passo. Evite comprehensions, que geram passos extras |

Blocos de código: `python`, `repl`, `saida`, `sessao`, `terminal`, `sql`, `json`, `texto`. Atributos do bloco `python`:

- `arquivo="loja.py"`: nome exibido e usado na execução;
- `entrada="Ana|30"`: respostas para `input()`, separadas por `|`;
- `erro="TypeError"`: o exemplo deve falhar com esse erro;
- `pular="1"`: não executar (também vale para `repl`, `saida` e `sessao`);
- `requer="emoji"`: só executar se esse pacote de terceiros estiver instalado.

Um bloco `saida` logo depois de um `python` é comparado com a saída real.

Arquivos de dados, nos demais blocos (`texto`, `json`...):

- `arquivo="notas.txt"`: o conteúdo é colocado na pasta de todos os exemplos seguintes da página;
- `gerado="saida.csv"`: depois de um `python`, é comparado com o arquivo que o exemplo criou.

Cada exemplo roda em uma pasta temporária própria, só com esses arquivos.

Nos projetos, os blocos `pular="1"` das etapas também são testados, desde que a página use estes nomes: o programa sempre com o mesmo `arquivo`, e as conferências em `arquivo="conferencia.py"`, a primeira delas com o `import`. O verificador acrescenta uma etapa por vez, executa a conferência acumulada, compara as etapas com a solução completa e executa `testes.py` e os desafios.

Uma página também pode alterar o programa de outra, como a refatoração do módulo 7:

- `base="06-strings-datas-arquivos/17-projeto-financeiro.html"`, em um bloco `python` qualquer: as etapas partem da solução completa daquela página. Em cada etapa, o que tem o mesmo nome é substituído, e o que é novo é acrescentado. Em uma classe, só mudam o cabeçalho e os métodos mostrados;
- `troca="financas.py"`, em um bloco `texto` com as linhas `Localizar:` e `Substituir por:`: aplica a substituição ao programa inteiro e acusa se não houver o que trocar.

Programas com vários arquivos e programas de terminal, a partir do módulo 8:

- `modulo="1"`, em um bloco `python` com `arquivo`: não executa. O conteúdo vira um arquivo da pasta de todos os exemplos seguintes da página, e um bloco posterior com o mesmo `arquivo` o substitui;
- `modulo="proximo"`: o mesmo, mas só para o exemplo seguinte. Serve para mostrar defeitos;
- `modulo="altera"`: aplica o trecho ao arquivo já mostrado, como nas páginas com `base`. Se depois a página mostrar o arquivo inteiro com `modulo="1"`, o verificador acusa qualquer diferença;
- bloco `sessao`: cada linha que começa com `> ` é um comando executado de verdade, e a tela toda é comparada. Aceita `python ...`, `$env:NOME = "valor"`, `Remove-Item Env:NOME` e `echo $LASTEXITCODE`. Nunca use ali um comando que instale pacotes ou grave fora da pasta: nesses casos, `pular="1"`;
- `quando="pronto"`: usa os arquivos como ficaram no fim da página, e permite mostrar o programa em uso antes de construí-lo.

Nessas páginas, os blocos `conferencia.py` são acumulados sozinhos, com os módulos escritos até ali, e dispensam `pular="1"`.

Ao escrever um módulo, `python ferramentas/verificar.py --so=08` executa só os exemplos dele. Antes de entregar, execute a verificação inteira.

## Padrão didático de cada capítulo

O que é, por que existe, como funciona, sintaxe, exemplo básico, exemplo prático, análise do código, erros comuns, boas práticas, exercícios e conteúdos relacionados (com a documentação oficial). Seções que não se aplicam ao assunto são omitidas. Cada módulo termina com uma página de exercícios em três níveis.

Regras adotadas depois da [análise dos módulos 1 a 6](revisao/analise-modulos-1-a-6.md):

- **Prática conforme o peso do assunto.** Um capítulo central tem de três a cinco exercícios básicos, e a maioria pede que se escreva código. Um capítulo conceitual pode ter um só.
- **Nada antes da hora.** Ao escrever um exercício, liste o que a solução usa (`if`, `for`, `lambda`, `class`...) e confirme que já foi ensinado. Um recurso adiantado recebe uma frase de explicação no lugar.
- **O texto só promete o que o código faz.** Para cada requisito ou afirmação, tente violá-lo com um dado absurdo. O teste que falhou entra no capítulo.
- **Revisão no começo.** O primeiro capítulo de cada módulo abre com "Antes de começar": três exercícios do módulo anterior.
- **Dica antes da solução** em cada etapa de projeto e nos desafios longos.
- **Opcional é opcional.** O que não é necessário para seguir leva a nota "Opcional na primeira leitura".
- **Cenários e formatos variados.** Nem tudo é dinheiro, e nem todo projeto é um cadastro com menu. O próximo projeto deve ter outro formato, como um processador de arquivos.

## Regras visuais

- Amarelo significa "você está aqui" (capítulo atual, linha em execução, progresso) ou o ponto em foco de um diagrama.
- Diagramas usam as classes `d-*` do CSS para acompanhar os temas claro e escuro.
- Toda ilustração explica um conceito. Nada decorativo.

## Situação

| Entrega | Situação |
|---|---|
| 1. Estrutura | Concluída |
| 2. Documentação | Módulos 1 a 8 concluídos (138 capítulos, com cinco projetos numerados, um de prática e uma refatoração guiada). Os seis primeiros já passaram pela análise. Módulos 9 a 15 pendentes, com 104 capítulos mapeados em `conteudo.js` |
| 3. Revisão | Verificação automática disponível. Revisão final depois do último módulo |
