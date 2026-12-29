# 50 Exercícios de Programação em Python (Básico ao Intermediário)

Este material contém 50 desafios práticos organizados por nível de dificuldade para você treinar lógica de programação e recursos da linguagem Python. **Nenhum código pronto é fornecido** — o objetivo é que você desenvolva sua própria solução!

---

## Nível 1: Básico (Entrada, Saída, Variáveis e Operadores)

**Conceitos necessários:**

* Entrada e saída de dados no terminal
* Variáveis e atribuição de valores
* Tipos primitivos (inteiros, decimais e strings)
* Conversão de tipos (casting)
* Operadores aritméticos (soma, subtração, multiplicação, divisão, potenciação e resto)
* Formatação de strings

 1. **Boas-vindas personalizadas:** Crie um programa que peça o nome do usuário e exiba uma mensagem de saudação personalizada contendo esse nome.
 2. **Soma de dois números:** Solicite dois números inteiros ao usuário, calcule a soma entre eles e exiba o resultado formatado.
 3. **Antecessor e sucessor:** Leia um número inteiro e mostre na tela o seu antecessor e o seu sucessor.
 4. **Média de notas:** Peça quatro notas bimestrais de um aluno, calcule e exiba a média aritmética.
 5. **Conversor de medidas:** Leia um valor em metros e o exiba convertido em centímetros e milímetros.
 6. **Conversor de temperatura:** Solicite uma temperatura em graus Celsius ($^{\circ}\text{C}$) e converta para Fahrenheit ($^{\circ}\text{F}$) usando a fórmula $F = C \times 1.8 + 32$.
 7. **Cálculo de área:** Leia a largura e a altura de uma parede em metros, calcule a área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de $2\text{ m}^2$.
 8. **Desconto no produto:** Leia o preço de um produto e mostre seu novo preço com $15\%$ de desconto.
 9. **Aluguel de carros:** Pergunte a quantidade de quilômetros percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R\$ 60 por dia e R\$ 0,15 por km rodado.
10. **Inversão de valores:** Peça dois valores para as variáveis `A` e `B`, troque os valores entre elas (o valor de `A` passa para `B` e vice-versa) e mostre o resultado.

---

## Nível 2: Estruturas Condicionais (`if`, `elif`, `else`)

**Conceitos necessários:**

* Operadores relacionais (igual, diferente, maior, menor, maior ou igual, menor ou igual)
* Operadores lógicos (E, OU, NÃO)
* Estruturas condicionais simples, compostas e aninhadas
* Indentação de blocos de código
* Operador de módulo (resto da divisão)

11. **Par ou ímpar:** Leia um número inteiro qualquer e mostre na tela se ele é par ou ímpar.
12. **Maior de dois números:** Peça dois números e informe qual deles é o maior, ou se ambos são iguais.
13. **Aprovação escolar:** Leia duas notas de um aluno, calcule a média e informe: "Aprovado" (média $\ge 7.0$), "Recuperação" (média entre $5.0$ e $6.9$) ou "Reprovado" (média $< 5.0$).
14. **Ano bissexto:** Faça um programa que leia um ano qualquer e mostre se ele é bissexto ou não.
15. **Classificação de triângulos:** Leia o comprimento de três retas e diga se elas podem formar um triângulo. Se puderem, informe se ele é Equilátero (todos os lados iguais), Isósceles (dois lados iguais) ou Escaleno (todos diferentes).
16. **Índice de Massa Corporal (IMC):** Leia o peso e a altura de uma pessoa, calcule seu IMC ($\text{peso} / \text{altura}^2$) e mostre seu status (Abaixo do peso, Peso ideal, Sobrepeso, Obesidade ou Obesidade mórbida).
17. **Aumento salarial:** Pergunte o salário de um funcionário e calcule o valor do seu aumento. Para salários superiores a R\$ 1.250,00, calcule um aumento de $10\%$. Para os inferiores ou iguais, o aumento é de $15\%$.
18. **Calculadora simples:** Peça dois números e uma operação matemática (`+`, `-`, `*`, `/`) e exiba o resultado correspondente. Trate o caso de divisão por zero.
19. **Simulador de empréstimo:** Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa. Pergunte o valor da casa, o salário do comprador e em quantos anos ele vai pagar. A prestação mensal não pode exceder $30\%$ do salário ou então o empréstimo será negado.
20. **Radar eletrônico:** Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar $80\text{ km/h}$, mostre uma mensagem dizendo que ele foi multado. A multa vai custar R\$ 7,00 por cada km acima do limite.

---

## Nível 3: Estruturas de Repetição (`for` e `while`)

**Conceitos necessários:**

* Laços de repetição contados (para um número conhecido de iterações)
* Laços de repetição condicionais (enquanto uma condição for verdadeira)
* Geração de sequências numéricas (intervalos)
* Variáveis contadoras e acumuladoras
* Controle de fluxo dentro de laços (interrupção e continuação)
* Geração de números aleatórios (módulo nativo)
* Divisão inteira

21. **Contagem regressiva:** Mostre na tela uma contagem regressiva para o estouro de fogos de artifício, indo de 10 até 0.
22. **Tabuada:** Peça um número inteiro qualquer ao usuário e mostre na tela a sua tabuada de 1 a 10.
23. **Soma dos pares:** Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares.
24. **Números primos:** Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.
25. **Fatorial:** Leia um número inteiro qualquer e mostre o seu fatorial (ex: $5! = 5 \times 4 \times 3 \times 2 \times 1 = 120$).
26. **Sequência de Fibonacci:** Escreva um programa que leia um número `N` inteiro qualquer e mostre na tela os `N` primeiros elementos de uma sequência de Fibonacci.
27. **Validação de dados:** Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores `'M'` ou `'F'`. Caso esteja errado, peça a digitação novamente até ter um valor correto.
28. **Jogo da adivinhação:** O computador deve "pensar" em um número inteiro entre 0 e 10. O jogador tenta adivinhar até acertar, mostrando no final quantos palpites foram necessários para vencer.
29. **Maior e menor da sequência:** Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o menor peso lidos.
30. **Caixa eletrônico:** Simule o funcionamento de um caixa eletrônico. Pergunte ao usuário qual será o valor a ser sacado (número inteiro) e informe quantas cédulas de cada valor (R\$ 50, R\$ 20, R\$ 10 e R\$ 1) serão entregues.

