=== modulos/05-poo/01-o-que-e-poo.html | O que é POO e por que ela existe | Juntar dados e as operações que cuidam deles em uma coisa só: o objeto.
## Antes de começar {#antes-de-comecar}

Três problemas do módulo 4, para resolver sem consultar. Se dois deles travarem, revise os capítulos indicados antes de seguir.

:::exercicio basico Aquecimento: encurtar um texto
Escreva `encurtar(texto, limite=12)`. Se o texto passar do limite, devolva o começo dele seguido de `...`. Se não, devolva-o inteiro.

:::solucao
```python
def encurtar(texto, limite=12):
    if len(texto) <= limite:
        return texto
    return texto[:limite] + "..."


print(encurtar("Python"))
print(encurtar("Programação orientada a objetos"))
```

```saida
Python
Programação ...
```

Para revisar: [parâmetros padrão](/modulos/04-funcoes/05-parametros-padrao.html) e [return](/modulos/04-funcoes/03-return.html).
:::
:::

:::exercicio basico Aquecimento: o maior, ou nada
Escreva `maior(numeros)`, sem usar `max`. Para uma lista vazia, devolva `None`. Confira com três `assert`.

:::solucao
```python
def maior(numeros):
    if not numeros:
        return None
    escolhido = numeros[0]
    for numero in numeros:
        if numero > escolhido:
            escolhido = numero
    return escolhido


assert maior([3, 9, 5]) == 9
assert maior([-4, -2]) == -2
assert maior([]) is None
print("Tudo certo")
```

```saida
Tudo certo
```

Para revisar: [assert](/modulos/04-funcoes/03-return.html#assert).
:::
:::

:::exercicio basico Aquecimento: classificação
Ordene `[{"nome": "Ana", "pontos": 7}, {"nome": "Rui", "pontos": 9}]` do maior para o menor número de pontos.

:::solucao
```python
atletas = [{"nome": "Ana", "pontos": 7}, {"nome": "Rui", "pontos": 9}]
for atleta in sorted(atletas, key=lambda a: a["pontos"], reverse=True):
    print(atleta["nome"], atleta["pontos"])
```

```saida
Rui 9
Ana 7
```

Para revisar: [lambda](/modulos/04-funcoes/09-lambda.html#ordenacao).
:::
:::

## O que é {#o-que-e}

**Programação orientada a objetos** (POO) é um modo de organizar programas em torno de **objetos**. Um objeto reúne duas coisas:

- **estado**: os dados que ele guarda, chamados de **atributos**;
- **comportamento**: as operações que ele sabe fazer, chamadas de **métodos**.

Você usa objetos desde o primeiro módulo. Um texto guarda letras e sabe fazer `upper()`. Uma lista guarda itens e sabe fazer `append()`. Neste módulo, você cria os seus próprios tipos.

```python
class Conta:
    def __init__(self, titular: str, saldo: float = 0) -> None:
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor: float) -> None:
        self.saldo += valor


ana = Conta("Ana", 100)
ana.depositar(50)
print(ana.titular, ana.saldo)
```

```saida
Ana 150
```

Não se preocupe com cada palavra agora. Os próximos capítulos explicam `class`, `__init__` e `self` um a um. Observe só o resultado: `ana` guarda os próprios dados e sabe depositar.

## Classe e objeto {#classe-e-objeto}

- **Classe** é a descrição: que atributos e métodos existem.
- **Objeto**, ou **instância**, é cada elemento criado a partir dela, com os próprios valores.

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="A classe Conta descreve titular, saldo e depositar. Dela são criados dois objetos, cada um com o próprio titular e saldo">
<rect class="d-azul" x="20" y="45" width="220" height="140" rx="6"/><text class="meio forte" x="130" y="70">classe Conta</text><path class="d-linha" d="M20 82H240"/><text class="mono" x="36" y="106">titular</text><text class="mono" x="36" y="128">saldo</text><path class="d-linha" d="M20 142H240"/><text class="mono" x="36" y="167">depositar()</text>
<path class="d-seta" d="M240 95L437 58"/><path class="d-seta" d="M240 135L437 172"/><text class="meio peq" x="335" y="62">Conta("Ana", 100)</text><text class="meio peq" x="335" y="182">Conta("Rui", 20)</text>
<rect class="d-aqui" x="440" y="15" width="230" height="90" rx="6"/><text class="meio forte" x="555" y="38">objeto ana</text><text class="mono" x="458" y="66">titular = 'Ana'</text><text class="mono" x="458" y="88">saldo = 100</text>
<rect class="d-aqui" x="440" y="130" width="230" height="90" rx="6"/><text class="meio forte" x="555" y="153">objeto rui</text><text class="mono" x="458" y="181">titular = 'Rui'</text><text class="mono" x="458" y="203">saldo = 20</text>
</svg><figcaption>A classe existe uma vez. Os objetos podem ser milhares, cada um com o próprio estado.</figcaption></figure>

:::analogia Comparação: formulário e formulários preenchidos
A classe é o modelo do formulário: diz que há um campo para nome e outro para data. Cada formulário preenchido é um objeto. Preencher um não altera os outros, e mudar o modelo afeta os próximos. A comparação termina aí: um formulário de papel não faz nada, e um objeto também tem comportamento.
:::

## Por que existe {#por-que-existe}

No [projeto do módulo 4](/modulos/04-funcoes/15-projeto-cadastro.html), quase todas as funções recebiam o mesmo dicionário `cadastro`. Os dados estavam em um lugar, e as operações, em outro. Isso traz três dificuldades quando o programa cresce:

1. **Nada liga os dados às operações.** Quem encontra o dicionário não sabe que existe uma função correta para alterá-lo.
2. **Qualquer trecho pode quebrar as regras.** `conta["saldo"] = -500` é aceito sem reclamação.
3. **Os nomes se acumulam.** `sacar_conta`, `sacar_carteira`, `listar_contas`, `listar_clientes`.

Com objetos, a operação pertence ao dado (`conta.sacar(50)`), as regras ficam junto do que protegem, e cada classe tem o próprio espaço de nomes.

## As quatro ideias centrais {#pilares}

| Ideia | Em uma frase | Capítulo |
|---|---|---|
| **Encapsulamento** | O objeto cuida do próprio estado, e os outros pedem em vez de mexer | [7](07-encapsulamento.html) |
| **Abstração** | Quem usa vê o que o objeto faz, e não como | [9](09-abstracao.html) |
| **Herança** | Uma classe pode ser criada a partir de outra, reaproveitando o que ela tem | [10](10-heranca.html) |
| **Polimorfismo** | Objetos diferentes respondem ao mesmo pedido, cada um a seu modo | [12](12-polimorfismo.html) |

Elas costumam ser chamadas de pilares da POO. São ferramentas para um objetivo: **permitir que o programa mude sem desmoronar**.

## Em Python, tudo é objeto {#tudo-e-objeto}

```python
print(type(5))
print((5).bit_length())
print(type("oi"), type([1]), type(print))
```

```saida
<class 'int'>
3
<class 'str'> <class 'list'> <class 'builtin_function_or_method'>
```

Números, textos e até funções têm tipo, atributos e métodos. `int`, `str` e `list` são classes. Escrever `class Conta` acrescenta um tipo ao lado deles.

Isso não obriga você a criar classes. Python permite misturar funções, dicionários e classes no mesmo programa, e bons programas fazem isso.

## Exemplo prático: um termostato {#exemplo-pratico}

```python arquivo="termostato.py"
class Termostato:
    """Controla a temperatura desejada, sempre entre 16 e 30 graus."""

    def __init__(self, ambiente: str, desejada: int = 23) -> None:
        self.ambiente = ambiente
        self.desejada = desejada

    def aumentar(self) -> None:
        self.desejada = min(self.desejada + 1, 30)

    def diminuir(self) -> None:
        self.desejada = max(self.desejada - 1, 16)

    def acao_para(self, temperatura_atual: float) -> str:
        if temperatura_atual > self.desejada + 1:
            return "resfriar"
        if temperatura_atual < self.desejada - 1:
            return "aquecer"
        return "manter"


sala = Termostato("Sala")
quarto = Termostato("Quarto", 20)
for _ in range(10):
    sala.aumentar()
quarto.diminuir()

for aparelho in (sala, quarto):
    print(f"{aparelho.ambiente}: {aparelho.desejada}°, com 25° deve {aparelho.acao_para(25)}")
```

```saida
Sala: 30°, com 25° deve aquecer
Quarto: 19°, com 25° deve resfriar
```

**Análise.**

- Os dois aparelhos usam o mesmo código e têm estados independentes.
- `sala.aumentar()` foi chamado dez vezes, e a temperatura parou em 30. A regra está **dentro** do objeto, e quem o usa não precisa conhecê-la.
- O `for` percorre objetos como percorreria números. Eles podem ficar em listas e dicionários e ser enviados a funções.

## Quando não usar classes {#quando-nao-usar}

- Um cálculo que recebe valores e devolve um resultado é uma **função**.
- Um script curto, que lê, transforma e grava, raramente precisa de classes.
- Uma classe com `__init__` e um único método costuma ser uma função disfarçada.

Use uma classe quando houver **estado que muda ao longo do tempo** e **regras** sobre como pode mudar, ou quando vários dados formam um conceito do problema: um pedido, um aluno, uma reserva.

## Erros comuns {#erros-comuns}

**Confundir a classe com o objeto.** `Conta` é a descrição e não tem saldo. `Conta("Ana")` cria um objeto, que tem.

**Criar classes para tudo.** Mais classes não significam um código melhor. O critério é o problema, e não a técnica.

**Decorar os pilares sem usá-los.** Em entrevistas, a definição ajuda. No trabalho, importa reconhecer qual problema cada um resolve.

## Boas práticas {#boas-praticas}

- Comece pelos dados e pelas regras do problema. As classes aparecem nos substantivos que têm comportamento.
- Dê às classes nomes no singular, com iniciais maiúsculas: `Conta`, `ItemDePedido`.

## Exercícios {#exercicios}

:::exercicio basico Classe ou objeto?
Classifique: (1) `str`; (2) `"Python"`; (3) `[1, 2]`; (4) `Termostato`; (5) `Termostato("Sala")`; (6) `list`.

:::solucao
Classes: 1, 4 e 6. Objetos: 2, 3 e 5. Uma regra que ajuda: `type(objeto)` devolve a classe dele, como em `type("Python")`, que é `str`.
:::
:::

:::exercicio intermediario Encontre os objetos
Um sistema de cinema precisa vender ingressos de sessões e impedir que a mesma poltrona seja vendida duas vezes. Liste duas ou três classes, com o estado e o comportamento de cada uma. Não escreva código.

:::solucao
Uma possibilidade:

| Classe | Estado | Comportamento |
|---|---|---|
| `Filme` | título, duração, classificação | informar se é permitido para uma idade |
| `Sessao` | filme, horário, poltronas ocupadas | vender uma poltrona, listar as livres |
| `Ingresso` | sessão, poltrona, preço | mostrar os dados |

A regra "não vender duas vezes" fica em `Sessao`, porque é ela que conhece as poltronas ocupadas. Decidir **quem é responsável por cada regra** é a parte mais importante da modelagem.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Programação procedural e orientada a objetos](02-procedural-e-oo.html)
- [Paradigmas em Python](/modulos/01-introducao/09-o-que-e-python.html)
- Documentação oficial: [classes](https://docs.python.org/pt-br/3/tutorial/classes.html) e [objetos, valores e tipos](https://docs.python.org/pt-br/3/reference/datamodel.html#objects-values-and-types)

=== modulos/05-poo/02-procedural-e-oo.html | Programação procedural e orientada a objetos | O mesmo problema resolvido dos dois modos, o que muda e como escolher.
## O que é {#o-que-e}

- Na programação **procedural**, o programa é uma sequência de funções que recebem dados, os transformam e devolvem resultados. Foi o que você fez até o módulo 4.
- Na **orientada a objetos**, os dados e as funções que cuidam deles formam objetos, e o programa é a colaboração entre eles.

Nenhuma é superior. São duas respostas para a mesma pergunta: **onde colocar cada parte do código?**

## O mesmo problema, dois modos {#comparacao}

Uma conta que não pode ficar negativa. Primeiro, com funções e dicionário:

```python
def criar_conta(titular: str, saldo: float = 0) -> dict:
    return {"titular": titular, "saldo": saldo}


def sacar(conta: dict, valor: float) -> bool:
    if valor <= 0 or valor > conta["saldo"]:
        return False
    conta["saldo"] -= valor
    return True


ana = criar_conta("Ana", 100)
print(sacar(ana, 30), ana["saldo"])
print(sacar(ana, 500), ana["saldo"])
```

```saida
True 70
False 70
```

Agora, com uma classe:

```python
class Conta:
    def __init__(self, titular: str, saldo: float = 0) -> None:
        self.titular = titular
        self.saldo = saldo

    def sacar(self, valor: float) -> bool:
        if valor <= 0 or valor > self.saldo:
            return False
        self.saldo -= valor
        return True


ana = Conta("Ana", 100)
print(ana.sacar(30), ana.saldo)
print(ana.sacar(500), ana.saldo)
```

```saida
True 70
False 70
```

A lógica é a mesma. Mudou a **posição** das coisas:

| Procedural | Orientada a objetos |
|---|---|
| `criar_conta("Ana", 100)` | `Conta("Ana", 100)` |
| `sacar(conta, 30)` | `conta.sacar(30)` |
| `conta["saldo"]` | `conta.saldo` |
| O primeiro parâmetro é o dicionário | O primeiro parâmetro é `self`, o próprio objeto |
| O tipo é `dict`, como qualquer outro | O tipo é `Conta` |

`self` não é mágica: é o parâmetro `conta` da versão procedural, preenchido automaticamente com o objeto à esquerda do ponto.

<figure class="diagrama"><svg viewBox="0 0 700 220" role="img" aria-label="No modo procedural, várias funções acessam os mesmos dados; no orientado a objetos, os métodos ficam dentro do objeto, em volta dos dados">
<text class="forte" x="20" y="24">Procedural</text>
<rect class="d-caixa" x="20" y="45" width="110" height="34" rx="6"/><text class="meio mono" x="75" y="67">sacar()</text><rect class="d-caixa" x="20" y="95" width="110" height="34" rx="6"/><text class="meio mono" x="75" y="117">depositar()</text><rect class="d-caixa" x="20" y="145" width="110" height="34" rx="6"/><text class="meio mono" x="75" y="167">extrato()</text>
<path class="d-seta" d="M130 62L217 98"/><path class="d-seta" d="M130 112H217"/><path class="d-seta" d="M130 162L217 126"/>
<rect class="d-aqui" x="220" y="85" width="100" height="54" rx="6"/><text class="meio" x="270" y="117">dados</text><text class="meio peq" x="170" y="208">qualquer código pode alterar os dados</text>
<path class="d-guia" d="M355 20V200"/>
<text class="forte" x="385" y="24">Orientada a objetos</text>
<rect class="d-azul" x="385" y="45" width="290" height="134" rx="10"/><text class="meio mono" x="450" y="75">sacar()</text><text class="meio mono" x="610" y="75">depositar()</text><text class="meio mono" x="530" y="168">extrato()</text>
<rect class="d-aqui" x="480" y="90" width="100" height="50" rx="6"/><text class="meio" x="530" y="120">dados</text><text class="meio peq" x="530" y="208">os métodos são o caminho até os dados</text>
</svg><figcaption>A diferença não está na quantidade de código, e sim em saber quem pode alterar o quê.</figcaption></figure>

## O que se ganha e o que se paga {#ganhos-e-custos}

| | Funções e dicionários | Classes |
|---|---|---|
| Começar | Imediato | Exige projetar antes |
| Descobrir as operações | Procurar no arquivo | Digitar `conta.` no editor |
| Erro no nome de um campo | `KeyError`, só na execução | O editor aponta antes |
| Proteger regras | Depende de disciplina | A classe concentra as regras |
| Variações do mesmo conceito | `if tipo == ...` espalhado | Cada classe responde a seu modo |
| Transformar dados em lote | **Mais simples** | Pode ser cerimônia demais |

## Do cadastro com funções ao cadastro com classe {#cadastro}

No módulo 4, você escreveu `incluir(cadastro, ...)`, `buscar(cadastro, ...)` e `excluir(cadastro, ...)`. Esta versão resumida mostra a mudança:

```python arquivo="cadastro.py"
class Cadastro:
    """Guarda usuários e garante que não haja e-mails repetidos."""

    def __init__(self) -> None:
        self.proximo_id = 1
        self.usuarios: dict[int, dict] = {}

    def incluir(self, nome: str, email: str) -> str:
        """Inclui um usuário. Devolve o problema, se houver."""
        email = email.strip().lower()
        if self.email_em_uso(email):
            return f"O e-mail {email} já está em uso."
        self.usuarios[self.proximo_id] = {"nome": nome, "email": email}
        self.proximo_id += 1
        return ""

    def email_em_uso(self, email: str) -> bool:
        return any(usuario["email"] == email for usuario in self.usuarios.values())

    def buscar(self, trecho: str) -> list[str]:
        return [u["nome"] for u in self.usuarios.values() if trecho.lower() in u["nome"].lower()]


clientes = Cadastro()
fornecedores = Cadastro()
clientes.incluir("Ana Souza", "ana@site.com")
print(clientes.incluir("Outra Ana", "ANA@site.com"))
print(repr(fornecedores.incluir("Ana Souza", "ana@site.com")))
print(clientes.buscar("ana"))
```

```saida
O e-mail ana@site.com já está em uso.
''
['Ana Souza']
```

**Análise.**

- A função `novo_cadastro()` virou o `__init__`. O parâmetro `cadastro`, repetido em todas as funções, virou `self`.
- Existem dois cadastros independentes. O e-mail pode se repetir entre eles, mas não dentro de cada um.
- Cada usuário ainda é um dicionário. Ele também poderia ser um objeto, e o capítulo sobre [dataclasses](18-dataclasses.html) mostra o modo mais curto de fazer isso.
- As funções que não dependem do cadastro, como `limpar_nome` e `simplificar`, **continuariam sendo funções**.

## Como escolher {#como-escolher}

1. Há dados que mudam e regras que precisam ser sempre respeitadas? **Classe.**
2. Várias funções recebem o mesmo dicionário como primeiro parâmetro? **Classe.**
3. Existem variações de um mesmo conceito, com comportamentos diferentes? **Classes.**
4. É só entrada, cálculo e saída? **Função.**
5. É um registro simples, sem regras? **Dataclass**, dicionário ou tupla.

## Erros comuns {#erros-comuns}

**Classe que é só um saco de funções.** Uma classe `Utilidades`, sem estado, com dez métodos sem relação, não é orientação a objetos. Em Python, funções soltas em um arquivo cumprem esse papel.

**Continuar mexendo nos dados por fora.** Escrever a classe `Conta` e fazer `ana.saldo -= 30` em outro arquivo elimina a vantagem dela.

**Converter tudo de uma vez.** Ao reorganizar um programa, transforme um conceito por vez e repita os testes.

## Boas práticas {#boas-praticas}

- Misture os estilos. Objetos para o que tem estado e regras, funções para cálculos.
- Antes de criar uma classe, escreva como você gostaria de **usá-la**. Se a chamada não ficou melhor, talvez a classe não seja necessária.

## Exercícios {#exercicios}

:::exercicio basico Traduza as chamadas
Converta para o estilo de objetos: (1) `adicionar_item(carrinho, "pão", 2)`; (2) `total(carrinho)`; (3) `carrinho = criar_carrinho("Ana")`; (4) `esvaziar(carrinho)`.

:::solucao
```texto
carrinho.adicionar_item("pão", 2)
carrinho.total()
carrinho = Carrinho("Ana")
carrinho.esvaziar()
```

O primeiro argumento passa para a esquerda do ponto, e a função de criação dá lugar à própria classe.
:::
:::

:::exercicio intermediario De funções para classe
Transforme em uma classe `Tarefa`, mantendo o comportamento:

```python
def nova_tarefa(titulo):
    return {"titulo": titulo, "feita": False}

def concluir(tarefa):
    tarefa["feita"] = True

def descrever(tarefa):
    marca = "x" if tarefa["feita"] else " "
    return f"[{marca}] {tarefa['titulo']}"
```

:::solucao
```python
class Tarefa:
    def __init__(self, titulo: str) -> None:
        self.titulo = titulo
        self.feita = False

    def concluir(self) -> None:
        self.feita = True

    def descrever(self) -> str:
        marca = "x" if self.feita else " "
        return f"[{marca}] {self.titulo}"


tarefa = Tarefa("Estudar classes")
print(tarefa.descrever())
tarefa.concluir()
print(tarefa.descrever())
```

```saida
[ ] Estudar classes
[x] Estudar classes
```

`feita` não é parâmetro do `__init__`, porque toda tarefa nasce pendente. Assim, é impossível criar uma tarefa em um estado sem sentido.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Classes, objetos e atributos](03-classes-e-objetos.html)
- [Organização e reutilização de funções](/modulos/04-funcoes/13-organizacao.html)
- Documentação oficial: [uma primeira olhada nas classes](https://docs.python.org/pt-br/3/tutorial/classes.html#a-first-look-at-classes)

=== modulos/05-poo/03-classes-e-objetos.html | Classes, objetos e atributos | Definir uma classe, criar objetos e entender o que o ponto faz.
## O que é {#o-que-e}

Uma **classe** é definida com a palavra `class`. Chamá-la, como se fosse uma função, cria um **objeto** novo. Os dados guardados em um objeto são os **atributos**, acessados com um ponto.

```python
class Livro:
    """Um livro da estante."""


a = Livro()
a.titulo = "Dom Casmurro"
a.paginas = 256

b = Livro()
b.titulo = "Vidas Secas"

print(a.titulo, a.paginas)
print(b.titulo)
```

```saida
Dom Casmurro 256
Vidas Secas
```

A classe mais simples possível tem só uma docstring, ou `pass`. Aqui os atributos foram criados **de fora**, um a um. Isso funciona e serve para entender o mecanismo, mas tem um defeito que veremos adiante.

## Sintaxe {#sintaxe}

```texto
class NomeDaClasse:
    corpo, com 4 espaços de recuo

objeto = NomeDaClasse()
```

- O nome usa iniciais maiúsculas, sem sublinhado: `ContaCorrente`. A PEP 8 chama esse estilo de *CapWords*.
- Não há parênteses na definição, a menos que haja [herança](10-heranca.html).
- Os parênteses na **criação** são obrigatórios. `a = Livro` só daria outro nome à classe.

## O que o ponto faz {#ponto}

| Escrita | Significado |
|---|---|
| `a.titulo` | Procura o atributo `titulo` no objeto `a` |
| `a.titulo = "X"` | Cria ou substitui o atributo |
| `del a.titulo` | Remove o atributo |

Cada objeto mantém os atributos em um dicionário próprio, que pode ser visto com `vars`:

```python
class Livro:
    """Um livro da estante."""


livro = Livro()
livro.titulo = "Vidas Secas"
print(vars(livro))
livro.titulo = "Vidas secas"
livro.lido = True
print(vars(livro))
```

```saida
{'titulo': 'Vidas Secas'}
{'titulo': 'Vidas secas', 'lido': True}
```

`vars` é útil para investigar um objeto. No código comum, use o ponto.

### Quando o atributo não existe {#attributeerror}

```python erro="AttributeError"
class Livro:
    """Um livro da estante."""


livro = Livro()
livro.titulo = "Vidas Secas"
print(livro.titlo)
```

A mensagem costuma sugerir a correção: `'Livro' object has no attribute 'titlo'. Did you mean '.titulo' instead of '.titlo'?`.

Atenção à assimetria: **ler** um nome errado gera erro, mas **atribuir** a um nome errado cria um atributo novo, em silêncio. `livro.titlo = "Outro"` não muda o título.

## O defeito de criar atributos por fora {#defeito}

```python erro="AttributeError"
class Livro:
    """Um livro da estante."""


def descrever(livro: Livro) -> str:
    return f"{livro.titulo}, {livro.paginas} páginas"


b = Livro()
b.titulo = "Vidas Secas"
print(descrever(b))
```

`b` é um `Livro` sem páginas. Nada garante que os objetos da mesma classe tenham os mesmos atributos. A solução é definir todos na criação, com o método `__init__`, assunto do [próximo capítulo](04-init-e-self.html).

## Identidade e tipo {#identidade}

Dois objetos com os mesmos valores continuam sendo dois objetos:

```python
class Livro:
    """Um livro da estante."""


a, b = Livro(), Livro()
a.titulo = b.titulo = "Vidas Secas"
c = a

print(a == b, a is b)
print(a is c)
print(type(a) is Livro, isinstance(a, Livro))
```

```saida
False False
True
True True
```

- Por padrão, `==` entre objetos compara a **identidade**, como `is`. O capítulo 17 mostra como [definir a igualdade](17-len-eq-lt.html).
- `c = a` não cria outro livro. São dois nomes para o mesmo objeto, como em [Referências de objetos](/modulos/03-estruturas-de-dados/15-referencias.html).
- `isinstance(objeto, Classe)` é o modo usual de perguntar o tipo.

### O que aparece ao exibir {#exibir}

`print(a)` mostra algo como `<__main__.Livro object at 0x000001E23FC78C20>`: o arquivo, a classe e o endereço na memória. Não é um erro. É a apresentação padrão, que você poderá [personalizar](16-str-e-repr.html).

## Objetos dentro de estruturas e funções {#em-estruturas}

Objetos são valores como outros quaisquer. Podem ficar em listas, ser ordenados por um atributo e ser enviados a funções:

```python
class Cidade:
    """Uma cidade e a sua população."""


def criar_cidade(nome: str, habitantes: int) -> Cidade:
    cidade = Cidade()
    cidade.nome = nome
    cidade.habitantes = habitantes
    return cidade


cidades = [criar_cidade("Natal", 751_300), criar_cidade("Palmas", 302_700), criar_cidade("Belém", 1_303_400)]
cidades.sort(key=lambda cidade: cidade.habitantes, reverse=True)
print([cidade.nome for cidade in cidades])
print(sum(cidade.habitantes for cidade in cidades))
```

```saida
['Belém', 'Natal', 'Palmas']
2357400
```

A função `criar_cidade` garante que toda cidade tenha os dois atributos. É exatamente o trabalho do `__init__`, só que fora da classe.

## Exemplo prático: comparar aparelhos {#exemplo-pratico}

```python arquivo="aparelhos.py"
class Aparelho:
    """Um eletrodoméstico, com a potência em watts e o uso diário em horas."""


def criar_aparelho(nome: str, potencia: int, horas: float) -> Aparelho:
    aparelho = Aparelho()
    aparelho.nome = nome
    aparelho.potencia = potencia
    aparelho.horas = horas
    return aparelho


def consumo_mensal(aparelho: Aparelho) -> float:
    """Calcula o consumo em kWh para 30 dias."""
    return aparelho.potencia * aparelho.horas * 30 / 1000


casa = [
    criar_aparelho("Geladeira", 150, 10),
    criar_aparelho("Chuveiro", 5500, 0.5),
    criar_aparelho("Televisão", 100, 5),
]
for aparelho in sorted(casa, key=consumo_mensal, reverse=True):
    print(f"{aparelho.nome:<10} {consumo_mensal(aparelho):>6.1f} kWh")
```

```saida
Chuveiro     82.5 kWh
Geladeira    45.0 kWh
Televisão    15.0 kWh
```

**Análise.** Os dados já formam um tipo com nome, e `aparelho.potencia` é mais claro que `aparelho["potencia"]`. Mas `criar_aparelho` e `consumo_mensal` ainda estão fora da classe, embora só façam sentido para aparelhos. Os dois próximos capítulos os levam para dentro.

## Alternativas {#alternativas}

Para agrupar valores sem comportamento, compare:

| Opção | Acesso | Quando usar |
|---|---|---|
| Dicionário | `d["nome"]` | Campos variáveis, dados vindos de JSON |
| Tupla nomeada | `t.nome` | Registro imutável e simples |
| Dataclass | `d.nome` | Registro com tipos definidos, o padrão atual |
| Classe comum | `o.nome` | Há regras e comportamento |

## Erros comuns {#erros-comuns}

**Esquecer os parênteses ao criar.** `a = Livro` e `a.titulo = "X"` gravam o título **na classe**, e todos os livros passam a tê-lo.

**Dar ao objeto o nome da classe.** `Livro = Livro()` faz a classe ficar inacessível. Os nomes de objetos usam minúsculas: `livro = Livro()`.

**Misturar ponto e colchetes.** `livro["titulo"]` gera `TypeError: 'Livro' object is not subscriptable`.

## Boas práticas {#boas-praticas}

- Toda classe merece uma docstring que diga o que um objeto dela representa.
- Defina os atributos na criação, e não ao longo do programa.
- Uma classe deve representar **um** conceito.

## Exercícios {#exercicios}

:::exercicio basico Preveja a saída
```python
class Ponto:
    pass

p = Ponto()
p.x = 1
q = p
q.x = 5
r = Ponto()
r.x = 5
print(p.x, p is q, p == r)
```

:::solucao
Mostra `5 True False`. `q` e `p` são o mesmo objeto, então a alteração aparece nos dois. `r` tem o mesmo valor em `x`, mas é outro objeto, e a comparação padrão é por identidade.
:::
:::

:::exercicio intermediario Atributo fantasma
O programa não dá erro, mas a promoção não funciona. Por quê?

```python
class Produto:
    pass

cafe = Produto()
cafe.preco = 20.0
cafe.preço = 15.0
print(cafe.preco)
```

:::solucao
`preço`, com cedilha, é outro nome, e a atribuição criou um segundo atributo. `vars(cafe)` revela os dois:

```python
class Produto:
    pass


cafe = Produto()
cafe.preco = 20.0
cafe.preço = 15.0
print(vars(cafe))
```

```saida
{'preco': 20.0, 'preço': 15.0}
```

Acentos são permitidos em nomes, mas causam esse tipo de engano. Por isso, evite-os. Em classes, um verificador de tipos aponta atribuições a atributos não declarados.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Construtores: `__init__` e self](04-init-e-self.html)
- [Referências de objetos](/modulos/03-estruturas-de-dados/15-referencias.html)
- Documentação oficial: [objetos de instância](https://docs.python.org/pt-br/3/tutorial/classes.html#instance-objects) e [`vars`](https://docs.python.org/pt-br/3/library/functions.html#vars)

=== modulos/05-poo/04-init-e-self.html | Construtores: __init__ e self | Garantir que todo objeto nasça completo e válido, e entender de uma vez por todas o que é self.
## O que é {#o-que-e}

`__init__` é o método que o Python executa **automaticamente** logo depois de criar um objeto. Sua função é preparar o estado inicial.

```python
class Livro:
    """Um livro da estante."""

    def __init__(self, titulo: str, paginas: int) -> None:
        self.titulo = titulo
        self.paginas = paginas


livro = Livro("Vidas Secas", 176)
print(livro.titulo, livro.paginas)
```

```saida
Vidas Secas 176
```

Agora é impossível criar um livro incompleto. `Livro("Vidas Secas")` gera `TypeError: Livro.__init__() missing 1 required positional argument: 'paginas'`.

Os nomes com dois sublinhados de cada lado indicam **métodos especiais**, que o Python chama em situações definidas. Pronuncia-se "dunder init", de *double underscore*.

## O que é self {#self}

`self` é **o próprio objeto** que está sendo criado ou usado. Em `self.titulo = titulo`, há dois nomes diferentes:

| Trecho | O que é |
|---|---|
| `titulo`, à direita | O parâmetro, uma variável local que desaparece no fim do método |
| `self.titulo`, à esquerda | O atributo, guardado no objeto, que permanece |

No rastreador, cada objeto recebe um número. Repare que `self` é o `Produto #1` em uma chamada e o `Produto #2` na outra:

:::rastreador

```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

a = Produto("Café", 12)
b = Produto("Chá", 8)
a.preco = 15
print(a.preco, b.preco)
```

```passos
A classe é registrada. Nenhum objeto existe ainda.
O Python cria um objeto vazio e chama __init__ com ele em self.
O parâmetro nome é copiado para um atributo do objeto.
O objeto está completo. __init__ termina, e a variável a passa a apontar para ele.
Um segundo objeto é criado. Agora self é outro.
O nome é guardado no segundo objeto. O primeiro não é afetado.
b está completo.
Altera o atributo de um objeto só.
Cada um tem o próprio preço.
```

:::

O nome `self` é uma convenção, e não uma palavra reservada. Qualquer nome funcionaria na primeira posição, mas **use sempre `self`**: todo programador e toda ferramenta esperam isso.

## Como funciona {#como-funciona}

`Livro("Vidas Secas", 176)` faz quatro coisas:

1. cria um objeto vazio do tipo `Livro`;
2. chama `__init__` com esse objeto em `self` e os argumentos nos demais parâmetros;
3. descarta o retorno de `__init__`, que deve ser `None`;
4. devolve o objeto pronto.

Você nunca escreve o argumento de `self`. É por isso que a mensagem de erro fala em "2 positional arguments" quando você acha que enviou um: o objeto também é contado.

:::nota Construtor ou inicializador?
A rigor, quem **constrói** o objeto é outro método, `__new__`, raramente usado. `__init__` recebe o objeto já criado e o inicializa. Na prática, quase todos chamam `__init__` de construtor, e este curso também.
:::

## Valores padrão e atributos calculados {#padroes}

Nem todo atributo precisa ser um parâmetro:

```python
class Pedido:
    def __init__(self, cliente: str, *, urgente: bool = False) -> None:
        self.cliente = cliente
        self.urgente = urgente
        self.itens: list[str] = []
        self.situacao = "aberto"


pedido = Pedido("Ana", urgente=True)
print(vars(pedido))
```

```saida
{'cliente': 'Ana', 'urgente': True, 'itens': [], 'situacao': 'aberto'}
```

- `cliente` é obrigatório. `urgente` é opcional e exige nome.
- `itens` e `situacao` não são parâmetros, porque todo pedido **começa** vazio e aberto.
- A lista é criada **dentro** do `__init__`, e cada pedido ganha a sua. Usar `itens=[]` como padrão causaria a [armadilha dos padrões mutáveis](/modulos/04-funcoes/05-parametros-padrao.html#armadilha).

## Recusar dados inválidos {#validar}

O `__init__` é a porta de entrada do objeto. Se ele recusar dados errados, nenhum objeto inválido existirá. Uma função poderia devolver `False`, mas `__init__` não pode devolver nada. A saída é **interromper com um erro**, usando `raise`:

```python erro="ValueError"
class Produto:
    def __init__(self, nome: str, preco: float) -> None:
        if not nome.strip():
            raise ValueError("O nome não pode ser vazio.")
        if preco < 0:
            raise ValueError(f"Preço inválido: {preco}")
        self.nome = nome.strip()
        self.preco = preco


Produto("Café", -5)
```

O programa para com `ValueError: Preço inválido: -5`. Quem cria o objeto pode tratar o erro com `try` e `except`, os mesmos que você usa desde o módulo 2 para `float(texto)`:

```python
class Produto:
    def __init__(self, nome: str, preco: float) -> None:
        if preco < 0:
            raise ValueError(f"Preço inválido: {preco}")
        self.nome = nome
        self.preco = preco


for preco in (12.5, -5):
    try:
        produto = Produto("Café", preco)
    except ValueError as erro:
        print("Recusado:", erro)
    else:
        print("Criado:", produto.nome, produto.preco)
```

```saida
Criado: Café 12.5
Recusado: Preço inválido: -5
```

- `raise ValueError("mensagem")` sinaliza que o valor recebido não é aceitável.
- `except ValueError as erro` guarda o erro na variável, e exibi-la mostra a mensagem.
- `else` executa quando não houve erro.

O [módulo 7](/modulos/07-excecoes/01-o-que-voce-ja-sabe.html) trata do assunto por completo. Para este módulo, isso basta.

## Exemplo prático: reserva de sala {#exemplo-pratico}

```python arquivo="reserva.py"
class Reserva:
    """Reserva de uma sala em um dia, com início e fim em horas inteiras."""

    def __init__(self, sala: str, inicio: int, fim: int, responsavel: str = "a definir") -> None:
        if not 0 <= inicio < fim <= 24:
            raise ValueError(f"Horário inválido: das {inicio}h às {fim}h.")
        self.sala = sala
        self.inicio = inicio
        self.fim = fim
        self.responsavel = responsavel
        self.duracao = fim - inicio


pedidos = [("Azul", 9, 11, "Lia"), ("Verde", 14, 13, "Rui"), ("Azul", 16, 17)]
reservas = []
for pedido in pedidos:
    try:
        reservas.append(Reserva(*pedido))
    except ValueError as erro:
        print(erro)

for r in reservas:
    print(f"{r.sala}: das {r.inicio}h às {r.fim}h ({r.duracao}h), {r.responsavel}")
```

```saida
Horário inválido: das 14h às 13h.
Azul: das 9h às 11h (2h), Lia
Azul: das 16h às 17h (1h), a definir
```

**Análise.**

- A comparação encadeada confere tudo de uma vez: início a partir de 0, fim até 24 e início antes do fim.
- A validação vem **antes** das atribuições. Um objeto pela metade nunca chega a existir.
- `Reserva(*pedido)` espalha a tupla, como em qualquer função.
- `duracao` foi calculada na criação. Se alguém alterar `fim` depois, ela ficará **desatualizada**. A solução é calculá-la quando for pedida, com um [método](05-metodos.html) ou uma [property](08-properties.html).

## Erros comuns {#erros-comuns}

**Esquecer `self.`** `titulo = titulo` dentro do `__init__` só cria uma variável local, que desaparece. O objeto fica sem o atributo.

**Esquecer `self` nos parâmetros:**

```python erro="TypeError"
class Livro:
    def __init__(titulo):
        titulo.nome = titulo


Livro("Vidas Secas")
```

A mensagem é `Livro.__init__() takes 1 positional argument but 2 were given`. Os dois são o objeto e o texto.

**Errar o nome.** `_init_` ou `__int__` são métodos comuns, que ninguém chama automaticamente. O sintoma é `TypeError: Livro() takes no arguments`.

**Fazer trabalho demais.** Um `__init__` que lê arquivos, pergunta ao usuário ou acessa a internet impede criar o objeto em um teste.

## Boas práticas {#boas-praticas}

- Defina **todos** os atributos no `__init__`, mesmo os que começam vazios ou com `None`. Quem lê a classe conhece o estado completo em um só lugar.
- Valide no início e recuse com uma mensagem que mostre o valor recebido.
- Receba dados prontos. A leitura e a conversão pertencem a quem cria o objeto.

## Exercícios {#exercicios}

:::exercicio basico Música
Crie a classe `Musica`, que recebe título e duração em segundos. Crie duas músicas e mostre o título da mais longa.

:::solucao
```python
class Musica:
    def __init__(self, titulo: str, segundos: int) -> None:
        self.titulo = titulo
        self.segundos = segundos


primeira = Musica("Maré", 214)
segunda = Musica("Neblina", 187)
mais_longa = primeira if primeira.segundos > segunda.segundos else segunda
print(mais_longa.titulo)
```

```saida
Maré
```

Cada `self.x = x` guarda no objeto o que chegou pelo parâmetro.
:::
:::

:::exercicio basico Jogador
Crie `Jogador(nome)`, que começa com 3 vidas e uma lista vazia de itens. Só o nome é informado. Mostre os atributos de um jogador com `vars`.

:::solucao
```python
class Jogador:
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self.vidas = 3
        self.itens: list[str] = []


print(vars(Jogador("Lia")))
```

```saida
{'nome': 'Lia', 'vidas': 3, 'itens': []}
```

Nem todo atributo precisa de um parâmetro. Como a lista é criada dentro do `__init__`, cada jogador tem a sua.
:::
:::

:::exercicio basico Recusar um valor impossível
Crie `Animal(nome, idade)`. Uma idade negativa deve ser recusada com `ValueError`. Confira com `try`.

:::solucao
```python
class Animal:
    def __init__(self, nome: str, idade: int) -> None:
        if idade < 0:
            raise ValueError(f"Idade inválida: {idade}")
        self.nome = nome
        self.idade = idade


print(Animal("Mel", 4).idade)
try:
    Animal("Bob", -1)
except ValueError as erro:
    print(erro)
```

```saida
4
Idade inválida: -1
```

A verificação vem antes das atribuições. Um objeto recusado não chega a existir.
:::
:::

:::exercicio basico Retângulo
Crie `Retangulo`, com base e altura. Se só a base for informada, é um quadrado. Recuse medidas que não sejam positivas.

:::solucao
```python
class Retangulo:
    def __init__(self, base: float, altura: float | None = None) -> None:
        if altura is None:
            altura = base
        if base <= 0 or altura <= 0:
            raise ValueError("As medidas devem ser positivas.")
        self.base = base
        self.altura = altura


print(vars(Retangulo(4, 3)))
print(vars(Retangulo(5)))
```

```saida
{'base': 4, 'altura': 3}
{'base': 5, 'altura': 5}
```

`altura=base` como valor padrão não funcionaria: os padrões são avaliados na definição, quando `base` ainda não existe.
:::
:::

:::exercicio intermediario A lista emprestada
O `or []` abaixo funciona em quase todos os testes. Em qual situação duas turmas passam a dividir a mesma lista?

```python
class Turma:
    def __init__(self, alunos=None):
        self.alunos = alunos or []
```

:::solucao
Quando a lista recebida **não está vazia**, a turma guarda a própria lista de quem chamou:

```python
class Turma:
    def __init__(self, alunos=None):
        self.alunos = alunos or []


a = Turma(["Lia"])
b = Turma(a.alunos)
b.alunos.append("Rui")
print(a.alunos)

c = Turma()
d = Turma(c.alunos)
d.alunos.append("Rui")
print(c.alunos)
```

```saida
['Lia', 'Rui']
[]
```

Com a lista vazia, que é falsa, `or []` cria outra, e o defeito some. Um erro que só aparece às vezes é o mais difícil de encontrar. O correto é copiar sempre: `self.alunos = [] if alunos is None else list(alunos)`.
:::
:::

:::exercicio intermediario Três defeitos
Encontre os problemas:

```python
class Turma:
    def __init__(self, nome, alunos=[]):
        nome = nome
        self.alunos = alunos
        return self
```

:::solucao
1. `nome = nome` não cria atributo. Falta `self.nome = nome`.
2. `alunos=[]` é uma lista única, compartilhada por todas as turmas criadas sem o argumento.
3. `__init__` não pode devolver um valor. O erro seria `__init__() should return None, not 'Turma'`.

```python
class Turma:
    def __init__(self, nome: str, alunos: list[str] | None = None) -> None:
        self.nome = nome
        self.alunos = list(alunos) if alunos else []


a, b = Turma("A"), Turma("B")
a.alunos.append("Lia")
print(a.alunos, b.alunos)
```

```saida
['Lia'] []
```

`list(alunos)` guarda uma **cópia**. Assim, quem criou a turma pode alterar a própria lista sem afetar o objeto.
:::
:::

:::exercicio desafiador Horário
Crie `Horario(hora, minuto=0)`, que aceite também um texto como `"14:35"` no lugar da hora. Recuse valores fora do intervalo. Teste com `Horario(9)`, `Horario("14:35")` e `Horario(25)`.

:::solucao
```python
class Horario:
    """Um momento do dia, de 0:00 a 23:59."""

    def __init__(self, hora: int | str, minuto: int = 0) -> None:
        if isinstance(hora, str):
            hora, minuto = (int(parte) for parte in hora.split(":"))
        if not (0 <= hora <= 23 and 0 <= minuto <= 59):
            raise ValueError(f"Horário inválido: {hora}:{minuto:02d}")
        self.hora = hora
        self.minuto = minuto


for valor in (9, "14:35", 25):
    try:
        h = Horario(valor)
        print(f"{h.hora:02d}:{h.minuto:02d}")
    except ValueError as erro:
        print(erro)
```

```saida
09:00
14:35
Horário inválido: 25:00
```

Aceitar dois formatos no mesmo parâmetro funciona, mas complica o construtor. O capítulo 13 mostra uma alternativa melhor: um [construtor alternativo](13-classmethod-e-staticmethod.html), como `Horario.de_texto("14:35")`.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Métodos](05-metodos.html)
- [Parâmetros padrão](/modulos/04-funcoes/05-parametros-padrao.html)
- Documentação oficial: [`object.__init__`](https://docs.python.org/pt-br/3/reference/datamodel.html#object.__init__) e [a instrução `raise`](https://docs.python.org/pt-br/3/reference/simple_stmts.html#the-raise-statement)

=== modulos/05-poo/05-metodos.html | Métodos | Funções que pertencem a um tipo e trabalham com o estado de cada objeto.
## O que é {#o-que-e}

Um **método** é uma função definida dentro de uma classe. Ele é chamado por meio de um objeto, e esse objeto chega ao método em `self`.

```python
class Retangulo:
    def __init__(self, base: float, altura: float) -> None:
        self.base = base
        self.altura = altura

    def area(self) -> float:
        return self.base * self.altura

    def ampliar(self, fator: float) -> None:
        self.base *= fator
        self.altura *= fator


r = Retangulo(3, 2)
print(r.area())
r.ampliar(10)
print(r.area())
```

```saida
6
600
```

## Como funciona {#como-funciona}

`r.area()` é uma forma abreviada de `Retangulo.area(r)`. O Python encontra a função na classe e envia o objeto como primeiro argumento:

```python
class Retangulo:
    def __init__(self, base: float, altura: float) -> None:
        self.base = base
        self.altura = altura

    def area(self) -> float:
        return self.base * self.altura


r = Retangulo(3, 2)
print(r.area(), Retangulo.area(r))
print("oi".upper(), str.upper("oi"))
```

```saida
6 6
OI OI
```

Isso vale para qualquer classe, inclusive `str`. É também a razão de `sorted(nomes, key=str.lower)` funcionar.

Acompanhe um método que altera o estado e chama outro:

:::rastreador

```python
class Conta:
    def __init__(self, saldo):
        self.saldo = saldo

    def tem_saldo(self, valor):
        return valor <= self.saldo

    def sacar(self, valor):
        if self.tem_saldo(valor):
            self.saldo -= valor

ana = Conta(100)
ana.sacar(30)
ana.sacar(500)
print(ana.saldo)
```

```passos
A classe é registrada com os três métodos.
Cria o objeto e chama __init__.
Guarda o saldo inicial.
Chama sacar com ana em self e 30 em valor.
Antes de sacar, pergunta ao próprio objeto se há saldo.
Dentro de tem_saldo, self é o mesmo objeto. 30 é menor ou igual a 100, e devolve True.
O atributo do objeto é alterado para 70.
Nova chamada, com 500.
Pergunta outra vez.
500 não é menor ou igual a 70. Devolve False, e sacar termina sem alterar nada.
O objeto manteve o estado entre as chamadas.
```

:::

## Dois tipos de método {#consulta-e-comando}

| Tipo | O que faz | Retorno | Exemplos |
|---|---|---|---|
| **Consulta** | Responde algo, sem alterar o objeto | O resultado | `area()`, `tem_saldo(valor)` |
| **Comando** | Altera o objeto | `None`, ou a confirmação | `ampliar(fator)`, `sacar(valor)` |

Mantê-los separados evita surpresas: consultar duas vezes deve dar a mesma resposta. É a mesma convenção de `sorted(lista)`, que devolve, e `lista.sort()`, que altera e devolve `None`.

## Chamar outros métodos {#outros-metodos}

Dentro da classe, os métodos e atributos **sempre** precisam de `self.`. Sem ele, o Python procura uma variável local ou global:

```python erro="NameError"
class Circulo:
    def __init__(self, raio: float) -> None:
        self.raio = raio

    def diametro(self) -> float:
        return self.raio * 2

    def perimetro(self) -> float:
        return diametro() * 3.14159


print(Circulo(2).perimetro())
```

O correto é `self.diametro() * 3.14159`. A mensagem `name 'diametro' is not defined` dentro de uma classe quase sempre indica um `self.` esquecido.

## Método ou função? {#metodo-ou-funcao}

- Usa ou altera atributos do objeto? **Método.**
- Só usa os parâmetros recebidos? Provavelmente é uma **função**, ou um [método estático](13-classmethod-e-staticmethod.html).
- Envolve vários objetos de tipos diferentes? Fica na classe que é **dona da regra**, ou em uma função.

Um bom sinal: se um método pede muitos dados de outro objeto (`pedido.cliente.endereco.cidade.taxa`), talvez a operação devesse estar naquele objeto.

## Exemplo prático: playlist {#exemplo-pratico}

```python arquivo="playlist.py"
class Playlist:
    """Lista de músicas com a posição da que está tocando."""

    def __init__(self, nome: str) -> None:
        self.nome = nome
        self.musicas: list[tuple[str, int]] = []
        self.posicao = 0

    def adicionar(self, titulo: str, segundos: int) -> None:
        self.musicas.append((titulo, segundos))

    def atual(self) -> str | None:
        """Devolve o título da música atual, ou None se a lista estiver vazia."""
        if not self.musicas:
            return None
        titulo, _ = self.musicas[self.posicao]
        return titulo

    def avancar(self) -> None:
        """Passa para a próxima. Depois da última, volta ao início."""
        if self.musicas:
            self.posicao = (self.posicao + 1) % len(self.musicas)

    def duracao(self) -> str:
        """Devolve o tempo total no formato minutos:segundos."""
        minutos, segundos = divmod(sum(s for _, s in self.musicas), 60)
        return f"{minutos}:{segundos:02d}"


estudo = Playlist("Estudo")
print(estudo.atual(), estudo.duracao())
estudo.adicionar("Aquarela", 254)
estudo.adicionar("Brasileirinho", 171)
estudo.avancar()
print(estudo.atual(), estudo.duracao())
estudo.avancar()
print(estudo.atual())
```

```saida
None 0:00
Brasileirinho 7:05
Aquarela
```

**Análise.**

- `atual` e `duracao` são consultas. `adicionar` e `avancar` são comandos.
- A lista vazia é tratada nos métodos que dependem de haver músicas. Sem o `if` em `avancar`, haveria divisão por zero.
- A duração é **calculada** quando pedida. Guardá-la em um atributo exigiria lembrar de atualizá-la a cada inclusão.
- Quem usa a playlist não precisa saber que as músicas são tuplas.

## Alternativas {#alternativas}

Alguns métodos devolvem `self` para permitir o encadeamento: `consulta.filtrar(...).ordenar(...)`. É comum em bibliotecas de banco de dados e de dados tabulares. Em classes comuns, devolver `None` em comandos é a convenção da linguagem e evita dúvida sobre se o objeto foi alterado ou copiado.

## Erros comuns {#erros-comuns}

**Esquecer `self` na definição.** `def area():` gera `TypeError: Retangulo.area() takes 0 positional arguments but 1 was given` na chamada.

**Esquecer os parênteses.** `r.area` é o método, e não o resultado. `print(r.area)` mostra algo como `<bound method Retangulo.area of ...>`, e `if conta.ativa:` é sempre verdadeiro se `ativa` for um método.

**Chamar pela classe.** `Retangulo.area()` falha, porque não há objeto: `missing 1 required positional argument: 'self'`.

**Atributo e método com o mesmo nome.** `self.area = 0` no `__init__` esconde o método `area`, e `r.area()` gera `'int' object is not callable`.

## Boas práticas {#boas-praticas}

- Dê verbos aos comandos (`sacar`) e substantivos ou perguntas às consultas (`saldo_disponivel`, `tem_saldo`).
- Métodos curtos, como as funções. Um método também tem uma responsabilidade.
- Não use `print` nos métodos de regra. Devolva o texto ou o resultado.

## Exercícios {#exercicios}

:::exercicio basico Contador de passos
Crie `Contador`, que começa em zero, com os métodos `andar(passos)` e `zerar()`.

:::solucao
```python
class Contador:
    def __init__(self) -> None:
        self.total = 0

    def andar(self, passos: int) -> None:
        self.total += passos

    def zerar(self) -> None:
        self.total = 0


contador = Contador()
contador.andar(1200)
contador.andar(800)
print(contador.total)
contador.zerar()
print(contador.total)
```

```saida
2000
0
```
:::
:::

:::exercicio basico Fila de atendimento
Crie `Fila`, com `chegar(nome)`, que coloca a pessoa no fim, e `chamar()`, que retira e devolve a primeira. Sem ninguém na fila, `chamar` devolve `None`.

:::solucao
```python
class Fila:
    def __init__(self) -> None:
        self.nomes: list[str] = []

    def chegar(self, nome: str) -> None:
        self.nomes.append(nome)

    def chamar(self) -> str | None:
        if not self.nomes:
            return None
        return self.nomes.pop(0)


fila = Fila()
fila.chegar("Ana")
fila.chegar("Rui")
print(fila.chamar(), fila.chamar(), fila.chamar())
```

```saida
Ana Rui None
```

Quem usa a fila não precisa saber que há uma lista dentro dela.
:::
:::

:::exercicio basico Plantas
Crie `Planta(nome)`, que começa com 0 dias sem água. `passar_dia()` soma um dia, `regar()` volta a zero, e `precisa_de_agua()` devolve `True` a partir de 3 dias.

:::solucao
```python
class Planta:
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self.dias_sem_agua = 0

    def passar_dia(self) -> None:
        self.dias_sem_agua += 1

    def regar(self) -> None:
        self.dias_sem_agua = 0

    def precisa_de_agua(self) -> bool:
        return self.dias_sem_agua >= 3


planta = Planta("Samambaia")
for _ in range(3):
    planta.passar_dia()
print(planta.precisa_de_agua())
planta.regar()
print(planta.precisa_de_agua())
```

```saida
True
False
```

Dois métodos mudam o estado, e um só responde a uma pergunta. Separar os dois tipos evita surpresas.
:::
:::

:::exercicio basico Lâmpada
Crie `Lampada`, que nasce apagada, com `alternar()` e `estado()`, que devolve `"acesa"` ou `"apagada"`. Conte também quantas vezes ela foi **acesa**.

:::solucao
```python
class Lampada:
    def __init__(self) -> None:
        self.acesa = False
        self.vezes_acesa = 0

    def alternar(self) -> None:
        self.acesa = not self.acesa
        if self.acesa:
            self.vezes_acesa += 1

    def estado(self) -> str:
        return "acesa" if self.acesa else "apagada"


lampada = Lampada()
for _ in range(3):
    lampada.alternar()
print(lampada.estado(), lampada.vezes_acesa)
```

```saida
acesa 2
```
:::
:::

:::exercicio intermediario Tanque de combustível
Crie `Carro(consumo, capacidade)`, com consumo em km por litro. `abastecer(litros)` devolve quantos litros **couberam**. `andar(km)` só acontece se houver combustível e devolve `True` ou `False`. `autonomia()` informa quantos km ainda pode andar.

:::solucao
```python
class Carro:
    def __init__(self, consumo: float, capacidade: float) -> None:
        self.consumo = consumo
        self.capacidade = capacidade
        self.combustivel = 0.0

    def abastecer(self, litros: float) -> float:
        """Coloca combustível até o limite e devolve quanto coube."""
        colocados = min(max(litros, 0), self.capacidade - self.combustivel)
        self.combustivel += colocados
        return colocados

    def autonomia(self) -> float:
        return self.combustivel * self.consumo

    def andar(self, km: float) -> bool:
        if km < 0 or km > self.autonomia():
            return False
        self.combustivel -= km / self.consumo
        return True


carro = Carro(consumo=12, capacidade=50)
print(carro.abastecer(60))
print(carro.andar(240), carro.autonomia())
print(carro.andar(500), carro.autonomia())
```

```saida
50.0
True 360.0
False 360.0
```

`andar` usa `autonomia` em vez de repetir a conta. `max(litros, 0)` impede que um valor negativo esvazie o tanque.
:::
:::

:::exercicio desafiador Desfazer
Crie `Editor`, com `escrever(texto)`, que acrescenta ao conteúdo, `apagar(quantidade)`, que remove do final, e `desfazer()`, que volta ao estado anterior quantas vezes for preciso.

:::solucao
```python
class Editor:
    def __init__(self) -> None:
        self.conteudo = ""
        self.historico: list[str] = []

    def mudar_para(self, novo: str) -> None:
        """Guarda o estado atual e troca o conteúdo."""
        if novo != self.conteudo:
            self.historico.append(self.conteudo)
            self.conteudo = novo

    def escrever(self, texto: str) -> None:
        self.mudar_para(self.conteudo + texto)

    def apagar(self, quantidade: int) -> None:
        if quantidade > 0:
            self.mudar_para(self.conteudo[:-quantidade])

    def desfazer(self) -> None:
        if self.historico:
            self.conteudo = self.historico.pop()


editor = Editor()
editor.escrever("Olá")
editor.escrever(", mundo")
editor.apagar(5)
print(repr(editor.conteudo))
editor.desfazer()
print(repr(editor.conteudo))
for _ in range(5):
    editor.desfazer()
print(repr(editor.conteudo))
```

```saida
'Olá, '
'Olá, mundo'
''
```

Toda mudança passa por `mudar_para`, e nenhuma operação pode esquecer o histórico. Repare no cuidado com `apagar(0)`: `texto[:-0]` é `texto[:0]`, um texto vazio.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Encapsulamento](07-encapsulamento.html)
- [Métodos de classe e métodos estáticos](13-classmethod-e-staticmethod.html)
- Documentação oficial: [objetos de método](https://docs.python.org/pt-br/3/tutorial/classes.html#method-objects)

=== modulos/05-poo/06-atributos-de-classe.html | Atributos de instância e de classe | O que pertence a cada objeto, o que é compartilhado por todos e a confusão que isso pode causar.
## O que é {#o-que-e}

- Um **atributo de instância** pertence a um objeto. É criado com `self.nome = ...`.
- Um **atributo de classe** pertence à classe e é compartilhado por todos os objetos dela. É criado no corpo da classe, fora dos métodos.

```python
class Funcionario:
    empresa = "Padaria Sol"          # de classe

    def __init__(self, nome: str) -> None:
        self.nome = nome             # de instância


lia = Funcionario("Lia")
rui = Funcionario("Rui")
print(lia.nome, lia.empresa)
print(rui.nome, rui.empresa)
print(Funcionario.empresa)
```

```saida
Lia Padaria Sol
Rui Padaria Sol
Padaria Sol
```

## Por que existe {#por-que-existe}

Alguns valores não variam entre objetos: a taxa de juros de um tipo de conta, o número máximo de itens de um carrinho, a unidade de uma medida. Repeti-los em cada objeto ocuparia memória e permitiria que um deles ficasse diferente dos outros.

## Como funciona a busca {#busca}

Ao **ler** `objeto.nome`, o Python procura primeiro no objeto. Se não encontrar, procura na classe. Ao **atribuir** `objeto.nome = valor`, ele grava sempre no objeto:

<figure class="diagrama"><svg viewBox="0 0 700 230" role="img" aria-label="Leitura: procura no objeto e depois na classe. Escrita: grava sempre no objeto">
<rect class="d-aqui" x="250" y="60" width="180" height="110" rx="6"/><text class="meio forte" x="340" y="84">objeto lia</text><path class="d-linha" d="M250 96H430"/><text class="meio mono" x="340" y="125">nome = 'Lia'</text>
<rect class="d-azul" x="510" y="60" width="180" height="110" rx="6"/><text class="meio forte" x="600" y="84">classe Funcionario</text><path class="d-linha" d="M510 96H690"/><text class="meio mono" x="600" y="125">empresa = '...'</text><text class="meio mono" x="600" y="150">__init__</text>
<path class="d-seta" d="M160 95H247"/><text class="peq" x="10" y="90">ler</text><text class="mono" x="10" y="110">lia.empresa</text>
<path class="d-seta" d="M430 115H507"/><text class="meio peq" x="470" y="100">não achou?</text>
<path class="d-seta" d="M200 145H247"/><text class="peq" x="10" y="140">gravar</text><text class="mono" x="10" y="160">lia.empresa = "X"</text>
<text class="meio peq" x="340" y="200">a gravação para aqui e nunca chega à classe</text>
</svg><figcaption>Os métodos também são encontrados na classe. É assim que todos os objetos os compartilham.</figcaption></figure>

A assimetria tem uma consequência importante:

```python
class Funcionario:
    empresa = "Padaria Sol"

    def __init__(self, nome: str) -> None:
        self.nome = nome


lia, rui = Funcionario("Lia"), Funcionario("Rui")

lia.empresa = "Padaria Lua"
print(lia.empresa, "|", rui.empresa)
print(vars(lia))

Funcionario.empresa = "Padaria Mar"
print(lia.empresa, "|", rui.empresa)
```

```saida
Padaria Lua | Padaria Sol
{'nome': 'Lia', 'empresa': 'Padaria Lua'}
Padaria Lua | Padaria Mar
```

`lia.empresa = ...` não alterou a classe. Criou um atributo **no objeto**, que passou a esconder o da classe. Para mudar o valor de todos, atribua à classe: `Funcionario.empresa = ...`.

## A armadilha: listas na classe {#armadilha}

```python
class Turma:
    alunos = []                      # defeito: uma lista só para todas as turmas

    def __init__(self, nome: str) -> None:
        self.nome = nome

    def matricular(self, aluno: str) -> None:
        self.alunos.append(aluno)


a, b = Turma("A"), Turma("B")
a.matricular("Lia")
print(b.alunos)
```

```saida
['Lia']
```

`self.alunos.append(...)` **lê** `self.alunos`, encontra a lista da classe e altera aquele objeto. Não houve atribuição, e nada foi criado na instância. Lia apareceu em uma turma em que nunca se matriculou.

A correção é criar a lista no `__init__`: `self.alunos = []`. A regra: **tudo que varia entre objetos, e toda coleção mutável, vai no `__init__`**.

## Usos corretos {#usos}

| Uso | Exemplo |
|---|---|
| Constante do conceito | `IDADE_MINIMA = 18` |
| Valor padrão que subclasses podem trocar | `taxa = 0.05` |
| Contador ou registro comum a todos | `total_criados = 0` |

Um contador precisa ser alterado **pela classe**:

```python
class Pedido:
    total_criados = 0

    def __init__(self, cliente: str) -> None:
        Pedido.total_criados += 1
        self.numero = Pedido.total_criados
        self.cliente = cliente


pedidos = [Pedido("Ana"), Pedido("Rui"), Pedido("Bia")]
print([pedido.numero for pedido in pedidos], Pedido.total_criados)
```

```saida
[1, 2, 3] 3
```

Com `self.total_criados += 1`, cada objeto leria o zero da classe e gravaria 1 em si mesmo. Todos teriam o número 1.

## Exemplo prático: planos de assinatura {#exemplo-pratico}

```python arquivo="assinatura.py"
class Assinatura:
    """Assinatura de um serviço, com limite de telas simultâneas."""

    PRECOS = {"básico": 19.90, "família": 39.90}
    TELAS = {"básico": 1, "família": 4}

    def __init__(self, cliente: str, plano: str = "básico") -> None:
        if plano not in self.PRECOS:
            raise ValueError(f"Plano desconhecido: {plano}")
        self.cliente = cliente
        self.plano = plano
        self.telas_em_uso = 0

    def abrir_tela(self) -> bool:
        """Inicia uma transmissão, se o plano permitir."""
        if self.telas_em_uso >= self.TELAS[self.plano]:
            return False
        self.telas_em_uso += 1
        return True

    def mensalidade(self) -> float:
        return self.PRECOS[self.plano]


lia = Assinatura("Lia")
rui = Assinatura("Rui", "família")
print(lia.abrir_tela(), lia.abrir_tela())
print(rui.abrir_tela(), rui.abrir_tela())
print(lia.mensalidade() + rui.mensalidade())
```

```saida
True False
True True
59.8
```

**Análise.**

- `PRECOS` e `TELAS` são iguais para todos e ficam na classe, em maiúsculas, para sinalizar que são constantes.
- `telas_em_uso` muda de cliente para cliente e fica na instância.
- `self.PRECOS` funciona, pois a busca chega à classe. Também permite que uma [subclasse](10-heranca.html) defina outra tabela.
- Um dicionário na classe é aceitável aqui, porque ninguém o altera durante o programa.

## Erros comuns {#erros-comuns}

**Declarar os atributos no corpo "por organização".** Escrever `nome = ""` no corpo da classe cria um valor compartilhado por todos os objetos. Para só documentar o tipo, use a anotação sem valor: `nome: str`.

**Achar que `self.x` é sempre do objeto.** Na leitura, pode vir da classe. Em caso de dúvida, `vars(objeto)` mostra só o que é da instância.

## Boas práticas {#boas-praticas}

- Constantes na classe, em maiúsculas. Estado no `__init__`.
- Altere atributos de classe pelo nome da classe, nunca por `self`.
- Desconfie de contadores na classe. Eles são variáveis globais com outro nome e dificultam os testes. Um objeto que cria e numera os pedidos costuma ser melhor.

## Exercícios {#exercicios}

:::exercicio basico Limite da sala
Crie `Sala(nome)`, com o atributo de classe `LUGARES = 30` e o método `cabem(pessoas)`, que devolve `True` ou `False`.

:::solucao
```python
class Sala:
    LUGARES = 30

    def __init__(self, nome: str) -> None:
        self.nome = nome

    def cabem(self, pessoas: int) -> bool:
        return pessoas <= self.LUGARES


sala = Sala("Azul")
print(sala.cabem(30), sala.cabem(31))
```

```saida
True False
```

O limite é o mesmo para todas as salas, e por isso fica na classe.
:::
:::

:::exercicio basico Classe ou instância?
Para `ContaPoupanca`, decida onde fica cada atributo: titular, taxa de rendimento definida pelo banco, saldo, extrato, valor mínimo de abertura.

:::solucao
Na classe: a taxa de rendimento e o valor mínimo, iguais para todas as contas. Na instância: titular, saldo e extrato. O extrato é uma lista e, na classe, misturaria os lançamentos de todos os clientes.
:::
:::

:::exercicio intermediario Preveja e explique
```python
class Jogador:
    vidas = 3

a, b = Jogador(), Jogador()
a.vidas -= 1
Jogador.vidas = 10
print(a.vidas, b.vidas)
```

:::solucao
Mostra `2 10`. `a.vidas -= 1` equivale a `a.vidas = a.vidas - 1`: a leitura encontra 3 na classe, e a escrita grava 2 no objeto `a`. Depois, a classe muda para 10. `b` não tem atributo próprio e segue a classe. `a` tem e não é afetado.
:::
:::

:::exercicio desafiador Fábrica de códigos
Crie `Etiqueta(prefixo)`, com um código no formato `ABC-001`. A numeração é **separada por prefixo**: duas etiquetas `ABC` recebem 001 e 002, e a primeira `XYZ` recebe 001.

:::solucao
```python
class Etiqueta:
    """Etiqueta com código sequencial para cada prefixo."""

    ultimos: dict[str, int] = {}

    def __init__(self, prefixo: str) -> None:
        numero = Etiqueta.ultimos.get(prefixo, 0) + 1
        Etiqueta.ultimos[prefixo] = numero
        self.codigo = f"{prefixo}-{numero:03d}"


print([Etiqueta(prefixo).codigo for prefixo in ("ABC", "XYZ", "ABC", "ABC")])
```

```saida
['ABC-001', 'XYZ-001', 'ABC-002', 'ABC-003']
```

Aqui o dicionário compartilhado é intencional. É o mesmo mecanismo da armadilha, usado de propósito e deixado explícito pelo nome da classe na alteração.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Construtores: `__init__` e self](04-init-e-self.html)
- [Mutabilidade e imutabilidade](/modulos/03-estruturas-de-dados/14-mutabilidade.html)
- Documentação oficial: [variáveis de classe e instância](https://docs.python.org/pt-br/3/tutorial/classes.html#class-and-instance-variables)

=== modulos/05-poo/07-encapsulamento.html | Encapsulamento | Deixar o objeto responsável pelo próprio estado, para que as regras não possam ser contornadas por acidente.
## O que é {#o-que-e}

**Encapsular** é reunir os dados e as operações que cuidam deles e deixar claro o que é de uso **público** e o que é **detalhe interno**. Quem usa o objeto pede coisas a ele. Quem decide como o estado muda é o próprio objeto.

```python
class Conta:
    """Conta que nunca fica com saldo negativo."""

    def __init__(self, titular: str) -> None:
        self.titular = titular
        self._saldo = 0.0

    def depositar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("O depósito deve ser positivo.")
        self._saldo += valor

    def sacar(self, valor: float) -> None:
        if not 0 < valor <= self._saldo:
            raise ValueError("Valor inválido ou saldo insuficiente.")
        self._saldo -= valor

    def saldo(self) -> float:
        return self._saldo


conta = Conta("Ana")
conta.depositar(100)
conta.sacar(30)
print(conta.saldo())
```

```saida
70.0
```

O sublinhado em `_saldo` avisa: "isto é interno, não mexa por fora".

## Por que existe {#por-que-existe}

Toda classe interessante tem **invariantes**: afirmações que precisam ser verdadeiras sempre. "O saldo nunca é negativo." "O fim vem depois do início." "O total é igual à soma dos itens."

Se qualquer parte do programa puder escrever `conta.saldo = -500`, a afirmação deixa de valer, e o defeito aparecerá longe da causa. Se todas as mudanças passam por `depositar` e `sacar`, só há **dois lugares** para verificar.

<figure class="diagrama"><svg viewBox="0 0 700 215" role="img" aria-label="O código externo usa os métodos públicos depositar, sacar e saldo, que conferem as regras antes de tocar no atributo interno _saldo">
<rect class="d-caixa" x="10" y="80" width="150" height="56" rx="6"/><text class="meio" x="85" y="104">código que usa</text><text class="meio" x="85" y="123">a conta</text>
<rect class="d-azul" x="250" y="15" width="430" height="185" rx="10"/><path class="d-seta" d="M160 95L267 62"/><path class="d-seta" d="M160 108H267"/><path class="d-seta" d="M160 121L267 154"/>
<rect class="d-caixa" x="270" y="42" width="150" height="34" rx="6"/><text class="meio mono" x="345" y="64">depositar()</text><rect class="d-caixa" x="270" y="91" width="150" height="34" rx="6"/><text class="meio mono" x="345" y="113">sacar()</text><rect class="d-caixa" x="270" y="140" width="150" height="34" rx="6"/><text class="meio mono" x="345" y="162">saldo()</text>
<path class="d-seta" d="M420 59L537 95"/><path class="d-seta" d="M420 108H537"/><path class="d-seta" d="M420 157L537 121"/><text class="meio peq" x="486" y="52">conferem as regras</text>
<rect class="d-aqui" x="540" y="82" width="120" height="52" rx="6"/><text class="meio mono" x="600" y="104">_saldo</text><text class="meio peq" x="600" y="122">interno</text>
</svg><figcaption>A parte pública é pequena e estável. A interna pode mudar sem que ninguém de fora perceba.</figcaption></figure>

## Três níveis, por convenção {#niveis}

| Escrita | Significado | O Python impede o acesso? |
|---|---|---|
| `self.titular` | Público: pode ser usado por todos | Não |
| `self._saldo` | Interno: só a classe, e as que herdam dela, devem usar | Não. É um aviso |
| `self.__chave` | Interno e com nome alterado, para evitar conflito com subclasses | Dificulta, mas não impede |

O Python confia em um acordo entre programadores: o sublinhado avisa, e quem usa a classe respeita. Os editores e verificadores ajudam, apontando o uso de `_nome` fora da classe.

:::nota Se você vem de outra linguagem
Não há equivalente exato ao `private` de Java e C#, em que o compilador recusa o acesso.
:::

### Dois sublinhados {#dois-sublinhados}

:::nota Opcional na primeira leitura
Você encontrará dois sublinhados em código de outras pessoas. No seu, um é suficiente, e nenhum capítulo depende desta parte.
:::

Um atributo que começa com dois sublinhados tem o nome trocado pelo Python para `_Classe__nome`:

```python
class Cofre:
    def __init__(self, segredo: str) -> None:
        self.__segredo = segredo


cofre = Cofre("1234")
print(vars(cofre))
print(hasattr(cofre, "__segredo"))
```

```saida
{'_Cofre__segredo': '1234'}
False
```

`hasattr(objeto, "nome")` diz se o objeto tem um atributo ou método com aquele nome. Aqui, o nome original não existe mais.

O objetivo é evitar que uma subclasse crie, sem querer, um atributo de mesmo nome. **Não é segurança**: o valor continua acessível. Na prática, um sublinhado é suficiente em quase todos os casos.

## Não entregue o estado interno {#copias}

Um método que devolve uma lista interna entrega o controle junto:

```python
class Turma:
    LIMITE = 2

    def __init__(self) -> None:
        self._alunos: list[str] = []

    def matricular(self, aluno: str) -> bool:
        if len(self._alunos) >= self.LIMITE:
            return False
        self._alunos.append(aluno)
        return True

    def alunos_inseguro(self) -> list[str]:
        return self._alunos

    def alunos(self) -> list[str]:
        return list(self._alunos)


turma = Turma()
turma.matricular("Lia")
turma.alunos_inseguro().extend(["X", "Y", "Z"])
print(turma.alunos())

outra = Turma()
outra.matricular("Rui")
outra.alunos().append("intruso")
print(outra.alunos())
```

```saida
['Lia', 'X', 'Y', 'Z']
['Rui']
```

A primeira turma ultrapassou o limite sem passar por `matricular`. Na segunda, `alunos()` devolve uma **cópia**, e alterá-la não tem efeito. Devolver uma tupla, com `tuple(self._alunos)`, deixa a intenção ainda mais clara.

## Peça, não pergunte {#peca}

Encapsular vai além do sublinhado. Compare:

```texto
# Quem usa conhece as regras e o interior do objeto
if pedido.situacao == "aberto" and len(pedido.itens) > 0:
    pedido.situacao = "pago"

# O objeto cuida das próprias regras
pedido.pagar()
```

Na primeira versão, cada lugar que paga um pedido precisa repetir a condição. Na segunda, a regra existe uma vez. Esse princípio é conhecido como *tell, don't ask*.

## Exemplo prático: ingresso com situação controlada {#exemplo-pratico}

```python arquivo="ingresso.py"
class Ingresso:
    """Ingresso que passa por disponível, vendido e usado, nesta ordem."""

    def __init__(self, evento: str) -> None:
        self.evento = evento
        self._comprador: str | None = None
        self._usado = False

    def situacao(self) -> str:
        if self._usado:
            return "usado"
        return "vendido" if self._comprador else "disponível"

    def vender(self, comprador: str) -> None:
        if self.situacao() != "disponível":
            raise ValueError(f"Ingresso já {self.situacao()}.")
        if not comprador.strip():
            raise ValueError("Informe o comprador.")
        self._comprador = comprador.strip()

    def usar(self) -> None:
        if self.situacao() != "vendido":
            raise ValueError(f"Não pode entrar: ingresso {self.situacao()}.")
        self._usado = True


ingresso = Ingresso("Show")
for acao in (ingresso.usar, lambda: ingresso.vender("Lia"), ingresso.usar, ingresso.usar):
    try:
        acao()
        print("Certo:", ingresso.situacao())
    except ValueError as erro:
        print("Recusado:", erro)
```

```saida
Recusado: Não pode entrar: ingresso disponível.
Certo: vendido
Certo: usado
Recusado: Não pode entrar: ingresso usado.
```

**Análise.**

- A situação não é um atributo. Ela é **deduzida** dos outros dois e nunca os contradiz.
- Um ingresso não pode ser usado sem venda, nem duas vezes, e isso não depende da atenção de quem usa a classe.
- `ingresso.usar`, sem parênteses, é o método já ligado ao objeto. Ele pode ser guardado e chamado depois, como qualquer [função](/modulos/04-funcoes/08-primeira-classe.html).

## Erros comuns {#erros-comuns}

**Pôr sublinhado em tudo.** Se `titular` pode ser lido e trocado livremente, é público. O sublinhado é para o que tem regra ou é detalhe.

**Criar `get_x` e `set_x` para cada atributo.** É um hábito de outras linguagens. Em Python, atributos simples são públicos, e as regras entram com [properties](08-properties.html), sem mudar quem usa a classe.

**Confundir encapsulamento com segredo.** Senhas não ficam protegidas por um sublinhado. Elas precisam de técnicas próprias, como *hashing*.

**Validar em um método e esquecer o outro.** Se `depositar` confere e `transferir` altera `_saldo` diretamente, a regra tem um buraco. Um método deve usar os outros.

## Boas práticas {#boas-praticas}

- Escreva as invariantes na docstring da classe: "Conta que nunca fica com saldo negativo".
- Comece com o mínimo público. Tornar público depois é fácil. Esconder o que já é usado, não.
- Fora da classe, nunca acesse `objeto._nome`, nem em testes.

## Exercícios {#exercicios}

:::exercicio basico Público ou interno?
Para um `Elevador`, decida: andar atual, `subir_para(andar)`, lista de chamadas pendentes, `esta_em_manutencao()`, `calcular_proxima_parada()`, usado só por outros métodos.

:::solucao
Públicos: `subir_para` e `esta_em_manutencao`, e o andar atual para **leitura**. Internos: a lista de chamadas (`_chamadas`) e `_calcular_proxima_parada`, que são o modo de funcionar. Alterar o andar de fora não faz sentido, porque o elevador precisa se mover até lá.
:::
:::

:::exercicio intermediario Cofrinho
Crie `Cofrinho`, em que só se pode **guardar** moedas de 5, 10, 25, 50 e 100 centavos. O total só é conhecido ao `quebrar()`, que devolve o valor em centavos e só funciona uma vez. Depois de quebrado, não aceita moedas.

:::solucao
```python
class Cofrinho:
    """Aceita moedas até ser quebrado, uma única vez."""

    MOEDAS = (5, 10, 25, 50, 100)

    def __init__(self) -> None:
        self._total = 0
        self._quebrado = False

    def guardar(self, centavos: int) -> None:
        self._exigir_inteiro()
        if centavos not in self.MOEDAS:
            raise ValueError(f"Não existe moeda de {centavos} centavos.")
        self._total += centavos

    def quebrar(self) -> int:
        self._exigir_inteiro()
        self._quebrado = True
        return self._total

    def _exigir_inteiro(self) -> None:
        if self._quebrado:
            raise ValueError("O cofrinho já foi quebrado.")


porquinho = Cofrinho()
for moeda in (50, 100, 25):
    porquinho.guardar(moeda)
print(porquinho.quebrar())
try:
    porquinho.guardar(10)
except ValueError as erro:
    print(erro)
```

```saida
175
O cofrinho já foi quebrado.
```

O método interno `_exigir_inteiro` evita repetir a verificação. Métodos também podem ser internos.
:::
:::

:::exercicio desafiador Encontre os vazamentos
A classe pretende garantir que o total nunca passe do limite. Há três maneiras de burlar. Encontre-as e corrija.

```python
class Carrinho:
    def __init__(self, itens, limite):
        self.itens = itens
        self.limite = limite

    def adicionar(self, preco):
        if sum(self.itens) + preco > self.limite:
            raise ValueError("Limite excedido.")
        self.itens.append(preco)

    def listar(self):
        return self.itens
```

:::solucao
1. A lista recebida em `itens` continua acessível a quem criou o carrinho e pode já começar acima do limite.
2. `listar` devolve a lista interna.
3. `itens` e `limite` são públicos.

Há ainda um quarto caso: um preço negativo abriria espaço para outros.

```python
class Carrinho:
    """Carrinho cujo total nunca passa do limite."""

    def __init__(self, precos: list[float], limite: float) -> None:
        self._limite = limite
        self._precos: list[float] = []
        for preco in precos:
            self.adicionar(preco)

    def adicionar(self, preco: float) -> None:
        if preco <= 0:
            raise ValueError("O preço deve ser positivo.")
        if self.total() + preco > self._limite:
            raise ValueError("Limite excedido.")
        self._precos.append(preco)

    def total(self) -> float:
        return sum(self._precos)

    def listar(self) -> tuple[float, ...]:
        return tuple(self._precos)


carrinho = Carrinho([30, 40], limite=100)
try:
    carrinho.adicionar(50)
except ValueError as erro:
    print(erro)
print(carrinho.listar(), carrinho.total())
```

```saida
Limite excedido.
(30, 40) 70
```

O `__init__` usa `adicionar`, e os itens iniciais passam pela mesma conferência.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Properties, getters e setters](08-properties.html)
- [Cópias rasas e profundas](/modulos/03-estruturas-de-dados/16-copias.html)
- Documentação oficial: [variáveis privadas](https://docs.python.org/pt-br/3/tutorial/classes.html#private-variables)

=== modulos/05-poo/08-properties.html | Properties, getters e setters | Métodos com aparência de atributo: regras e cálculos sem mudar o modo de usar o objeto.
## O que é {#o-que-e}

Uma **property** é um método acessado como se fosse um atributo, sem parênteses. Com ela, `objeto.nome` pode executar código ao ser lido ou alterado.

```python
class Retangulo:
    def __init__(self, base: float, altura: float) -> None:
        self.base = base
        self.altura = altura

    @property
    def area(self) -> float:
        return self.base * self.altura


r = Retangulo(3, 2)
print(r.area)
r.base = 10
print(r.area)
```

```saida
6
20
```

A linha `@property` é um **decorador**: uma marca acima do método que muda o modo como ele funciona. O módulo 9 mostra como criar os seus. Aqui, basta usar os prontos.

## Por que existe {#por-que-existe}

Considere uma classe com o atributo público `preco`, usada em cem lugares. Um dia surge a regra: o preço não pode ser negativo. Sem properties, seria preciso criar um método para alterar o preço e corrigir os cem lugares.

Com elas, comece com um atributo simples. Quando a regra aparecer, transforme-o em property. As cem linhas que usam `produto.preco` continuam iguais.

:::nota Se você vem de outra linguagem
Em Java, é comum escrever `getPreco()` e `setPreco()` para todo atributo, desde o início, por precaução. Em Python, isso é desnecessário.
:::

## Sintaxe {#sintaxe}

```python
class Produto:
    def __init__(self, nome: str, preco: float) -> None:
        self.nome = nome
        self.preco = preco                # já passa pela regra

    @property
    def preco(self) -> float:
        return self._preco

    @preco.setter
    def preco(self, valor: float) -> None:
        if valor < 0:
            raise ValueError(f"Preço inválido: {valor}")
        self._preco = valor


cafe = Produto("Café", 12.5)
cafe.preco = 14
print(cafe.preco)
try:
    cafe.preco = -1
except ValueError as erro:
    print(erro)
print(cafe.preco)
```

```saida
14
Preço inválido: -1
14
```

| Parte | Nome comum | Quando executa |
|---|---|---|
| `@property` | *getter* | Ao ler `cafe.preco` |
| `@preco.setter` | *setter* | Ao atribuir `cafe.preco = 14` |
| `self._preco` | | Onde o valor fica guardado de fato |

Os dois métodos têm o **mesmo nome**, o da property. O valor precisa ficar em um atributo de nome diferente, por convenção com um sublinhado.

:::rastreador

```python
class Produto:
    def __init__(self, preco):
        self.preco = preco

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, valor):
        self._preco = max(valor, 0)

cafe = Produto(12)
cafe.preco = -5
print(cafe.preco)
```

```passos
A classe é registrada com a property preco.
Cria o objeto.
Parece uma atribuição comum, mas preco é uma property. O Python chama o setter.
O setter guarda o valor em _preco. O maior entre 12 e 0 é 12.
De fora, a atribuição também passa pelo setter.
Aqui a regra corrige o valor: o maior entre -5 e 0 é 0.
A leitura chama o getter.
O getter devolve _preco, e print mostra 0.
```

:::

## Property só de leitura {#somente-leitura}

Sem um setter, o atributo não pode ser alterado por fora:

```python erro="AttributeError"
class Conta:
    def __init__(self) -> None:
        self._saldo = 0.0

    @property
    def saldo(self) -> float:
        return self._saldo


conta = Conta()
print(conta.saldo)
conta.saldo = 1_000_000
```

A mensagem é `property 'saldo' of 'Conta' object has no setter`. É o modo mais comum de expor um estado que só os métodos da classe podem mudar, e completa o [encapsulamento](07-encapsulamento.html).

## Valores calculados {#calculados}

Uma property elimina o risco de um valor derivado ficar desatualizado. No [exemplo da reserva](04-init-e-self.html#exemplo-pratico), `duracao` era calculada uma vez e guardada. Como property, ela acompanha qualquer mudança:

```python
class Reserva:
    def __init__(self, inicio: int, fim: int) -> None:
        self.inicio = inicio
        self.fim = fim

    @property
    def duracao(self) -> int:
        return self.fim - self.inicio


r = Reserva(9, 11)
r.fim = 13
print(r.duracao)
```

```saida
4
```

A regra: **não guarde o que pode ser calculado**, a menos que o cálculo seja demorado.

## Property ou método? {#property-ou-metodo}

| Use property | Use método |
|---|---|
| Parece uma característica: `conta.saldo`, `pedido.total` | É uma ação: `conta.sacar(50)` |
| Não precisa de argumentos | Precisa de argumentos |
| É rápida e não altera nada | Pode demorar, acessar arquivos ou a rede |
| Repetir dá o mesmo resultado | Cada chamada pode ter um efeito |

Quem lê `x.total` espera algo tão barato quanto ler um atributo. Não decepcione.

## Exemplo prático: temperatura em duas escalas {#exemplo-pratico}

```python arquivo="temperatura.py"
class Temperatura:
    """Temperatura que pode ser lida e alterada em Celsius ou Fahrenheit."""

    ZERO_ABSOLUTO = -273.15

    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, valor: float) -> None:
        if valor < self.ZERO_ABSOLUTO:
            raise ValueError(f"{valor} °C está abaixo do zero absoluto.")
        self._celsius = valor

    @property
    def fahrenheit(self) -> float:
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, valor: float) -> None:
        self.celsius = (valor - 32) * 5 / 9


t = Temperatura(25)
print(t.fahrenheit)
t.fahrenheit = 32
print(t.celsius)
try:
    t.fahrenheit = -500
except ValueError:
    print("Recusado. Continua em", t.celsius)
```

```saida
77.0
0.0
Recusado. Continua em 0.0
```

**Análise.**

- Só existe **um** valor guardado, `_celsius`. As duas escalas nunca discordam.
- O setter de `fahrenheit` converte e atribui a `self.celsius`, passando pela validação que já existe.
- Quem usa a classe não sabe, nem precisa saber, qual escala é a guardada.

## Erros comuns {#erros-comuns}

**Usar o mesmo nome dentro da property:**

```python erro="RecursionError"
class Produto:
    @property
    def preco(self) -> float:
        return self.preco


Produto().preco
```

`self.preco` chama a própria property, que chama a si mesma, sem fim. O atributo guardado precisa de outro nome: `self._preco`.

**Atribuir a `self._preco` no `__init__`.** A validação do setter é pulada, e o objeto pode nascer inválido. Use `self.preco = preco`.

**Chamar com parênteses.** `r.area()` calcula a área e tenta chamá-la: `'int' object is not callable`.

**Getters e setters que não fazem nada.** Um par que só lê e grava `_x` equivale a um atributo público, com mais linhas.

## Boas práticas {#boas-praticas}

- Comece com atributos simples e crie a property quando houver uma regra ou um cálculo.
- A docstring da property vai no getter.
- No setter, valide **antes** de alterar.

## Exercícios {#exercicios}

:::exercicio basico Vídeo em minutos
Crie `Video(segundos)`, com a property de leitura `minutos`, que devolve os minutos completos.

:::solucao
```python
class Video:
    def __init__(self, segundos: int) -> None:
        self.segundos = segundos

    @property
    def minutos(self) -> int:
        return self.segundos // 60


video = Video(200)
print(video.minutos)
video.segundos = 600
print(video.minutos)
```

```saida
3
10
```

`video.minutos` é usado sem parênteses e está sempre atualizado, porque é calculado a cada leitura.
:::
:::

:::exercicio basico Nome completo
Crie `Pessoa(nome, sobrenome)`, com as properties de leitura `nome_completo` e `iniciais`.

:::solucao
```python
class Pessoa:
    def __init__(self, nome: str, sobrenome: str) -> None:
        self.nome = nome
        self.sobrenome = sobrenome

    @property
    def nome_completo(self) -> str:
        return f"{self.nome} {self.sobrenome}"

    @property
    def iniciais(self) -> str:
        return "".join(parte[0] for parte in self.nome_completo.split()).upper()


p = Pessoa("Maria", "da Silva")
print(p.nome_completo, p.iniciais)
p.nome = "Ana"
print(p.nome_completo)
```

```saida
Maria da Silva MDS
Ana da Silva
```
:::
:::

:::exercicio intermediario Volume
Crie `Volume`, com `nivel` de 0 a 100. Valores fora do intervalo devem ser **ajustados** ao limite, e não recusados. Inclua a property `mudo`, verdadeira quando o nível é 0, e os métodos `aumentar` e `diminuir`, de 10 em 10.

:::solucao
```python
class Volume:
    PASSO = 10

    def __init__(self, nivel: int = 50) -> None:
        self.nivel = nivel

    @property
    def nivel(self) -> int:
        return self._nivel

    @nivel.setter
    def nivel(self, valor: int) -> None:
        self._nivel = max(0, min(100, valor))

    @property
    def mudo(self) -> bool:
        return self.nivel == 0

    def aumentar(self) -> None:
        self.nivel += self.PASSO

    def diminuir(self) -> None:
        self.nivel -= self.PASSO


v = Volume(95)
v.aumentar()
print(v.nivel, v.mudo)
v.nivel = -30
print(v.nivel, v.mudo)
```

```saida
100 False
0 True
```

`self.nivel += 10` lê pelo getter e grava pelo setter. Os métodos não precisam repetir os limites. Ajustar ou recusar é uma decisão do problema: para um volume, ajustar é razoável. Para um valor em dinheiro, seria perigoso.
:::
:::

:::exercicio desafiador Migração sem quebrar
Uma classe usada em todo o sistema guarda `self.nome` como um texto único. Agora é preciso guardar nome e sobrenome separados. Altere a classe de modo que todo código que lê ou atribui `cliente.nome` continue funcionando.

:::solucao
```python
class Cliente:
    def __init__(self, nome: str) -> None:
        self.nome = nome

    @property
    def nome(self) -> str:
        return f"{self.primeiro_nome} {self.sobrenome}".strip()

    @nome.setter
    def nome(self, texto: str) -> None:
        primeiro, _, resto = " ".join(texto.split()).partition(" ")
        if not primeiro:
            raise ValueError("O nome não pode ser vazio.")
        self.primeiro_nome = primeiro
        self.sobrenome = resto


cliente = Cliente("Ana  Maria Souza")
print(cliente.nome, "|", cliente.primeiro_nome, "|", cliente.sobrenome)
cliente.nome = "Pelé"
print(repr(cliente.nome), repr(cliente.sobrenome))
```

```saida
Ana Maria Souza | Ana | Maria Souza
'Pelé' ''
```

O código antigo não percebe a mudança, e o novo já pode usar os dois campos. É o principal motivo para as properties existirem.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Encapsulamento](07-encapsulamento.html)
- [Dataclasses](18-dataclasses.html)
- Documentação oficial: [`property`](https://docs.python.org/pt-br/3/library/functions.html#property)

=== modulos/05-poo/09-abstracao.html | Abstração | Mostrar o que o objeto faz e esconder como faz, para que as partes do programa possam mudar separadamente.
## O que é {#o-que-e}

**Abstrair** é reter o essencial para um propósito e deixar o resto de fora. Em uma classe, o essencial é a **interface**: os métodos e atributos públicos. O resto é a **implementação**.

Você dirige um carro com volante e pedais, e isso não muda se o motor é elétrico. Em Python, você usa `lista.sort()` sem saber que algoritmo há por dentro.

## Abstração e encapsulamento {#e-encapsulamento}

As duas ideias andam juntas e costumam ser confundidas:

| | Abstração | Encapsulamento |
|---|---|---|
| Pergunta | **O que** o objeto oferece? | **Como** o estado fica protegido? |
| Momento | Ao projetar a classe | Ao escrevê-la |
| Resultado | Uma interface simples | Regras que não podem ser contornadas |

A abstração decide que uma `Conta` tem `sacar` e `saldo`. O encapsulamento garante que não haja outro caminho para mudar o saldo.

## Por que existe {#por-que-existe}

Uma boa interface permite **trocar a implementação** sem alterar quem a usa. Veja um contador de votos que guarda todos os votos em uma lista:

```python
class Urna:
    def __init__(self) -> None:
        self._votos: list[str] = []

    def votar(self, candidato: str) -> None:
        self._votos.append(candidato)

    def total_de(self, candidato: str) -> int:
        return self._votos.count(candidato)


def apurar(urna: Urna, candidatos: list[str]) -> str:
    return max(candidatos, key=urna.total_de)


urna = Urna()
for voto in ["Ana", "Rui", "Ana"]:
    urna.votar(voto)
print(apurar(urna, ["Ana", "Rui"]), urna.total_de("Ana"))
```

```saida
Ana 2
```

Com milhões de votos, `count` percorre a lista inteira a cada consulta. A implementação pode ser trocada por um dicionário, e `apurar` continua **exatamente igual**:

```python
class Urna:
    def __init__(self) -> None:
        self._totais: dict[str, int] = {}

    def votar(self, candidato: str) -> None:
        self._totais[candidato] = self._totais.get(candidato, 0) + 1

    def total_de(self, candidato: str) -> int:
        return self._totais.get(candidato, 0)


def apurar(urna: Urna, candidatos: list[str]) -> str:
    return max(candidatos, key=urna.total_de)


urna = Urna()
for voto in ["Ana", "Rui", "Ana"]:
    urna.votar(voto)
print(apurar(urna, ["Ana", "Rui"]), urna.total_de("Ana"))
```

```saida
Ana 2
```

<figure class="diagrama"><svg viewBox="0 0 700 200" role="img" aria-label="A função apurar conhece apenas a interface votar e total_de. Atrás dela, a implementação com lista foi trocada por outra com dicionário">
<rect class="d-caixa" x="10" y="70" width="140" height="56" rx="6"/><text class="meio mono" x="80" y="94">apurar()</text><text class="meio peq" x="80" y="113">usa a urna</text>
<path class="d-seta" d="M150 98H237"/>
<rect class="d-aqui" x="240" y="45" width="170" height="106" rx="6"/><text class="meio forte" x="325" y="70">interface</text><text class="meio mono" x="325" y="100">votar()</text><text class="meio mono" x="325" y="125">total_de()</text>
<path class="d-seta" d="M410 75L497 48"/><path class="d-seta" d="M410 121L497 148"/>
<rect class="d-caixa" x="500" y="15" width="190" height="56" rx="6"/><text class="meio" x="595" y="39">implementação 1</text><text class="meio peq" x="595" y="58">lista de votos</text>
<rect class="d-azul" x="500" y="125" width="190" height="56" rx="6"/><text class="meio" x="595" y="149">implementação 2</text><text class="meio peq" x="595" y="168">dicionário de totais</text>
</svg><figcaption>Quem depende só da interface não precisa saber que houve uma troca.</figcaption></figure>

Se `apurar` tivesse usado `urna._votos.count(...)`, a mudança a quebraria. É por isso que o sublinhado deve ser respeitado.

## Escolher o nível certo {#nivel}

O que é essencial depende do **propósito**. Uma pessoa, em sistemas diferentes:

| Sistema | O que interessa |
|---|---|
| Hospital | Tipo sanguíneo, alergias, histórico |
| Academia | Plano, frequência, medidas |
| Biblioteca | Empréstimos em aberto, multas |

Modelar "a pessoa completa" é impossível e inútil. Inclua só o que o programa usa. Nomes também indicam o nível: `enviar_confirmacao(pedido)` expressa a intenção, e `abrir_conexao_smtp_e_enviar_texto(...)` expõe o mecanismo.

## Exemplo prático: um cronômetro testável {#exemplo-pratico}

```python arquivo="cronometro.py"
import time
from collections.abc import Callable


class Cronometro:
    """Mede tempo decorrido, com pausas."""

    def __init__(self, relogio: Callable[[], float] = time.perf_counter) -> None:
        self._relogio = relogio
        self._acumulado = 0.0
        self._inicio: float | None = None

    @property
    def decorrido(self) -> float:
        """Segundos medidos até agora, sem contar as pausas."""
        if self._inicio is None:
            return self._acumulado
        return self._acumulado + self._relogio() - self._inicio

    def iniciar(self) -> None:
        if self._inicio is None:
            self._inicio = self._relogio()

    def pausar(self) -> None:
        self._acumulado = self.decorrido
        self._inicio = None


instantes = [10.0, 13.0, 100.0, 102.5]
cronometro = Cronometro(relogio=lambda: instantes.pop(0))
cronometro.iniciar()
cronometro.pausar()
print(cronometro.decorrido)
cronometro.iniciar()
cronometro.pausar()
print(cronometro.decorrido)
```

```saida
3.0
5.5
```

**Análise.**

- A interface tem três elementos: `iniciar`, `pausar` e `decorrido`. Quem usa não vê instantes, somas nem pausas.
- Iniciar duas vezes ou pausar duas vezes não causa erro nem distorce a medida.
- O relógio é recebido como parâmetro. No uso normal, é o do sistema. No teste, uma lista de instantes fictícios permite conferir o resultado sem esperar.
- `instantes.pop(0)` retira e devolve o primeiro instante da lista. A cada consulta, o relógio falso avança para o próximo.

## Quando abstrair demais atrapalha {#excesso}

Cada camada tem um custo: mais arquivos, mais nomes, mais saltos para entender o que acontece. Sinais de excesso:

- uma classe que só repassa chamadas para outra;
- uma interface com uma única implementação e nenhuma previsão de outra;
- nomes vagos, como `GerenciadorDeProcessamento`.

Abstraia quando houver **dois casos concretos**, ou uma razão clara para esperar a mudança.

## Erros comuns {#erros-comuns}

**Vazar a implementação no nome.** `obter_lista_de_votos()` obriga a sempre haver uma lista.

**Interface enorme.** Vinte métodos públicos são vinte promessas. Pergunte de cada um: alguém de fora precisa disto?

**Abstrair antes de entender.** A primeira ideia de generalização costuma estar errada. Escreva o caso concreto e observe o que se repete.

## Boas práticas {#boas-praticas}

- Escreva primeiro o código que **usará** a classe.
- Documente o que os métodos prometem, e não como trabalham.
- Dependa da interface, nunca de atributos com sublinhado.

## Exercícios {#exercicios}

:::exercicio basico Interface de uma cafeteira
Liste os métodos públicos de uma `Cafeteira` e o que deve ficar escondido.

:::solucao
Público: `abastecer_agua(ml)`, `colocar_po(gramas)`, `preparar(xicaras)` e uma consulta como `pronta`. Escondido: temperatura da resistência, pressão, tempo de cada fase, sensores. Se `preparar` exigisse a temperatura como argumento, a pessoa precisaria entender de resistências para tomar um café.
:::
:::

:::exercicio intermediario Troque a implementação
A classe guarda todas as notas. Reescreva-a para guardar só o necessário, sem alterar a interface:

```python
class Media:
    def __init__(self):
        self._notas = []

    def registrar(self, nota):
        self._notas.append(nota)

    @property
    def valor(self):
        return sum(self._notas) / len(self._notas) if self._notas else None
```

:::solucao
```python
class Media:
    """Média de valores registrados um a um."""

    def __init__(self) -> None:
        self._soma = 0.0
        self._quantidade = 0

    def registrar(self, nota: float) -> None:
        self._soma += nota
        self._quantidade += 1

    @property
    def valor(self) -> float | None:
        return self._soma / self._quantidade if self._quantidade else None


media = Media()
print(media.valor)
for nota in (7, 9, 8):
    media.registrar(nota)
print(media.valor)
```

```saida
None
8.0
```

A memória usada deixa de crescer com a quantidade de notas. O preço: não é mais possível, no futuro, remover uma nota ou calcular a mediana. Toda implementação favorece algumas operações.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Classes abstratas e ABC](14-classes-abstratas.html)
- [Uma função é um contrato](/modulos/04-funcoes/01-o-que-sao-funcoes.html#contrato)
- Documentação oficial: [`time.perf_counter`](https://docs.python.org/pt-br/3/library/time.html#time.perf_counter)

=== modulos/05-poo/10-heranca.html | Herança e super() | Criar uma classe a partir de outra, reaproveitando o que é comum e acrescentando o que é específico.
## O que é {#o-que-e}

**Herança** é o mecanismo pelo qual uma classe recebe os atributos e métodos de outra. A classe original é a **superclasse** (ou classe base, ou mãe). A nova é a **subclasse** (ou derivada, ou filha).

```python
class Funcionario:
    def __init__(self, nome: str, salario: float) -> None:
        self.nome = nome
        self.salario = salario

    def descrever(self) -> str:
        return f"{self.nome}, R$ {self.salario:.2f}"


class Gerente(Funcionario):
    def aprovar_ferias(self, funcionario: Funcionario) -> str:
        return f"{self.nome} aprovou as férias de {funcionario.nome}"


rui = Funcionario("Rui", 2500)
lia = Gerente("Lia", 6000)
print(lia.descrever())
print(lia.aprovar_ferias(rui))
```

```saida
Lia, R$ 6000.00
Lia aprovou as férias de Rui
```

`Gerente` não define `__init__` nem `descrever`. Recebeu os dois de `Funcionario` e acrescentou um método.

## Por que existe {#por-que-existe}

Para expressar a relação **"é um"**: todo gerente **é um** funcionário, e tudo que vale para funcionários vale para gerentes. O código comum fica em um lugar, e um objeto da subclasse pode ser usado onde se espera a superclasse.

O reaproveitamento sozinho **não** justifica a herança. Se a frase "X é um Y" soa errada, a relação é outra, e o capítulo 15 mostra [a alternativa](15-composicao.html).

## Como funciona {#como-funciona}

Ao procurar um atributo ou método, o Python olha no objeto, na classe dele e depois em cada superclasse, até `object`, da qual todas herdam:

<figure class="diagrama"><svg viewBox="0 0 700 290" role="img" aria-label="Busca de lia.descrever: não está no objeto nem em Gerente, e é encontrado em Funcionario">
<rect class="d-caixa" x="230" y="10" width="220" height="38" rx="6"/><text class="meio mono" x="340" y="34">object</text>
<rect class="d-aqui" x="230" y="78" width="220" height="72" rx="6"/><text class="meio forte" x="340" y="100">Funcionario</text><path class="d-linha" d="M230 110H450"/><text class="meio mono peq" x="340" y="135">__init__, descrever</text>
<rect class="d-azul" x="230" y="180" width="220" height="56" rx="6"/><text class="meio forte" x="340" y="201">Gerente</text><path class="d-linha" d="M230 210H450"/><text class="meio mono peq" x="340" y="228">aprovar_ferias</text>
<path class="d-seta" d="M340 78V51"/><path class="d-seta" d="M340 180V153"/>
<rect class="d-caixa" x="10" y="190" width="150" height="38" rx="6"/><text class="meio mono" x="85" y="214">lia</text><path class="d-seta" d="M160 209H227"/>
<text class="peq" x="475" y="205">1. lia.descrever: não está</text><text class="peq" x="475" y="222">em Gerente</text><text class="peq" x="475" y="110">2. está em Funcionario:</text><text class="peq" x="475" y="127">a busca termina</text><text class="peq" x="475" y="34">não chega até aqui</text>
<text class="meio peq" x="340" y="268">a seta entre classes significa "herda de" e aponta para a superclasse</text>
</svg><figcaption>É a mesma busca dos atributos de classe, estendida para cima.</figcaption></figure>

```python
class Funcionario:
    pass


class Gerente(Funcionario):
    pass


lia = Gerente()
print(isinstance(lia, Gerente), isinstance(lia, Funcionario))
print(issubclass(Gerente, Funcionario), issubclass(Funcionario, Gerente))
print([classe.__name__ for classe in Gerente.__mro__])
```

```saida
True True
True False
['Gerente', 'Funcionario', 'object']
```

`__mro__` (*method resolution order*) é a ordem de busca. `type(lia) == Funcionario` seria falso. Por isso, prefira `isinstance` para perguntar o tipo.

## super(): completar o que foi herdado {#super}

Se a subclasse define o próprio `__init__`, o da superclasse **não** é executado automaticamente. `super()` dá acesso à versão herdada:

:::rastreador

```python
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

class Vendedor(Funcionario):
    def __init__(self, nome, salario, comissao):
        super().__init__(nome, salario)
        self.comissao = comissao

ana = Vendedor("Ana", 2000, 5)
print(ana.nome, ana.comissao)
```

```passos
Registra a superclasse.
Registra a subclasse, que tem um __init__ próprio.
Cria um Vendedor e chama o __init__ dele.
super() encontra a versão de Funcionario e a chama com o mesmo objeto.
Dentro do __init__ de Funcionario, self continua sendo o Vendedor #1.
O nome já foi guardado. Agora, o salário.
De volta ao __init__ de Vendedor, só falta o que é específico.
O objeto tem os três atributos.
```

:::

Sem a chamada a `super().__init__`, o objeto não teria `nome` nem `salario`, e o erro só apareceria ao usá-los. Chame-a na **primeira linha** do `__init__` da subclasse, salvo se houver um motivo para fazer algo antes.

## Exemplo prático: conteúdo de uma plataforma {#exemplo-pratico}

```python arquivo="plataforma.py"
class Conteudo:
    """Item publicado em uma plataforma de cursos."""

    def __init__(self, titulo: str, autor: str) -> None:
        self.titulo = titulo
        self.autor = autor
        self._concluido_por: set[str] = set()

    def concluir(self, aluno: str) -> None:
        self._concluido_por.add(aluno)

    @property
    def conclusoes(self) -> int:
        return len(self._concluido_por)


class Video(Conteudo):
    def __init__(self, titulo: str, autor: str, segundos: int) -> None:
        super().__init__(titulo, autor)
        self.segundos = segundos

    @property
    def duracao(self) -> str:
        return f"{self.segundos // 60}min{self.segundos % 60:02d}s"


class Teste(Conteudo):
    def __init__(self, titulo: str, autor: str, gabarito: str) -> None:
        super().__init__(titulo, autor)
        self._gabarito = gabarito

    def corrigir(self, aluno: str, respostas: str) -> int:
        """Devolve a quantidade de acertos e registra a conclusão."""
        self.concluir(aluno)
        return sum(r == g for r, g in zip(respostas, self._gabarito))


aula = Video("Herança", "Lia", 754)
teste = Teste("Revisão", "Lia", "abcd")
aula.concluir("Rui")
aula.concluir("Rui")
print(aula.duracao, aula.conclusoes)
print(teste.corrigir("Rui", "abdd"), teste.conclusoes)
```

```saida
12min34s 1
3 1
```

**Análise.**

- Título, autor e conclusões estão em um lugar só. Um novo tipo, como `Artigo`, ganha tudo isso de graça.
- `corrigir` usa `self.concluir`, um método herdado, como se fosse da própria classe.
- O conjunto evita contar duas vezes o mesmo aluno.
- A frase passa no teste: um vídeo **é um** conteúdo, e um teste também.

## Herança múltipla {#multipla}

:::nota Opcional na primeira leitura
Siga para os erros comuns e volte aqui quando encontrar uma classe com duas superclasses em uma biblioteca.
:::

Uma classe pode herdar de várias: `class A(B, C)`. A busca segue a ordem de `__mro__`, da esquerda para a direita, visitando cada classe uma vez. O uso mais comum são os *mixins*, classes pequenas que acrescentam uma capacidade:

```python
class Exportavel:
    """Acrescenta a exportação dos atributos como texto."""

    def exportar(self) -> str:
        return ";".join(f"{nome}={valor}" for nome, valor in vars(self).items())


class Produto:
    def __init__(self, nome: str, preco: float) -> None:
        self.nome = nome
        self.preco = preco


class ProdutoExportavel(Exportavel, Produto):
    pass


print(ProdutoExportavel("Café", 12.5).exportar())
```

```saida
nome=Café;preco=12.5
```

Você a encontrará em bibliotecas como o Django. No próprio código, use-a raramente: com duas superclasses que têm estado, o comportamento fica difícil de prever.

## Herdar de tipos embutidos {#embutidos}

`class MinhaLista(list)` é permitido, mas traz surpresas: a subclasse ganha dezenas de métodos (`insert`, `extend`, `+=`), e todos precisariam respeitar as regras dela. Uma classe que **contém** uma lista e expõe só o necessário é quase sempre melhor.

## Erros comuns {#erros-comuns}

**Esquecer `super().__init__()`.** O sintoma é `AttributeError` em um atributo que "deveria existir".

**Escrever `super().__init__(self, nome)`.** `self` já é enviado. O erro é de argumentos em excesso.

**Herdar para aproveitar código.** `class Pilha(list)` ou `class Carro(Motor)`. Um carro não é um motor. Ele **tem** um motor.

**Hierarquias profundas.** Com quatro ou cinco níveis, entender um método exige abrir quatro ou cinco classes. Dois níveis bastam para a maioria dos casos.

## Boas práticas {#boas-praticas}

- Faça o teste do "é um", e um segundo: a subclasse funciona em **todo** lugar em que a superclasse é usada?
- Coloque na superclasse só o que vale para todas as subclasses.
- Entre herança e composição, comece pela composição.

## Exercícios {#exercicios}

:::exercicio basico Primeira subclasse
Crie `Instrumento(nome)`, com o método `apresentar()`, que devolve `Este é um violino.` Depois, crie a subclasse `InstrumentoDeCorda`, que recebe também o número de cordas e tem o método `afinar()`, que devolve `Afinando 4 cordas.`

:::solucao
```python
class Instrumento:
    def __init__(self, nome: str) -> None:
        self.nome = nome

    def apresentar(self) -> str:
        return f"Este é um {self.nome}."


class InstrumentoDeCorda(Instrumento):
    def __init__(self, nome: str, cordas: int) -> None:
        super().__init__(nome)
        self.cordas = cordas

    def afinar(self) -> str:
        return f"Afinando {self.cordas} cordas."


violino = InstrumentoDeCorda("violino", 4)
print(violino.apresentar())
print(violino.afinar())
```

```saida
Este é um violino.
Afinando 4 cordas.
```

`apresentar` não foi escrito na subclasse: veio da superclasse. Sem `super().__init__(nome)`, ele falharia com `AttributeError`.
:::
:::

:::exercicio basico Livro digital
Crie `Livro(titulo, paginas)` e a subclasse `LivroDigital`, que recebe também o tamanho em megabytes. Mostre com `isinstance` que um livro digital também é um livro, e que o contrário não vale.

:::solucao
```python
class Livro:
    def __init__(self, titulo: str, paginas: int) -> None:
        self.titulo = titulo
        self.paginas = paginas


class LivroDigital(Livro):
    def __init__(self, titulo: str, paginas: int, megabytes: float) -> None:
        super().__init__(titulo, paginas)
        self.megabytes = megabytes


impresso = Livro("Vidas Secas", 176)
digital = LivroDigital("Vidas Secas", 176, 2.4)
print(isinstance(digital, Livro), isinstance(impresso, LivroDigital))
```

```saida
True False
```
:::
:::

:::exercicio basico É um ou tem um?
Classifique: (1) carro e roda; (2) gato e animal; (3) pedido e cliente; (4) quadrado e forma geométrica; (5) turma e aluno; (6) conta poupança e conta.

:::solucao
"É um" (herança possível): 2, 4 e 6. "Tem um" (composição): 1, 3 e 5.
:::
:::

:::exercicio intermediario Veículos
Crie `Veiculo(placa, diaria)`, com `custo(dias)`. `Caminhao` tem também a carga em toneladas e um método `custo_por_tonelada(dias)`. Não repita código.

:::solucao
```python
class Veiculo:
    def __init__(self, placa: str, diaria: float) -> None:
        self.placa = placa
        self.diaria = diaria

    def custo(self, dias: int) -> float:
        return self.diaria * dias


class Caminhao(Veiculo):
    def __init__(self, placa: str, diaria: float, toneladas: float) -> None:
        super().__init__(placa, diaria)
        self.toneladas = toneladas

    def custo_por_tonelada(self, dias: int) -> float:
        return self.custo(dias) / self.toneladas


frota = [Veiculo("ABC1D23", 150), Caminhao("XYZ9K87", 800, 10)]
print([veiculo.custo(3) for veiculo in frota])
print(frota[1].custo_por_tonelada(3))
```

```saida
[450, 2400]
240.0
```
:::
:::

## Conteúdos relacionados {#relacionados}

- [Sobrescrita de métodos](11-sobrescrita.html)
- [Associação, agregação e composição](15-composicao.html)
- Documentação oficial: [herança](https://docs.python.org/pt-br/3/tutorial/classes.html#inheritance) e [`super`](https://docs.python.org/pt-br/3/library/functions.html#super)

=== modulos/05-poo/11-sobrescrita.html | Sobrescrita de métodos | Dar a uma subclasse a própria versão de um método herdado, sem quebrar as expectativas de quem o usa.
## O que é {#o-que-e}

**Sobrescrever** um método é definir, na subclasse, outro com o **mesmo nome**. Para os objetos da subclasse, a nova versão substitui a herdada.

```python
class Funcionario:
    def __init__(self, salario: float) -> None:
        self.salario = salario

    def bonus(self) -> float:
        return self.salario * 0.05


class Gerente(Funcionario):
    def bonus(self) -> float:
        return self.salario * 0.15


print(Funcionario(2000).bonus(), Gerente(2000).bonus())
```

```saida
100.0 300.0
```

Funciona por causa da ordem de busca: `Gerente` é consultada antes de `Funcionario`, e a procura termina na primeira definição.

## Substituir ou estender {#substituir-ou-estender}

| | Substituir | Estender |
|---|---|---|
| O que faz | Ignora a versão herdada | Usa a versão herdada e acrescenta algo |
| Como | Não chama `super()` | Chama `super().metodo()` |
| Quando | A regra é outra | A regra é a mesma, com um adicional |

```python
class Funcionario:
    def __init__(self, nome: str, salario: float) -> None:
        self.nome = nome
        self.salario = salario

    def descrever(self) -> str:
        return f"{self.nome}: R$ {self.salario:.2f}"

    def pagamento(self) -> float:
        return self.salario


class Vendedor(Funcionario):
    def __init__(self, nome: str, salario: float, vendas: float) -> None:
        super().__init__(nome, salario)
        self.vendas = vendas

    def pagamento(self) -> float:
        return super().pagamento() + self.vendas * 0.03

    def descrever(self) -> str:
        return f"{super().descrever()} + comissão"


ana = Vendedor("Ana", 2000, 50_000)
print(ana.descrever())
print(ana.pagamento())
```

```saida
Ana: R$ 2000.00 + comissão
3500.0
```

Se amanhã o pagamento base passar a incluir vale-transporte, `Vendedor` acompanha sem alteração, porque usa `super().pagamento()` em vez de repetir `self.salario`.

## Métodos herdados de object {#object}

Toda classe herda de `object` algumas versões padrão. Sobrescrevê-las é tão comum que há capítulos só para isso: a [exibição do objeto](16-str-e-repr.html) e a [comparação](17-len-eq-lt.html).

```python
class Moeda:
    def __init__(self, centavos: int) -> None:
        self.centavos = centavos

    def __str__(self) -> str:
        return f"R$ {self.centavos / 100:.2f}"


print(Moeda(1250))
```

```saida
R$ 12.50
```

## Respeitar o contrato {#contrato}

Quem recebe um `Funcionario` espera poder chamar `pagamento()` sem argumentos e receber um número. Uma subclasse que muda isso quebra esse código:

```python erro="TypeError"
class Funcionario:
    def pagamento(self) -> float:
        return 2000.0


class Horista(Funcionario):
    def pagamento(self, horas: int) -> float:
        return horas * 25.0


def folha(equipe: list[Funcionario]) -> float:
    return sum(funcionario.pagamento() for funcionario in equipe)


print(folha([Funcionario(), Horista()]))
```

`folha` está correta. O erro é de `Horista`, que se apresenta como um funcionário e não se comporta como um. A solução é guardar as horas no objeto e manter a assinatura. Ao sobrescrever:

- aceite pelo menos os mesmos argumentos;
- devolva o mesmo tipo de resultado;
- não exija condições que a superclasse não exigia;
- não cause erros que a superclasse não causava.

É o **princípio da substituição de Liskov**, retomado no [capítulo sobre SOLID](20-solid.html).

## O decorador @override {#override}

:::nota Opcional na primeira leitura
É uma ajuda para quem usa um verificador de tipos. A sobrescrita funciona do mesmo modo sem ela.
:::

Um erro de digitação ao sobrescrever não gera aviso: cria um método novo, e o antigo continua valendo. Desde o Python 3.12, é possível declarar a intenção:

```python
from typing import override


class Relatorio:
    def cabecalho(self) -> str:
        return "Relatório"


class RelatorioMensal(Relatorio):
    @override
    def cabecalho(self) -> str:
        return super().cabecalho() + " mensal"


print(RelatorioMensal().cabecalho())
```

```saida
Relatório mensal
```

Como as anotações de tipo, `@override` não é verificado na execução. São os verificadores que apontam quando não existe, na superclasse, um método com aquele nome.

## Exemplo prático: descontos em uma loja {#exemplo-pratico}

```python arquivo="precos.py"
class Produto:
    """Produto com preço normal."""

    def __init__(self, nome: str, preco: float) -> None:
        self.nome = nome
        self.preco = preco

    def preco_para(self, quantidade: int) -> float:
        """Devolve o valor total para a quantidade pedida."""
        return self.preco * quantidade


class ProdutoEmPromocao(Produto):
    """A cada três unidades, uma é grátis."""

    def preco_para(self, quantidade: int) -> float:
        gratis = quantidade // 3
        return super().preco_para(quantidade - gratis)


class ProdutoAtacado(Produto):
    """Desconto de 20% a partir de dez unidades."""

    def preco_para(self, quantidade: int) -> float:
        total = super().preco_para(quantidade)
        return total * 0.8 if quantidade >= 10 else total


carrinho = [
    (Produto("Pão", 1.0), 10),
    (ProdutoEmPromocao("Suco", 6.0), 7),
    (ProdutoAtacado("Copo", 0.5), 100),
]
for produto, quantidade in carrinho:
    print(f"{quantidade:>3} x {produto.nome:<4} {produto.preco_para(quantidade):>6.2f}")
print("Total:", sum(p.preco_para(q) for p, q in carrinho))
```

```saida
 10 x Pão   10.00
  7 x Suco  30.00
100 x Copo  40.00
Total: 80.0
```

**Análise.**

- O cálculo do carrinho não sabe que existem promoções. Chama `preco_para` e confia no contrato.
- Uma nova política é uma nova classe, sem tocar nas existentes.
- As duas subclasses usam `super()`: uma muda a **entrada** (a quantidade cobrada), e a outra, a **saída** (o total).
- Limite deste modelo: um produto não pode estar em promoção **e** no atacado. Quando as variações se combinam, a [composição](15-composicao.html) é melhor.

## Erros comuns {#erros-comuns}

**Chamar a si mesmo.** `return self.preco_para(q) * 0.8` dentro de `preco_para` causa recursão infinita. O correto é `super().preco_para(q)`.

**Escrever dois métodos com o mesmo nome na mesma classe.** Mesmo que os parâmetros sejam diferentes, o segundo simplesmente **substitui** o primeiro. Use parâmetros padrão.

:::nota Se você vem de outra linguagem
Em Java e C#, os dois métodos coexistiriam, o que se chama de *sobrecarga*. Em Python, ela não existe.
:::

**Sobrescrever para desativar.** Uma subclasse que implementa um método com `raise ValueError("não permitido")` não deveria herdar daquela classe.

## Boas práticas {#boas-praticas}

- Mantenha a mesma assinatura.
- Prefira estender a copiar o código da superclasse.
- Use `@override` em projetos com verificador de tipos.

## Exercícios {#exercicios}

:::exercicio basico Saudações
Crie `Atendente`, com `saudar(nome)`, que devolve `Olá, Ana!`. `AtendenteFormal` devolve `Prezado(a) Ana,`. `AtendenteNoturno` devolve a saudação comum seguida de ` Boa noite.`. Qual substitui e qual estende?

:::solucao
```python
class Atendente:
    def saudar(self, nome: str) -> str:
        return f"Olá, {nome}!"


class AtendenteFormal(Atendente):
    def saudar(self, nome: str) -> str:
        return f"Prezado(a) {nome},"


class AtendenteNoturno(Atendente):
    def saudar(self, nome: str) -> str:
        return super().saudar(nome) + " Boa noite."


for atendente in (Atendente(), AtendenteFormal(), AtendenteNoturno()):
    print(atendente.saudar("Ana"))
```

```saida
Olá, Ana!
Prezado(a) Ana,
Olá, Ana! Boa noite.
```

`AtendenteFormal` substitui. `AtendenteNoturno` estende, com `super()`.
:::
:::

:::exercicio intermediario Conta com limite
A partir de `Conta`, crie `ContaEspecial`, que pode ficar negativa até um limite. Só o critério de saque deve mudar.

```python
class Conta:
    def __init__(self, saldo=0):
        self._saldo = saldo

    def sacar(self, valor):
        if valor <= 0 or valor > self._saldo:
            raise ValueError("Saque não permitido.")
        self._saldo -= valor
```

:::solucao
Copiar `sacar` inteiro funcionaria, mas repetiria a regra do valor positivo. É melhor separar a parte que varia:

```python
class Conta:
    def __init__(self, saldo: float = 0) -> None:
        self._saldo = saldo

    @property
    def saldo(self) -> float:
        return self._saldo

    @property
    def disponivel(self) -> float:
        return self._saldo

    def sacar(self, valor: float) -> None:
        if valor <= 0 or valor > self.disponivel:
            raise ValueError("Saque não permitido.")
        self._saldo -= valor


class ContaEspecial(Conta):
    def __init__(self, saldo: float = 0, limite: float = 500) -> None:
        super().__init__(saldo)
        self.limite = limite

    @property
    def disponivel(self) -> float:
        return super().disponivel + self.limite


for conta in (Conta(100), ContaEspecial(100)):
    try:
        conta.sacar(300)
        print("Saldo:", conta.saldo)
    except ValueError as erro:
        print(erro)
```

```saida
Saque não permitido.
Saldo: -200
```

`sacar` existe uma vez só. A superclasse define o procedimento, e a subclasse ajusta um passo. Properties também podem ser sobrescritas.
:::
:::

:::exercicio desafiador Siga a busca
Sem executar, diga o que é exibido e explique a primeira linha:

```python
class A:
    nome = "A"

    def quem(self):
        return self.nome

    def mostrar(self):
        return "mostra " + self.quem()

class B(A):
    nome = "B"

class C(B):
    def quem(self):
        return "C/" + super().quem()

print(C().mostrar())
print(B().mostrar())
```

:::solucao
```texto
mostra C/B
mostra B
```

`mostrar` está em `A`, mas `self` é um objeto `C`. A busca de `self.quem` **recomeça** em `C`, que tem a própria versão. Ela chama a de `A` por meio de `super()`, e ali `self.nome` também é procurado a partir de `C`: não há em `C`, e é encontrado em `B`.

A regra que resolve todos esses casos: a busca por `self` sempre começa na classe **do objeto**, não importa em que classe o método foi escrito.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Polimorfismo](12-polimorfismo.html)
- [Princípios SOLID em Python](20-solid.html)
- Documentação oficial: [`typing.override`](https://docs.python.org/pt-br/3/library/typing.html#typing.override)

=== modulos/05-poo/12-polimorfismo.html | Polimorfismo | O mesmo pedido feito a objetos diferentes, com cada um respondendo a seu modo.
## O que é {#o-que-e}

**Polimorfismo** significa "muitas formas". Em programação, é a capacidade de usar objetos de tipos diferentes **do mesmo modo**, desde que todos ofereçam a operação pedida.

Você já o utiliza sem perceber:

```python
print(len("abc"), len([1, 2]), len({"a": 1}))
print(2 + 3, "a" + "b", [1] + [2])
```

```saida
3 2 1
5 ab [1, 2]
```

`len` não tem um `if` para cada tipo. Ele pede o tamanho, e cada objeto sabe o seu.

## Por que existe {#por-que-existe}

Sem polimorfismo, cada ponto do programa que lida com variações precisa conhecer todas elas:

```python
import math


def area(forma: dict) -> float:
    if forma["tipo"] == "círculo":
        return math.pi * forma["raio"] ** 2
    if forma["tipo"] == "retângulo":
        return forma["base"] * forma["altura"]
    raise ValueError(f"Forma desconhecida: {forma['tipo']}")


print(area({"tipo": "retângulo", "base": 3, "altura": 2}))
```

```saida
6
```

O problema não é este `if`. São os **outros**: haverá um igual em `perimetro`, em `desenhar` e em `exportar`. Acrescentar o triângulo exige encontrar e alterar todos. Com polimorfismo, cada forma responde por si:

```python
import math


class Circulo:
    def __init__(self, raio: float) -> None:
        self.raio = raio

    def area(self) -> float:
        return math.pi * self.raio ** 2


class Retangulo:
    def __init__(self, base: float, altura: float) -> None:
        self.base = base
        self.altura = altura

    def area(self) -> float:
        return self.base * self.altura


formas = [Circulo(1), Retangulo(3, 2), Retangulo(1, 1)]
print(f"{sum(forma.area() for forma in formas):.2f}")
```

```saida
10.14
```

A soma não pergunta o tipo. Um `Triangulo` com o método `area` entraria na lista sem que nenhuma linha existente mudasse.

<figure class="diagrama"><svg viewBox="0 0 700 225" role="img" aria-label="A mesma chamada forma.area() leva a códigos diferentes, conforme a classe do objeto">
<rect class="d-aqui" x="20" y="85" width="190" height="56" rx="6"/><text class="meio mono" x="115" y="109">forma.area()</text><text class="meio peq" x="115" y="128">uma única chamada</text>
<path class="d-seta" d="M210 100L387 42"/><path class="d-seta" d="M210 113H387"/><path class="d-seta" d="M210 126L387 184"/>
<text class="meio peq" x="292" y="52">é Circulo</text><text class="meio peq" x="300" y="105">é Retangulo</text><text class="meio peq" x="292" y="178">é Triangulo</text>
<rect class="d-azul" x="390" y="15" width="290" height="46" rx="6"/><text class="meio mono" x="535" y="43">math.pi * raio ** 2</text>
<rect class="d-azul" x="390" y="90" width="290" height="46" rx="6"/><text class="meio mono" x="535" y="118">base * altura</text>
<rect class="d-caixa" x="390" y="165" width="290" height="46" rx="6"/><text class="meio mono" x="535" y="187">base * altura / 2</text><text class="meio peq" x="535" y="203">acrescentada depois</text>
</svg><figcaption>Quem escolhe o código é o objeto, no momento da chamada.</figcaption></figure>

## Com herança e sem herança {#com-e-sem-heranca}

O polimorfismo **não exige** uma superclasse em comum: `Circulo` e `Retangulo` acima não têm relação entre si. Basta ter o método. É o que se chama de [duck typing](19-duck-typing.html).

:::nota Se você vem de outra linguagem
Em Java e C#, as duas classes precisariam de uma superclasse ou interface em comum.
:::

A herança continua útil em dois casos: quando há **código comum** a aproveitar e quando se quer **garantir** que todas as variações implementem os métodos, com uma [classe abstrata](14-classes-abstratas.html).

```python
class Notificacao:
    """Base das notificações: cuida do que é comum a todas."""

    LIMITE = 100

    def __init__(self, destino: str) -> None:
        self.destino = destino

    def enviar(self, mensagem: str) -> str:
        return f"{self.canal()} para {self.destino}: {mensagem[:self.LIMITE]}"

    def canal(self) -> str:
        return "Aviso"


class Email(Notificacao):
    def canal(self) -> str:
        return "E-mail"


class Sms(Notificacao):
    LIMITE = 10

    def canal(self) -> str:
        return "SMS"


for notificacao in (Email("ana@site.com"), Sms("9999-0001")):
    print(notificacao.enviar("Seu pedido foi enviado."))
```

```saida
E-mail para ana@site.com: Seu pedido foi enviado.
SMS para 9999-0001: Seu pedido
```

`enviar` está só na superclasse e chama `self.canal()` e `self.LIMITE`, que são procurados a partir da classe do objeto. A superclasse define o roteiro, e as subclasses preenchem as lacunas.

## Exemplo prático: formas de pagamento {#exemplo-pratico}

```python arquivo="pagamentos.py"
class Pix:
    def cobrar(self, valor: float) -> str:
        return f"Pix de R$ {valor * 0.95:.2f}, com 5% de desconto"


class Boleto:
    TARIFA = 3.50

    def cobrar(self, valor: float) -> str:
        return f"Boleto de R$ {valor + self.TARIFA:.2f}, com a tarifa"


class Cartao:
    def __init__(self, parcelas: int = 1) -> None:
        self.parcelas = parcelas

    def cobrar(self, valor: float) -> str:
        return f"Cartão em {self.parcelas}x de R$ {valor / self.parcelas:.2f}"


FORMAS = {"1": Pix(), "2": Boleto(), "3": Cartao(parcelas=3)}


def finalizar(valor: float, opcao: str) -> str:
    forma = FORMAS.get(opcao)
    if forma is None:
        return "Forma de pagamento inválida."
    return forma.cobrar(valor)


for opcao in ("1", "2", "3", "9"):
    print(finalizar(300, opcao))
```

```saida
Pix de R$ 285.00, com 5% de desconto
Boleto de R$ 303.50, com a tarifa
Cartão em 3x de R$ 100.00
Forma de pagamento inválida.
```

**Análise.**

- `finalizar` tem um `if` só, para a opção inválida. Não há nenhum por forma de pagamento.
- `Cartao` tem configuração própria, e isso não afeta quem o usa. Cada objeto chega pronto.
- É o [dicionário de funções](/modulos/04-funcoes/08-primeira-classe.html#dicionario) do módulo 4, agora com objetos. Se não houvesse estado nem outros métodos, funções seriam suficientes.
- Onde o `if` por tipo desaparece do uso, ele reaparece uma única vez na **escolha** do objeto. Isso é esperado.

## Quando o if é melhor {#quando-if}

Polimorfismo compensa quando as variações **se repetem** em várias operações ou **crescem** com o tempo. Uma única decisão entre dois casos estáveis é mais clara com `if`.

## Erros comuns {#erros-comuns}

**Perguntar o tipo antes de chamar.** `if isinstance(f, Circulo): ... elif isinstance(f, Retangulo): ...` recria o problema que o polimorfismo resolve. Mova cada ramo para a classe correspondente.

**Métodos com o mesmo nome e significados diferentes.** `Porta.abrir()` e `Arquivo.abrir()` não são polimorfismo. Só faz sentido tratar igual o que promete a mesma coisa.

**Retornos incompatíveis.** Se um `area` devolve número e outro, texto, a soma falha.

## Boas práticas {#boas-praticas}

- Defina primeiro a operação comum, com o mesmo nome, parâmetros e retorno.
- Dependa da operação, e não da classe.
- Ao ver o mesmo `if tipo` pela segunda vez, considere classes.

## Exercícios {#exercicios}

:::exercicio basico Animais, sem herança
Crie três classes com o método `som()` e uma função `coro(animais)`, que devolve os sons separados por vírgula. Nenhuma classe deve herdar de outra.

:::solucao
```python
class Gato:
    def som(self) -> str:
        return "miau"


class Cachorro:
    def som(self) -> str:
        return "au"


class Sapo:
    def som(self) -> str:
        return "croac"


def coro(animais: list) -> str:
    return ", ".join(animal.som() for animal in animais)


print(coro([Gato(), Sapo(), Cachorro(), Gato()]))
```

```saida
miau, croac, au, miau
```
:::
:::

:::exercicio intermediario Elimine os ifs
Reescreva com classes, de modo que `frete` não precise mudar quando surgir outra modalidade:

```python
def frete(modalidade, peso):
    if modalidade == "retirada":
        return 0
    elif modalidade == "econômica":
        return 5 + peso * 1.5
    elif modalidade == "expressa":
        return 15 + peso * 3

def prazo(modalidade):
    if modalidade == "retirada":
        return 0
    elif modalidade == "econômica":
        return 8
    elif modalidade == "expressa":
        return 2
```

:::solucao
As três têm a mesma forma e só diferem em **valores**. Não é preciso uma classe para cada: basta uma, com atributos.

```python
class Modalidade:
    def __init__(self, nome: str, fixo: float, por_kg: float, dias: int) -> None:
        self.nome = nome
        self.fixo = fixo
        self.por_kg = por_kg
        self.dias = dias

    def frete(self, peso: float) -> float:
        return self.fixo + peso * self.por_kg


MODALIDADES = [
    Modalidade("retirada", 0, 0, 0),
    Modalidade("econômica", 5, 1.5, 8),
    Modalidade("expressa", 15, 3, 2),
]
for m in MODALIDADES:
    print(f"{m.nome}: R$ {m.frete(4):.2f} em {m.dias} dia(s)")
```

```saida
retirada: R$ 0.00 em 0 dia(s)
econômica: R$ 11.00 em 8 dia(s)
expressa: R$ 27.00 em 2 dia(s)
```

Quando a diferença está nos **dados**, use objetos de uma classe. Quando está no **comportamento**, use classes diferentes. Se surgir uma modalidade com cálculo próprio, ela pode ser uma classe com os mesmos métodos, e nada mais precisa mudar.
:::
:::

:::exercicio desafiador Filtros combináveis
Crie objetos de filtro com o método `aceita(produto)`: `PrecoMaximo(valor)`, `Categoria(nome)`, `Todos(*filtros)`, que exige todos, e `Nao(filtro)`, que inverte. Uma única função `filtrar(produtos, filtro)` deve servir para qualquer combinação.

:::solucao
```python
class PrecoMaximo:
    def __init__(self, valor: float) -> None:
        self.valor = valor

    def aceita(self, produto: dict) -> bool:
        return produto["preco"] <= self.valor


class Categoria:
    def __init__(self, nome: str) -> None:
        self.nome = nome

    def aceita(self, produto: dict) -> bool:
        return produto["categoria"] == self.nome


class Todos:
    def __init__(self, *filtros) -> None:
        self.filtros = filtros

    def aceita(self, produto: dict) -> bool:
        return all(filtro.aceita(produto) for filtro in self.filtros)


class Nao:
    def __init__(self, filtro) -> None:
        self.filtro = filtro

    def aceita(self, produto: dict) -> bool:
        return not self.filtro.aceita(produto)


def filtrar(produtos: list[dict], filtro) -> list[str]:
    return [p["nome"] for p in produtos if filtro.aceita(p)]


produtos = [
    {"nome": "Caneca", "preco": 30, "categoria": "cozinha"},
    {"nome": "Panela", "preco": 180, "categoria": "cozinha"},
    {"nome": "Caderno", "preco": 20, "categoria": "papelaria"},
]
barato = PrecoMaximo(50)
print(filtrar(produtos, barato))
print(filtrar(produtos, Todos(barato, Nao(Categoria("cozinha")))))
```

```saida
['Caneca', 'Caderno']
['Caderno']
```

`Todos` e `Nao` contêm filtros e **também são** filtros, e por isso podem ser combinados em qualquer profundidade. Essa estrutura é conhecida como padrão *Composite*.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Classes abstratas e ABC](14-classes-abstratas.html)
- [Duck typing e protocolos](19-duck-typing.html)
- Documentação oficial: [glossário: duck-typing](https://docs.python.org/pt-br/3/glossary.html#term-duck-typing)

=== modulos/05-poo/13-classmethod-e-staticmethod.html | Métodos de classe e métodos estáticos | Métodos que não pertencem a um objeto em particular, e a forma idiomática de criar construtores alternativos.
## O que é {#o-que-e}

| Tipo | Decorador | Primeiro parâmetro | Acesso |
|---|---|---|---|
| De instância | nenhum | `self`, o objeto | Ao objeto e à classe |
| De classe | `@classmethod` | `cls`, a classe | Só à classe |
| Estático | `@staticmethod` | nenhum especial | Nem um, nem outro |

```python
class Demonstracao:
    def de_instancia(self) -> str:
        return f"recebi um objeto {type(self).__name__}"

    @classmethod
    def de_classe(cls) -> str:
        return f"recebi a classe {cls.__name__}"

    @staticmethod
    def estatico(x: int) -> int:
        return x * 2


print(Demonstracao().de_instancia())
print(Demonstracao.de_classe())
print(Demonstracao.estatico(4))
```

```saida
recebi um objeto Demonstracao
recebi a classe Demonstracao
8
```

Os dois últimos podem ser chamados pela classe, sem criar um objeto.

## Métodos de classe {#classmethod}

### Construtores alternativos {#construtores}

É o uso mais importante. Uma classe tem um só `__init__`, mas pode haver várias origens para os dados. Cada uma ganha um método com nome próprio:

```python
from typing import Self


class Horario:
    """Um momento do dia, de 0:00 a 23:59."""

    def __init__(self, hora: int, minuto: int = 0) -> None:
        if not (0 <= hora <= 23 and 0 <= minuto <= 59):
            raise ValueError(f"Horário inválido: {hora}:{minuto:02d}")
        self.hora = hora
        self.minuto = minuto

    @classmethod
    def de_texto(cls, texto: str) -> Self:
        """Cria a partir de um texto como '14:35'."""
        hora, minuto = texto.split(":")
        return cls(int(hora), int(minuto))

    @classmethod
    def de_minutos(cls, total: int) -> Self:
        """Cria a partir dos minutos desde a meia-noite."""
        return cls(*divmod(total, 60))

    def formatar(self) -> str:
        return f"{self.hora:02d}:{self.minuto:02d}"


print(Horario(9).formatar())
print(Horario.de_texto("14:35").formatar())
print(Horario.de_minutos(615).formatar())
```

```saida
09:00
14:35
10:15
```

Compare com o [desafio do capítulo 4](04-init-e-self.html#exercicios), em que um único construtor tentava adivinhar o formato. Aqui o `__init__` recebe dados prontos e valida. Os demais convertem e terminam chamando `cls(...)`, passando pela mesma validação.

A biblioteca padrão segue o mesmo modelo: `dict.fromkeys(...)`, `datetime.fromisoformat(...)`, `int.from_bytes(...)`.

### Por que cls, e não o nome da classe {#cls}

`cls` é a classe **usada na chamada**, que pode ser uma subclasse:

```python
class Documento:
    def __init__(self, texto: str) -> None:
        self.texto = texto

    @classmethod
    def em_branco(cls):
        return cls("")


class Contrato(Documento):
    pass


print(type(Documento.em_branco()).__name__, type(Contrato.em_branco()).__name__)
```

```saida
Documento Contrato
```

Com `return Documento("")`, a segunda chamada criaria o tipo errado. A anotação `Self` expressa exatamente isso: "devolve um objeto da classe em que foi chamado".

### Alterar o estado da classe {#estado-da-classe}

O segundo uso é trabalhar com [atributos de classe](06-atributos-de-classe.html), como uma configuração comum:

```python
class Loja:
    _frete_gratis_acima_de = 200.0

    @classmethod
    def definir_frete_gratis(cls, valor: float) -> None:
        cls._frete_gratis_acima_de = valor

    def frete(self, total: float) -> float:
        return 0.0 if total >= self._frete_gratis_acima_de else 19.9


Loja.definir_frete_gratis(100)
print(Loja().frete(150))
```

```saida
0.0
```

Use com moderação, porque é um estado global.

## Métodos estáticos {#staticmethod}

Um método estático é uma função comum que mora dentro da classe por ter relação com ela:

```python
class Placa:
    """Placa de veículo no padrão Mercosul: ABC1D23."""

    def __init__(self, texto: str) -> None:
        texto = texto.strip().upper()
        if not self.valida(texto):
            raise ValueError(f"Placa inválida: {texto}")
        self.texto = texto

    @staticmethod
    def valida(texto: str) -> bool:
        modelo = "LLLNLNN"
        return len(texto) == len(modelo) and texto.isascii() and all(
            c.isalpha() if tipo == "L" else c.isdigit() for c, tipo in zip(texto, modelo)
        )


print(Placa.valida("ABC1D23"), Placa.valida("ABC1234"))
print(Placa(" xyz9k87 ").texto)
```

```saida
True False
XYZ9K87
```

`Placa.valida` pode ser usada antes de criar o objeto, por exemplo, em um formulário.

### Estático ou função solta? {#estatico-ou-funcao}

Em Python, uma função no mesmo arquivo cumpre o mesmo papel, e muitas equipes a preferem. O método estático se justifica quando a função só faz sentido **junto** da classe ou quando as subclasses podem querer sobrescrevê-la.

## Exemplo prático: cores {#exemplo-pratico}

```python arquivo="cores.py"
from typing import Self


class Cor:
    """Cor formada por vermelho, verde e azul, de 0 a 255."""

    def __init__(self, vermelho: int, verde: int, azul: int) -> None:
        if not all(self._no_intervalo(c) for c in (vermelho, verde, azul)):
            raise ValueError("Cada componente deve estar entre 0 e 255.")
        self.vermelho = vermelho
        self.verde = verde
        self.azul = azul

    @classmethod
    def de_hexadecimal(cls, codigo: str) -> Self:
        """Cria a partir de um código como '#1F6FEB'."""
        codigo = codigo.removeprefix("#")
        if len(codigo) != 6:
            raise ValueError(f"Código inválido: {codigo}")
        return cls(*(int(codigo[i : i + 2], 16) for i in (0, 2, 4)))

    @classmethod
    def cinza(cls, nivel: int) -> Self:
        return cls(nivel, nivel, nivel)

    @staticmethod
    def _no_intervalo(valor: int) -> bool:
        return 0 <= valor <= 255

    @property
    def hexadecimal(self) -> str:
        return f"#{self.vermelho:02X}{self.verde:02X}{self.azul:02X}"


azul = Cor.de_hexadecimal("#1f6feb")
print(azul.vermelho, azul.verde, azul.azul)
print(azul.hexadecimal, Cor.cinza(128).hexadecimal)
```

```saida
31 111 235
#1F6FEB #808080
```

**Análise.**

- Três formas de criar uma cor, cada uma com um nome que explica a origem.
- `int(texto, 16)` interpreta o texto na base 16, e `:02X` faz o caminho inverso, com dois dígitos.
- Não importa o caminho: todos passam pelo `__init__` e pela validação.

## Erros comuns {#erros-comuns}

**Usar `self` em um método estático.** Ele não recebe o objeto. Se você precisou de `self`, o método é de instância.

**Esquecer o decorador.** Sem `@classmethod`, `Horario.de_texto("14:35")` coloca o texto no lugar de `cls` e falha por falta de argumento.

**Fazer tudo estático.** Uma classe só com métodos estáticos é um módulo disfarçado. Use funções em um arquivo.

## Boas práticas {#boas-praticas}

- Dê aos construtores alternativos nomes que comecem com `de_`, ou `from_` em código em inglês.
- Use `cls`, e não o nome da classe.
- Mantenha o `__init__` simples e deixe as conversões para os métodos de classe.

## Exercícios {#exercicios}

:::exercicio basico Escolha o tipo
De instância, de classe ou estático? (1) `conta.sacar(50)`; (2) criar um `Produto` a partir de uma linha `"café;12.5"`; (3) verificar se um texto é um CPF válido, sem ter um cliente; (4) `pedido.total()`; (5) quantos pedidos já foram criados.

:::solucao
1. De instância.
2. De classe: é um construtor alternativo.
3. Estático, ou uma função solta.
4. De instância.
5. De classe: usa só um atributo da classe.
:::
:::

:::exercicio intermediario Produto a partir de texto
Crie `Produto(nome, preco)` com `Produto.de_linha("café;12,50")` e `Produto.de_dicionario({...})`. Recuse preços negativos nas três formas, sem repetir a verificação.

:::solucao
```python
from typing import Self


class Produto:
    def __init__(self, nome: str, preco: float) -> None:
        if preco < 0:
            raise ValueError(f"Preço inválido: {preco}")
        self.nome = nome
        self.preco = preco

    @classmethod
    def de_linha(cls, linha: str) -> Self:
        nome, preco = linha.split(";")
        return cls(nome.strip(), float(preco.replace(",", ".")))

    @classmethod
    def de_dicionario(cls, dados: dict) -> Self:
        return cls(dados["nome"], dados["preco"])


print(vars(Produto.de_linha("café;12,50")))
print(vars(Produto.de_dicionario({"nome": "chá", "preco": 8})))
try:
    Produto.de_linha("erro;-1")
except ValueError as erro:
    print(erro)
```

```saida
{'nome': 'café', 'preco': 12.5}
{'nome': 'chá', 'preco': 8}
Preço inválido: -1.0
```
:::
:::

## Conteúdos relacionados {#relacionados}

- [Atributos de instância e de classe](06-atributos-de-classe.html)
- [Construtores: `__init__` e self](04-init-e-self.html)
- Documentação oficial: [`classmethod`](https://docs.python.org/pt-br/3/library/functions.html#classmethod), [`staticmethod`](https://docs.python.org/pt-br/3/library/functions.html#staticmethod) e [`typing.Self`](https://docs.python.org/pt-br/3/library/typing.html#typing.Self)

=== modulos/05-poo/14-classes-abstratas.html | Classes abstratas e ABC | Declarar o que toda subclasse precisa ter e deixar o Python cobrar.
## O que é {#o-que-e}

Uma **classe abstrata** descreve um conceito incompleto e não pode gerar objetos. Ela declara **métodos abstratos**, que cada subclasse é obrigada a implementar.

```python
import math
from abc import ABC, abstractmethod


class Forma(ABC):
    """Figura plana com área."""

    @abstractmethod
    def area(self) -> float:
        """Devolve a área em unidades quadradas."""


class Circulo(Forma):
    def __init__(self, raio: float) -> None:
        self.raio = raio

    def area(self) -> float:
        return math.pi * self.raio ** 2


print(f"{Circulo(1).area():.2f}")
```

```saida
3.14
```

`ABC` vem de *abstract base class*. O módulo `abc` faz parte da biblioteca padrão.

## Por que existe {#por-que-existe}

Uma superclasse comum pode ser usada por engano, ou ter subclasses que esquecem um método. O erro só aparece quando o método faltante é chamado, talvez em produção. Com uma classe abstrata, ele aparece **na criação do objeto**:

```python erro="TypeError"
from abc import ABC, abstractmethod


class Forma(ABC):
    @abstractmethod
    def area(self) -> float:
        """Devolve a área."""

    @abstractmethod
    def perimetro(self) -> float:
        """Devolve o perímetro."""


class Quadrado(Forma):
    def __init__(self, lado: float) -> None:
        self.lado = lado

    def area(self) -> float:
        return self.lado ** 2


Quadrado(3)
```

A mensagem diz o que falta: `Can't instantiate abstract class Quadrado without an implementation for abstract method 'perimetro'`. Criar `Forma()` diretamente também é recusado.

## O que pode haver em uma classe abstrata {#conteudo}

Ela não precisa ser vazia. É comum combinar três tipos de membro:

| Membro | Papel |
|---|---|
| Método abstrato | A lacuna que a subclasse precisa preencher |
| Método comum | Código pronto, que pode usar os abstratos |
| Property abstrata | Um valor que a subclasse precisa fornecer: `@property` acima de `@abstractmethod` |

Um método comum que segue um roteiro e chama os abstratos é conhecido como **método modelo** (*template method*):

```python
from abc import ABC, abstractmethod


class Exportador(ABC):
    """Transforma registros em texto. As subclasses definem o formato."""

    def exportar(self, registros: list[dict]) -> str:
        if not registros:
            return ""
        partes = [self.cabecalho(list(registros[0]))]
        partes += [self.linha(list(registro.values())) for registro in registros]
        return "\n".join(parte for parte in partes if parte)

    @abstractmethod
    def linha(self, valores: list) -> str:
        """Formata um registro."""

    def cabecalho(self, campos: list[str]) -> str:
        """Formata os nomes dos campos. Por padrão, não há cabeçalho."""
        return ""


class ExportadorCsv(Exportador):
    def linha(self, valores: list) -> str:
        return ";".join(str(valor) for valor in valores)

    def cabecalho(self, campos: list[str]) -> str:
        return self.linha(campos)


class ExportadorLista(Exportador):
    def linha(self, valores: list) -> str:
        return "- " + ", ".join(str(valor) for valor in valores)


dados = [{"nome": "Ana", "nota": 9}, {"nome": "Rui", "nota": 7}]
for exportador in (ExportadorCsv(), ExportadorLista()):
    print(exportador.exportar(dados))
```

```saida
nome;nota
Ana;9
Rui;7
- Ana, 9
- Rui, 7
```

- `linha` é obrigatória. `cabecalho` é **opcional**: tem uma versão padrão que as subclasses podem sobrescrever.
- O tratamento da lista vazia e a ordem das partes estão em um lugar só.

## Exemplo prático: regras de desconto {#exemplo-pratico}

```python arquivo="descontos.py"
from abc import ABC, abstractmethod


class Desconto(ABC):
    """Política de desconto. O total nunca fica negativo."""

    @property
    @abstractmethod
    def nome(self) -> str:
        """Nome mostrado ao cliente."""

    @abstractmethod
    def valor(self, total: float) -> float:
        """Calcula quanto descontar, sem se preocupar com limites."""

    def aplicar(self, total: float) -> float:
        desconto = min(max(self.valor(total), 0), total)
        return round(total - desconto, 2)


class Percentual(Desconto):
    def __init__(self, percentual: float) -> None:
        self.percentual = percentual

    @property
    def nome(self) -> str:
        return f"{self.percentual}% de desconto"

    def valor(self, total: float) -> float:
        return total * self.percentual / 100


class ValeCompra(Desconto):
    def __init__(self, credito: float) -> None:
        self.credito = credito

    @property
    def nome(self) -> str:
        return f"vale de R$ {self.credito:.2f}"

    def valor(self, total: float) -> float:
        return self.credito


politicas: list[Desconto] = [Percentual(10), ValeCompra(50)]
for total in (30, 200):
    for politica in politicas:
        print(f"R$ {total} com {politica.nome}: R$ {politica.aplicar(total):.2f}")
    melhor = min(politicas, key=lambda politica: politica.aplicar(total))
    print("  melhor:", melhor.nome)
```

```saida
R$ 30 com 10% de desconto: R$ 27.00
R$ 30 com vale de R$ 50.00: R$ 0.00
  melhor: vale de R$ 50.00
R$ 200 com 10% de desconto: R$ 180.00
R$ 200 com vale de R$ 50.00: R$ 150.00
  melhor: vale de R$ 50.00
```

**Análise.**

- A regra "nunca negativo" está em `aplicar`, na classe abstrata. As subclasses não têm como esquecê-la, porque só calculam o valor.
- `list[Desconto]` documenta que qualquer política serve.
- Uma política nova precisa de um nome e de um cálculo, e o Python cobra os dois.

## Classe abstrata, protocolo ou nada? {#qual-usar}

| Situação | Prefira |
|---|---|
| Há código comum e lacunas bem definidas | Classe abstrata |
| Só importa que o objeto tenha certo método, venha de onde vier | [Protocolo](19-duck-typing.html) |
| Duas classes pequenas, no mesmo arquivo | Nenhum dos dois |

## Erros comuns {#erros-comuns}

**Esquecer de herdar de `ABC`.** Sem ela, `@abstractmethod` não tem efeito, e a classe pode gerar objetos.

**Usar `raise NotImplementedError` no lugar.** É a forma antiga, ainda comum. O erro só aparece ao chamar o método, e não ao criar o objeto.

**Tornar tudo abstrato.** Se as subclasses precisam implementar dez métodos para existir, a classe exige demais.

**Esperar que a assinatura seja conferida.** O Python só verifica se o nome existe. Os parâmetros e o retorno são responsabilidade dos verificadores de tipo.

## Boas práticas {#boas-praticas}

- Documente cada método abstrato com o que se espera dele. A docstring é o contrato.
- Crie a classe abstrata **depois** de ter duas implementações, extraindo o que há de comum.

## Exercícios {#exercicios}

:::exercicio basico Conserte a classe
Por que `Triangulo` não pode ser criado?

```python
from abc import ABC, abstractmethod

class Forma(ABC):
    @abstractmethod
    def area(self): ...

class Triangulo(Forma):
    def __init__(self, base, altura):
        self.base, self.altura = base, altura

    def calcular_area(self):
        return self.base * self.altura / 2
```

:::solucao
O método obrigatório é `area`, e a subclasse definiu `calcular_area`. Para o Python, `area` continua abstrato. Basta renomear. É justamente o tipo de engano que a classe abstrata existe para revelar cedo.
:::
:::

:::exercicio intermediario Jogos por turnos
Crie a classe abstrata `Jogo`, com o método pronto `jogar()`, que chama `iniciar()`, repete `turno()` enquanto `acabou` for falso e devolve `resultado()`. Implemente uma contagem regressiva a partir de 3.

:::solucao
```python
from abc import ABC, abstractmethod


class Jogo(ABC):
    """Roteiro comum a jogos por turnos."""

    def jogar(self) -> str:
        self.iniciar()
        while not self.acabou:
            self.turno()
        return self.resultado()

    def iniciar(self) -> None:
        """Prepara o jogo. Por padrão, não faz nada."""

    @property
    @abstractmethod
    def acabou(self) -> bool: ...

    @abstractmethod
    def turno(self) -> None: ...

    @abstractmethod
    def resultado(self) -> str: ...


class Contagem(Jogo):
    def __init__(self, inicio: int) -> None:
        self.restante = inicio
        self.falas: list[str] = []

    @property
    def acabou(self) -> bool:
        return self.restante == 0

    def turno(self) -> None:
        self.falas.append(str(self.restante))
        self.restante -= 1

    def resultado(self) -> str:
        return "... ".join([*self.falas, "já!"])


print(Contagem(3).jogar())
```

```saida
3... 2... 1... já!
```

Os três pontos (`...`) são um corpo vazio válido, comum em métodos abstratos. `iniciar` não é abstrato, porque nem todo jogo precisa de preparação.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Polimorfismo](12-polimorfismo.html)
- [Duck typing e protocolos](19-duck-typing.html)
- Documentação oficial: [módulo `abc`](https://docs.python.org/pt-br/3/library/abc.html)

=== modulos/05-poo/15-composicao.html | Associação, agregação e composição | Objetos que usam, reúnem ou são feitos de outros objetos, e por que essa costuma ser uma escolha melhor que a herança.
## O que é {#o-que-e}

Quase nenhum objeto trabalha sozinho. Além da herança ("é um"), há três relações do tipo "tem um" ou "usa um", que diferem pela **força do vínculo**:

| Relação | Vínculo | Exemplo | Se o todo deixar de existir |
|---|---|---|---|
| **Associação** | Um conhece o outro | Um médico atende pacientes | Os dois continuam |
| **Agregação** | Um todo reúne partes independentes | Um time tem jogadores | As partes continuam |
| **Composição** | Um todo é formado por partes que só existem nele | Um pedido tem itens | As partes perdem o sentido |

Em código Python, as três são parecidas: um objeto guarda outro em um atributo. A diferença está em **quem cria** a parte e **quem é responsável** por ela.

## Diagrama de classes {#diagrama}

Diagramas de classes mostram essas relações. O padrão mais usado é a UML. Você precisa reconhecer poucos símbolos:

<figure class="diagrama"><svg viewBox="0 0 700 330" role="img" aria-label="Símbolos da UML: triângulo vazio para herança, linha simples para associação, losango vazio para agregação e losango cheio para composição">
<rect class="d-azul" x="20" y="15" width="180" height="96" rx="4"/><text class="meio forte" x="110" y="36">Pedido</text><path class="d-linha" d="M20 46H200"/><text class="mono peq" x="32" y="65">- itens: list[Item]</text><path class="d-linha" d="M20 75H200"/><text class="mono peq" x="32" y="94">+ total(): float</text>
<text class="peq" x="225" y="35">nome da classe</text><text class="peq" x="225" y="65">atributos: - é interno, + é público</text><text class="peq" x="225" y="94">métodos</text>
<path class="d-guia" d="M20 130H680"/>
<text class="meio peq" x="65" y="160">Gerente</text><path class="d-linha" d="M100 156H178"/><path class="d-vazio" d="M178 147L196 156L178 165Z"/><text class="peq" x="205" y="160">Funcionario</text><text class="forte" x="340" y="160">herança</text><text class="peq" x="450" y="160">gerente é um funcionário</text>
<text class="meio peq" x="65" y="205">Medico</text><path class="d-linha" d="M100 201H196"/><text class="peq" x="205" y="205">Paciente</text><text class="forte" x="340" y="205">associação</text><text class="peq" x="450" y="205">um conhece o outro</text>
<text class="meio peq" x="65" y="250">Time</text><path class="d-vazio" d="M100 246L112 238L124 246L112 254Z"/><path class="d-linha" d="M124 246H196"/><text class="peq" x="205" y="250">Jogador</text><text class="forte" x="340" y="250">agregação</text><text class="peq" x="450" y="250">time reúne jogadores independentes</text>
<text class="meio peq" x="65" y="295">Pedido</text><path class="d-cheio" d="M100 291L112 283L124 291L112 299Z"/><path class="d-linha" d="M124 291H196"/><text class="peq" x="205" y="295">Item</text><text class="forte" x="340" y="295">composição</text><text class="peq" x="450" y="295">itens só existem dentro do pedido</text>
</svg><figcaption>O losango fica sempre do lado do todo. O triângulo fica do lado da superclasse.</figcaption></figure>

Um diagrama serve para **conversar** sobre o projeto antes de escrevê-lo. Inclua só o que ajuda a entender, e não todos os métodos.

## Associação {#associacao}

O outro objeto é recebido, muitas vezes só durante uma chamada:

```python
class Paciente:
    def __init__(self, nome: str) -> None:
        self.nome = nome


class Medico:
    def __init__(self, nome: str) -> None:
        self.nome = nome

    def atender(self, paciente: Paciente) -> str:
        return f"{self.nome} atendeu {paciente.nome}"


print(Medico("Dra. Lia").atender(Paciente("Rui")))
```

```saida
Dra. Lia atendeu Rui
```

## Agregação {#agregacao}

O todo guarda as partes, mas elas são criadas **fora** e podem pertencer a outros:

```python
class Jogador:
    def __init__(self, nome: str) -> None:
        self.nome = nome


class Time:
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self._jogadores: list[Jogador] = []

    def contratar(self, jogador: Jogador) -> None:
        self._jogadores.append(jogador)

    @property
    def elenco(self) -> list[str]:
        return [jogador.nome for jogador in self._jogadores]


marta = Jogador("Marta")
clube, selecao = Time("Clube"), Time("Seleção")
clube.contratar(marta)
selecao.contratar(marta)
marta.nome = "Marta Vieira"
print(clube.elenco, selecao.elenco)
```

```saida
['Marta Vieira'] ['Marta Vieira']
```

Os dois times guardam referências ao **mesmo** objeto. A mudança do nome aparece em ambos, e aqui isso é desejado.

## Composição {#composicao}

O todo **cria** as partes e é o único a lidar com elas:

```python
class Item:
    def __init__(self, produto: str, preco: float, quantidade: int) -> None:
        self.produto = produto
        self.preco = preco
        self.quantidade = quantidade

    @property
    def subtotal(self) -> float:
        return self.preco * self.quantidade


class Pedido:
    def __init__(self, cliente: str) -> None:
        self.cliente = cliente
        self._itens: list[Item] = []

    def adicionar(self, produto: str, preco: float, quantidade: int = 1) -> None:
        self._itens.append(Item(produto, preco, quantidade))

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self._itens)


pedido = Pedido("Ana")
pedido.adicionar("Café", 12.5, 2)
pedido.adicionar("Pão", 0.8, 10)
print(pedido.total)
```

```saida
33.0
```

Quem usa `Pedido` nem precisa saber que `Item` existe. Cada classe faz a sua parte: o item conhece o subtotal, e o pedido soma. Isso é **delegar**.

## Composição em vez de herança {#em-vez-de-heranca}

Suponha uma loja em que os produtos podem ter garantia, ser importados e estar em promoção. Com herança, as combinações explodem: `ProdutoImportado`, `ProdutoComGarantia`, `ProdutoImportadoComGarantiaEmPromocao`... Com três características, são oito classes. Com composição, cada característica é uma **peça**:

```python
class SemDesconto:
    def aplicar(self, preco: float) -> float:
        return preco


class DescontoPercentual:
    def __init__(self, percentual: float) -> None:
        self.percentual = percentual

    def aplicar(self, preco: float) -> float:
        return preco * (1 - self.percentual / 100)


class Produto:
    def __init__(self, nome: str, preco: float, *, desconto=None, meses_de_garantia: int = 0) -> None:
        self.nome = nome
        self.preco = preco
        self.desconto = desconto or SemDesconto()
        self.meses_de_garantia = meses_de_garantia

    @property
    def preco_final(self) -> float:
        return self.desconto.aplicar(self.preco)


tv = Produto("TV", 2000, meses_de_garantia=12)
print(tv.preco_final)
tv.desconto = DescontoPercentual(15)
print(tv.preco_final)
```

```saida
2000
1700.0
```

| | Herança | Composição |
|---|---|---|
| Relação | Fixada na definição da classe | Pode mudar durante a execução |
| Combinar variações | Uma classe para cada combinação | Uma peça para cada variação |
| Dependência | A subclasse conhece detalhes da superclasse | Só a interface da peça |
| Quando usar | O "é um" é verdadeiro e estável | Nos demais casos |

"Prefira composição a herança" é um dos conselhos mais repetidos da área. Ele não proíbe a herança: diz por onde começar.

## Exemplo prático: biblioteca de fotos {#exemplo-pratico}

```python arquivo="fotos.py"
class Foto:
    def __init__(self, arquivo: str, megabytes: float) -> None:
        self.arquivo = arquivo
        self.megabytes = megabytes


class Album:
    """Reúne fotos, que podem estar em vários álbuns (agregação)."""

    def __init__(self, titulo: str) -> None:
        self.titulo = titulo
        self._fotos: list[Foto] = []

    def incluir(self, foto: Foto) -> None:
        if foto not in self._fotos:
            self._fotos.append(foto)

    def descartar(self, foto: Foto) -> None:
        if foto in self._fotos:
            self._fotos.remove(foto)

    def __len__(self) -> int:
        return len(self._fotos)


class Biblioteca:
    """Dona das fotos e dos álbuns (composição)."""

    def __init__(self) -> None:
        self._fotos: list[Foto] = []
        self._albuns: dict[str, Album] = {}

    def importar(self, arquivo: str, megabytes: float) -> Foto:
        foto = Foto(arquivo, megabytes)
        self._fotos.append(foto)
        return foto

    def album(self, titulo: str) -> Album:
        """Devolve o álbum com esse título, criando-o se for preciso."""
        if titulo not in self._albuns:
            self._albuns[titulo] = Album(titulo)
        return self._albuns[titulo]

    def apagar(self, foto: Foto) -> None:
        """Remove a foto da biblioteca e de todos os álbuns."""
        self._fotos.remove(foto)
        for album in self._albuns.values():
            album.descartar(foto)

    @property
    def espaco_usado(self) -> float:
        return sum(foto.megabytes for foto in self._fotos)


biblioteca = Biblioteca()
praia = biblioteca.importar("praia.jpg", 4.5)
serra = biblioteca.importar("serra.jpg", 3.0)
for titulo in ("Férias", "Favoritas"):
    biblioteca.album(titulo).incluir(praia)
biblioteca.album("Férias").incluir(serra)
print(len(biblioteca.album("Férias")), len(biblioteca.album("Favoritas")), biblioteca.espaco_usado)
biblioteca.apagar(praia)
print(len(biblioteca.album("Férias")), len(biblioteca.album("Favoritas")), biblioteca.espaco_usado)
```

```saida
2 1 7.5
1 0 3.0
```

**Análise.**

- A mesma foto em dois álbuns ocupa espaço uma vez só, porque os álbuns guardam referências.
- Tirar de um álbum não apaga a foto. Apagar da biblioteca a tira de todos. As duas operações refletem os dois tipos de vínculo.
- A regra "apagar de todos os lugares" fica em `Biblioteca`, a única que conhece todos os álbuns.
- `__len__` permite `len(album)`, assunto do [capítulo 17](17-len-eq-lt.html).

## Erros comuns {#erros-comuns}

**Herdar quando a relação é "tem um".** `class Pedido(Cliente)` faria todo pedido ter e-mail, senha e aniversário.

**Compartilhar uma parte que deveria ser exclusiva.** Se dois pedidos receberem a mesma lista de itens, alterar um altera o outro.

**Discutir se é agregação ou composição por muito tempo.** Em Python, a distinção não muda a sintaxe. O que importa é decidir quem cria, quem altera e quem remove.

**Correntes longas.** `pedido.cliente.endereco.cidade.nome` prende o código à estrutura de quatro classes. Ofereça `pedido.cidade_de_entrega`.

## Boas práticas {#boas-praticas}

- Comece pela composição e use herança quando o "é um" for indiscutível.
- Receba os colaboradores pelo `__init__`. Assim, um teste pode enviar uma versão simplificada.
- Cada classe responde pelos próprios dados. O todo coordena.

## Exercícios {#exercicios}

:::exercicio basico Playlist
Crie `Musica(titulo, segundos)` e `Playlist(nome)`. A playlist tem uma lista de músicas, o método `adicionar(musica)` e o método `duracao()`, que devolve o total em segundos.

:::solucao
```python
class Musica:
    def __init__(self, titulo: str, segundos: int) -> None:
        self.titulo = titulo
        self.segundos = segundos


class Playlist:
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self.musicas: list[Musica] = []

    def adicionar(self, musica: Musica) -> None:
        self.musicas.append(musica)

    def duracao(self) -> int:
        return sum(musica.segundos for musica in self.musicas)


viagem = Playlist("Viagem")
viagem.adicionar(Musica("Maré", 214))
viagem.adicionar(Musica("Neblina", 186))
print(viagem.duracao())
```

```saida
400
```

Uma playlist **tem** músicas, e não **é** uma música. Por isso, não há herança.
:::
:::

:::exercicio basico Qual relação?
Classifique em herança, associação, agregação ou composição: (1) livro e capítulos; (2) universidade e professores; (3) `Cachorro` e `Animal`; (4) motorista e carro alugado por um dia; (5) casa e cômodos; (6) lista de reprodução e músicas.

:::solucao
1. Composição: um capítulo não existe fora do livro.
2. Agregação: os professores continuam se a universidade fechar.
3. Herança.
4. Associação: vínculo temporário de uso.
5. Composição.
6. Agregação: a mesma música pode estar em várias listas.
:::
:::

:::exercicio intermediario Carro com motor
Modele `Carro`, que **tem um** `Motor`. O motor liga, desliga e informa se está ligado. O carro só acelera com o motor ligado. Deve ser possível trocar o motor por outro.

:::solucao
```python
class Motor:
    def __init__(self, potencia: int) -> None:
        self.potencia = potencia
        self.ligado = False

    def ligar(self) -> None:
        self.ligado = True

    def desligar(self) -> None:
        self.ligado = False


class Carro:
    def __init__(self, motor: Motor) -> None:
        self.motor = motor
        self.velocidade = 0

    def dar_partida(self) -> None:
        self.motor.ligar()

    def acelerar(self) -> bool:
        if not self.motor.ligado:
            return False
        self.velocidade += self.motor.potencia // 10
        return True


carro = Carro(Motor(100))
print(carro.acelerar(), carro.velocidade)
carro.dar_partida()
print(carro.acelerar(), carro.velocidade)
carro.motor = Motor(200)
print(carro.acelerar(), carro.velocidade)
```

```saida
False 0
True 10
False 10
```

O motor novo chega desligado, e o carro não acelera até uma nova partida. O comportamento correto surgiu sem nenhum código extra, porque cada objeto cuida do próprio estado. Como o motor é recebido de fora, a relação é uma agregação.
:::
:::

:::exercicio desafiador Desenhe e implemente
Uma escola tem turmas. Cada turma tem um professor e vários alunos. Um aluno pode estar em mais de uma turma. Ao **fechar** uma turma, professor e alunos continuam. Desenhe as relações e implemente `Escola.turmas_de(aluno)`.

:::solucao
`Escola` ◆— `Turma` (composição). `Turma` — `Professor` (associação). `Turma` ◇— `Aluno` (agregação).

```python
class Pessoa:
    def __init__(self, nome: str) -> None:
        self.nome = nome


class Turma:
    def __init__(self, nome: str, professor: Pessoa) -> None:
        self.nome = nome
        self.professor = professor
        self._alunos: list[Pessoa] = []

    def matricular(self, aluno: Pessoa) -> None:
        if aluno not in self._alunos:
            self._alunos.append(aluno)

    def tem(self, aluno: Pessoa) -> bool:
        return aluno in self._alunos


class Escola:
    def __init__(self) -> None:
        self._turmas: dict[str, Turma] = {}

    def abrir_turma(self, nome: str, professor: Pessoa) -> Turma:
        if nome in self._turmas:
            raise ValueError(f"A turma {nome} já existe.")
        self._turmas[nome] = Turma(nome, professor)
        return self._turmas[nome]

    def fechar_turma(self, nome: str) -> None:
        self._turmas.pop(nome, None)

    def turmas_de(self, aluno: Pessoa) -> list[str]:
        return [turma.nome for turma in self._turmas.values() if turma.tem(aluno)]


escola = Escola()
lia, rui = Pessoa("Lia"), Pessoa("Rui")
escola.abrir_turma("Python", lia).matricular(rui)
escola.abrir_turma("Lógica", lia).matricular(rui)
print(escola.turmas_de(rui))
escola.fechar_turma("Python")
print(escola.turmas_de(rui), rui.nome)
```

```saida
['Python', 'Lógica']
['Lógica'] Rui
```

Não foi preciso criar `Professor` e `Aluno` como subclasses de `Pessoa`. Neste problema, ser professor ou aluno é um **papel** em uma turma, e a mesma pessoa pode ter os dois.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Herança e super()](10-heranca.html)
- [Referências de objetos](/modulos/03-estruturas-de-dados/15-referencias.html)
- [Estudo de caso](21-estudo-de-caso.html)
- Documentação oficial: [observações aleatórias sobre classes](https://docs.python.org/pt-br/3/tutorial/classes.html#random-remarks)

=== modulos/05-poo/16-str-e-repr.html | Métodos especiais: __str__ e __repr__ | Como um objeto se apresenta para as pessoas e para quem está programando.
## O que são métodos especiais {#metodos-especiais}

**Métodos especiais** têm dois sublinhados de cada lado do nome, e o Python os chama em situações definidas. `__init__` é chamado na criação. Outros são chamados por operadores e funções embutidas:

| Você escreve | O Python chama |
|---|---|
| `print(x)`, `str(x)`, `f"{x}"` | `x.__str__()` |
| `repr(x)`, exibição dentro de listas | `x.__repr__()` |
| `len(x)` | `x.__len__()` |
| `a == b` | `a.__eq__(b)` |
| `a < b` | `a.__lt__(b)` |
| `a + b` | `a.__add__(b)` |

Ao defini-los, seus objetos passam a funcionar com a própria linguagem. Você os **define**, mas quase nunca os chama diretamente: escreva `len(x)`, e não `x.__len__()`.

## O problema {#problema}

Sem uma apresentação própria, um objeto mostra a classe e um endereço na memória, algo como `<__main__.Produto object at 0x000001E23FC78C20>`. Isso não ajuda nem quem usa o programa, nem quem procura um defeito.

## __str__ e __repr__ {#str-e-repr}

```python
class Produto:
    def __init__(self, nome: str, preco: float) -> None:
        self.nome = nome
        self.preco = preco

    def __str__(self) -> str:
        return f"{self.nome} por R$ {self.preco:.2f}"

    def __repr__(self) -> str:
        return f"Produto({self.nome!r}, {self.preco!r})"


cafe = Produto("Café", 12.5)
print(cafe)
print(repr(cafe))
print([cafe, Produto("Chá", 8)])
print(f"Hoje: {cafe}")
```

```saida
Café por R$ 12.50
Produto('Café', 12.5)
[Produto('Café', 12.5), Produto('Chá', 8)]
Hoje: Café por R$ 12.50
```

| | `__str__` | `__repr__` |
|---|---|---|
| Público | Quem usa o programa | Quem programa |
| Objetivo | Ser legível | Ser **inequívoco** |
| Formato | Livre | De preferência, o código que recriaria o objeto |
| Usado por | `print`, `str`, f-strings | Interpretador, listas, depurador, mensagens de erro |

Você já viu a diferença com textos: `print("oi")` mostra `oi`, e `print(["oi"])` mostra `['oi']`, com aspas. Dentro da lista, é usado o `repr`, que distingue o texto `'5'` do número `5`.

## Como funciona {#como-funciona}

- Se a classe não tem `__str__`, o Python usa `__repr__`. O contrário **não** acontece.
- Os dois devem **devolver** um texto. Se usarem `print`, o retorno é `None`, e ocorre `TypeError: Produto.__str__() must return a str, not NoneType`.
- `!r` dentro de uma f-string aplica `repr`. É o que põe as aspas em volta do nome.

Portanto, se for escrever só um, escreva `__repr__`: ele serve aos dois usos.

```python
class Ponto:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Ponto(x={self.x}, y={self.y})"


p = Ponto(3, 4)
print(p)
print([p])
print(f"{p = }")
```

```saida
Ponto(x=3, y=4)
[Ponto(x=3, y=4)]
p = Ponto(x=3, y=4)
```

A forma `f"{p = }"` mostra o nome e o valor, e é muito prática para investigar um programa.

## Exemplo prático: extrato {#exemplo-pratico}

```python arquivo="extrato.py"
class Lancamento:
    """Entrada ou saída de dinheiro, em centavos."""

    def __init__(self, descricao: str, centavos: int) -> None:
        self.descricao = descricao
        self.centavos = centavos

    def __str__(self) -> str:
        sinal = "-" if self.centavos < 0 else "+"
        return f"{self.descricao:<12}{sinal}{abs(self.centavos) / 100:>9.2f}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.descricao!r}, {self.centavos})"


class Extrato:
    def __init__(self, titular: str) -> None:
        self.titular = titular
        self._lancamentos: list[Lancamento] = []

    def lancar(self, descricao: str, centavos: int) -> None:
        self._lancamentos.append(Lancamento(descricao, centavos))

    @property
    def saldo(self) -> int:
        return sum(lancamento.centavos for lancamento in self._lancamentos)

    def __str__(self) -> str:
        linhas = [f"Extrato de {self.titular}", *map(str, self._lancamentos)]
        linhas.append(str(Lancamento("Saldo", self.saldo)))
        return "\n".join(linhas)

    def __repr__(self) -> str:
        return f"<Extrato de {self.titular!r}: {len(self._lancamentos)} lançamentos>"


extrato = Extrato("Lia")
extrato.lancar("Salário", 350_000)
extrato.lancar("Aluguel", -120_050)
print(extrato)
print([extrato])
print(Lancamento("Bônus", 5000).__repr__())
```

```saida
Extrato de Lia
Salário     +  3500.00
Aluguel     -  1200.50
Saldo       +  2299.50
[<Extrato de 'Lia': 2 lançamentos>]
Lancamento('Bônus', 5000)
```

**Análise.**

- O extrato **delega**: cada lançamento sabe se formatar, e o extrato junta as linhas.
- O `__repr__` do extrato não recria o objeto, porque isso exigiria todos os lançamentos. Nesses casos, a convenção é um resumo entre `<` e `>`.
- `type(self).__name__` mostra o nome correto também em subclasses.
- Guardar centavos inteiros evita os [erros de arredondamento](/modulos/02-fundamentos/06-decimais.html) dos números com vírgula.

## Quando não usar __str__ {#quando-nao}

`__str__` só permite uma apresentação. Se o mesmo objeto aparece de várias formas (resumido, detalhado, em HTML), crie métodos com nomes próprios, como `resumo()` e `ficha()`, ou funções de saída separadas.

## Erros comuns {#erros-comuns}

**Usar `print` em vez de `return`.** O texto aparece, seguido de um `TypeError`.

**Incluir dados sensíveis no `__repr__`.** Ele aparece em registros e mensagens de erro. Senhas, documentos e chaves não devem estar ali.

**Um `__repr__` que falha.** Se ele usar um atributo que ainda não existe, o erro aparecerá justamente durante a investigação de outro erro.

## Boas práticas {#boas-praticas}

- Escreva um `__repr__` para toda classe própria. O tempo economizado em depuração compensa.
- Acrescente `__str__` quando houver um formato natural para as pessoas.
- As [dataclasses](18-dataclasses.html) geram o `__repr__` automaticamente.

## Exercícios {#exercicios}

:::exercicio basico Horário
Crie `Horario(hora, minuto)`, que aparece como `14:05` quando exibido com `print`.

:::solucao
```python
class Horario:
    def __init__(self, hora: int, minuto: int) -> None:
        self.hora = hora
        self.minuto = minuto

    def __str__(self) -> str:
        return f"{self.hora:02d}:{self.minuto:02d}"


print(Horario(14, 5))
```

```saida
14:05
```

`__str__` **devolve** o texto. Quem exibe é o `print`.
:::
:::

:::exercicio basico Preveja a saída
```python
class Nota:
    def __init__(self, valor):
        self.valor = valor

    def __str__(self):
        return f"nota {self.valor}"

    def __repr__(self):
        return f"Nota({self.valor})"

n = Nota(8)
print(n)
print([n], (n,), {"a": n})
print(f"{n} e {n!r}")
```

:::solucao
```texto
nota 8
[Nota(8)] (Nota(8),) {'a': Nota(8)}
nota 8 e Nota(8)
```

Toda estrutura usa `repr` para os elementos.
:::
:::

:::exercicio intermediario Fração
Crie `Fracao(numerador, denominador)`. `str` mostra `3/4`, ou só `2` quando o denominador é 1. `repr` mostra `Fracao(3, 4)`. A fração deve ser **simplificada** na criação, com `math.gcd`.

:::solucao
```python
import math


class Fracao:
    def __init__(self, numerador: int, denominador: int = 1) -> None:
        if denominador == 0:
            raise ValueError("O denominador não pode ser zero.")
        divisor = math.gcd(numerador, denominador)
        if denominador < 0:
            divisor = -divisor
        self.numerador = numerador // divisor
        self.denominador = denominador // divisor

    def __str__(self) -> str:
        if self.denominador == 1:
            return str(self.numerador)
        return f"{self.numerador}/{self.denominador}"

    def __repr__(self) -> str:
        return f"Fracao({self.numerador}, {self.denominador})"


print(Fracao(6, 8), Fracao(10, 5), Fracao(1, -2))
print([Fracao(6, 8), Fracao(3)])
```

```saida
3/4 2 -1/2
[Fracao(3, 4), Fracao(3, 1)]
```

O sinal fica sempre no numerador. A biblioteca padrão tem `fractions.Fraction`, com o mesmo comportamento e todas as operações.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Métodos especiais: `__len__`, `__eq__` e `__lt__`](17-len-eq-lt.html)
- [f-strings](/modulos/02-fundamentos/15-f-strings.html)
- Documentação oficial: [`object.__repr__`](https://docs.python.org/pt-br/3/reference/datamodel.html#object.__repr__) e [`object.__str__`](https://docs.python.org/pt-br/3/reference/datamodel.html#object.__str__)

=== modulos/05-poo/17-len-eq-lt.html | Métodos especiais: __len__, __eq__ e __lt__ | Fazer seus objetos funcionarem com len, ==, <, sorted, in e +.
## O que é {#o-que-e}

Este capítulo trata dos métodos especiais que integram seus objetos aos operadores e às funções da linguagem. O objetivo não é economizar letras, e sim permitir que quem já sabe Python use a sua classe sem aprender nada novo.

## __len__: tamanho {#len}

```python
class Fila:
    def __init__(self) -> None:
        self._pessoas: list[str] = []

    def entrar(self, nome: str) -> None:
        self._pessoas.append(nome)

    def __len__(self) -> int:
        return len(self._pessoas)


fila = Fila()
print(len(fila), bool(fila))
fila.entrar("Ana")
print(len(fila), bool(fila))
```

```saida
0 False
1 True
```

Um efeito que surpreende: ao definir `__len__`, o objeto passa a ser **falso** quando o tamanho é zero, como as listas. `if fila:` deixa de significar "existe uma fila" e passa a significar "a fila tem alguém". Para testar se há um objeto, use `is not None`.

## __eq__: igualdade {#eq}

Por padrão, `==` só é verdadeiro para o mesmo objeto. Quando dois objetos com os mesmos valores **significam a mesma coisa**, defina `__eq__`:

```python
class Dinheiro:
    def __init__(self, centavos: int, moeda: str = "BRL") -> None:
        self.centavos = centavos
        self.moeda = moeda

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Dinheiro):
            return NotImplemented
        return (self.centavos, self.moeda) == (outro.centavos, outro.moeda)


print(Dinheiro(500) == Dinheiro(500))
print(Dinheiro(500) == Dinheiro(500, "USD"))
print(Dinheiro(500) == 500, Dinheiro(500) != Dinheiro(300))
print(Dinheiro(500) in [Dinheiro(100), Dinheiro(500)])
```

```saida
True
False
False True
True
```

- `NotImplemented` informa ao Python: "não sei comparar com esse tipo". Ele tenta a comparação no outro sentido e, se também não der, conclui `False`. É melhor que devolver `False` diretamente.
- `!=` é obtido automaticamente a partir de `__eq__`.
- `in`, `index`, `count` e `remove` passam a funcionar, porque usam `==`.
- Comparar tuplas é uma forma curta de comparar vários campos.

### Igualdade e hash {#hash}

:::nota Opcional na primeira leitura
Você precisará desta parte quando quiser guardar seus objetos em conjuntos ou usá-los como chaves de dicionário. As [dataclasses](18-dataclasses.html), no próximo capítulo, resolvem os casos comuns sozinhas.
:::

Ao definir `__eq__`, a classe **deixa** de poder ser usada em conjuntos e como chave de dicionário:

```python erro="TypeError"
class Dinheiro:
    def __init__(self, centavos: int) -> None:
        self.centavos = centavos

    def __eq__(self, outro: object) -> bool:
        return isinstance(outro, Dinheiro) and self.centavos == outro.centavos


print({Dinheiro(500)})
```

O motivo está no funcionamento do [hash](/modulos/03-estruturas-de-dados/06-conjuntos.html): objetos iguais precisam ter o mesmo hash, e o padrão, baseado na identidade, violaria isso. Se o objeto for **imutável**, defina também `__hash__`, com os mesmos campos:

```texto
def __hash__(self) -> int:
    return hash((self.centavos, self.moeda))
```

Se o objeto puder mudar, não defina: o hash mudaria depois de ele ser guardado, e ele não seria mais encontrado.

### Quando não definir a igualdade {#quando-nao}

Duas contas com o mesmo titular e o mesmo saldo não são a mesma conta. Objetos com **identidade própria** (contas, pedidos, usuários) devem ser comparados pelo código, ou manter o padrão. A igualdade por valor serve para **valores**: dinheiro, data, ponto, cor.

## __lt__: ordem {#lt}

`<` chama `__lt__` (*less than*). `sorted`, `min` e `max` só precisam dele:

```python
class Versao:
    """Versão de um programa, como 3.15.2."""

    def __init__(self, texto: str) -> None:
        self.numeros = tuple(int(parte) for parte in texto.split("."))

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Versao):
            return NotImplemented
        return self.numeros == outro.numeros

    def __lt__(self, outro: "Versao") -> bool:
        if not isinstance(outro, Versao):
            return NotImplemented
        return self.numeros < outro.numeros

    def __repr__(self) -> str:
        return f"Versao('{'.'.join(map(str, self.numeros))}')"


versoes = [Versao("3.10.1"), Versao("3.9.7"), Versao("3.15")]
print(sorted(versoes))
print(max(versoes), Versao("3.9.7") > Versao("3.10.1"))
print("3.9.7" < "3.10.1")
```

```saida
[Versao('3.9.7'), Versao('3.10.1'), Versao('3.15')]
Versao('3.15') False
False
```

A última linha mostra por que a classe é útil: como texto, `3.9.7` viria depois de `3.10.1`.

`a > b` funciona porque o Python inverte e tenta `b < a`. Já `<=` e `>=` precisam dos próprios métodos. O decorador `functools.total_ordering` cria os que faltam a partir de `__eq__` e `__lt__`:

```texto
from functools import total_ordering

@total_ordering
class Versao:
    ...
```

:::pratica Muitas vezes, basta key
Se a ordem varia conforme a situação (alunos por nome, por nota, por idade), não defina `__lt__`. Use `sorted(alunos, key=lambda a: a.nota)`. Defina a ordem na classe só quando houver **uma** ordem natural.
:::

## Outros métodos úteis {#outros}

| Método | Permite | Exemplo |
|---|---|---|
| `__contains__(self, item)` | `item in objeto` | `"Ana" in turma` |
| `__iter__(self)` | `for x in objeto`, `list(objeto)` | percorrer um pedido |
| `__getitem__(self, chave)` | `objeto[chave]` | `agenda["Ana"]` |
| `__add__(self, outro)` | `objeto + outro` | somar valores em dinheiro |
| `__bool__(self)` | `if objeto:` | quando não houver `__len__` |
| `__call__(self, ...)` | `objeto(...)` | objetos que agem como funções |

`__iter__` pode delegar à coleção interna com `return iter(self._itens)`. O módulo 9 explica os iteradores.

## Exemplo prático: turma que se comporta como coleção {#exemplo-pratico}

```python arquivo="turma.py"
class Aluno:
    def __init__(self, matricula: int, nome: str) -> None:
        self.matricula = matricula
        self.nome = nome

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Aluno):
            return NotImplemented
        return self.matricula == outro.matricula

    def __hash__(self) -> int:
        return hash(self.matricula)

    def __repr__(self) -> str:
        return f"Aluno({self.matricula}, {self.nome!r})"


class Turma:
    """Coleção de alunos sem repetição, na ordem de chegada."""

    def __init__(self, *alunos: Aluno) -> None:
        self._alunos = list(dict.fromkeys(alunos))

    def __len__(self) -> int:
        return len(self._alunos)

    def __iter__(self):
        return iter(self._alunos)

    def __contains__(self, aluno: Aluno) -> bool:
        return aluno in self._alunos

    def __add__(self, outra: "Turma") -> "Turma":
        if not isinstance(outra, Turma):
            return NotImplemented
        return Turma(*self, *outra)


manha = Turma(Aluno(1, "Ana"), Aluno(2, "Rui"), Aluno(1, "Ana"))
tarde = Turma(Aluno(2, "Rui"), Aluno(3, "Bia"))
todos = manha + tarde
print(len(manha), len(todos))
print(Aluno(3, "Beatriz") in todos)
print([aluno.nome for aluno in todos], sorted(todos, key=lambda a: a.nome)[0])
```

```saida
2 3
True
['Ana', 'Rui', 'Bia'] Aluno(1, 'Ana')
```

**Análise.**

- Dois objetos `Aluno` com a mesma matrícula são o mesmo aluno, ainda que o nome tenha sido escrito de outra forma.
- A matrícula define a igualdade **e** o hash. `dict.fromkeys` usa os dois para eliminar repetições e manter a ordem.
- `+` devolve uma turma nova e não altera nenhuma das duas, como acontece com listas.
- `*self` funciona por causa de `__iter__`. Cada método especial habilita vários recursos da linguagem.
- A matrícula não deve mudar depois da criação. Em um programa real, seria uma [property só de leitura](08-properties.html#somente-leitura).

## Erros comuns {#erros-comuns}

**Comparar sem conferir o tipo.** `self.numeros == outro.numeros` gera `AttributeError` em `versao == 3`. Use `isinstance` e `NotImplemented`.

**Confundir `NotImplemented` com `NotImplementedError`.** O primeiro é um **valor** devolvido por operadores. O segundo é um **erro**, usado com `raise`.

**`__add__` que altera o objeto.** `a + b` não deve mudar `a`. Para isso existe `+=`, com `__iadd__`.

**Operadores com significado inventado.** `usuario + grupo` para incluir alguém é obscuro. `grupo.incluir(usuario)` é claro.

## Boas práticas {#boas-praticas}

- Só implemente o que tiver um significado evidente.
- Se definir `__eq__`, decida conscientemente sobre `__hash__`.
- Para classes que são só valores, as [dataclasses](18-dataclasses.html) geram tudo isso.

## Exercícios {#exercicios}

:::exercicio basico Ponto
Crie `Ponto(x, y)` de modo que pontos com as mesmas coordenadas sejam iguais, `p + q` some as coordenadas e a exibição seja `(3, 4)`.

:::solucao
```python
class Ponto:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Ponto):
            return NotImplemented
        return (self.x, self.y) == (outro.x, outro.y)

    def __add__(self, outro: "Ponto") -> "Ponto":
        if not isinstance(outro, Ponto):
            return NotImplemented
        return Ponto(self.x + outro.x, self.y + outro.y)

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"


p = Ponto(1, 2) + Ponto(2, 2)
print(p, p == Ponto(3, 4), p == (3, 4))
```

```saida
(3, 4) True False
```
:::
:::

:::exercicio intermediario Cartas
Crie `Carta(valor, naipe)`, com valores de `2` a `A`. A ordem é pelo valor, e o naipe não importa para ordenar, mas importa para a igualdade. Mostre a mão ordenada e a maior carta.

:::solucao
```python
class Carta:
    ORDEM = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

    def __init__(self, valor: str, naipe: str) -> None:
        if valor not in self.ORDEM:
            raise ValueError(f"Valor inválido: {valor}")
        self.valor = valor
        self.naipe = naipe

    def __eq__(self, outra: object) -> bool:
        if not isinstance(outra, Carta):
            return NotImplemented
        return (self.valor, self.naipe) == (outra.valor, outra.naipe)

    def __lt__(self, outra: "Carta") -> bool:
        return self.ORDEM.index(self.valor) < self.ORDEM.index(outra.valor)

    def __repr__(self) -> str:
        return f"{self.valor}{self.naipe}"


mao = [Carta("10", "♠"), Carta("A", "♥"), Carta("2", "♦"), Carta("K", "♠")]
print(sorted(mao), max(mao))
print(Carta("A", "♥") in mao, Carta("A", "♠") in mao)
```

```saida
[2♦, 10♠, K♠, A♥] A♥
True False
```

Como `Carta("A", "♥")` e `Carta("A", "♠")` não são iguais nem uma é menor que a outra, `total_ordering` daria respostas confusas aqui. Quando a ordem ignora campos que a igualdade considera, `key` costuma ser mais seguro.
:::
:::

:::exercicio desafiador Conjunto de intervalos
Crie `Intervalo(inicio, fim)` com inteiros, que aceite `5 in intervalo`, `len(intervalo)`, `for n in intervalo` e `a & b`, que devolve a interseção ou `None`. O operador `&` chama `__and__`. Os limites são inclusos.

:::solucao
```python
class Intervalo:
    """Inteiros de início a fim, com os dois inclusos."""

    def __init__(self, inicio: int, fim: int) -> None:
        if inicio > fim:
            raise ValueError("O início não pode ser maior que o fim.")
        self.inicio = inicio
        self.fim = fim

    def __contains__(self, numero: int) -> bool:
        return self.inicio <= numero <= self.fim

    def __len__(self) -> int:
        return self.fim - self.inicio + 1

    def __iter__(self):
        return iter(range(self.inicio, self.fim + 1))

    def __and__(self, outro: "Intervalo") -> "Intervalo | None":
        if not isinstance(outro, Intervalo):
            return NotImplemented
        inicio, fim = max(self.inicio, outro.inicio), min(self.fim, outro.fim)
        return Intervalo(inicio, fim) if inicio <= fim else None

    def __repr__(self) -> str:
        return f"Intervalo({self.inicio}, {self.fim})"


a = Intervalo(3, 8)
print(5 in a, 9 in a, len(a), list(a))
print(a & Intervalo(6, 20), a & Intervalo(10, 12))
```

```saida
True False 6 [3, 4, 5, 6, 7, 8]
Intervalo(6, 8) None
```

`__contains__` responde com duas comparações, sem percorrer os números. Se ele não existisse, `in` funcionaria por meio de `__iter__`, um a um. A escolha do `&` segue a dos conjuntos, em que ele também significa interseção.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Conjuntos: hash](/modulos/03-estruturas-de-dados/06-conjuntos.html)
- [Dataclasses](18-dataclasses.html)
- Documentação oficial: [nomes de métodos especiais](https://docs.python.org/pt-br/3/reference/datamodel.html#special-method-names) e [`functools.total_ordering`](https://docs.python.org/pt-br/3/library/functools.html#functools.total_ordering)

=== modulos/05-poo/18-dataclasses.html | Dataclasses | Classes de dados sem repetição: declare os campos e receba pronto o construtor, a exibição e a comparação.
## O que é {#o-que-e}

Uma **dataclass** é uma classe comum em que o Python escreve por você os métodos repetitivos. Você declara os campos, com os tipos:

```python
from dataclasses import dataclass


@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int = 0


cafe = Produto("Café", 12.5)
print(cafe)
print(cafe == Produto("Café", 12.5), cafe.estoque)
```

```saida
Produto(nome='Café', preco=12.5, estoque=0)
True 0
```

O decorador gerou `__init__`, `__repr__` e `__eq__`.

## Por que existe {#por-que-existe}

Sem ela, a mesma classe exigiria repetir cada campo várias vezes:

```python
class Produto:
    def __init__(self, nome: str, preco: float, estoque: int = 0) -> None:
        self.nome = nome
        self.preco = preco
        self.estoque = estoque

    def __repr__(self) -> str:
        return f"Produto(nome={self.nome!r}, preco={self.preco!r}, estoque={self.estoque!r})"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Produto):
            return NotImplemented
        return (self.nome, self.preco, self.estoque) == (outro.nome, outro.preco, outro.estoque)


print(Produto("Café", 12.5))
```

```saida
Produto(nome='Café', preco=12.5, estoque=0)
```

O nome `preco` aparece sete vezes. Ao acrescentar um campo, é fácil esquecer um dos lugares.

## Sintaxe {#sintaxe}

```texto
@dataclass
class Nome:
    obrigatorio: tipo
    opcional: tipo = valor
    lista: list[tipo] = field(default_factory=list)
```

- As anotações de tipo são **obrigatórias**: é por elas que os campos são reconhecidos. Um `x = 5` sem anotação é um atributo de classe comum.
- Os campos sem valor padrão vêm primeiro.
- Os tipos **não são conferidos**. `Produto("Café", "caro")` é aceito.

### Listas e outros mutáveis {#default-factory}

```python erro="ValueError"
from dataclasses import dataclass


@dataclass
class Pedido:
    cliente: str
    itens: list[str] = []
```

A armadilha da lista compartilhada é detectada: `mutable default <class 'list'> for field itens is not allowed: use default_factory`. Com `field`, uma função cria um valor novo para cada objeto:

```python
from dataclasses import dataclass, field


@dataclass
class Pedido:
    cliente: str
    itens: list[str] = field(default_factory=list)


a, b = Pedido("Ana"), Pedido("Rui")
a.itens.append("café")
print(a, b)
```

```saida
Pedido(cliente='Ana', itens=['café']) Pedido(cliente='Rui', itens=[])
```

## Validar e calcular: __post_init__ {#post-init}

O `__init__` é gerado, e não há onde escrever as verificações. Para isso, ele chama `__post_init__` no final, se existir:

```python
from dataclasses import dataclass


@dataclass
class Reserva:
    sala: str
    inicio: int
    fim: int

    def __post_init__(self) -> None:
        if not 0 <= self.inicio < self.fim <= 24:
            raise ValueError(f"Horário inválido: {self.inicio}h às {self.fim}h")
        self.sala = self.sala.strip().title()

    @property
    def duracao(self) -> int:
        return self.fim - self.inicio


print(Reserva(" sala azul ", 9, 11))
try:
    Reserva("Verde", 15, 14)
except ValueError as erro:
    print(erro)
```

```saida
Reserva(sala='Sala Azul', inicio=9, fim=11)
Horário inválido: 15h às 14h
```

Uma dataclass pode ter métodos e properties como qualquer classe.

:::atencao A validação só ocorre na criação
`reserva.fim = 0` depois é aceito. Se o valor muda durante o programa e tem regras, use uma classe com [properties](08-properties.html), ou torne a dataclass imutável.
:::

## Opções do decorador {#opcoes}

| Opção | Efeito |
|---|---|
| `frozen=True` | Os campos não podem ser reatribuídos, e o objeto pode ser usado em conjuntos e como chave |
| `order=True` | Gera `<`, `<=`, `>` e `>=`, comparando os campos na ordem em que foram declarados |
| `kw_only=True` | Exige o nome dos campos na criação |
| `slots=True` | Usa menos memória e impede criar atributos não declarados |

```python erro="FrozenInstanceError"
from dataclasses import dataclass, replace


@dataclass(frozen=True, order=True)
class Data:
    ano: int
    mes: int
    dia: int


natal = Data(2026, 12, 25)
print(sorted([natal, Data(2026, 1, 31), Data(2025, 12, 31)])[0])
print({natal: "feriado"}[Data(2026, 12, 25)])
print(replace(natal, ano=2027))
natal.ano = 2030
```

`replace` cria uma cópia com alguns campos trocados. É o modo de "alterar" um objeto imutável. A última linha gera `FrozenInstanceError: cannot assign to field 'ano'`.

**Prefira `frozen=True` para valores**: dinheiro, data, coordenada, endereço. Um objeto que não muda pode ser compartilhado sem risco.

## Converter em dicionário {#asdict}

`asdict` transforma a dataclass, e as que estiverem dentro dela, em dicionários. É útil para gravar em JSON, assunto do [módulo 6](/modulos/06-strings-datas-arquivos/12-serializacao.html):

```python
from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class Item:
    produto: str
    quantidade: int = 1


@dataclass
class Pedido:
    cliente: str
    itens: list[Item] = field(default_factory=list)


dados = asdict(Pedido("Ana", [Item("café", 2), Item("pão")]))
print(dados)
print(Item(**dados["itens"][0]))
```

```saida
{'cliente': 'Ana', 'itens': [{'produto': 'café', 'quantidade': 2}, {'produto': 'pão', 'quantidade': 1}]}
Item(produto='café', quantidade=2)
```

O caminho de volta usa o `**`, visto em [`*args` e `**kwargs`](/modulos/04-funcoes/06-args-e-kwargs.html#espalhar).

## Exemplo prático: placar de um torneio {#exemplo-pratico}

```python arquivo="torneio.py"
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Partida:
    casa: str
    gols_casa: int
    gols_fora: int
    fora: str

    @property
    def vencedor(self) -> str | None:
        if self.gols_casa == self.gols_fora:
            return None
        return self.casa if self.gols_casa > self.gols_fora else self.fora


@dataclass
class Torneio:
    nome: str
    partidas: list[Partida] = field(default_factory=list)

    def registrar(self, texto: str) -> None:
        """Registra uma partida descrita como 'Azul 2 x 1 Verde'."""
        casa, gols_casa, _, gols_fora, fora = texto.split()
        self.partidas.append(Partida(casa, int(gols_casa), int(gols_fora), fora))

    def pontos(self) -> dict[str, int]:
        tabela: dict[str, int] = {}
        for partida in self.partidas:
            for time in (partida.casa, partida.fora):
                ganhos = 1 if partida.vencedor is None else 3 * (partida.vencedor == time)
                tabela[time] = tabela.get(time, 0) + ganhos
        return dict(sorted(tabela.items(), key=lambda par: (-par[1], par[0])))


torneio = Torneio("Copa do Bairro")
for resultado in ("Azul 2 x 1 Verde", "Verde 0 x 0 Branco", "Branco 1 x 3 Azul"):
    torneio.registrar(resultado)
print(torneio.partidas[0])
print(torneio.pontos())
```

```saida
Partida(casa='Azul', gols_casa=2, gols_fora=1, fora='Verde')
{'Azul': 6, 'Branco': 1, 'Verde': 1}
```

**Análise.**

- Uma partida encerrada não muda, e por isso é `frozen`. O torneio cresce, e por isso não é.
- `vencedor` e `pontos` são calculados. Não há risco de o placar e a tabela discordarem.
- `3 * (condição)` aproveita que `True` vale 1. Um `if` seria igualmente correto e talvez mais claro.

## Qual usar? {#qual-usar}

| | Dicionário | Dataclass | Classe comum |
|---|---|---|---|
| Campos fixos, com tipos | Não | **Sim** | Sim |
| Exibição e igualdade prontas | Sim | **Sim** | Não |
| Regras a cada mudança | Não | Não | **Sim** |
| Campos que variam conforme os dados | **Sim** | Não | Não |

Dataclasses são o padrão para registros em Python atual. Comece por elas e passe a uma classe comum quando as regras exigirem. Em relação às [tuplas nomeadas](/modulos/03-estruturas-de-dados/05-tuplas.html), têm valores padrão, métodos e tipos de forma mais natural.

## Erros comuns {#erros-comuns}

**Esquecer a anotação.** `estoque = 0` não vira campo: não entra no `__init__` nem na exibição.

**Esquecer o `@dataclass`.** `Produto("Café", 12.5)` gera `TypeError: Produto() takes no arguments`.

**Escrever `field(default_factory=list())`.** É preciso enviar a **função**, sem parênteses.

**Achar que `frozen` congela o conteúdo.** Uma lista dentro de uma dataclass imutável ainda pode ser alterada. Use tuplas.

## Boas práticas {#boas-praticas}

- Use `frozen=True` sempre que o objeto for um valor.
- Use `kw_only=True` com mais de quatro ou cinco campos.
- Mantenha no `__post_init__` só validação e normalização.

## Exercícios {#exercicios}

:::exercicio basico Converta para dataclass
Reescreva `Livro`, com título, autor, páginas e `lido`, que começa falso. Acrescente `marcar_como_lido()`.

:::solucao
```python
from dataclasses import dataclass


@dataclass
class Livro:
    titulo: str
    autor: str
    paginas: int
    lido: bool = False

    def marcar_como_lido(self) -> None:
        self.lido = True


livro = Livro("Vidas Secas", "Graciliano Ramos", 176)
livro.marcar_como_lido()
print(livro)
```

```saida
Livro(titulo='Vidas Secas', autor='Graciliano Ramos', paginas=176, lido=True)
```
:::
:::

:::exercicio intermediario Dinheiro
Crie `Dinheiro`, imutável e ordenável, com o valor em centavos. Permita somar, criar a partir de reais com `Dinheiro.de_reais(12.34)` e exibir `R$ 12.34`. Recuse valores que não sejam inteiros.

:::solucao
```python
from dataclasses import dataclass
from typing import Self


@dataclass(frozen=True, order=True)
class Dinheiro:
    centavos: int

    def __post_init__(self) -> None:
        if not isinstance(self.centavos, int):
            raise ValueError("Informe os centavos como inteiro.")

    @classmethod
    def de_reais(cls, valor: float) -> Self:
        return cls(round(valor * 100))

    def __add__(self, outro: Self) -> Self:
        if not isinstance(outro, Dinheiro):
            return NotImplemented
        return type(self)(self.centavos + outro.centavos)

    def __str__(self) -> str:
        return f"R$ {self.centavos / 100:.2f}"


total = Dinheiro.de_reais(0.1) + Dinheiro.de_reais(0.2)
print(total, total == Dinheiro(30), 0.1 + 0.2 == 0.3)
print(max(Dinheiro(500), Dinheiro.de_reais(4.99)))
```

```saida
R$ 0.30 True False
R$ 5.00
```

O `__str__` escrito por você convive com o `__repr__` gerado. A comparação na primeira linha mostra a vantagem dos centavos inteiros sobre `float`.
:::
:::

:::exercicio desafiador Agenda sem conflitos
Com uma dataclass imutável `Compromisso(inicio, fim, titulo)` e uma classe `Agenda`, recuse compromissos que se sobreponham, informando com qual há conflito, e liste-os sempre em ordem.

:::solucao
```python
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Compromisso:
    inicio: int
    fim: int
    titulo: str

    def __post_init__(self) -> None:
        if self.inicio >= self.fim:
            raise ValueError("O fim deve vir depois do início.")

    def conflita_com(self, outro: "Compromisso") -> bool:
        return self.inicio < outro.fim and outro.inicio < self.fim


class Agenda:
    """Compromissos de um dia, sem sobreposição."""

    def __init__(self) -> None:
        self._compromissos: list[Compromisso] = []

    def marcar(self, novo: Compromisso) -> None:
        for existente in self._compromissos:
            if novo.conflita_com(existente):
                raise ValueError(f"{novo.titulo} conflita com {existente.titulo}.")
        self._compromissos.append(novo)
        self._compromissos.sort()

    def __iter__(self):
        return iter(self._compromissos)


agenda = Agenda()
for dados in [(14, 16, "Aula"), (9, 10, "Café"), (15, 17, "Reunião"), (16, 17, "Leitura")]:
    try:
        agenda.marcar(Compromisso(*dados))
    except ValueError as erro:
        print(erro)
print([f"{c.inicio}h {c.titulo}" for c in agenda])
```

```saida
Reunião conflita com Aula.
['9h Café', '14h Aula', '16h Leitura']
```

`order=True` compara pelo primeiro campo, `inicio`, e por isso ele foi declarado antes do título. A dataclass cuida do **valor**, e a classe comum, da **regra** entre vários valores.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Properties, getters e setters](08-properties.html)
- [Type hints: TypedDict](/modulos/04-funcoes/12-type-hints.html#funcoes-e-registros)
- Documentação oficial: [módulo `dataclasses`](https://docs.python.org/pt-br/3/library/dataclasses.html)

=== modulos/05-poo/19-duck-typing.html | Duck typing e protocolos | O que importa é o que o objeto sabe fazer, e não de que classe ele é. E como registrar isso nas anotações.
## O que é {#o-que-e}

**Duck typing** ("tipagem do pato") vem da frase: "se anda como um pato e grasna como um pato, é um pato". Em Python, uma função não exige que o objeto seja de certa classe. Exige que ele **tenha os métodos** que ela usa.

```python
class Pato:
    def falar(self) -> str:
        return "Quack"


class Robo:
    def falar(self) -> str:
        return "Bip"


def apresentar(quem) -> str:
    return f"Ele diz: {quem.falar()}"


print(apresentar(Pato()), "|", apresentar(Robo()))
```

```saida
Ele diz: Quack | Ele diz: Bip
```

`Pato` e `Robo` não têm uma superclasse em comum. A função aceita os dois, e aceitará qualquer outro que saiba `falar`.

## Por que existe {#por-que-existe}

Porque favorece a reutilização. `for` percorre listas, textos, arquivos e objetos seus, porque pede só que sejam iteráveis. `sorted` ordena tudo que saiba responder a `<`. `print` pode escrever em qualquer objeto com o método `write`:

```python
class Gravador:
    """Guarda o que for escrito, em vez de exibir."""

    def __init__(self) -> None:
        self.partes: list[str] = []

    def write(self, texto: str) -> None:
        self.partes.append(texto)


gravador = Gravador()
print("Olá", "mundo", file=gravador)
print(gravador.partes)
```

```saida
['Olá', ' ', 'mundo', '\n']
```

`print` foi escrito décadas antes de `Gravador` e funciona com ele. Nenhuma herança foi necessária.

## O ponto fraco {#ponto-fraco}

A função `apresentar(quem)` não diz o que espera. O leitor precisa examinar o corpo, e o verificador de tipos não pode ajudar. A anotação `quem: Pato` seria falsa, porque excluiria `Robo`.

## Protocolos {#protocolos}

Um **protocolo** descreve os métodos exigidos, sem obrigar ninguém a herdar dele:

```python
from typing import Protocol


class Falante(Protocol):
    def falar(self) -> str: ...


class Pato:
    def falar(self) -> str:
        return "Quack"


def apresentar(quem: Falante) -> str:
    return f"Ele diz: {quem.falar()}"


print(apresentar(Pato()))
```

```saida
Ele diz: Quack
```

`Pato` não menciona `Falante`. Mesmo assim, o verificador de tipos aceita a chamada, porque a **estrutura** combina: há um método `falar` que devolve `str`. Se faltasse, ele apontaria o problema antes da execução. É o duck typing com verificação.

<figure class="diagrama"><svg viewBox="0 0 700 235" role="img" aria-label="Com classe abstrata, as classes declaram a herança. Com protocolo, a função declara o que precisa e qualquer classe com o método serve">
<text class="meio forte" x="165" y="22">Classe abstrata</text><rect class="d-azul" x="85" y="38" width="160" height="42" rx="6"/><text class="meio mono" x="165" y="64">Falante(ABC)</text>
<rect class="d-caixa" x="20" y="140" width="130" height="42" rx="6"/><text class="meio mono" x="85" y="166">Pato</text><rect class="d-caixa" x="180" y="140" width="130" height="42" rx="6"/><text class="meio mono" x="245" y="166">Robo</text>
<path class="d-seta" d="M85 140L135 83"/><path class="d-seta" d="M245 140L195 83"/><text class="meio peq" x="165" y="125">herdam</text><text class="meio peq" x="165" y="215">as classes conhecem Falante</text>
<path class="d-guia" d="M350 15V220"/>
<text class="meio forte" x="530" y="22">Protocolo</text><rect class="d-aqui" x="440" y="38" width="180" height="42" rx="6"/><text class="meio mono" x="530" y="64">Falante(Protocol)</text>
<rect class="d-caixa" x="385" y="140" width="130" height="42" rx="6"/><text class="meio mono" x="450" y="166">Pato</text><rect class="d-caixa" x="545" y="140" width="130" height="42" rx="6"/><text class="meio mono" x="610" y="166">Robo</text>
<path class="d-traco" d="M450 138L500 84"/><path class="d-traco" d="M610 138L560 84"/><text class="meio peq" x="530" y="125">têm o método</text><text class="meio peq" x="530" y="215">as classes não conhecem Falante</text>
</svg><figcaption>O protocolo pertence a quem usa o objeto. Serve até para classes de bibliotecas que você não pode alterar.</figcaption></figure>

## Classe abstrata ou protocolo? {#abc-ou-protocolo}

| | Classe abstrata | Protocolo |
|---|---|---|
| Relação | Declarada: `class Pato(Falante)` | Pela estrutura |
| Quem confere | O Python, ao criar o objeto | O verificador de tipos, antes de executar |
| Pode oferecer código pronto | **Sim** | Não é esse o objetivo |
| Funciona com classes de terceiros | Não | **Sim** |
| Expressa | "Você faz parte desta família" | "Preciso de algo que faça isto" |

Se há código a compartilhar, use a classe abstrata. Se só importa a capacidade, o protocolo é mais leve.

## Protocolos que você já usa {#embutidos}

A biblioteca padrão traz protocolos prontos em `collections.abc`, ideais para anotar parâmetros:

| Anotação | Aceita |
|---|---|
| `Iterable[int]` | Tudo que possa ser percorrido: lista, tupla, conjunto, gerador |
| `Sequence[int]` | Tem ordem, índice e tamanho: lista, tupla, `range` |
| `Mapping[str, int]` | Consulta por chave, sem alterar |
| `Callable[[int], str]` | Pode ser chamado com um inteiro e devolve texto |
| `Sized` | Funciona com `len` |

```python
from collections.abc import Iterable


def media(valores: Iterable[float]) -> float:
    numeros = list(valores)
    return sum(numeros) / len(numeros)


print(media([7, 9]), media((7, 9)), media({7, 9}), media(range(1, 4)))
```

```saida
8.0 8.0 8.0 2.0
```

Anotar `list[float]` faria o verificador recusar as três últimas chamadas sem necessidade. A regra: **seja flexível no que recebe e específico no que devolve**.

## Pedir perdão em vez de permissão {#eafp}

O duck typing combina com um estilo comum em Python: tentar usar o objeto e tratar o erro, em vez de perguntar o tipo antes.

```python
def tamanho(objeto) -> int:
    try:
        return len(objeto)
    except TypeError:
        return 1


print(tamanho([1, 2, 3]), tamanho("oi"), tamanho(42))
```

```saida
3 2 1
```

Esse estilo é conhecido pela sigla EAFP (*easier to ask forgiveness than permission*). O oposto, verificar antes, é o LBYL (*look before you leap*). Os dois são válidos. Verifique antes quando a checagem for simples, e tente quando a pergunta certa for "isto funciona?".

## Exemplo prático: destinos de um aviso {#exemplo-pratico}

```python arquivo="avisos.py"
from typing import Protocol


class Destino(Protocol):
    """Qualquer objeto capaz de receber uma mensagem."""

    def receber(self, mensagem: str) -> None: ...


class Tela:
    def receber(self, mensagem: str) -> None:
        print(f"[tela] {mensagem}")


class Historico:
    def __init__(self) -> None:
        self.mensagens: list[str] = []

    def receber(self, mensagem: str) -> None:
        self.mensagens.append(mensagem)


class SoUrgentes:
    """Repassa a outro destino apenas o que for urgente."""

    def __init__(self, destino: Destino) -> None:
        self.destino = destino

    def receber(self, mensagem: str) -> None:
        if mensagem.startswith("!"):
            self.destino.receber(mensagem[1:].strip())


def avisar(destinos: list[Destino], mensagem: str) -> None:
    for destino in destinos:
        destino.receber(mensagem)


historico = Historico()
destinos: list[Destino] = [SoUrgentes(Tela()), historico]
avisar(destinos, "Backup iniciado")
avisar(destinos, "! Disco cheio")
print(historico.mensagens)
```

```saida
[tela] Disco cheio
['Backup iniciado', '! Disco cheio']
```

**Análise.**

- `avisar` depende só de `Destino`. Um destino novo, como e-mail, não exige mudança nela.
- `Historico` serve ao programa e também aos **testes**: basta usá-lo e conferir a lista, sem capturar a tela.
- `SoUrgentes` é um destino que contém outro destino. A composição se combina naturalmente com protocolos.

## Erros comuns {#erros-comuns}

**Verificar a classe exata.** `if type(x) == list` recusa tuplas e subclasses que funcionariam. Se for preciso verificar, use `isinstance` com um tipo abrangente, como `Sequence`.

**Usar `isinstance` com um protocolo comum.** Gera `TypeError`. É preciso decorá-lo com `@runtime_checkable`, e mesmo assim só a existência dos métodos é conferida, e não a assinatura.

**Criar um protocolo para uma única classe.** Se só há um tipo possível, anote com ele.

## Boas práticas {#boas-praticas}

- Protocolos pequenos, com um ou dois métodos, são os mais reutilizáveis.
- Defina o protocolo **perto de quem o usa**, e não de quem o cumpre.
- Dê nomes que indiquem capacidade: `Destino`, `Ordenavel`, `Exportavel`.

## Exercícios {#exercicios}

:::exercicio basico Serve ou não serve?
`def mostrar_total(x: Sized) -> None: print(len(x))`. Quais funcionam: (1) `"abc"`; (2) `{1, 2}`; (3) `42`; (4) um objeto seu com `__len__`; (5) `range(10)`?

:::solucao
Funcionam 1, 2, 4 e 5. O inteiro não tem tamanho, e ocorreria `TypeError: object of type 'int' has no len()`. O objeto com `__len__` serve sem declarar nada.
:::
:::

:::exercicio intermediario Anote com um protocolo
A função aceita qualquer objeto com `preco` e `nome`. Defina o protocolo e teste com duas classes sem relação entre si.

```python
def mais_barato(itens):
    return min(itens, key=lambda item: item.preco).nome
```

:::solucao
```python
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Protocol


class Vendavel(Protocol):
    nome: str
    preco: float


@dataclass
class Livro:
    nome: str
    preco: float
    autor: str


@dataclass
class Curso:
    nome: str
    preco: float
    horas: int


def mais_barato(itens: Iterable[Vendavel]) -> str:
    return min(itens, key=lambda item: item.preco).nome


print(mais_barato([Livro("Dom Casmurro", 35, "Machado de Assis"), Curso("Lógica", 20, 8)]))
```

```saida
Lógica
```

Protocolos também podem exigir **atributos**, e não só métodos.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Polimorfismo](12-polimorfismo.html)
- [Classes abstratas e ABC](14-classes-abstratas.html)
- Documentação oficial: [`typing.Protocol`](https://docs.python.org/pt-br/3/library/typing.html#typing.Protocol) e [`collections.abc`](https://docs.python.org/pt-br/3/library/collections.abc.html)

=== modulos/05-poo/20-solid.html | Princípios SOLID em Python | Cinco orientações para classes que resistem a mudanças, com exemplos do antes e do depois.
## O que é {#o-que-e}

**SOLID** reúne cinco princípios de projeto de classes, divulgados por Robert C. Martin a partir dos anos 2000. Eles aparecem em entrevistas, revisões de código e livros. O objetivo comum é um só: **permitir mudanças com pouco risco**.

| Letra | Princípio | Em uma frase |
|---|---|---|
| **S** | Responsabilidade única | Uma classe deve ter um só motivo para mudar |
| **O** | Aberto/fechado | Acrescente comportamento sem alterar o que já funciona |
| **L** | Substituição de Liskov | Uma subclasse deve funcionar onde a superclasse funciona |
| **I** | Segregação de interfaces | Não obrigue ninguém a depender do que não usa |
| **D** | Inversão de dependência | Dependa de contratos, e não de detalhes |

:::nota São orientações, e não leis
Seguir os cinco à risca em um programa de cem linhas produz mais classes que soluções. Aplique-os quando a dificuldade que eles resolvem aparecer.
:::

:::nota Opcional na primeira leitura
O primeiro princípio, **S**, é útil desde já. Leia os outros quatro uma vez, sem tentar decorá-los, e volte a eles no módulo 11, quando os sistemas forem maiores.
:::

## S: responsabilidade única {#s}

**Sintoma:** a classe muda por motivos sem relação entre si.

```python
class Relatorio:
    def __init__(self, vendas: list[float]) -> None:
        self.vendas = vendas

    def total(self) -> float:
        return sum(self.vendas)

    def em_html(self) -> str:
        return f"<b>Total: {self.total():.2f}</b>"

    def enviar_por_email(self, destino: str) -> str:
        return f"enviando para {destino}: {self.em_html()}"


print(Relatorio([10, 20]).enviar_por_email("ana@site.com"))
```

```saida
enviando para ana@site.com: <b>Total: 30.00</b>
```

São três motivos de mudança: a regra de cálculo, a aparência e o meio de envio. Separados, cada um pode mudar e ser testado sozinho:

```python
class Relatorio:
    def __init__(self, vendas: list[float]) -> None:
        self.vendas = vendas

    def total(self) -> float:
        return sum(self.vendas)


def em_html(relatorio: Relatorio) -> str:
    return f"<b>Total: {relatorio.total():.2f}</b>"


def em_texto(relatorio: Relatorio) -> str:
    return f"Total: {relatorio.total():.2f}"


relatorio = Relatorio([10, 20])
print(em_html(relatorio))
print(em_texto(relatorio))
```

```saida
<b>Total: 30.00</b>
Total: 30.00
```

Em Python, a parte separada pode ser uma **função**. É a mesma divisão entre [entrada, regras e saída](/modulos/04-funcoes/13-organizacao.html#camadas) do módulo 4.

## O: aberto para extensão, fechado para alteração {#o}

**Sintoma:** cada novidade exige abrir a mesma função e acrescentar um `elif`.

```python
def comissao(cargo: str, vendas: float) -> float:
    if cargo == "júnior":
        return vendas * 0.02
    elif cargo == "sênior":
        return vendas * 0.05
    return 0


print(comissao("sênior", 1000))
```

```saida
50.0
```

Com [polimorfismo](12-polimorfismo.html), a novidade é uma classe nova:

```python
from typing import Protocol


class Comissao(Protocol):
    def calcular(self, vendas: float) -> float: ...


class Percentual:
    def __init__(self, percentual: float) -> None:
        self.percentual = percentual

    def calcular(self, vendas: float) -> float:
        return vendas * self.percentual / 100


class ComMeta:
    """Paga o percentual só sobre o que passar da meta."""

    def __init__(self, meta: float, percentual: float) -> None:
        self.meta = meta
        self.percentual = percentual

    def calcular(self, vendas: float) -> float:
        return max(vendas - self.meta, 0) * self.percentual / 100


def folha(equipe: dict[str, tuple[Comissao, float]]) -> dict[str, float]:
    return {nome: regra.calcular(vendas) for nome, (regra, vendas) in equipe.items()}


print(folha({"Ana": (Percentual(5), 1000), "Rui": (ComMeta(800, 10), 1000)}))
```

```saida
{'Ana': 50.0, 'Rui': 20.0}
```

`ComMeta` foi acrescentada sem tocar em `folha` nem em `Percentual`.

**Cuidado:** não tente prever todas as extensões. Escreva o `if` e refatore quando o segundo ou terceiro caso aparecer.

## L: substituição de Liskov {#l}

**Sintoma:** o código precisa perguntar "é desta subclasse?" para não falhar.

O exemplo clássico: matematicamente, um quadrado é um retângulo. Em código, com objetos que mudam, não é:

```python
class Retangulo:
    def __init__(self, base: float, altura: float) -> None:
        self.base = base
        self.altura = altura

    def mudar_base(self, base: float) -> None:
        self.base = base

    def area(self) -> float:
        return self.base * self.altura


class Quadrado(Retangulo):
    def __init__(self, lado: float) -> None:
        super().__init__(lado, lado)

    def mudar_base(self, base: float) -> None:
        self.base = base
        self.altura = base          # os lados precisam continuar iguais


def dobrar_base(r: Retangulo) -> bool:
    """Ao dobrar a base, a área também deve dobrar."""
    antes = r.area()
    r.mudar_base(r.base * 2)
    return r.area() == antes * 2


print(dobrar_base(Retangulo(3, 2)), dobrar_base(Quadrado(3)))
```

```saida
True False
```

`Quadrado` sobrescreve `mudar_base` para manter os lados iguais, o que parece razoável. Mas a função `dobrar_base` está correta para qualquer retângulo e falha para o quadrado, porque ele não cumpre a promessa "mudar a base não muda a altura".

**Soluções:** tornar os dois imutáveis, com `frozen=True`, e o conflito desaparece. Ou fazê-los irmãos, ambos com o método `area`, sem herança entre si.

A pergunta útil não é "X é um Y?", e sim "**X se comporta como Y** em todos os usos?".

## I: segregação de interfaces {#i}

**Sintoma:** classes com métodos vazios ou que só geram erro, porque a interface os exige.

```python
from abc import ABC, abstractmethod


class Aparelho(ABC):
    @abstractmethod
    def imprimir(self, texto: str) -> str: ...

    @abstractmethod
    def digitalizar(self) -> str: ...


class ImpressoraSimples(Aparelho):
    def imprimir(self, texto: str) -> str:
        return f"impresso: {texto}"

    def digitalizar(self) -> str:
        raise ValueError("Este aparelho não digitaliza.")


print(ImpressoraSimples().imprimir("oi"))
```

```saida
impresso: oi
```

Quem recebe um `Aparelho` acredita que ele digitaliza. Com protocolos pequenos, cada função pede só o que usa:

```python
from typing import Protocol


class Impressora(Protocol):
    def imprimir(self, texto: str) -> str: ...


class Digitalizador(Protocol):
    def digitalizar(self) -> str: ...


class ImpressoraSimples:
    def imprimir(self, texto: str) -> str:
        return f"impresso: {texto}"


class Multifuncional:
    def imprimir(self, texto: str) -> str:
        return f"impresso: {texto}"

    def digitalizar(self) -> str:
        return "página"


def imprimir_todos(impressora: Impressora, textos: list[str]) -> list[str]:
    return [impressora.imprimir(texto) for texto in textos]


def arquivar(digitalizador: Digitalizador) -> str:
    return f"arquivado: {digitalizador.digitalizar()}"


print(imprimir_todos(ImpressoraSimples(), ["a", "b"]))
print(arquivar(Multifuncional()))
```

```saida
['impresso: a', 'impresso: b']
arquivado: página
```

## D: inversão de dependência {#d}

**Sintoma:** não é possível testar a regra sem banco de dados, internet ou o relógio do sistema.

```python
class BancoDeDados:
    def salvar(self, registro: dict) -> None:
        print("conectando ao servidor e gravando", registro)


class ServicoDePedidos:
    def __init__(self) -> None:
        self.banco = BancoDeDados()          # preso a uma implementação

    def fechar(self, cliente: str, total: float) -> None:
        self.banco.salvar({"cliente": cliente, "total": total})


ServicoDePedidos().fechar("Ana", 50)
```

```saida
conectando ao servidor e gravando {'cliente': 'Ana', 'total': 50}
```

A regra, que é o importante, depende de um detalhe técnico. A correção é **receber** a dependência, descrita por um contrato:

```python
from typing import Protocol


class Repositorio(Protocol):
    def salvar(self, registro: dict) -> None: ...


class ServicoDePedidos:
    def __init__(self, repositorio: Repositorio) -> None:
        self.repositorio = repositorio

    def fechar(self, cliente: str, total: float) -> None:
        if total <= 0:
            raise ValueError("O total deve ser positivo.")
        self.repositorio.salvar({"cliente": cliente, "total": total})


class RepositorioEmMemoria:
    def __init__(self) -> None:
        self.registros: list[dict] = []

    def salvar(self, registro: dict) -> None:
        self.registros.append(registro)


memoria = RepositorioEmMemoria()
ServicoDePedidos(memoria).fechar("Ana", 50)
print(memoria.registros)
```

```saida
[{'cliente': 'Ana', 'total': 50}]
```

<figure class="diagrama"><svg viewBox="0 0 700 215" role="img" aria-label="Antes, o serviço aponta para o banco de dados. Depois, o serviço aponta para o contrato Repositorio, e as implementações também">
<text class="forte" x="10" y="22">Antes</text><rect class="d-azul" x="80" y="10" width="190" height="40" rx="6"/><text class="meio" x="175" y="35">ServicoDePedidos</text><path class="d-seta" d="M270 30H427"/><text class="meio peq" x="349" y="22">depende de</text><rect class="d-caixa" x="430" y="10" width="190" height="40" rx="6"/><text class="meio" x="525" y="35">BancoDeDados</text>
<path class="d-guia" d="M10 75H690"/>
<text class="forte" x="10" y="112">Depois</text><rect class="d-azul" x="80" y="95" width="190" height="40" rx="6"/><text class="meio" x="175" y="120">ServicoDePedidos</text><path class="d-seta" d="M270 115H427"/><text class="meio peq" x="349" y="107">depende de</text><rect class="d-aqui" x="430" y="95" width="190" height="40" rx="6"/><text class="meio" x="525" y="120">Repositorio</text>
<rect class="d-caixa" x="330" y="168" width="170" height="36" rx="6"/><text class="meio" x="415" y="191">BancoDeDados</text><rect class="d-caixa" x="530" y="168" width="160" height="36" rx="6"/><text class="meio" x="610" y="191">EmMemoria</text>
<path class="d-traco" d="M430 166L490 139"/><path class="d-traco" d="M600 166L560 139"/><text class="peq" x="90" y="190">as implementações cumprem</text><text class="peq" x="90" y="206">o contrato e são trocáveis</text>
</svg><figcaption>Enviar as dependências pelo construtor se chama injeção de dependência. É a técnica que torna o código testável.</figcaption></figure>

Você já fez isso no [cronômetro](09-abstracao.html#exemplo-pratico), ao receber o relógio como parâmetro.

## Como os princípios se ajudam {#juntos}

- Classes com uma responsabilidade (**S**) têm interfaces pequenas (**I**).
- Interfaces pequenas são fáceis de cumprir por completo (**L**).
- Depender delas (**D**) permite acrescentar implementações sem alterar quem as usa (**O**).

## Erros comuns {#erros-comuns}

**Fragmentar demais.** "Uma responsabilidade" não é "um método". É um motivo de mudança.

**Interfaces para tudo.** Se existe uma implementação e não há previsão de outra, nem de testes que precisem substituí-la, use a classe diretamente.

**Citar o princípio em vez do problema.** Em uma revisão de código, "isto viola o S" ajuda menos que "se o formato do e-mail mudar, teremos que mexer no cálculo".

## Boas práticas {#boas-praticas}

- Use os sintomas como guia. Sem sintoma, não há o que corrigir.
- Comece por **S** e **D**. São os que trazem mais retorno no dia a dia.

## Exercícios {#exercicios}

:::exercicio basico Qual princípio?
Identifique o princípio violado: (1) uma classe `Usuario` que também envia e-mails; (2) para aceitar um novo tipo de arquivo, é preciso editar um `if` de 40 linhas; (3) `Pinguim(Ave)`, em que `voar()` gera erro; (4) um serviço que cria a própria conexão com a internet no `__init__`; (5) uma classe que implementa seis métodos e deixa quatro vazios.

:::solucao
1. **S**, responsabilidade única.
2. **O**, aberto/fechado.
3. **L**, Liskov: nem toda ave voa, e a hierarquia prometeu o que não podia.
4. **D**, inversão de dependência.
5. **I**, segregação de interfaces.
:::
:::

:::exercicio intermediario Torne testável
A função depende do sorteio e não pode ser testada. Aplique a inversão de dependência.

```python
import random

class Sorteio:
    def __init__(self, participantes):
        self.participantes = participantes

    def realizar(self):
        return random.choice(self.participantes)
```

:::solucao
```python
import random
from collections.abc import Callable, Sequence


class Sorteio:
    def __init__(
        self,
        participantes: Sequence[str],
        escolher: Callable[[Sequence[str]], str] = random.choice,
    ) -> None:
        if not participantes:
            raise ValueError("Não há participantes.")
        self.participantes = participantes
        self._escolher = escolher

    def realizar(self) -> str:
        return self._escolher(self.participantes)


teste = Sorteio(["Ana", "Rui", "Bia"], escolher=lambda nomes: nomes[-1])
print(teste.realizar())
```

```saida
Bia
```

O valor padrão mantém o uso simples: `Sorteio(nomes).realizar()`. Quando a dependência é uma única operação, uma **função** basta, e não é preciso um protocolo.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Associação, agregação e composição](15-composicao.html)
- [Sobrescrita de métodos: respeitar o contrato](11-sobrescrita.html#contrato)
- [Duck typing e protocolos](19-duck-typing.html)
- Documentação oficial: [`typing.Protocol`](https://docs.python.org/pt-br/3/library/typing.html#typing.Protocol)

=== modulos/05-poo/21-estudo-de-caso.html | Estudo de caso: um pequeno sistema orientado a objetos | Do enunciado às classes, passo a passo: como decidir o que vira objeto, quem cuida de cada regra e o que fazer quando o pedido muda.
## O problema {#problema}

:::nota O pedido do cliente
Um estacionamento tem um número fixo de vagas. Quando um carro entra, registram-se a placa e o horário. Na saída, calcula-se o valor pelo tempo. Os primeiros 15 minutos são grátis. Depois, cobra-se por hora iniciada. O dono quer saber quantas vagas estão livres e quanto foi arrecadado.
:::

O objetivo deste capítulo é o **processo**, e não o resultado. Há mais de uma boa solução.

## Passo 1: substantivos e verbos {#passo-1}

Releia o enunciado e separe:

| Substantivos | Verbos |
|---|---|
| estacionamento, vaga, carro, placa, horário, valor, hora, arrecadação | entrar, sair, registrar, calcular, saber quantas vagas |

Nem todo substantivo vira classe. Para cada um, pergunte: **tem estado e regras próprias?**

| Candidato | Decisão | Motivo |
|---|---|---|
| Estacionamento | **Classe** | Controla vagas e entradas, com regras |
| Carro | Texto (a placa) | O problema só usa a placa |
| Vaga | Número | As vagas não têm diferença entre si. Basta contar |
| Permanência | **Classe** | Não está no enunciado, mas une placa, entrada e saída |
| Valor da cobrança | **Classe**, `Tarifa` | A regra de preço tende a mudar |
| Horário | Inteiro, em minutos | Simplifica. O [módulo 6](/modulos/06-strings-datas-arquivos/04-date-time-datetime.html) traz `datetime` |

As duas descobertas mais importantes estão no meio da tabela. `Carro` parecia óbvio e foi descartado. `Permanencia` não foi citada e é o centro do problema.

## Passo 2: quem cuida de cada regra {#passo-2}

| Regra | Responsável | Por quê |
|---|---|---|
| Não entrar sem vaga | `Estacionamento` | Só ele sabe quantos estão dentro |
| A mesma placa não entra duas vezes | `Estacionamento` | Conhece todas as placas |
| A saída vem depois da entrada | `Permanencia` | Tem os dois horários |
| 15 minutos grátis, hora iniciada | `Tarifa` | É a política de preço |
| Arrecadação | `Estacionamento` | Conhece todas as permanências encerradas |

## Passo 3: o diagrama {#passo-3}

<figure class="diagrama"><svg viewBox="0 0 700 330" role="img" aria-label="Estacionamento é composto de permanências e usa uma tarifa. PorHora e Diaria cumprem o protocolo Tarifa">
<rect class="d-azul" x="20" y="20" width="240" height="150" rx="4"/><text class="meio forte" x="140" y="41">Estacionamento</text><path class="d-linha" d="M20 51H260"/><text class="mono peq" x="32" y="70">+ vagas: int</text><text class="mono peq" x="32" y="88">+ livres: int</text><text class="mono peq" x="32" y="106">+ arrecadado: float</text><path class="d-linha" d="M20 116H260"/><text class="mono peq" x="32" y="136">+ entrar(placa, agora)</text><text class="mono peq" x="32" y="154">+ sair(placa, agora): float</text>
<rect class="d-aqui" x="430" y="20" width="240" height="112" rx="4"/><text class="meio forte" x="550" y="41">Permanencia</text><path class="d-linha" d="M430 51H670"/><text class="mono peq" x="442" y="70">+ placa, entrada, saida</text><text class="mono peq" x="442" y="89">+ valor: float</text><path class="d-linha" d="M430 99H670"/><text class="mono peq" x="442" y="118">+ encerrar(agora, tarifa)</text>
<path class="d-cheio" d="M260 75L273 66L286 75L273 84Z"/><path class="d-linha" d="M286 75H430"/><text class="meio peq" x="358" y="66">reúne várias</text>
<rect class="d-caixa" x="55" y="235" width="170" height="62" rx="4"/><text class="meio peq" x="140" y="252">protocolo</text><text class="meio forte" x="140" y="269">Tarifa</text><text class="meio mono peq" x="140" y="288">calcular(minutos)</text>
<path class="d-seta" d="M140 170V232"/><text class="peq" x="150" y="206">usa uma</text>
<rect class="d-caixa" x="360" y="240" width="130" height="50" rx="4"/><text class="meio forte" x="425" y="270">PorHora</text><rect class="d-caixa" x="540" y="240" width="130" height="50" rx="4"/><text class="meio forte" x="605" y="270">Diaria</text>
<path class="d-traco" d="M360 265H225"/><path class="d-traco" d="M605 290V314H140V297"/><text class="meio peq" x="293" y="257">cumpre</text><text class="meio peq" x="372" y="327">cumpre</text>
</svg><figcaption>Três classes e um contrato. O diagrama cabe em meia página e já mostra onde cada mudança aconteceria.</figcaption></figure>

## Passo 4: escrever primeiro o uso {#passo-4}

Antes das classes, escreva como elas serão **usadas**. Se a leitura for natural, a interface está boa:

```texto
patio = Estacionamento(vagas=2, tarifa=PorHora(valor=8))
patio.entrar("ABC1D23", agora=600)
valor = patio.sair("ABC1D23", agora=690)
print(patio.livres, patio.arrecadado)
```

O horário é um **parâmetro**, e não lido do relógio dentro da classe. Assim, testar uma permanência de 90 minutos não exige esperar 90 minutos.

## Passo 5: a implementação {#passo-5}

```python arquivo="estacionamento.py"
"""Controle de um estacionamento. Os horários são minutos desde a meia-noite."""

import math
from dataclasses import dataclass
from typing import Protocol


class Tarifa(Protocol):
    """Regra que transforma o tempo de permanência em valor."""

    def calcular(self, minutos: int) -> float: ...


@dataclass(frozen=True)
class PorHora:
    """Cobra cada hora iniciada, com alguns minutos de tolerância."""

    valor: float
    tolerancia: int = 15

    def calcular(self, minutos: int) -> float:
        if minutos <= self.tolerancia:
            return 0.0
        return math.ceil(minutos / 60) * self.valor


@dataclass(frozen=True)
class Diaria:
    """Cobra um valor fixo, não importa o tempo."""

    valor: float

    def calcular(self, minutos: int) -> float:
        return self.valor


@dataclass
class Permanencia:
    """O período de um carro no estacionamento."""

    placa: str
    entrada: int
    saida: int | None = None
    valor: float = 0.0

    def encerrar(self, agora: int, tarifa: Tarifa) -> None:
        if agora < self.entrada:
            raise ValueError("A saída não pode ser antes da entrada.")
        self.saida = agora
        self.valor = tarifa.calcular(agora - self.entrada)


class Estacionamento:
    """Controla as vagas, as permanências e a arrecadação."""

    def __init__(self, vagas: int, tarifa: Tarifa) -> None:
        if vagas <= 0:
            raise ValueError("É preciso haver ao menos uma vaga.")
        self.vagas = vagas
        self.tarifa = tarifa
        self._presentes: dict[str, Permanencia] = {}
        self._encerradas: list[Permanencia] = []

    @property
    def livres(self) -> int:
        return self.vagas - len(self._presentes)

    @property
    def arrecadado(self) -> float:
        return sum(permanencia.valor for permanencia in self._encerradas)

    def entrar(self, placa: str, agora: int) -> None:
        placa = self._padronizar(placa)
        if placa in self._presentes:
            raise ValueError(f"{placa} já está no estacionamento.")
        if self.livres == 0:
            raise ValueError("Não há vagas.")
        self._presentes[placa] = Permanencia(placa, agora)

    def sair(self, placa: str, agora: int) -> float:
        """Encerra a permanência e devolve o valor a pagar."""
        placa = self._padronizar(placa)
        if placa not in self._presentes:
            raise ValueError(f"{placa} não está no estacionamento.")
        permanencia = self._presentes[placa]
        permanencia.encerrar(agora, self.tarifa)
        del self._presentes[placa]
        self._encerradas.append(permanencia)
        return permanencia.valor

    @staticmethod
    def _padronizar(placa: str) -> str:
        return placa.replace("-", "").strip().upper()


def main() -> None:
    patio = Estacionamento(vagas=2, tarifa=PorHora(valor=8))
    patio.entrar("ABC1D23", agora=600)
    patio.entrar("xyz-9k87", agora=610)
    try:
        patio.entrar("QWE4R56", agora=615)
    except ValueError as erro:
        print("Recusado:", erro)
    print("Tolerância:", patio.sair("XYZ9K87", agora=625))
    print("90 minutos:", patio.sair("ABC1D23", agora=690))
    print("Livres:", patio.livres, "Arrecadado:", patio.arrecadado)


if __name__ == "__main__":
    main()
```

```saida
Recusado: Não há vagas.
Tolerância: 0.0
90 minutos: 16
Livres: 2 Arrecadado: 16.0
```

**Análise.**

- Em `sair`, a permanência é encerrada **antes** de o carro ser removido. Se o horário for inválido, o erro interrompe o método, e o carro continua registrado. A ordem das linhas evita um estado incoerente.
- O carro é encontrado pela placa em um dicionário, sem percorrer uma lista.
- `livres` e `arrecadado` são calculados e não podem divergir dos registros.
- O **valor cobrado** fica guardado na permanência. Se a tarifa mudar amanhã, o que foi cobrado ontem não muda. É a exceção à regra de não guardar o que pode ser calculado: aqui, trata-se de um **fato histórico**.

## Passo 6: testar as regras {#passo-6}

Cada linha da tabela do passo 2 merece um teste, sobretudo nas fronteiras:

| Situação | Minutos | Esperado com `PorHora(8)` |
|---|---|---|
| Entrou e saiu | 0 | 0 |
| No limite da tolerância | 15 | 0 |
| Um minuto depois | 16 | 8 |
| Exatamente uma hora | 60 | 8 |
| Uma hora e um minuto | 61 | 16 |

```python
import math


def por_hora(minutos: int, valor: float = 8, tolerancia: int = 15) -> float:
    return 0.0 if minutos <= tolerancia else math.ceil(minutos / 60) * valor


esperados = {0: 0, 15: 0, 16: 8, 60: 8, 61: 16}
for minutos, esperado in esperados.items():
    assert por_hora(minutos) == esperado, minutos
print("Tarifa conferida.")
```

```saida
Tarifa conferida.
```

## Passo 7: o pedido muda {#passo-7}

É aqui que o projeto mostra o seu valor. O dono pede: "ninguém deve pagar mais de R$ 40 por dia". Em vez de alterar `PorHora`, uma nova tarifa **envolve** outra:

```python
import math
from dataclasses import dataclass
from typing import Protocol


class Tarifa(Protocol):
    def calcular(self, minutos: int) -> float: ...


@dataclass(frozen=True)
class PorHora:
    valor: float
    tolerancia: int = 15

    def calcular(self, minutos: int) -> float:
        return 0.0 if minutos <= self.tolerancia else math.ceil(minutos / 60) * self.valor


@dataclass(frozen=True)
class ComTeto:
    """Limita o valor de qualquer outra tarifa."""

    tarifa: Tarifa
    teto: float

    def calcular(self, minutos: int) -> float:
        return min(self.tarifa.calcular(minutos), self.teto)


tarifa = ComTeto(PorHora(8), teto=40)
print([tarifa.calcular(minutos) for minutos in (10, 90, 299, 720)])
```

```saida
[0.0, 16, 40, 40]
```

`Estacionamento` não mudou. A troca é feita em uma linha, na criação: `Estacionamento(vagas=2, tarifa=ComTeto(PorHora(8), teto=40))`.

Compare com outros pedidos possíveis:

| Pedido | O que muda |
|---|---|
| Mensalistas não pagam | `Estacionamento` precisa conhecer as placas dos mensalistas |
| Motos pagam metade | É preciso registrar o tipo do veículo. `Carro` ou `Veiculo` passa a merecer uma classe |
| Emitir recibo | Uma função nova, que recebe a `Permanencia` |

O segundo é o mais trabalhoso, e tudo bem. Um bom projeto não torna **toda** mudança fácil. Ele torna fáceis as prováveis e localizadas as demais.

## O roteiro, em resumo {#roteiro}

1. Marque substantivos e verbos, e descarte o que não tem estado nem regra.
2. Procure o conceito escondido que o enunciado não nomeou.
3. Dê cada regra a quem tem os dados para cumpri-la.
4. Escreva o uso antes das classes.
5. Implemente de dentro para fora: primeiro os valores, depois quem os coordena.
6. Teste as fronteiras.
7. Imagine duas mudanças e veja quantas classes elas atingem.

## Exercícios {#exercicios}

:::exercicio intermediario Permanências longas
Acrescente a `Estacionamento` o método `ha_mais_de(minutos, agora)`, que devolve as placas dos carros presentes há mais tempo que o informado, do mais antigo para o mais recente. Que classe deve saber calcular o tempo?

:::solucao
`Permanencia` tem o horário de entrada e deve calcular o tempo. `Estacionamento` seleciona:

```python
from dataclasses import dataclass


@dataclass
class Permanencia:
    placa: str
    entrada: int

    def minutos_ate(self, agora: int) -> int:
        return agora - self.entrada


class Estacionamento:
    def __init__(self) -> None:
        self._presentes: dict[str, Permanencia] = {}

    def entrar(self, placa: str, agora: int) -> None:
        self._presentes[placa] = Permanencia(placa, agora)

    def ha_mais_de(self, minutos: int, agora: int) -> list[str]:
        """Placas presentes há mais tempo que o informado, da mais antiga à mais recente."""
        antigas = [p for p in self._presentes.values() if p.minutos_ate(agora) > minutos]
        return [p.placa for p in sorted(antigas, key=lambda p: p.entrada)]


patio = Estacionamento()
for placa, entrada in [("AAA", 600), ("BBB", 480), ("CCC", 700)]:
    patio.entrar(placa, entrada)
print(patio.ha_mais_de(60, agora=720))
```

```saida
['BBB', 'AAA']
```
:::
:::

:::exercicio desafiador Modele uma academia
"Uma academia tem alunos com planos mensal ou anual. O aluno só entra se o plano estiver em dia. A academia quer saber quem veio em cada dia e quais alunos não aparecem há mais de 30 dias." Faça os passos 1 a 3, sem código.

:::solucao
Uma solução possível:

| Classe | Estado | Responsabilidade |
|---|---|---|
| `Plano` (valor imutável) | nome, duração em dias, preço | dizer até quando vale, a partir de uma data |
| `Aluno` | nome, plano, data do pagamento, visitas | dizer se está em dia e qual foi a última visita |
| `Academia` | alunos | autorizar a entrada, listar visitantes do dia e ausentes |

- Mensal e anual diferem só em **valores**. Bastam dois objetos de `Plano`, sem subclasses.
- `Aluno.em_dia(hoje)` usa o plano. `Academia.registrar_entrada(aluno, hoje)` pergunta ao aluno e registra a visita. Ninguém precisa consultar as datas diretamente.
- `hoje` é sempre um parâmetro, para que os testes escolham a data.
- `Catraca` e `Entrada` são substantivos do ambiente, sem regra própria neste enunciado.
:::
:::

## Conteúdos relacionados {#relacionados}

- [Princípios SOLID em Python](20-solid.html)
- [Desenvolvimento de algoritmos em Python](/modulos/02-fundamentos/24-desenvolvimento-de-algoritmos.html)
- [Projeto 3: Controle de estoque](23-projeto-estoque.html)
- Documentação oficial: [`dataclasses`](https://docs.python.org/pt-br/3/library/dataclasses.html)

=== modulos/05-poo/22-exercicios.html | Exercícios do módulo 5 | Dezoito problemas sobre classes, do primeiro objeto ao projeto de pequenos sistemas.
## Como aproveitar {#como-aproveitar}

- Escreva primeiro **como a classe será usada**, em duas ou três linhas. Depois, a classe.
- Anote as invariantes: o que precisa ser sempre verdadeiro? Tente quebrá-las de fora.
- Dê um `__repr__` às suas classes, ou use dataclasses. Fica muito mais fácil ver o que acontece.
- Várias soluções são possíveis. Ao comparar com a resolução, pergunte qual das duas aceitaria melhor uma mudança.

## Básico {#basico}

:::exercicio basico 1. Preveja a saída
```python
class Turma:
    escola = "Central"

    def __init__(self, nome):
        self.nome = nome
        self.alunos = []

a = Turma("A")
b = Turma("B")
c = b
c.alunos.append("Lia")
c.nome = "C"
b.escola = "Norte"
print(a.alunos, b.alunos)
print(b.nome, a.escola, c.escola)
```

:::solucao
```texto
[] ['Lia']
C Central Norte
```

- Cada turma cria a própria lista no `__init__`. A de `a` continua vazia.
- `c` e `b` são o mesmo objeto. A aluna e o nome novo aparecem nos dois.
- `b.escola = "Norte"` cria um atributo no objeto e não altera a classe.
:::
:::

:::exercicio basico 2. Lanterna
Crie `Lanterna(bateria=100)`, com `ligar()`, `desligar()` e `passar_tempo(minutos)`. Ligada, gasta 2% por minuto. Sem bateria, apaga sozinha e não liga.

:::solucao
```python
class Lanterna:
    """Lanterna que gasta bateria apenas enquanto está ligada."""

    CONSUMO_POR_MINUTO = 2

    def __init__(self, bateria: int = 100) -> None:
        self._bateria = max(0, min(100, bateria))
        self._ligada = False

    @property
    def bateria(self) -> int:
        return self._bateria

    @property
    def ligada(self) -> bool:
        return self._ligada

    def ligar(self) -> None:
        self._ligada = self._bateria > 0

    def desligar(self) -> None:
        self._ligada = False

    def passar_tempo(self, minutos: int) -> None:
        if self._ligada:
            self._bateria = max(0, self._bateria - minutos * self.CONSUMO_POR_MINUTO)
            self._ligada = self._bateria > 0


lanterna = Lanterna(30)
lanterna.passar_tempo(60)
print(lanterna.bateria, lanterna.ligada)
lanterna.ligar()
lanterna.passar_tempo(10)
print(lanterna.bateria, lanterna.ligada)
lanterna.passar_tempo(10)
lanterna.ligar()
print(lanterna.bateria, lanterna.ligada)
```

```saida
30 False
10 True
0 False
```

As properties permitem consultar o estado sem permitir alterá-lo.
:::
:::

:::exercicio basico 3. Ficha de filme
Crie a dataclass `Filme`, com título, ano e duração em minutos. Acrescente a property `duracao_formatada` (`2h05`) e o construtor alternativo `Filme.de_texto("Central do Brasil; 1998; 113")`.

:::solucao
```python
from dataclasses import dataclass
from typing import Self


@dataclass
class Filme:
    titulo: str
    ano: int
    minutos: int

    @classmethod
    def de_texto(cls, texto: str) -> Self:
        titulo, ano, minutos = texto.split(";")
        return cls(titulo.strip(), int(ano), int(minutos))

    @property
    def duracao_formatada(self) -> str:
        horas, minutos = divmod(self.minutos, 60)
        return f"{horas}h{minutos:02d}"


filme = Filme.de_texto("Central do Brasil; 1998; 113")
print(filme)
print(filme.duracao_formatada, Filme("Exemplo", 2020, 125).duracao_formatada)
```

```saida
Filme(titulo='Central do Brasil', ano=1998, minutos=113)
1h53 2h05
```

`int(" 1998")` funciona porque a conversão ignora espaços nas pontas.
:::
:::

:::exercicio basico 4. Escolha a ferramenta
Função, dicionário, dataclass, classe comum ou classe abstrata?

1. Converter milhas em quilômetros.
2. Coordenadas de um ponto em um mapa.
3. Quantas vezes cada palavra aparece em um texto.
4. Um semáforo, que só pode mudar na ordem verde, amarelo, vermelho.
5. Base para os exportadores CSV, HTML e texto, que compartilham o tratamento dos dados.
6. Um elevador com chamadas, andar atual e estado das portas.

:::solucao
1. **Função**: não há estado.
2. **Dataclass imutável**: é um valor.
3. **Dicionário**: as chaves variam com os dados.
4. **Classe comum**: há um estado com regra de mudança.
5. **Classe abstrata**: há código comum e uma lacuna a preencher.
6. **Classe comum**: há estado, regras e operações.
:::
:::

:::exercicio basico 5. Conserte a classe
Há cinco defeitos. Encontre-os antes de executar.

```python
class Conta:
    movimentos = []

    def _init_(self, titular, saldo=0):
        self.titular = titular
        saldo = saldo

    def depositar(valor):
        self.saldo += valor
        self.movimentos.append(valor)

    def __str__(self):
        print(f"{self.titular}: {self.saldo}")
```

:::solucao
1. `_init_` tem um sublinhado de cada lado. O Python não o reconhece, e a criação falha com argumentos.
2. `saldo = saldo` não guarda nada no objeto. Falta `self.`.
3. `depositar` não declara `self`.
4. `movimentos` é uma lista da classe, dividida por todas as contas.
5. `__str__` usa `print` em vez de `return`.

```python
class Conta:
    def __init__(self, titular: str, saldo: float = 0) -> None:
        self.titular = titular
        self.saldo = saldo
        self.movimentos: list[float] = []

    def depositar(self, valor: float) -> None:
        self.saldo += valor
        self.movimentos.append(valor)

    def __str__(self) -> str:
        return f"{self.titular}: {self.saldo}"


ana, rui = Conta("Ana"), Conta("Rui", 50)
ana.depositar(10)
print(ana, "|", rui, "|", rui.movimentos)
```

```saida
Ana: 10 | Rui: 50 | []
```
:::
:::

:::exercicio basico 6. Custo, margem e preço
Crie `Produto(custo, margem)`, com a margem em porcentagem. `preco` é calculado. Ao **atribuir** um preço, a margem é recalculada. Um preço abaixo do custo deve ser recusado.

:::solucao
```python
class Produto:
    def __init__(self, custo: float, margem: float) -> None:
        self.custo = custo
        self.margem = margem

    @property
    def preco(self) -> float:
        return self.custo * (1 + self.margem / 100)

    @preco.setter
    def preco(self, valor: float) -> None:
        if valor < self.custo:
            raise ValueError("O preço não pode ficar abaixo do custo.")
        self.margem = (valor / self.custo - 1) * 100


caneca = Produto(custo=20, margem=50)
print(caneca.preco)
caneca.preco = 25
print(caneca.margem)
caneca.custo = 40
print(caneca.preco)
try:
    caneca.preco = 39
except ValueError as erro:
    print(erro)
```

```saida
30.0
25.0
50.0
O preço não pode ficar abaixo do custo.
```

O preço nunca é guardado. Por isso, uma mudança no custo se reflete nele na mesma hora.
:::
:::

## Intermediário {#intermediario}

:::exercicio intermediario 7. Lista de reprodução
Crie `ListaDeReproducao(nome)`, que aceite `adicionar(musica)`, `len(lista)`, `for musica in lista` e `"X" in lista`. `atual` informa a música corrente, ou `None`. `avancar()` passa à próxima e volta ao início depois da última.

:::solucao
```python
class ListaDeReproducao:
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self._musicas: list[str] = []
        self._posicao = 0

    def adicionar(self, musica: str) -> None:
        self._musicas.append(musica)

    @property
    def atual(self) -> str | None:
        return self._musicas[self._posicao] if self._musicas else None

    def avancar(self) -> None:
        if self._musicas:
            self._posicao = (self._posicao + 1) % len(self._musicas)

    def __len__(self) -> int:
        return len(self._musicas)

    def __iter__(self):
        return iter(self._musicas)


lista = ListaDeReproducao("Estudo")
lista.avancar()
print(lista.atual, len(lista))
for musica in ("Prelúdio", "Noturno", "Valsa"):
    lista.adicionar(musica)
for _ in range(4):
    print(lista.atual, end=" ")
    lista.avancar()
print("Valsa" in lista, "Samba" in lista)
```

```saida
None 0
Prelúdio Noturno Valsa Prelúdio True False
```

O resto da divisão faz a volta ao início. `in` funciona sem `__contains__`, por meio de `__iter__`.
:::
:::

:::exercicio intermediario 8. Assinatura com estados
Uma assinatura começa **ativa**. Pode ser pausada, retomada e cancelada. Uma assinatura cancelada não muda mais. Só uma pausada pode ser retomada. Implemente sem uma sequência de `if` para cada método.

:::solucao
As transições permitidas são **dados** e cabem em um dicionário:

```python
class Assinatura:
    """Assinatura cuja situação só muda pelas transições previstas."""

    _TRANSICOES = {
        "ativa": {"pausar": "pausada", "cancelar": "cancelada"},
        "pausada": {"retomar": "ativa", "cancelar": "cancelada"},
        "cancelada": {},
    }

    def __init__(self) -> None:
        self._situacao = "ativa"

    @property
    def situacao(self) -> str:
        return self._situacao

    def pausar(self) -> None:
        self._mudar("pausar")

    def retomar(self) -> None:
        self._mudar("retomar")

    def cancelar(self) -> None:
        self._mudar("cancelar")

    def _mudar(self, acao: str) -> None:
        permitidas = self._TRANSICOES[self._situacao]
        if acao not in permitidas:
            raise ValueError(f"Não é possível {acao}: a assinatura está {self._situacao}.")
        self._situacao = permitidas[acao]


assinatura = Assinatura()
for acao in ("retomar", "pausar", "retomar", "cancelar", "pausar"):
    try:
        getattr(assinatura, acao)()
        print(acao, "->", assinatura.situacao)
    except ValueError as erro:
        print(erro)
```

```saida
Não é possível retomar: a assinatura está ativa.
pausar -> pausada
retomar -> ativa
cancelar -> cancelada
Não é possível pausar: a assinatura está cancelada.
```

A tabela mostra todas as regras de uma vez. `getattr(objeto, "nome")` obtém um atributo a partir do nome em texto, e aqui serve só para testar em sequência. Esse modelo é conhecido como máquina de estados.
:::
:::

:::exercicio intermediario 9. Vetor
Crie `Vetor(x, y)` imutável, com `+`, `-`, multiplicação por um número (`v * 3`), igualdade e `abs(v)`, que devolve o comprimento. O operador `*` chama `__mul__`, e `abs`, `__abs__`.

:::solucao
```python
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Vetor:
    x: float
    y: float

    def __add__(self, outro: "Vetor") -> "Vetor":
        if not isinstance(outro, Vetor):
            return NotImplemented
        return Vetor(self.x + outro.x, self.y + outro.y)

    def __mul__(self, numero: float) -> "Vetor":
        if not isinstance(numero, (int, float)):
            return NotImplemented
        return Vetor(self.x * numero, self.y * numero)

    def __sub__(self, outro: "Vetor") -> "Vetor":
        if not isinstance(outro, Vetor):
            return NotImplemented
        return self + outro * -1

    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)


a, b = Vetor(3, 4), Vetor(1, 1)
print(a + b, a - b)
print(b * 3 == Vetor(3, 3), abs(a))
```

```saida
Vetor(x=4, y=5) Vetor(x=2, y=3)
True 5.0
```

A subtração foi escrita com as duas outras operações. `3 * v`, com o número à esquerda, exigiria também `__rmul__`.
:::
:::

:::exercicio intermediario 10. Tarefa que se repete
`Tarefa(titulo, dia)` tem `concluir()`, que a marca como concluída. `TarefaRecorrente(titulo, dia, intervalo)`, ao ser concluída, passa para o próximo dia e continua pendente. Uma função `concluir_do_dia(tarefas, dia)` deve servir às duas, sem perguntar o tipo.

:::solucao
```python
class Tarefa:
    def __init__(self, titulo: str, dia: int) -> None:
        self.titulo = titulo
        self.dia = dia
        self.concluida = False

    def concluir(self) -> None:
        self.concluida = True

    def __repr__(self) -> str:
        situacao = "feita" if self.concluida else f"dia {self.dia}"
        return f"<{self.titulo}: {situacao}>"


class TarefaRecorrente(Tarefa):
    def __init__(self, titulo: str, dia: int, intervalo: int) -> None:
        super().__init__(titulo, dia)
        self.intervalo = intervalo

    def concluir(self) -> None:
        self.dia += self.intervalo


def concluir_do_dia(tarefas: list[Tarefa], dia: int) -> None:
    for tarefa in tarefas:
        if not tarefa.concluida and tarefa.dia == dia:
            tarefa.concluir()


tarefas = [Tarefa("Pagar luz", 5), TarefaRecorrente("Regar plantas", 5, 3), Tarefa("Dentista", 9)]
concluir_do_dia(tarefas, 5)
print(tarefas)
concluir_do_dia(tarefas, 8)
print(tarefas)
```

```saida
[<Pagar luz: feita>, <Regar plantas: dia 8>, <Dentista: dia 9>]
[<Pagar luz: feita>, <Regar plantas: dia 11>, <Dentista: dia 9>]
```

Há uma sutileza: quem ler `concluir()` em `Tarefa` pode esperar que `concluida` fique verdadeira depois, e a subclasse não cumpre isso. Vale documentar o contrato como "resolve a ocorrência atual". É o tipo de decisão que o [princípio de Liskov](20-solid.html#l) ajuda a enxergar.
:::
:::

:::exercicio intermediario 11. Desfazer e refazer
Crie `Editor`, com `escrever(texto)`, `desfazer()` e `refazer()`. Escrever algo novo depois de desfazer elimina o que poderia ser refeito. Desfazer sem nada a desfazer não tem efeito.

:::solucao
```python
class Editor:
    """Texto com histórico de alterações."""

    def __init__(self) -> None:
        self._texto = ""
        self._anteriores: list[str] = []
        self._desfeitos: list[str] = []

    @property
    def texto(self) -> str:
        return self._texto

    def escrever(self, texto: str) -> None:
        self._anteriores.append(self._texto)
        self._desfeitos.clear()
        self._texto += texto

    def desfazer(self) -> None:
        if self._anteriores:
            self._desfeitos.append(self._texto)
            self._texto = self._anteriores.pop()

    def refazer(self) -> None:
        if self._desfeitos:
            self._anteriores.append(self._texto)
            self._texto = self._desfeitos.pop()


editor = Editor()
editor.escrever("Olá")
editor.escrever(", mundo")
editor.desfazer()
print(editor.texto)
editor.refazer()
print(editor.texto)
editor.desfazer()
editor.escrever(", Ana")
editor.refazer()
print(editor.texto)
```

```saida
Olá
Olá, mundo
Olá, Ana
```

As duas listas funcionam como [pilhas](/modulos/03-estruturas-de-dados/02-listas.html): o último a entrar é o primeiro a sair. Quem usa o editor não sabe que elas existem.
:::
:::

:::exercicio intermediario 12. Uma pilha que não é uma lista
A classe permite `pilha.insert(0, "x")` e `pilha[2] = "y"`, que não fazem sentido em uma pilha. Reescreva com composição, com `empilhar`, `desempilhar`, `topo` e `len`.

```python
class Pilha(list):
    def empilhar(self, item):
        self.append(item)
```

:::solucao
```python
class Pilha:
    """O último item a entrar é o primeiro a sair."""

    def __init__(self) -> None:
        self._itens: list = []

    def empilhar(self, item) -> None:
        self._itens.append(item)

    def desempilhar(self):
        if not self._itens:
            raise ValueError("A pilha está vazia.")
        return self._itens.pop()

    @property
    def topo(self):
        return self._itens[-1] if self._itens else None

    def __len__(self) -> int:
        return len(self._itens)


pratos = Pilha()
for prato in ("raso", "fundo"):
    pratos.empilhar(prato)
print(pratos.topo, pratos.desempilhar(), pratos.topo, len(pratos))
print(hasattr(pratos, "insert"))
```

```saida
fundo fundo raso 1
False
```

`hasattr(pratos, "insert")` pergunta se o objeto tem um método `insert`. Não tem, e é o que se queria: uma pilha **usa** uma lista, mas não **é** uma lista, porque não aceita tudo que uma lista aceita.
:::
:::

## Desafiador {#desafiador}

:::exercicio desafiador 13. Mochila
Uma mochila suporta até 10 kg. Cada `Item` tem nome e peso. A mochila aceita `mochila + item`, que devolve uma **nova** mochila, `"corda" in mochila` e `len(mochila)`. Um item que excede o limite é recusado. Escreva também `mais_leves(itens)`, que devolve uma mochila com a maior quantidade possível de itens.

:::solucao
```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    nome: str
    peso: float


@dataclass(frozen=True)
class Mochila:
    itens: tuple[Item, ...] = ()
    capacidade: float = 10

    def __post_init__(self) -> None:
        if self.peso > self.capacidade:
            raise ValueError(f"{self.peso} kg excedem o limite de {self.capacidade} kg.")

    @property
    def peso(self) -> float:
        return sum(item.peso for item in self.itens)

    def __add__(self, item: Item) -> "Mochila":
        if not isinstance(item, Item):
            return NotImplemented
        return Mochila(self.itens + (item,), self.capacidade)

    def __contains__(self, nome: str) -> bool:
        return any(item.nome == nome for item in self.itens)

    def __len__(self) -> int:
        return len(self.itens)


def mais_leves(itens: list[Item]) -> Mochila:
    """Devolve uma mochila com a maior quantidade possível de itens."""
    mochila = Mochila()
    for item in sorted(itens, key=lambda item: item.peso):
        try:
            mochila = mochila + item
        except ValueError:
            break
    return mochila


vazia = Mochila()
com_corda = vazia + Item("corda", 3)
print(len(vazia), len(com_corda), "corda" in com_corda)
try:
    com_corda + Item("barraca", 8)
except ValueError as erro:
    print(erro)
equipamento = [Item("barraca", 8), Item("água", 2), Item("corda", 3), Item("fogareiro", 4)]
print([item.nome for item in mais_leves(equipamento).itens])
```

```saida
0 1 True
11 kg excedem o limite de 10 kg.
['água', 'corda', 'fogareiro']
```

Por ser imutável, a mochila só precisa ser validada na criação. Começar pelos mais leves garante a maior **quantidade**. Se cada item tivesse um valor e o objetivo fosse o maior valor total, a solução seria bem mais difícil: é o clássico *problema da mochila*.
:::
:::

:::exercicio desafiador 14. Expressões matemáticas
Represente `(2 + 3) * 4` com objetos: `Numero(valor)`, `Soma(a, b)` e `Produto(a, b)`. Todos têm `calcular()` e uma exibição em texto. As partes podem ser outras expressões, em qualquer profundidade.

:::solucao
```python
from abc import ABC, abstractmethod
from dataclasses import dataclass


class Expressao(ABC):
    @abstractmethod
    def calcular(self) -> float: ...

    def __add__(self, outra: "Expressao") -> "Expressao":
        return Soma(self, outra)

    def __mul__(self, outra: "Expressao") -> "Expressao":
        return Produto(self, outra)


@dataclass(frozen=True)
class Numero(Expressao):
    valor: float

    def calcular(self) -> float:
        return self.valor

    def __str__(self) -> str:
        return str(self.valor)


@dataclass(frozen=True)
class Soma(Expressao):
    a: Expressao
    b: Expressao

    def calcular(self) -> float:
        return self.a.calcular() + self.b.calcular()

    def __str__(self) -> str:
        return f"({self.a} + {self.b})"


@dataclass(frozen=True)
class Produto(Expressao):
    a: Expressao
    b: Expressao

    def calcular(self) -> float:
        return self.a.calcular() * self.b.calcular()

    def __str__(self) -> str:
        return f"{self.a} * {self.b}"


conta = Produto(Soma(Numero(2), Numero(3)), Numero(4))
print(conta, "=", conta.calcular())
outra = (Numero(1) + Numero(2)) * (Numero(3) + Numero(4))
print(outra, "=", outra.calcular())
```

```saida
(2 + 3) * 4 = 20
(1 + 2) * (3 + 4) = 21
```

`calcular` é recursivo, mas a recursão está distribuída: cada objeto pergunta às suas partes, e `Numero` é o caso base. Acrescentar `Divisao` não altera nenhuma classe existente. Os operadores definidos na superclasse são um bônus que torna a construção legível.
:::
:::

:::exercicio desafiador 15. Quem quiser saber, que se inscreva
Um `Sensor` mede temperaturas. Vários interessados querem ser avisados a cada medida: um guarda o histórico, outro alerta acima de um limite. O sensor não pode conhecer as classes deles. Deve ser possível cancelar a inscrição.

:::solucao
```python
from collections.abc import Callable

Ouvinte = Callable[[float], None]


class Sensor:
    """Avisa todos os inscritos a cada nova medida."""

    def __init__(self) -> None:
        self._ouvintes: list[Ouvinte] = []

    def inscrever(self, ouvinte: Ouvinte) -> None:
        if ouvinte not in self._ouvintes:
            self._ouvintes.append(ouvinte)

    def cancelar(self, ouvinte: Ouvinte) -> None:
        if ouvinte in self._ouvintes:
            self._ouvintes.remove(ouvinte)

    def medir(self, temperatura: float) -> None:
        for ouvinte in list(self._ouvintes):
            ouvinte(temperatura)


class Alarme:
    def __init__(self, limite: float) -> None:
        self.limite = limite

    def verificar(self, temperatura: float) -> None:
        if temperatura > self.limite:
            print(f"ALERTA: {temperatura} °C")


historico: list[float] = []
alarme = Alarme(limite=30)
sensor = Sensor()
sensor.inscrever(historico.append)
sensor.inscrever(alarme.verificar)
sensor.medir(25)
sensor.medir(34)
sensor.cancelar(alarme.verificar)
sensor.medir(40)
print(historico)
```

```saida
ALERTA: 34 °C
[25, 34, 40]
```

O sensor recebe **funções**. Um método ligado a um objeto, como `alarme.verificar`, também serve, e até `historico.append`. O laço percorre uma cópia porque um ouvinte pode cancelar a própria inscrição durante o aviso. O padrão é conhecido como *Observer*.
:::
:::

:::exercicio desafiador 16. Máquina de venda
Modele uma máquina com produtos (nome, preço em centavos e quantidade). A pessoa insere moedas, escolhe um produto e recebe o troco. Se cancelar, recebe tudo de volta. A quantidade só diminui se a venda ocorrer.

:::solucao
```python
from dataclasses import dataclass


@dataclass
class Compartimento:
    produto: str
    preco: int
    quantidade: int


class MaquinaDeVenda:
    """Valores em centavos."""

    MOEDAS = (5, 10, 25, 50, 100)

    def __init__(self, compartimentos: dict[str, Compartimento]) -> None:
        self._compartimentos = compartimentos
        self._credito = 0
        self._vendido = 0

    @property
    def credito(self) -> int:
        return self._credito

    @property
    def vendido(self) -> int:
        return self._vendido

    def inserir(self, moeda: int) -> None:
        if moeda not in self.MOEDAS:
            raise ValueError("Moeda recusada.")
        self._credito += moeda

    def cancelar(self) -> int:
        """Devolve todo o crédito."""
        devolvido, self._credito = self._credito, 0
        return devolvido

    def comprar(self, codigo: str) -> tuple[str, int]:
        """Entrega o produto e devolve (nome, troco)."""
        compartimento = self._compartimentos.get(codigo)
        if compartimento is None:
            raise ValueError("Código inexistente.")
        if compartimento.quantidade == 0:
            raise ValueError(f"{compartimento.produto} esgotado.")
        if self._credito < compartimento.preco:
            falta = compartimento.preco - self._credito
            raise ValueError(f"Faltam {falta} centavos.")
        compartimento.quantidade -= 1
        self._credito -= compartimento.preco
        self._vendido += compartimento.preco
        return compartimento.produto, self.cancelar()


maquina = MaquinaDeVenda({"A1": Compartimento("Água", 250, 1), "B1": Compartimento("Suco", 400, 5)})
for moeda in (100, 100, 100):
    maquina.inserir(moeda)
for codigo in ("B1", "A1", "A1"):
    try:
        print(maquina.comprar(codigo))
    except ValueError as erro:
        print(erro)
maquina.inserir(50)
print(maquina.cancelar(), maquina.credito, maquina.vendido)
```

```saida
Faltam 100 centavos.
('Água', 50)
Água esgotado.
50 0 250
```

Em `comprar`, **todas** as verificações vêm antes da primeira alteração. Se algo falhar, nada mudou. É a regra mais importante para métodos que alteram mais de um valor. Devolver o troco é o mesmo que cancelar o crédito restante, e o método é reaproveitado.
:::
:::

:::exercicio desafiador 17. Reorganize o programa
O código controla senhas de atendimento com variáveis globais. Reescreva com classes. Deve ser possível ter duas filas independentes e testar sem ler a tela.

```python
senhas = []
prioritarias = []
numero = 0
atendidos = 0

def nova(prioritaria):
    global numero
    numero += 1
    if prioritaria:
        prioritarias.append("P" + str(numero))
        print("Senha P" + str(numero))
    else:
        senhas.append("N" + str(numero))
        print("Senha N" + str(numero))

def chamar():
    global atendidos
    if len(prioritarias) > 0:
        print("Chamando", prioritarias.pop(0))
        atendidos += 1
    elif len(senhas) > 0:
        print("Chamando", senhas.pop(0))
        atendidos += 1
    else:
        print("Ninguém na fila")
```

:::solucao
```python
from collections import deque


class FilaDeAtendimento:
    """Distribui senhas e chama primeiro as prioritárias."""

    def __init__(self) -> None:
        self._prioritarias: deque[str] = deque()
        self._comuns: deque[str] = deque()
        self._emitidas = 0

    def emitir(self, *, prioritaria: bool = False) -> str:
        self._emitidas += 1
        fila, letra = (self._prioritarias, "P") if prioritaria else (self._comuns, "N")
        senha = f"{letra}{self._emitidas}"
        fila.append(senha)
        return senha

    def chamar(self) -> str | None:
        """Devolve a próxima senha, ou None se não houver ninguém."""
        for fila in (self._prioritarias, self._comuns):
            if fila:
                return fila.popleft()
        return None

    def __len__(self) -> int:
        return len(self._prioritarias) + len(self._comuns)

    @property
    def atendidas(self) -> int:
        return self._emitidas - len(self)


caixa, gerencia = FilaDeAtendimento(), FilaDeAtendimento()
print(caixa.emitir(), caixa.emitir(prioritaria=True), caixa.emitir(), gerencia.emitir())
print(caixa.chamar(), caixa.chamar(), len(caixa), caixa.atendidas)
print(caixa.chamar(), caixa.chamar(), len(gerencia))
```

```saida
N1 P2 N3 N1
P2 N1 1 2
N3 None 1
```

- As quatro variáveis globais viraram estado de cada objeto. Uma segunda fila não exige nada a mais.
- Os métodos **devolvem** o resultado, e quem os chama decide se exibe na tela ou em um painel.
- `atendidas` é calculada: toda senha emitida ou está na fila ou foi atendida.
- `deque`, citada no [módulo 3](/modulos/03-estruturas-de-dados/17-qual-estrutura.html), funciona como uma lista com o método `popleft()`, que retira o primeiro item sem deslocar os demais. Com listas comuns e `pop(0)`, o resultado seria o mesmo.
:::
:::

:::exercicio desafiador 18. Encontre os defeitos
O código executa sem erros e está errado em cinco pontos. Encontre-os, explique as consequências e corrija.

```python
class Evento:
    participantes = []

    def __init__(self, nome, vagas):
        self.nome = nome
        self.vagas = vagas

    def inscrever(self, pessoa):
        self.participantes.append(pessoa)
        if len(self.participantes) > self.vagas:
            raise ValueError("Lotado.")

    def listar(self):
        return self.participantes

    def __eq__(self, outro):
        return self.nome == outro.nome

class EventoPago(Evento):
    def __init__(self, nome, vagas, preco):
        self.nome = nome
        self.preco = preco

    def arrecadado(self):
        return self.vagas * self.preco
```

:::solucao
1. `participantes` pertence à classe. Todos os eventos dividem os mesmos inscritos.
2. `inscrever` acrescenta **antes** de verificar. A pessoa recusada fica inscrita.
3. `listar` entrega a lista interna, que pode ser alterada por fora.
4. `EventoPago.__init__` não chama `super().__init__`, e o objeto fica sem `vagas`. O erro aparece longe, ao inscrever.
5. `arrecadado` multiplica pelas vagas, e não pelos inscritos.

Além disso, `__eq__` falha com objetos de outro tipo e, por não haver `__hash__`, impede o uso em conjuntos. Dois eventos com o mesmo nome não são necessariamente o mesmo evento. O melhor é não o definir.

```python
class Evento:
    """Evento cujo número de inscritos nunca passa das vagas."""

    def __init__(self, nome: str, vagas: int) -> None:
        self.nome = nome
        self.vagas = vagas
        self._participantes: list[str] = []

    @property
    def participantes(self) -> tuple[str, ...]:
        return tuple(self._participantes)

    def inscrever(self, pessoa: str) -> None:
        if len(self._participantes) >= self.vagas:
            raise ValueError("Lotado.")
        self._participantes.append(pessoa)


class EventoPago(Evento):
    def __init__(self, nome: str, vagas: int, preco: float) -> None:
        super().__init__(nome, vagas)
        self.preco = preco

    @property
    def arrecadado(self) -> float:
        return len(self.participantes) * self.preco


curso, palestra = EventoPago("Curso", 2, 80), Evento("Palestra", 1)
for pessoa in ("Ana", "Rui", "Bia"):
    try:
        curso.inscrever(pessoa)
    except ValueError as erro:
        print(pessoa, erro)
print(curso.participantes, curso.arrecadado, palestra.participantes)
```

```saida
Bia Lotado.
('Ana', 'Rui') 160 ()
```
:::
:::

## O que você já deve saber {#autoavaliacao}

- Escrever uma classe com `__init__`, métodos e um `__repr__`, sem consultar.
- Explicar o que é `self` e por que ele aparece em todo método.
- Dizer quais são as invariantes de uma classe e onde cada uma é garantida.
- Decidir entre atributo, property e método.
- Escolher entre herança e composição e justificar a escolha.
- Criar uma dataclass e saber quando ela deve ser imutável.
- Ler um diagrama de classes simples.

Se a escolha entre herança e composição ainda parecer arbitrária, releia os capítulos [10](10-heranca.html) e [15](15-composicao.html), que se completam, e depois o [estudo de caso](21-estudo-de-caso.html). O projeto a seguir usa tudo isso.

## Conteúdos relacionados {#relacionados}

- [Projeto 3: Controle de estoque](23-projeto-estoque.html), o próximo passo
- [Trilha de estudos](/trilha.html#etapa-4)
- [Exercícios do módulo 4](/modulos/04-funcoes/14-exercicios.html), para revisar as funções

=== modulos/05-poo/23-projeto-estoque.html | Projeto 3: Controle de estoque | Produtos, categorias e movimentações como classes que se ajudam, com um estoque que nunca fica negativo e um histórico que sempre confere.
## Objetivo {#objetivo}

Construir um controle de estoque em que os **objetos garantem as regras**. Não deve existir, em nenhum lugar do programa, um caminho que deixe a quantidade negativa ou que a altere sem registro no histórico.

No [projeto anterior](/modulos/04-funcoes/15-projeto-cadastro.html), quase toda função recebia o cadastro como parâmetro. Aqui, os dados e as operações que cuidam deles ficam juntos, e cada classe responde por uma parte do problema.

**Você vai praticar:** [encapsulamento](07-encapsulamento.html), [properties](08-properties.html), [herança](10-heranca.html), [polimorfismo](12-polimorfismo.html), [métodos de classe](13-classmethod-e-staticmethod.html), [classes abstratas](14-classes-abstratas.html), [composição](15-composicao.html), [métodos especiais](17-len-eq-lt.html) e [dataclasses](18-dataclasses.html).

## Requisitos {#requisitos}

1. Cada produto tem código, nome, categoria, preço e estoque mínimo. Não há dois produtos com o mesmo código, sem diferenciar maiúsculas.
2. A quantidade só muda por **entradas** e **saídas**, cada uma com quantidade e motivo.
3. A quantidade **nunca fica negativa**. Uma saída maior que o estoque é recusada por inteiro.
4. O histórico mostra todas as movimentações e o saldo depois de cada uma. Movimentações registradas não podem ser alteradas.
5. O programa avisa quando um produto fica abaixo do mínimo e lista tudo que precisa ser reposto.
6. O resumo mostra o valor armazenado, por categoria e no total, sem erros de arredondamento.
7. Apenas uma classe usa `input` e `print`.

Datas nas movimentações e gravação em arquivo ficam para o [módulo 6](/modulos/06-strings-datas-arquivos/12-serializacao.html#exemplo-pratico).

### Exemplo de uso {#exemplo-de-uso}

```texto
=== CONTROLE DE ESTOQUE ===

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 1
Código: caf01
Nome: Café
Categoria: bebidas
Preço: doze
  Digite um valor como 12,50.
Preço: 12,50
Estoque mínimo: 5
Café (CAF01) cadastrado com estoque zero.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 2
Código: caf01
Quantidade de Café: 20
Motivo: compra
Entrada registrada. Café (CAF01) tem 20.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 3
Código: caf01
Quantidade de Café: 17
Motivo: venda
Saída registrada. Café (CAF01) tem 3.
ATENÇÃO: abaixo do mínimo, que é 5.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 3
Código: caf01
Quantidade de Café: 4
Motivo: venda
Estoque insuficiente. Café (CAF01) tem 3.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 0
Até logo!
```

## Planejamento {#planejamento}

### Que classes existem {#classes}

Aplicando o roteiro do [estudo de caso](21-estudo-de-caso.html#roteiro):

| Candidato | Decisão | Responsabilidade |
|---|---|---|
| Produto | Classe | Conhece os próprios dados e o próprio histórico, e recusa saídas impossíveis |
| Categoria | Dataclass imutável | É um valor: duas categorias com o mesmo nome são a mesma |
| Movimentação | Classe abstrata, com `Entrada` e `Saida` | Registra um fato que não muda mais |
| Estoque | Classe | Reúne os produtos e garante códigos únicos |
| Menu | Classe `Terminal` | Conversa com a pessoa |
| Preço | Inteiro, em centavos | Evita os erros de `float` |
| Quantidade | **Não é guardada** | É calculada a partir do histórico |

### A decisão mais importante {#decisao}

A solução imediata seria ter um atributo `quantidade` e uma lista `historico`, e atualizar os dois a cada movimentação. Funciona, até que algum método atualize um e esqueça o outro. A partir daí, o sistema tem duas versões da verdade e nenhuma forma de saber qual é a correta.

Neste projeto, só o **histórico** é guardado. A quantidade é a soma dos efeitos dele:

| Movimentação | Efeito | Soma |
|---|---|---|
| Entrada de 20 | +20 | 20 |
| Saída de 17 | -17 | 3 |
| Entrada de 10 | +10 | 13 |

Os dois não podem discordar, porque só existe um. Somar o histórico a cada consulta custa um pouco mais. Com centenas de movimentações, isso não é perceptível. Com milhões, seria preciso guardar saldos intermediários, como fazem os bancos.

### Como as classes se relacionam {#diagrama}

<figure class="diagrama"><svg viewBox="0 0 700 410" role="img" aria-label="Terminal usa Estoque. Estoque é composto de Produtos. Produto tem uma Categoria e é composto de Movimentações. Entrada e Saida herdam de Movimentacao">
<rect class="d-caixa" x="10" y="20" width="130" height="66" rx="4"/><text class="meio forte" x="75" y="41">Terminal</text><path class="d-linha" d="M10 51H140"/><text class="mono peq" x="20" y="71">+ executar()</text>
<path class="d-seta" d="M140 53H197"/><text class="meio peq" x="168" y="44">usa um</text>
<rect class="d-azul" x="200" y="20" width="190" height="128" rx="4"/><text class="meio forte" x="295" y="41">Estoque</text><path class="d-linha" d="M200 51H390"/><text class="mono peq" x="210" y="71">+ valor_total</text><path class="d-linha" d="M200 81H390"/><text class="mono peq" x="210" y="101">+ cadastrar(produto)</text><text class="mono peq" x="210" y="119">+ buscar(codigo)</text><text class="mono peq" x="210" y="137">+ para_repor()</text>
<path class="d-cheio" d="M390 53L403 44L416 53L403 62Z"/><path class="d-linha" d="M416 53H470"/><text class="meio peq" x="440" y="36">vários</text>
<rect class="d-azul" x="470" y="20" width="220" height="128" rx="4"/><text class="meio forte" x="580" y="41">Produto</text><path class="d-linha" d="M470 51H690"/><text class="mono peq" x="480" y="71">+ codigo, preco, minimo</text><text class="mono peq" x="480" y="89">+ quantidade, valor</text><text class="mono peq" x="480" y="107">+ historico</text><path class="d-linha" d="M470 116H690"/><text class="mono peq" x="480" y="137">+ registrar(movimentacao)</text>
<path class="d-linha" d="M470 130L390 232"/><text class="peq" x="350" y="190" style="text-anchor:end">cada produto tem uma</text>
<rect class="d-caixa" x="230" y="232" width="190" height="56" rx="4"/><text class="meio forte" x="325" y="253">Categoria</text><path class="d-linha" d="M230 262H420"/><text class="mono peq" x="240" y="280">+ nome</text>
<path class="d-cheio" d="M580 148L589 161L580 174L571 161Z"/><path class="d-linha" d="M580 174V210"/><text class="peq" x="598" y="196">várias</text>
<rect class="d-aqui" x="470" y="210" width="220" height="92" rx="4"/><text class="meio forte" x="580" y="231">Movimentacao</text><text class="meio peq" x="580" y="247">classe abstrata</text><path class="d-linha" d="M470 255H690"/><text class="mono peq" x="480" y="274">+ quantidade, motivo</text><text class="mono peq" x="480" y="292">+ efeito</text>
<path class="d-vazio" d="M580 302L590 320H570Z"/><path class="d-linha" d="M580 320V336M497 352V336H632V352"/>
<rect class="d-caixa" x="440" y="352" width="115" height="44" rx="4"/><text class="meio forte" x="497" y="371">Entrada</text><text class="meio mono peq" x="497" y="387">+quantidade</text>
<rect class="d-caixa" x="575" y="352" width="115" height="44" rx="4"/><text class="meio forte" x="632" y="371">Saida</text><text class="meio mono peq" x="632" y="387">-quantidade</text>
<path class="d-cheio" d="M20 352L33 343L46 352L33 361Z"/><text class="peq" x="56" y="356">composição: a parte só existe no todo</text><path class="d-vazio" d="M33 372L43 390H23Z"/><text class="peq" x="56" y="386">herança: é um</text>
</svg><figcaption>Só Movimentacao tem subclasses. As demais relações são de composição, associação e uso.</figcaption></figure>

Por que a herança é adequada em `Movimentacao`? Toda entrada **é uma** movimentação, ambas têm os mesmos dados e a mesma validação, e só diferem no efeito. O produto trabalha com qualquer movimentação sem perguntar o tipo.

## Construção em etapas {#etapas}

Escreva de dentro para fora: primeiro os valores, depois quem os reúne e, por último, o terminal. Cada etapa acrescenta código ao fim do mesmo arquivo, `estoque.py`.

As conferências ficam em `conferencia.py`, na mesma pasta, como no [projeto 2](/modulos/04-funcoes/15-projeto-cadastro.html#etapas). Ao terminar uma etapa, acrescente a conferência dela ao final desse arquivo e execute `python conferencia.py`. Se nada aparecer, tudo passou: [grave a versão com Git](/modulos/04-funcoes/15-projeto-cadastro.html#git) e siga.

As regras usam `raise ValueError(...)`. Para conferir uma recusa com `assert`, é útil uma pequena função que executa uma ação e informa se ela foi recusada. O arquivo começa assim:

```python arquivo="conferencia.py" pular="1"
from estoque import *


def recusa(acao) -> bool:
    """Executa a ação e informa se ela foi recusada com ValueError."""
    try:
        acao()
    except ValueError:
        return True
    return False
```

A ação é enviada como função, e por isso as conferências a envolvem em uma lambda: `recusa(lambda: Entrada(0, "nada"))`. Sem ela, o erro aconteceria antes de `recusa` começar.

Tente cada etapa antes de abrir qualquer bloco. Se travar, abra primeiro a dica. As anotações mais longas, como `Callable`, `Self` e `type[Movimentacao]`, são opcionais e podem ser acrescentadas no fim.

### Etapa 1: textos, dinheiro e categoria {#etapa-1}

Escreva `limpar` e `limpar_codigo`, para textos, `para_inteiro` e `para_centavos`, que convertem o que a pessoa digita, e `em_reais`, que faz o caminho inverso. Crie a dataclass imutável `Categoria`, com o construtor alternativo `de_texto`, que padroniza o nome.

:::solucao Travou? Uma dica por parte
- `limpar`: a mesma ideia de `limpar_nome`, do projeto 2, com um `raise ValueError` quando o resultado é vazio. `limpar_codigo` chama `limpar` e põe em maiúsculas.
- `para_inteiro`: `isdecimal` recusa sinal, vírgula e letras. Limite também a quantidade de dígitos.
- `para_centavos`: troque a vírgula por ponto e use `partition(".")`. Complete os centavos com zeros à direita, usando `ljust(2, "0")`. Recuse o que não for dígito e o que tiver mais de duas casas. Só então converta as duas partes para `int`.
- `em_reais`: `divmod(centavos, 100)` devolve os reais e o resto de uma vez.
- `Categoria`: uma dataclass com `frozen=True` e um campo, `nome`. A recusa do nome vazio vai em `__post_init__`, e `de_texto` é um `@classmethod`.
:::

:::solucao Ver uma solução para a etapa 1
```python arquivo="estoque.py" pular="1"
"""Controle de estoque em memória, usado pelo terminal. Os preços são em centavos."""

from abc import ABC, abstractmethod
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import Any, Self

MAXIMO_DE_DIGITOS = 9


# ---------- Textos e números ----------

def limpar(texto: str) -> str:
    """Remove espaços extras e recusa um texto vazio."""
    limpo = " ".join(texto.split())
    if not limpo:
        raise ValueError("Este campo não pode ficar em branco.")
    return limpo


def limpar_codigo(texto: str) -> str:
    """Padroniza um código de produto em maiúsculas."""
    return limpar(texto).upper()


def para_inteiro(texto: str) -> int:
    """Converte '12' em 12. Recusa sinais, letras e números enormes."""
    texto = texto.strip()
    if not texto.isdecimal() or len(texto) > MAXIMO_DE_DIGITOS:
        raise ValueError("Digite um número inteiro, sem sinal.")
    return int(texto)


def para_centavos(texto: str) -> int:
    """Converte '12,50', '12.5' ou '12' em centavos."""
    reais, _, centavos = texto.strip().replace(",", ".").partition(".")
    centavos = centavos.ljust(2, "0")
    if not (reais.isdecimal() and centavos.isdecimal()) or len(centavos) > 2 or len(reais) > MAXIMO_DE_DIGITOS:
        raise ValueError("Digite um valor como 12,50.")
    return int(reais) * 100 + int(centavos)


def em_reais(centavos: int) -> str:
    """Converte 1250 em 'R$ 12,50'."""
    reais, resto = divmod(centavos, 100)
    return f"R$ {reais},{resto:02d}"


# ---------- Categorias e movimentações ----------

@dataclass(frozen=True)
class Categoria:
    """Grupo de produtos. Duas categorias com o mesmo nome são iguais."""

    nome: str

    def __post_init__(self) -> None:
        if not self.nome.strip():
            raise ValueError("Informe a categoria.")

    @classmethod
    def de_texto(cls, texto: str) -> Self:
        """Cria a categoria a partir do que foi digitado, já padronizada."""
        return cls(" ".join(texto.split()).capitalize())
```
:::

```python arquivo="conferencia.py" pular="1"
assert limpar("  café   torrado ") == "café torrado"
assert para_centavos("12,50") == para_centavos("12.5") == 1250
assert para_centavos("7") == 700 and em_reais(705) == "R$ 7,05"
for texto in ("", "abc", "-1", "1,234", "1.234,50"):
    assert recusa(lambda: para_centavos(texto)), texto
assert Categoria.de_texto("  BEBIDAS ") == Categoria("Bebidas")
assert recusa(lambda: Categoria.de_texto("   "))
```

`para_centavos` nunca passa por `float`. Separa o texto na vírgula, completa os centavos com zeros e trabalha só com inteiros. O valor `1.234,50` é recusado, e não interpretado errado: na dúvida sobre dinheiro, peça de novo.

### Etapa 2: as movimentações {#etapa-2}

Crie a classe abstrata `Movimentacao`, também uma dataclass imutável, com quantidade e motivo. A quantidade deve ser positiva. A property abstrata `efeito` diz quanto ela soma ao estoque. `Entrada` e `Saida` a implementam.

:::solucao Travou? Uma dica por parte
- `Movimentacao` herda de `ABC` e também é uma dataclass com `frozen=True`, com os campos `quantidade` e `motivo`.
- `efeito` leva os dois decoradores, nesta ordem: `@property` e, abaixo, `@abstractmethod`.
- `Entrada` e `Saida` só precisam definir `efeito`. Uma devolve a quantidade, e a outra, a quantidade com sinal trocado.
:::

:::solucao Ver uma solução para a etapa 2
```python arquivo="estoque.py" pular="1"
@dataclass(frozen=True)
class Movimentacao(ABC):
    """Mudança na quantidade de um produto. É um fato: depois de criada, não muda."""

    ROTULO = "Movimentação"

    quantidade: int
    motivo: str

    def __post_init__(self) -> None:
        if self.quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

    @property
    @abstractmethod
    def efeito(self) -> int:
        """Quanto a movimentação soma ao estoque. Negativo, se ela retira."""


class Entrada(Movimentacao):
    """Compra, devolução de cliente ou qualquer acréscimo."""

    ROTULO = "Entrada"

    @property
    def efeito(self) -> int:
        return self.quantidade


class Saida(Movimentacao):
    """Venda, perda ou qualquer retirada."""

    ROTULO = "Saída"

    @property
    def efeito(self) -> int:
        return -self.quantidade
```
:::

```python arquivo="conferencia.py" pular="1"
assert Entrada(5, "compra").efeito == 5
assert Saida(5, "venda").efeito == -5
assert recusa(lambda: Entrada(0, "nada")) and recusa(lambda: Saida(-3, "truque"))
assert Entrada(5, "compra") != Saida(5, "compra")
```

- As subclasses não repetem `@dataclass`, porque não acrescentam campos. Herdam o construtor, a validação e a imutabilidade.
- `ROTULO` não tem anotação de tipo e, por isso, não vira campo da dataclass. É um [atributo de classe](06-atributos-de-classe.html) comum.
- Sem a validação, `Saida(-3, ...)` teria efeito +3: uma saída que **aumenta** o estoque.

### Etapa 3: o produto {#etapa-3}

`Produto` guarda o histórico e calcula `quantidade`, `valor` e `precisa_repor`. O código é somente para leitura. Preço e mínimo não podem ser negativos. `registrar` é o **único** caminho para mudar a quantidade.

:::solucao Travou? Uma dica por parte
- Comece pelo `__init__` e por `registrar`. Execute. Acrescente as properties uma por vez.
- `quantidade` não é guardada: é a soma do `efeito` de cada movimentação do histórico.
- `registrar`: calcule como a quantidade **ficaria**. Se for negativa, recuse. Só depois use `append`.
- `preco` e `minimo` precisam de um setter que recuse valores negativos. No `__init__`, escreva `self.preco = preco`, sem sublinhado, para que o setter também valha na criação.
- `historico` deve devolver uma cópia. Uma tupla impede alterações.
:::

:::solucao Ver uma solução para a etapa 3
```python arquivo="estoque.py" pular="1"
# ---------- Produto ----------

class Produto:
    """Item do estoque, cuja quantidade nunca é negativa e vem sempre do histórico."""

    def __init__(self, codigo: str, nome: str, categoria: Categoria, preco: int, minimo: int = 0) -> None:
        self._codigo = limpar_codigo(codigo)
        self.nome = limpar(nome)
        self.categoria = categoria
        self.preco = preco
        self.minimo = minimo
        self._historico: list[Movimentacao] = []

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def preco(self) -> int:
        """Preço de uma unidade, em centavos."""
        return self._preco

    @preco.setter
    def preco(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("O preço não pode ser negativo.")
        self._preco = valor

    @property
    def minimo(self) -> int:
        """Quantidade abaixo da qual é preciso repor."""
        return self._minimo

    @minimo.setter
    def minimo(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("O estoque mínimo não pode ser negativo.")
        self._minimo = valor

    @property
    def historico(self) -> tuple[Movimentacao, ...]:
        return tuple(self._historico)

    @property
    def quantidade(self) -> int:
        return sum(movimentacao.efeito for movimentacao in self._historico)

    @property
    def valor(self) -> int:
        """Valor de todas as unidades, em centavos."""
        return self.quantidade * self.preco

    @property
    def precisa_repor(self) -> bool:
        return self.quantidade < self.minimo

    def registrar(self, movimentacao: Movimentacao) -> None:
        """Acrescenta a movimentação ao histórico, se houver estoque para ela."""
        if self.quantidade + movimentacao.efeito < 0:
            raise ValueError(f"Estoque insuficiente. {self} tem {self.quantidade}.")
        self._historico.append(movimentacao)

    def __str__(self) -> str:
        return f"{self.nome} ({self.codigo})"

    def __repr__(self) -> str:
        return f"<Produto {self.codigo}: {self.quantidade} de {self.nome!r}>"
```
:::

```python arquivo="conferencia.py" pular="1"
cafe = Produto("caf01", "Café", Categoria("Bebidas"), preco=1250, minimo=5)
cafe.registrar(Entrada(20, "compra"))
cafe.registrar(Saida(17, "venda"))
assert (cafe.codigo, cafe.quantidade, cafe.valor, cafe.precisa_repor) == ("CAF01", 3, 3750, True)
assert recusa(lambda: cafe.registrar(Saida(4, "venda")))
assert cafe.quantidade == 3 and len(cafe.historico) == 2
```

A última linha é a mais importante: depois de uma recusa, **nada** pode ter mudado.

### Etapa 4: o estoque {#etapa-4}

`Estoque` reúne os produtos em um dicionário, com o código como chave. Ele cadastra, busca, calcula totais e pode ser percorrido com `for`, em ordem alfabética.

:::solucao Travou? Uma dica por parte
- `codigo_livre`: padronize o código e recuse se ele já for uma chave do dicionário. `cadastrar` usa essa função e guarda o produto.
- `buscar`: padronize e recuse se **não** for uma chave.
- `__iter__`: devolva `iter(...)` sobre a lista ordenada dos produtos. A partir daí, os outros métodos podem usar `for produto in self`.
- `valor_por_categoria`: é o acumulador com `get`, do capítulo de dicionários, com a categoria como chave.
:::

:::solucao Ver uma solução para a etapa 4
```python arquivo="estoque.py" pular="1"
# ---------- Estoque ----------

class Estoque:
    """Reúne os produtos, sem códigos repetidos."""

    def __init__(self) -> None:
        self._produtos: dict[str, Produto] = {}

    def codigo_livre(self, texto: str) -> str:
        """Devolve o código padronizado e recusa se já estiver em uso."""
        codigo = limpar_codigo(texto)
        if codigo in self._produtos:
            raise ValueError(f"Código em uso por {self._produtos[codigo].nome}.")
        return codigo

    def cadastrar(self, produto: Produto) -> None:
        self._produtos[self.codigo_livre(produto.codigo)] = produto

    def buscar(self, codigo: str) -> Produto:
        codigo = limpar_codigo(codigo)
        if codigo not in self._produtos:
            raise ValueError(f"Não há produto com o código {codigo}.")
        return self._produtos[codigo]

    def __len__(self) -> int:
        return len(self._produtos)

    def __iter__(self) -> Iterator[Produto]:
        """Percorre os produtos em ordem alfabética."""
        return iter(sorted(self._produtos.values(), key=lambda produto: produto.nome.lower()))

    @property
    def valor_total(self) -> int:
        return sum(produto.valor for produto in self)

    def para_repor(self) -> list[Produto]:
        return [produto for produto in self if produto.precisa_repor]

    def valor_por_categoria(self) -> dict[Categoria, int]:
        valores: dict[Categoria, int] = {}
        for produto in self:
            valores[produto.categoria] = valores.get(produto.categoria, 0) + produto.valor
        return valores
```
:::

```python arquivo="conferencia.py" pular="1"
estoque = Estoque()
estoque.cadastrar(cafe)
estoque.cadastrar(Produto("CHA01", "chá", Categoria("Bebidas"), preco=800))
estoque.buscar("cha01").registrar(Entrada(10, "compra"))
assert recusa(lambda: estoque.cadastrar(Produto("Caf01", "Outro", Categoria("X"), 1)))
assert recusa(lambda: estoque.buscar("nada"))
assert [produto.nome for produto in estoque] == ["Café", "chá"]
assert estoque.valor_total == 3750 + 8000
assert estoque.valor_por_categoria() == {Categoria("Bebidas"): 11750}
assert estoque.para_repor() == [cafe]
```

`Categoria` é usada como **chave de dicionário**. Isso só é possível por ser uma dataclass com `frozen=True`, que gera o hash a partir do nome.

### Etapa 5: as ações do terminal {#etapa-5}

`Terminal` recebe o estoque no construtor e tem um método interno para cada opção do menu. `_perguntar` repete a pergunta até que a conversão aceite a resposta. Ainda não há laço principal.

:::solucao Travou? Uma dica por parte
- `_perguntar`: um laço infinito com `try`. Se a conversão funcionar, `return`. Se gerar `ValueError`, mostre a mensagem e repita.
- Escreva primeiro `_listar` e `_cadastrar`, e teste com `Terminal(Estoque())._cadastrar()` em um arquivo à parte.
- `_movimentar` serve para entrada e saída. Receba a classe como parâmetro, `tipo`, e crie o objeto com `tipo(quantidade, motivo)`.
- `_mostrar_historico`: comece com saldo zero e some o efeito de cada movimentação ao percorrer.
:::

:::solucao Ver uma solução para a etapa 5
```python arquivo="estoque.py" pular="1"
# ---------- Terminal ----------

class Terminal:
    """Opera um estoque pelo teclado. É a única parte que usa input e print."""

    def __init__(self, estoque: Estoque) -> None:
        self._estoque = estoque

    @staticmethod
    def _perguntar(rotulo: str, converter: Callable[[str], Any]) -> Any:
        """Repete a pergunta até a conversão aceitar a resposta."""
        while True:
            try:
                return converter(input(rotulo))
            except ValueError as erro:
                print(f"  {erro}")

    def _cadastrar(self) -> None:
        produto = Produto(
            codigo=self._perguntar("Código: ", self._estoque.codigo_livre),
            nome=self._perguntar("Nome: ", limpar),
            categoria=self._perguntar("Categoria: ", Categoria.de_texto),
            preco=self._perguntar("Preço: ", para_centavos),
            minimo=self._perguntar("Estoque mínimo: ", para_inteiro),
        )
        self._estoque.cadastrar(produto)
        print(f"{produto} cadastrado com estoque zero.")

    def _movimentar(self, tipo: type[Movimentacao]) -> None:
        produto = self._estoque.buscar(input("Código: "))
        quantidade = self._perguntar(f"Quantidade de {produto.nome}: ", para_inteiro)
        produto.registrar(tipo(quantidade, self._perguntar("Motivo: ", limpar)))
        print(f"{tipo.ROTULO} registrada. {produto} tem {produto.quantidade}.")
        if produto.precisa_repor:
            print(f"ATENÇÃO: abaixo do mínimo, que é {produto.minimo}.")

    def _listar(self) -> None:
        if len(self._estoque) == 0:
            print("Nenhum produto cadastrado.")
        for produto in self._estoque:
            aviso = "  repor" if produto.precisa_repor else ""
            print(
                f"  {produto.codigo:<6} {produto.nome:<16} {produto.categoria.nome:<12}"
                f"{produto.quantidade:>5} x {em_reais(produto.preco):<10}{aviso}".rstrip()
            )

    def _mostrar_historico(self) -> None:
        produto = self._estoque.buscar(input("Código: "))
        print(f"Histórico de {produto}")
        saldo = 0
        for movimentacao in produto.historico:
            saldo += movimentacao.efeito
            print(f"  {movimentacao.ROTULO:<8}{movimentacao.efeito:>+5}  saldo {saldo:<5} {movimentacao.motivo}")
        if not produto.historico:
            print("  Nenhuma movimentação.")

    def _resumir(self) -> None:
        for categoria, valor in self._estoque.valor_por_categoria().items():
            print(f"  {categoria.nome:<12} {em_reais(valor)}")
        print(f"Valor total: {em_reais(self._estoque.valor_total)}")
        for produto in self._estoque.para_repor():
            print(f"Repor {produto}: tem {produto.quantidade}, mínimo {produto.minimo}.")
```
:::

- `_movimentar` recebe uma **classe** como argumento, `Entrada` ou `Saida`, e cria o objeto com `tipo(quantidade, motivo)`. Classes também são valores, como as funções. A anotação é `type[Movimentacao]`.
- `_perguntar` recebe a conversão. O método `self._estoque.codigo_livre` converte **e** confere se o código está disponível, usando a mesma regra que `cadastrar` usa.

### Etapa 6: o menu e o laço {#etapa-6}

Acrescente a `Terminal` o método `executar`, que mostra o menu e chama a ação escolhida, e a função `main`.

:::solucao Travou? Uma dica por parte
- A estrutura é a do menu do projeto 2: um dicionário que leva a tecla ao título e à ação.
- As ações são métodos, como `self._listar`, sem parênteses. Para enviar um argumento, use uma lambda.
- Coloque **um** `try` em volta da chamada da ação. Ele vale para todas as regras.
:::

:::solucao Ver uma solução para a etapa 6
```python arquivo="estoque.py" pular="1"
    def executar(self) -> None:
        opcoes: dict[str, tuple[str, Callable[[], None]]] = {
            "1": ("Cadastrar", self._cadastrar),
            "2": ("Entrada", lambda: self._movimentar(Entrada)),
            "3": ("Saída", lambda: self._movimentar(Saida)),
            "4": ("Listar", self._listar),
            "5": ("Histórico", self._mostrar_historico),
            "6": ("Resumo", self._resumir),
        }
        menu = "  ".join(f"{tecla} {titulo}" for tecla, (titulo, _) in opcoes.items())
        print("=== CONTROLE DE ESTOQUE ===")
        while True:
            print(f"\n{menu}  0 Sair")
            opcao = input("Opção: ").strip()
            if opcao == "0":
                break
            if opcao not in opcoes:
                print("Opção inexistente.")
                continue
            _, acao = opcoes[opcao]
            try:
                acao()
            except ValueError as erro:
                print(erro)
        print("Até logo!")


# ---------- Programa principal ----------

def main() -> None:
    Terminal(Estoque()).executar()


if __name__ == "__main__":
    main()
```
:::

Um único `try` protege todas as ações. Qualquer regra violada, em qualquer classe, interrompe a ação, mostra a explicação e devolve a pessoa ao menu.

## Solução completa {#solucao}

:::solucao Ver o programa completo
```python arquivo="estoque.py" entrada="1|caf01|Café|bebidas|doze|12,50|5|1|CAF01|cha01|Chá|bebidas|8|2|2|caf01|20|compra|2|cha01|10|compra|3|caf01|17|venda|3|caf01|4|venda|4|5|caf01|6|9|0"
"""Controle de estoque em memória, usado pelo terminal. Os preços são em centavos."""

from abc import ABC, abstractmethod
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import Any, Self

MAXIMO_DE_DIGITOS = 9


# ---------- Textos e números ----------

def limpar(texto: str) -> str:
    """Remove espaços extras e recusa um texto vazio."""
    limpo = " ".join(texto.split())
    if not limpo:
        raise ValueError("Este campo não pode ficar em branco.")
    return limpo


def limpar_codigo(texto: str) -> str:
    """Padroniza um código de produto em maiúsculas."""
    return limpar(texto).upper()


def para_inteiro(texto: str) -> int:
    """Converte '12' em 12. Recusa sinais, letras e números enormes."""
    texto = texto.strip()
    if not texto.isdecimal() or len(texto) > MAXIMO_DE_DIGITOS:
        raise ValueError("Digite um número inteiro, sem sinal.")
    return int(texto)


def para_centavos(texto: str) -> int:
    """Converte '12,50', '12.5' ou '12' em centavos."""
    reais, _, centavos = texto.strip().replace(",", ".").partition(".")
    centavos = centavos.ljust(2, "0")
    if not (reais.isdecimal() and centavos.isdecimal()) or len(centavos) > 2 or len(reais) > MAXIMO_DE_DIGITOS:
        raise ValueError("Digite um valor como 12,50.")
    return int(reais) * 100 + int(centavos)


def em_reais(centavos: int) -> str:
    """Converte 1250 em 'R$ 12,50'."""
    reais, resto = divmod(centavos, 100)
    return f"R$ {reais},{resto:02d}"


# ---------- Categorias e movimentações ----------

@dataclass(frozen=True)
class Categoria:
    """Grupo de produtos. Duas categorias com o mesmo nome são iguais."""

    nome: str

    def __post_init__(self) -> None:
        if not self.nome.strip():
            raise ValueError("Informe a categoria.")

    @classmethod
    def de_texto(cls, texto: str) -> Self:
        """Cria a categoria a partir do que foi digitado, já padronizada."""
        return cls(" ".join(texto.split()).capitalize())


@dataclass(frozen=True)
class Movimentacao(ABC):
    """Mudança na quantidade de um produto. É um fato: depois de criada, não muda."""

    ROTULO = "Movimentação"

    quantidade: int
    motivo: str

    def __post_init__(self) -> None:
        if self.quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

    @property
    @abstractmethod
    def efeito(self) -> int:
        """Quanto a movimentação soma ao estoque. Negativo, se ela retira."""


class Entrada(Movimentacao):
    """Compra, devolução de cliente ou qualquer acréscimo."""

    ROTULO = "Entrada"

    @property
    def efeito(self) -> int:
        return self.quantidade


class Saida(Movimentacao):
    """Venda, perda ou qualquer retirada."""

    ROTULO = "Saída"

    @property
    def efeito(self) -> int:
        return -self.quantidade


# ---------- Produto ----------

class Produto:
    """Item do estoque, cuja quantidade nunca é negativa e vem sempre do histórico."""

    def __init__(self, codigo: str, nome: str, categoria: Categoria, preco: int, minimo: int = 0) -> None:
        self._codigo = limpar_codigo(codigo)
        self.nome = limpar(nome)
        self.categoria = categoria
        self.preco = preco
        self.minimo = minimo
        self._historico: list[Movimentacao] = []

    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def preco(self) -> int:
        """Preço de uma unidade, em centavos."""
        return self._preco

    @preco.setter
    def preco(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("O preço não pode ser negativo.")
        self._preco = valor

    @property
    def minimo(self) -> int:
        """Quantidade abaixo da qual é preciso repor."""
        return self._minimo

    @minimo.setter
    def minimo(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("O estoque mínimo não pode ser negativo.")
        self._minimo = valor

    @property
    def historico(self) -> tuple[Movimentacao, ...]:
        return tuple(self._historico)

    @property
    def quantidade(self) -> int:
        return sum(movimentacao.efeito for movimentacao in self._historico)

    @property
    def valor(self) -> int:
        """Valor de todas as unidades, em centavos."""
        return self.quantidade * self.preco

    @property
    def precisa_repor(self) -> bool:
        return self.quantidade < self.minimo

    def registrar(self, movimentacao: Movimentacao) -> None:
        """Acrescenta a movimentação ao histórico, se houver estoque para ela."""
        if self.quantidade + movimentacao.efeito < 0:
            raise ValueError(f"Estoque insuficiente. {self} tem {self.quantidade}.")
        self._historico.append(movimentacao)

    def __str__(self) -> str:
        return f"{self.nome} ({self.codigo})"

    def __repr__(self) -> str:
        return f"<Produto {self.codigo}: {self.quantidade} de {self.nome!r}>"


# ---------- Estoque ----------

class Estoque:
    """Reúne os produtos, sem códigos repetidos."""

    def __init__(self) -> None:
        self._produtos: dict[str, Produto] = {}

    def codigo_livre(self, texto: str) -> str:
        """Devolve o código padronizado e recusa se já estiver em uso."""
        codigo = limpar_codigo(texto)
        if codigo in self._produtos:
            raise ValueError(f"Código em uso por {self._produtos[codigo].nome}.")
        return codigo

    def cadastrar(self, produto: Produto) -> None:
        self._produtos[self.codigo_livre(produto.codigo)] = produto

    def buscar(self, codigo: str) -> Produto:
        codigo = limpar_codigo(codigo)
        if codigo not in self._produtos:
            raise ValueError(f"Não há produto com o código {codigo}.")
        return self._produtos[codigo]

    def __len__(self) -> int:
        return len(self._produtos)

    def __iter__(self) -> Iterator[Produto]:
        """Percorre os produtos em ordem alfabética."""
        return iter(sorted(self._produtos.values(), key=lambda produto: produto.nome.lower()))

    @property
    def valor_total(self) -> int:
        return sum(produto.valor for produto in self)

    def para_repor(self) -> list[Produto]:
        return [produto for produto in self if produto.precisa_repor]

    def valor_por_categoria(self) -> dict[Categoria, int]:
        valores: dict[Categoria, int] = {}
        for produto in self:
            valores[produto.categoria] = valores.get(produto.categoria, 0) + produto.valor
        return valores


# ---------- Terminal ----------

class Terminal:
    """Opera um estoque pelo teclado. É a única parte que usa input e print."""

    def __init__(self, estoque: Estoque) -> None:
        self._estoque = estoque

    @staticmethod
    def _perguntar(rotulo: str, converter: Callable[[str], Any]) -> Any:
        """Repete a pergunta até a conversão aceitar a resposta."""
        while True:
            try:
                return converter(input(rotulo))
            except ValueError as erro:
                print(f"  {erro}")

    def _cadastrar(self) -> None:
        produto = Produto(
            codigo=self._perguntar("Código: ", self._estoque.codigo_livre),
            nome=self._perguntar("Nome: ", limpar),
            categoria=self._perguntar("Categoria: ", Categoria.de_texto),
            preco=self._perguntar("Preço: ", para_centavos),
            minimo=self._perguntar("Estoque mínimo: ", para_inteiro),
        )
        self._estoque.cadastrar(produto)
        print(f"{produto} cadastrado com estoque zero.")

    def _movimentar(self, tipo: type[Movimentacao]) -> None:
        produto = self._estoque.buscar(input("Código: "))
        quantidade = self._perguntar(f"Quantidade de {produto.nome}: ", para_inteiro)
        produto.registrar(tipo(quantidade, self._perguntar("Motivo: ", limpar)))
        print(f"{tipo.ROTULO} registrada. {produto} tem {produto.quantidade}.")
        if produto.precisa_repor:
            print(f"ATENÇÃO: abaixo do mínimo, que é {produto.minimo}.")

    def _listar(self) -> None:
        if len(self._estoque) == 0:
            print("Nenhum produto cadastrado.")
        for produto in self._estoque:
            aviso = "  repor" if produto.precisa_repor else ""
            print(
                f"  {produto.codigo:<6} {produto.nome:<16} {produto.categoria.nome:<12}"
                f"{produto.quantidade:>5} x {em_reais(produto.preco):<10}{aviso}".rstrip()
            )

    def _mostrar_historico(self) -> None:
        produto = self._estoque.buscar(input("Código: "))
        print(f"Histórico de {produto}")
        saldo = 0
        for movimentacao in produto.historico:
            saldo += movimentacao.efeito
            print(f"  {movimentacao.ROTULO:<8}{movimentacao.efeito:>+5}  saldo {saldo:<5} {movimentacao.motivo}")
        if not produto.historico:
            print("  Nenhuma movimentação.")

    def _resumir(self) -> None:
        for categoria, valor in self._estoque.valor_por_categoria().items():
            print(f"  {categoria.nome:<12} {em_reais(valor)}")
        print(f"Valor total: {em_reais(self._estoque.valor_total)}")
        for produto in self._estoque.para_repor():
            print(f"Repor {produto}: tem {produto.quantidade}, mínimo {produto.minimo}.")

    def executar(self) -> None:
        opcoes: dict[str, tuple[str, Callable[[], None]]] = {
            "1": ("Cadastrar", self._cadastrar),
            "2": ("Entrada", lambda: self._movimentar(Entrada)),
            "3": ("Saída", lambda: self._movimentar(Saida)),
            "4": ("Listar", self._listar),
            "5": ("Histórico", self._mostrar_historico),
            "6": ("Resumo", self._resumir),
        }
        menu = "  ".join(f"{tecla} {titulo}" for tecla, (titulo, _) in opcoes.items())
        print("=== CONTROLE DE ESTOQUE ===")
        while True:
            print(f"\n{menu}  0 Sair")
            opcao = input("Opção: ").strip()
            if opcao == "0":
                break
            if opcao not in opcoes:
                print("Opção inexistente.")
                continue
            _, acao = opcoes[opcao]
            try:
                acao()
            except ValueError as erro:
                print(erro)
        print("Até logo!")


# ---------- Programa principal ----------

def main() -> None:
    Terminal(Estoque()).executar()


if __name__ == "__main__":
    main()
```

```saida
=== CONTROLE DE ESTOQUE ===

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 1
Código: caf01
Nome: Café
Categoria: bebidas
Preço: doze
  Digite um valor como 12,50.
Preço: 12,50
Estoque mínimo: 5
Café (CAF01) cadastrado com estoque zero.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 1
Código: CAF01
  Código em uso por Café.
Código: cha01
Nome: Chá
Categoria: bebidas
Preço: 8
Estoque mínimo: 2
Chá (CHA01) cadastrado com estoque zero.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 2
Código: caf01
Quantidade de Café: 20
Motivo: compra
Entrada registrada. Café (CAF01) tem 20.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 2
Código: cha01
Quantidade de Chá: 10
Motivo: compra
Entrada registrada. Chá (CHA01) tem 10.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 3
Código: caf01
Quantidade de Café: 17
Motivo: venda
Saída registrada. Café (CAF01) tem 3.
ATENÇÃO: abaixo do mínimo, que é 5.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 3
Código: caf01
Quantidade de Café: 4
Motivo: venda
Estoque insuficiente. Café (CAF01) tem 3.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 4
  CAF01  Café             Bebidas         3 x R$ 12,50    repor
  CHA01  Chá              Bebidas        10 x R$ 8,00

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 5
Código: caf01
Histórico de Café (CAF01)
  Entrada   +20  saldo 20    compra
  Saída     -17  saldo 3     venda

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 6
  Bebidas      R$ 117,50
Valor total: R$ 117,50
Repor Café (CAF01): tem 3, mínimo 5.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 9
Opção inexistente.

1 Cadastrar  2 Entrada  3 Saída  4 Listar  5 Histórico  6 Resumo  0 Sair
Opção: 0
Até logo!
```
:::

## Análise da solução {#analise}

- **Cada regra está onde estão os dados.** Quantidade positiva, em `Movimentacao`. Estoque não negativo, em `Produto`. Código único, em `Estoque`. Nenhuma está em `Terminal`.
- **A quantidade não pode ser atribuída.** `cafe.quantidade = 50` gera `AttributeError`, porque a property não tem setter. Para corrigir um erro de contagem, é preciso registrar uma movimentação, com motivo, e o histórico explica o que houve.
- **`historico` devolve uma tupla**, e as movimentações são imutáveis. Quem consulta não tem como alterar o passado.
- **O polimorfismo elimina decisões.** `registrar` soma `movimentacao.efeito` e não tem `if` para entrada ou saída.
- **As exceções simplificaram a comunicação.** No projeto 2, cada regra devolvia a descrição do problema, e era fácil esquecer de conferi-la. Um `raise` não pode ser ignorado por esquecimento: ou alguém o trata, ou o programa para.
- **`Terminal` recebe o estoque pronto.** Um teste pode criar um estoque já preenchido. Um site poderia usar as mesmas classes e descartar só o terminal.

## Testes {#testes}

Salve na mesma pasta e execute `python testes.py`:

```python arquivo="testes.py" pular="1"
from estoque import Categoria, Entrada, Estoque, Produto, Saida, em_reais, para_centavos, para_inteiro


def recusa(acao) -> bool:
    """Executa a ação e informa se ela foi recusada com ValueError."""
    try:
        acao()
    except ValueError:
        return True
    return False


bebidas = Categoria.de_texto(" bebidas")

# Dinheiro e números
for texto, esperado in {"0": 0, "0,05": 5, "12,5": 1250, "12.50": 1250, " 7 ": 700}.items():
    assert para_centavos(texto) == esperado, texto
for texto in ("", ",", ",50", "-1", "1e3", "1,999", "1.234,50", "nan"):
    assert recusa(lambda: para_centavos(texto)), texto
for texto in ("", "-1", "1,5", "dez", "9" * 10):
    assert recusa(lambda: para_inteiro(texto)), texto
assert em_reais(0) == "R$ 0,00" and em_reais(100_005) == "R$ 1000,05"

# Produto: dados inválidos
assert recusa(lambda: Produto("", "Café", bebidas, 100))
assert recusa(lambda: Produto("C1", "   ", bebidas, 100))
assert recusa(lambda: Produto("C1", "Café", bebidas, -1))
assert recusa(lambda: Produto("C1", "Café", bebidas, 100, minimo=-1))

# A quantidade nunca é negativa, e uma recusa não deixa rastro
cafe = Produto("c1", "Café", bebidas, 1250, minimo=5)
assert recusa(lambda: cafe.registrar(Saida(1, "venda")))
cafe.registrar(Entrada(10, "compra"))
assert recusa(lambda: cafe.registrar(Saida(11, "venda")))
cafe.registrar(Saida(10, "venda"))
assert cafe.quantidade == 0 and len(cafe.historico) == 2

# O alerta só vale abaixo do mínimo
cafe.registrar(Entrada(5, "compra"))
assert not cafe.precisa_repor
cafe.registrar(Saida(1, "venda"))
assert cafe.precisa_repor

# O estado não pode ser alterado por fora. setattr(cafe, "codigo", 99) equivale a cafe.codigo = 99
for nome in ("quantidade", "codigo", "historico", "valor"):
    try:
        setattr(cafe, nome, 99)
    except AttributeError:
        continue
    raise AssertionError(f"{nome} foi alterado")

# Estoque
estoque = Estoque()
estoque.cadastrar(cafe)
assert recusa(lambda: estoque.cadastrar(Produto(" C1 ", "Outro", bebidas, 1)))
assert estoque.buscar("c1") is cafe and len(estoque) == 1
assert estoque.valor_total == 4 * 1250

print("Todos os testes passaram.")
```

Confira à mão o que depende do terminal:

| Situação | Como testar | Resultado esperado |
|---|---|---|
| Código repetido | Cadastrar `caf01` duas vezes | A recusa aparece logo após o código |
| Preço inválido | `abc`, `-5`, `1,999` | Pede só o preço outra vez |
| Saída maior que o estoque | Retirar 10 quando há 3 | Mensagem, e o histórico não muda |
| Saída exata | Retirar 3 quando há 3 | Aceita, e a quantidade é 0 |
| Abaixo do mínimo | Ficar com menos que o mínimo | Aviso na hora e no resumo |
| Código inexistente | Movimentar `xyz` | Mensagem, e o menu volta |
| Estoque vazio | Listar antes de cadastrar | "Nenhum produto cadastrado." |

## Erros comuns neste projeto {#erros-comuns}

- **Guardar a quantidade e o histórico.** Mais cedo ou mais tarde, eles divergem.
- **Registrar antes de verificar.** Se `append` vem antes do `if`, a movimentação recusada fica no histórico.
- **Validar só no terminal.** As classes ficam desprotegidas, e um segundo programa que as use repetirá os defeitos.
- **Usar `float` para o preço.** Somas de muitos itens acumulam diferenças de centavos.
- **Fazer `Produto` herdar de `Categoria`.** Um produto não **é** uma categoria. Ele **tem** uma.
- **Testar `if self._estoque:` para saber se há um estoque.** Com `__len__`, um estoque vazio é falso.

## Desafios extras {#desafios}

:::exercicio basico Reajuste por categoria
Escreva a função `reajustar(estoque, categoria, percentual)`, que altera os preços dos produtos daquela categoria e devolve quantos foram alterados. Percentuais negativos são descontos. Os preços continuam em centavos inteiros.

:::solucao
```python arquivo="reajuste.py" pular="1"
from estoque import Categoria, Estoque, Produto, em_reais


def reajustar(estoque: Estoque, categoria: Categoria, percentual: float) -> int:
    """Reajusta os preços da categoria e devolve quantos produtos mudaram."""
    alterados = 0
    for produto in estoque:
        if produto.categoria == categoria:
            produto.preco = round(produto.preco * (1 + percentual / 100))
            alterados += 1
    return alterados


bebidas, limpeza = Categoria("Bebidas"), Categoria("Limpeza")
estoque = Estoque()
for codigo, nome, categoria, preco in [
    ("C1", "Café", bebidas, 1250),
    ("C2", "Chá", bebidas, 799),
    ("S1", "Sabão", limpeza, 350),
]:
    estoque.cadastrar(Produto(codigo, nome, categoria, preco))
print(reajustar(estoque, bebidas, 10))
print([em_reais(produto.preco) for produto in estoque])
```

```saida
2
['R$ 13,75', 'R$ 8,79', 'R$ 3,50']
```

`for produto in estoque` e `==` entre categorias funcionam graças às etapas 1 e 4. O setter de `preco` continua protegendo: um percentual de -200 seria recusado por ele.
:::
:::

:::exercicio intermediario Perdas e devoluções
A loja quer diferenciar **perdas** (validade vencida, quebra) das vendas e **devoluções** das compras, e saber quanto perdeu em dinheiro. Nenhuma classe existente pode ser alterada.

:::solucao
```python arquivo="perdas.py" pular="1"
from estoque import Categoria, Entrada, Estoque, Produto, Saida, em_reais


class Perda(Saida):
    """Saída sem venda: vencimento, quebra ou extravio."""

    ROTULO = "Perda"


class Devolucao(Entrada):
    """Produto que um cliente trouxe de volta."""

    ROTULO = "Devol."


def valor_perdido(estoque: Estoque) -> int:
    """Soma as perdas de todos os produtos, em centavos, pelo preço atual."""
    return sum(
        movimentacao.quantidade * produto.preco
        for produto in estoque
        for movimentacao in produto.historico
        if isinstance(movimentacao, Perda)
    )


cafe = Produto("C1", "Café", Categoria("Bebidas"), 1250)
for movimentacao in (Entrada(20, "compra"), Saida(5, "venda"), Devolucao(1, "troca"), Perda(2, "vencido")):
    cafe.registrar(movimentacao)
    print(f"{movimentacao.ROTULO:<8}{movimentacao.efeito:+}")
estoque = Estoque()
estoque.cadastrar(cafe)
print(cafe.quantidade, em_reais(valor_perdido(estoque)))
```

```saida
Entrada +20
Saída   -5
Devol.  +1
Perda   -2
14 R$ 25,00
```

Uma perda **é uma** saída: retira do estoque e obedece às mesmas regras. Basta uma subclasse com outro rótulo, e o terminal e o histórico já sabem exibi-la. Aqui `isinstance` é adequado, porque o relatório quer justamente **selecionar por tipo**, e não decidir como cada um se comporta.

Há um limite: o valor é calculado com o preço atual. Se os preços mudam, seria melhor a movimentação guardar o preço do momento.
:::
:::

:::exercicio desafiador Kits
Uma cesta de café da manhã é formada por 2 cafés e 1 chá. O kit não tem estoque próprio: a quantidade disponível depende dos componentes. Vender um kit dá saída em todos eles, ou em **nenhum**, se faltar algum.

:::solucao
```python arquivo="kits.py" pular="1"
from estoque import Categoria, Entrada, Produto, Saida


class Kit:
    """Produtos vendidos juntos. Não tem estoque próprio: depende dos componentes."""

    def __init__(self, nome: str, componentes: dict[Produto, int]) -> None:
        if not componentes or any(quantidade <= 0 for quantidade in componentes.values()):
            raise ValueError("Informe ao menos um componente, com quantidade positiva.")
        self.nome = nome
        self._componentes = dict(componentes)

    @property
    def disponivel(self) -> int:
        """Quantos kits podem ser montados agora."""
        return min(produto.quantidade // usada for produto, usada in self._componentes.items())

    def vender(self, quantidade: int = 1) -> None:
        """Dá saída em todos os componentes, ou em nenhum."""
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        if quantidade > self.disponivel:
            raise ValueError(f"Só é possível montar {self.disponivel} de {self.nome}.")
        for produto, usada in self._componentes.items():
            produto.registrar(Saida(usada * quantidade, f"kit {self.nome}"))


bebidas = Categoria("Bebidas")
cafe, cha = Produto("C1", "Café", bebidas, 1250), Produto("C2", "Chá", bebidas, 800)
cafe.registrar(Entrada(9, "compra"))
cha.registrar(Entrada(3, "compra"))
cesta = Kit("Cesta", {cafe: 2, cha: 1})
print(cesta.disponivel)
cesta.vender(2)
print(cesta.disponivel, cafe.quantidade, cha.quantidade)
try:
    cesta.vender(2)
except ValueError as erro:
    print(erro)
print(cafe.quantidade, cha.quantidade)
```

```saida
3
1 5 1
Só é possível montar 1 de Cesta.
5 1
```

- A verificação de `disponivel` acontece **antes** da primeira saída. Sem ela, faltaria chá depois de já ter retirado os cafés, e o estoque ficaria incoerente.
- `Produto` pode ser chave de dicionário porque não define `__eq__`: dois produtos só são iguais se forem o mesmo objeto, o que é correto para algo com identidade própria.
- `Kit` **não** herda de `Produto`. Ele não tem código, histórico nem entradas. É composição.
:::
:::

## Lista de conclusão {#conclusao}

- Todos os requisitos foram atendidos, e os testes passam.
- Não há como alterar a quantidade sem passar por `registrar`.
- Cada classe tem uma docstring que diz o que ela garante.
- `input` e `print` aparecem só em `Terminal`.
- Você sabe explicar por que `Saida` herda de `Movimentacao` e `Produto` não herda de `Categoria`.
- Uma recusa nunca deixa dados pela metade.

Concluído o projeto, avance na [trilha de estudos](/trilha.html#etapa-5). O [módulo 6](/modulos/06-strings-datas-arquivos/01-strings-avancadas.html) trata de textos, datas e arquivos, e permitirá guardar o estoque entre uma execução e outra.

## Conteúdos relacionados {#relacionados}

- [Estudo de caso: um pequeno sistema orientado a objetos](21-estudo-de-caso.html)
- [Todos os projetos](/projetos.html)
- [Projeto 2: Cadastro de usuários](/modulos/04-funcoes/15-projeto-cadastro.html), para comparar as duas organizações
- Documentação oficial: [classes](https://docs.python.org/pt-br/3/tutorial/classes.html) e [`dataclasses`](https://docs.python.org/pt-br/3/library/dataclasses.html)
