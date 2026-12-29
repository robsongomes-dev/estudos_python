# Semana 01: Ambiente e sintaxe básica

**Fase:** [01 Fundamentos](_fase.md)
**Período:** segunda a sexta (8h por dia)
**Status:** Iniciada

---

## Objetivo

Preparar o ambiente de desenvolvimento e escrever programas simples com variáveis, tipos, entrada e saída e controle de fluxo.

---

## Conceitos-chave

_Escreva com suas palavras depois de estudar cada item._

- Instalação do Python 3.12+ e verificação com `python3 --version`
- Ambientes virtuais: `python3 -m venv .venv` e ativação
- `pip` e instalação de pacotes dentro do ambiente virtual
- Tipos primitivos: `int`, `float`, `str`, `bool`, `None`
- Operadores aritméticos, de comparação e lógicos
- Entrada e saída com `input()` e `print()`, incluindo f-strings
- Estruturas condicionais: `if`, `elif`, `else`
- Laços: `for` com `range()` e `while`, além de `break` e `continue`
- Conversão de tipos e como ela pode falhar

---

## Plano por dia

| Dia     | Foco                                                     | Entrega do dia                                                             |
| ------- | -------------------------------------------------------- | -------------------------------------------------------------------------- |
| Segunda | Ambiente (Python, venv, VS Code, ruff) e `print`/`input` | Script que pergunta nome e idade e exibe uma mensagem                      |
| Terça   | Tipos, operadores e conversão                            | Calculadora de IMC com validação de entrada                                |
| Quarta  | Condicionais                                             | Programa que classifica notas em faixas (aprovado, recuperação, reprovado) |
| Quinta  | Laços `for` e `while`                                    | Jogo de adivinhação com número de tentativas                               |
| Sexta   | Revisão e fixação                                        | Refazer de cabeça um dos programas da semana, sem consulta                 |

---

## Perguntas de rememoração

_Responda sem consultar o material. Só depois confira._

1. Qual a diferença entre `int` e `float`, e o que acontece ao somar um `str` com um `int`?
2. Por que `5 / 2` retorna `2.5` e `5 // 2` retorna `2`?
3. Quando `elif` é executado e em que caso ele não é?
4. Qual a diferença entre `range(5)` e `range(1, 5)`?
5. O que `break` e `continue` fazem dentro de um laço?
6. Para que serve um ambiente virtual, e o que acontece se você não usar um?

---

## Exercícios

Pasta sugerida: `exercicios/semana-01/`

- [ ] Olá, mundo com nome do usuário (f-string)
- [ ] Conversor de temperatura (Celsius para Fahrenheit e vice-versa)
- [ ] Calculadora de IMC com tratamento de entrada inválida
- [ ] Classificador de notas com `if`/`elif`/`else`
- [ ] Tabuada de um número informado pelo usuário, usando `for`
- [ ] Jogo de adivinhação com `while`, limite de tentativas e dicas (maior ou menor)
- [ ] Verificador de número primo (usa laço e condicional)

---

## Entrega da semana

Repositório `estudos-python` com:

- Pasta `exercicios/semana-01/` contendo os exercícios acima
- Um ambiente virtual configurado e um `requirements.txt` vazio ou com `ruff`
- Esta página atualizada com as dúvidas e a revisão

**Critério de conclusão:** consegue explicar cada pergunta de rememoração sem consultar e fazer o jogo de adivinhação do zero em até 30 minutos.

---

## Dúvidas e revisão

- **Dúvidas abertas:**
- **Pontos que travaram:**
- **Revisar na semana 2:**
- **Flashcards criados:**

---

## Links

- [Documentação oficial: tipos embutidos](https://docs.python.org/pt-br/3/library/stdtypes.html)
- [Documentação oficial: controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- [Tutorial oficial de ambientes virtuais](https://docs.python.org/pt-br/3/library/venv.html)