---

## Nível 4: Intermediário (Strings, Listas, Tuplas e Dicionários)

**Conceitos necessários:**

* Manipulação e fatiamento de strings (maiúsculas, minúsculas, divisão, junção, remoção de espaços)
* Listas (criação, indexação, adição, remoção, ordenação e listas aninhadas)
* Tuplas (imutabilidade)
* Dicionários (chaves, valores, inserção, busca e remoção)
* Iteração sobre coleções
* Conceito de pilha (LIFO - último a entrar, primeiro a sair)
* Manipulação de datas (obtenção do ano atual)

31. **Analisador de textos:** Crie um programa que leia o nome completo de uma pessoa e mostre: o nome com todas as letras maiúsculas, com todas minúsculas, quantas letras ao todo (sem considerar espaços) e quantas letras tem o primeiro nome.
32. **Detector de palíndromo:** Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo (lê-se igual de trás para frente), desconsiderando os espaços e a capitalização.
33. **Contagem de vogais:** Peça uma frase ao usuário e conte quantas vezes cada vogal (`a`, `e`, `i`, `o`, `u`) aparece nela.
34. **Lista sem duplicatas:** Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. No final, exiba todos os valores únicos digitados, em ordem crescente.
35. **Dividindo valores em várias listas:** Leia vários números e coloque-os em uma lista. Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente. Ao final, mostre o conteúdo das três listas geradas.
36. **Boletim escolar:** Crie um programa que leia o nome e duas notas de vários alunos e guarde tudo em uma lista composta. No final, mostre um boletim contendo a média de cada um.
37. **Frequência de palavras:** Peça ao usuário uma frase e use um dicionário para contar quantas vezes cada palavra aparece na frase.
38. **Cadastro de jogador/pessoa:** Crie um programa que leia nome, ano de nascimento e carteira de trabalho de uma pessoa e cadastre-os (com idade calculada) em um dicionário. Se a CTPS for diferente de zero, o dicionário receberá também o ano de contratação e o salário. Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.
39. **Agenda telefônica simples:** Implemente um programa usando um dicionário que permita ao usuário adicionar contatos (nome e telefone), buscar um telefone pelo nome e remover um contato.
40. **Validando expressões matemáticas:** Crie um programa onde o usuário digite uma expressão qualquer que use parênteses (ex: `(a + b) * c`). Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.

---

## Nível 5: Intermediário Plus (Funções, Manipulação de Erros e Arquivos)

**Conceitos necessários:**

* Definição e chamada de funções
* Parâmetros posicionais, opcionais (valor padrão) e empacotamento de argumentos
* Retorno de valores em funções
* Funções anônimas (lambda) e ordenação por chave customizada
* Manipulação de códigos de caracteres (tabela ASCII)
* Tratamento de exceções e erros específicos
* Leitura, escrita e gerenciamento de contexto de arquivos de texto
* Serialização de dados (formato JSON)

41. **Função de cálculo de área:** Faça um programa que tenha uma função chamada `area()`, que receba as dimensões de um terreno retangular (largura e comprimento) e mostre a área do terreno.
42. **Função de maior valor:** Faça um programa que tenha uma função chamada `maior()`, que receba vários parâmetros com valores inteiros (usando `*args`). Seu programa tem que analisar todos os valores e dizer qual deles é o maior.
43. **Validador de senha forte:** Crie uma função que receba uma senha como string e retorne `True` se ela atender aos critérios: mínimo de 8 caracteres, pelo menos uma letra maiúscula, uma minúscula, um número e um caractere especial.
44. **Função para fatorial com opção:** Crie um programa que tenha uma função `fatorial(n, show=False)` que calcule o fatorial de um número `n` e, caso `show` seja `True`, mostre o processo de cálculo na tela.
45. **Ordenação personalizada:** Dada uma lista de dicionários representando produtos (com `nome` e `preco`), escreva uma função que retorne a lista ordenada do produto mais barato para o mais caro (dica: use `sorted` com `lambda`).
46. **Tratamento de divisão segura:** Crie uma função que receba dois números e realize a divisão entre eles. Utilize blocos `try/except` para tratar erros de divisão por zero (`ZeroDivisionError`) e entradas inválidas (`ValueError`).
47. **Filtro de números primos em lista:** Escreva uma função que receba uma lista de números inteiros e retorne uma nova lista contendo apenas os números que são primos.
48. **Cifra de César:** Crie duas funções, `criptografar(texto, deslocamento)` e `descriptografar(texto, deslocamento)`, que implementem a Cifra de César (substituição de cada letra por outra deslocada em um número fixo de posições no alfabeto).
49. **Leitor e contador de arquivo `.txt`:** Escreva um programa que leia um arquivo de texto existente e conte quantas linhas, palavras e caracteres ele possui. Trate o erro caso o arquivo não exista (`FileNotFoundError`).
50. **Gerenciador de tarefas (To-Do List) com persistência:** Crie um pequeno sistema de linha de comando que permita adicionar, listar e marcar tarefas como concluídas. As tarefas devem ser salvas em um arquivo `.txt` ou `.json` para não serem perdidas quando o programa for fechado.