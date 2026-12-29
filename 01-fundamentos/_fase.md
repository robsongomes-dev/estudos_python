# Fase 01: Fundamentos

**Semanas:** 1 a 4
**Carga:** 8h por dia, de segunda a sexta (40h por semana)
**Status:** ⬜ não iniciada

---

## Objetivos da fase

Ao final das quatro semanas, você deve conseguir:

- Configurar um ambiente Python com ambiente virtual e ferramentas de qualidade (`ruff`)
- Usar os tipos de dados, estruturas de controle e laços com segurança
- Escrever funções reutilizáveis, com parâmetros flexíveis e sem efeitos colaterais desnecessários
- Modelar problemas com classes, herança e tratamento de exceções
- Organizar um projeto em módulos e pacotes, ler e gravar arquivos (texto, CSV e JSON)
- Versionar o código com Git e publicá-lo no GitHub

---

## Visão geral das semanas

| Semana | Tema | Entrega principal |
|--------|------|-------------------|
| [1](semana-01-sintaxe.md) | Ambiente e sintaxe básica | Jogo de adivinhação com `while` |
| [2](semana-02-estruturas.md) | Estruturas de dados e funções | Processador de contatos |
| [3](semana-03-poo-erros.md) | POO e tratamento de erros | Sistema de estoque com classes |
| [4](semana-04-modulos-git.md) | Módulos, arquivos e Git | Projeto versionado que lê e grava JSON |

---

## Plano detalhado

### Semana 1: Ambiente e sintaxe básica

| Dia | Foco | Entrega do dia |
|-----|------|----------------|
| Segunda | Ambiente (Python, venv, VS Code, ruff), `print` e `input` | Script que pergunta nome e idade |
| Terça | Tipos, operadores e conversão | Calculadora de IMC com validação |
| Quarta | Condicionais `if`/`elif`/`else` | Classificador de notas |
| Quinta | Laços `for` e `while`, `break` e `continue` | Jogo de adivinhação |
| Sexta | Revisão e rememoração | Refazer um programa sem consulta |

### Semana 2: Estruturas de dados e funções

| Dia | Foco | Entrega do dia |
|-----|------|----------------|
| Segunda | Listas: criação, índices, fatiamento, métodos (`append`, `pop`, `sort`) | Gerenciador de lista de tarefas no terminal |
| Terça | Tuplas, dicionários e conjuntos: quando usar cada um | Contador de palavras com dicionário |
| Quarta | Compreensões de lista, dicionário e conjunto | Filtro e transformação de uma lista de produtos |
| Quinta | Funções: parâmetros posicionais e nomeados, `*args`, `**kwargs`, escopo, `lambda` | Biblioteca de funções utilitárias com testes manuais |
| Sexta | Revisão e rememoração | Processador de contatos: busca, filtro e ordenação |

### Semana 3: Orientação a objetos e tratamento de erros

| Dia | Foco | Entrega do dia |
|-----|------|----------------|
| Segunda | Classes, atributos, métodos e `self` | Classe `Produto` com preço e quantidade |
| Terça | Herança, polimorfismo e `super()` | Hierarquia `Pessoa` → `Cliente` e `Funcionario` |
| Quarta | Métodos especiais (`__init__`, `__repr__`, `__eq__`) e dataclasses | Classe de produto com `dataclass` |
| Quinta | Exceções: `try`, `except`, `finally`, exceções próprias | Validação de entradas com exceções customizadas |
| Sexta | Revisão e rememoração | Sistema de estoque: adicionar, remover e listar, com erros tratados |

### Semana 4: Módulos, arquivos e Git

| Dia | Foco | Entrega do dia |
|-----|------|----------------|
| Segunda | Módulos, pacotes, `import` e `__init__.py` | Projeto organizado em pacotes |
| Terça | Leitura e escrita de arquivos, `with` e context managers | Programa que lê e grava um arquivo de texto |
| Quarta | CSV e JSON com os módulos `csv` e `json` | Conversor de CSV para JSON |
| Quinta | Git: `init`, `add`, `commit`, `branch`, `merge`, `push` | Repositório no GitHub com histórico |
| Sexta | Revisão geral da fase | Projeto da fase publicado e documentado |

---

## Critérios de conclusão da fase

A fase só é considerada concluída quando todos os itens abaixo forem atendidos:

- [ ] Todas as entregas das quatro semanas estão no repositório
- [ ] As perguntas de rememoração de cada semana foram respondidas sem consulta
- [ ] O projeto da semana 4 tem README com instruções de execução
- [ ] Há pelo menos 15 flashcards criados em `flashcards/`
- [ ] O código passa no `ruff check` sem erros

---

## Checkpoints

- **Fim da semana 1:** consegue criar e ativar um ambiente virtual e escrever um programa com laço e condicional sem consultar?
- **Fim da semana 2:** consegue escolher entre lista, tupla, dicionário e conjunto e justificar a escolha?
- **Fim da semana 3:** consegue modelar um problema com classes e tratar erros sem usar `except` genérico?
- **Fim da semana 4:** consegue organizar um projeto em módulos, ler e gravar JSON e publicar no GitHub?

Se algum checkpoint não for atingido, revise a semana correspondente antes de avançar. Não pule para a fase 02 com lacunas.

---

## Dicas específicas da fase

- **Escreva o código do zero.** Copiar exemplos atrapalha a rememoração.
- **Use `ruff` desde a semana 1.** Ele aponta erros de estilo e de lógica cedo.
- **Leia mensagens de erro inteiras.** Em Python, o traceback mostra exatamente a linha e o motivo.
- **Não tente decorar a sintaxe de tudo.** Foque em entender os conceitos e consultar a documentação quando precisar.

---

## Recursos

- [Tutorial oficial de Python (pt-BR)](https://docs.python.org/pt-br/3/tutorial/index.html)
- [Documentação de tipos embutidos](https://docs.python.org/pt-br/3/library/stdtypes.html)
- [Documentação de módulos e pacotes](https://docs.python.org/pt-br/3/tutorial/modules.html)
- [Documentação de classes](https://docs.python.org/pt-br/3/tutorial/classes.html)
- [Documentação de exceções](https://docs.python.org/pt-br/3/tutorial/errors.html)
- *Python Crash Course*, de Eric Matthes, para reforço dos primeiros capítulos
- *Automate the Boring Stuff with Python*, de Al Sweigart, para exemplos práticos com arquivos
