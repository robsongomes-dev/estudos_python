# 50 Exercícios de Lógica de Programação com Python

Este guia é focado no desenvolvimento do **raciocínio lógico e algorítmico** usando Python. Os exercícios estão divididos por tipo de problema lógico, acompanhados apenas dos conceitos necessários — **sem código pronto**.

---

## Bloco 1: Lógica Sequencial e Matemática

**Conceitos necessários:**

* Entrada, processamento e saída de dados
* Precedência de operadores aritméticos
* Divisão inteira e resto da divisão (módulo)
* Manipulação de fórmulas matemáticas
* Decomposição de valores

 1. **Cálculo de tempo de viagem:** Leia a distância a percorrer e a velocidade média esperada para a viagem. Calcule o tempo total em horas e minutos.
 2. **Conversor de segundos:** Leia um valor inteiro representando o tempo de duração em segundos e converta-o para o formato `horas : minutos : segundos`.
 3. **Idade em dias:** Leia a idade de uma pessoa expressa em anos, meses e dias e mostre-a expressa apenas em dias (considere ano com 365 dias e mês com 30 dias).
 4. **Dígitos de um número:** Leia um número inteiro de 4 dígitos (ex: `1234`) e separe na tela cada um de seus algarismos: unidade, dezena, centena e milhar, usando apenas operações matemáticas.
 5. **Decomposição em cédulas e moedas:** Leia um valor monetário com centavos (ex: `187.65`) e determine a menor quantidade possível de notas e moedas necessárias para compor esse valor.
 6. **Inversão de número:** Leia um número inteiro de 3 dígitos (ex: `345`) e gere um novo número com os dígitos invertidos (`543`), sem converter para texto.
 7. **Distância entre dois pontos:** Leia as coordenadas $(x_1, y_1)$ e $(x_2, y_2)$ de dois pontos no plano cartesiano e calcule a distância euclidiana entre eles.
 8. **Equação do 2º grau (Bhaskara):** Leia os coeficientes $a$, $b$ e $c$ de uma equação quadrática ($ax^2 + bx + c = 0$) e calcule as raízes reais usando o discriminante ($\Delta$).
 9. **Rendimento de poupança:** Leia um valor inicial depositado, a taxa de juros mensal (%) e o tempo em meses. Calcule o montante final usando juros compostos.
10. **Cálculo de dia do ano:** Leia um dia e um mês (considere um ano não bissexto) e calcule qual é o número do dia no ano (de 1 a 365).

---

## Bloco 2: Lógica Condicional e Tomada de Decisão

**Conceitos necessários:**

* Tabelas-verdade e lógica booleana (E, OU, NÃO)
* Condições mutuamente exclusivas
* Validação de intervalos e faixas de valores
* Árvores de decisão (condições aninhadas)

11. **Quadrante cartesiano:** Leia as coordenadas $(x, y)$ de um ponto e determine em qual quadrante ele se encontra ($Q1, Q2, Q3, Q4$), se está sobre um dos eixos ou na origem.
12. **Ordenação de três valores:** Leia três números distintos e exiba-os em ordem crescente sem utilizar funções prontas de ordenação.
13. **Validação de data:** Leia dia, mês e ano e verifique se essa é uma data válida no calendário gregoriano (considerando meses de 30 e 31 dias e fevereiro em anos bissextos).
14. **Duração de um jogo:** Leia a hora de início e a hora de término de um jogo (apenas horas inteiras). Calcule a duração sabendo que o jogo pode começar em um dia e terminar no outro (duração máxima de 24h).
15. **Classificação de triângulo pelos ângulos:** Leia três lados que formam um triângulo e classifique-o quanto aos ângulos: Retângulo, Obtusângulo ou Acutângulo.
16. **Interseção de intervalos:** Leia dois intervalos numéricos $[a, b]$ e $[c, d]$ e determine se há sobreposição entre eles e qual é o intervalo da interseção.
17. **Sistema de impostos por faixa:** Leia o salário de um cidadão e calcule o imposto de renda devido de forma progressiva (cada faixa do salário é tributada com uma alíquota diferente).
18. **Movimento do cavalo no xadrez:** Leia a posição inicial e final de um cavalo em um tabuleiro (linha e coluna de 1 a 8) e diga se o movimento é válido ou não.
19. **Verificador de colisão de retângulos:** Dados os cantos inferior esquerdo e superior direito de dois retângulos em um plano 2D, determine se eles se sobrepõem.
20. **Cálculo de tarifa de estacionamento:** Leia a hora/minuto de entrada e saída de um veículo. Cobre R\$ 5 pela primeira hora, R\$ 3 da segunda à quarta hora e R\$ 2 por hora adicional (arredondando frações para cima).

---

## Bloco 3: Lógica Iterativa e Padrões (Laços)

**Conceitos necessários:**

* Rastreamento de estado (variáveis de controle, contadores e acumuladores)
* Laços aninhados (linhas e colunas)
* Critérios de parada em problemas numéricos
* Manipulação de sequências passo a passo

21. **Soma dos dígitos:** Leia um número inteiro positivo qualquer e calcule a soma de todos os seus algarismos usando um laço de repetição.
22. **Número perfeito:** Verifique se um número inteiro positivo é perfeito (um número é perfeito quando a soma de seus divisores próprios é igual a ele mesmo, ex: $6 = 1 + 2 + 3$).
23. **Máximo Divisor Comum (MDC):** Implemente o Algoritmo de Euclides para calcular o MDC entre dois números inteiros positivos.
24. **Mínimo Múltiplo Comum (MMC):** Calcule o MMC entre dois números inteiros usando lógica iterativa ou a relação com o MDC.
25. **Conversor decimal para binário:** Leia um número inteiro positivo na base decimal e converta-o para a base binária utilizando divisões sucessivas por 2 (sem usar funções prontas de conversão).
26. **Conversor binário para decimal:** Leia uma sequência representando um número binário e converta-o para decimal usando potências de 2.
27. **Conjectura de Collatz:** Dado um número inteiro $n > 1$, se for par divida por 2; se for ímpar multiplique por 3 e some 1. Repita até chegar a 1 e conte quantos passos foram necessários.
28. **Pirâmide de asteriscos:** Leia um número $N$ e imprima uma pirâmide centralizada de asteriscos com $N$ linhas de altura.
29. **Triângulo de Floyd:** Leia um número $N$ e imprima as $N$ primeiras linhas do Triângulo de Floyd (números sequenciais crescentes a cada linha).
30. **Números de Armstrong:** Encontre todos os números de 3 dígitos que são iguais à soma dos cubos de seus próprios dígitos (ex: $153 = 1^3 + 5^3 + 3^3$).

---

## Bloco 4: Lógica com Vetores e Matrizes (Listas)

**Conceitos necessários:**

* Percorrimento de vetores com índices
* Algoritmos manuais de busca e ordenação
* Manipulação de matrizes (listas de listas)
* Comparação de elementos adjacentes e opostos

31. **Inversão de vetor no local (in-place):** Dada uma lista de elementos, inverta a ordem de seus elementos sem criar uma nova lista e sem usar funções ou fatiamentos prontos.
32. **Rotação de vetor:** Leia uma lista e um número $k$. Rotacione todos os elementos da lista $k$ posições para a direita.
33. **Busca binária:** Implemente o algoritmo de busca binária para encontrar a posição de um número em uma lista previamente ordenada.
34. **Ordenação por bolha (Bubble Sort):** Implemente manualmente o algoritmo Bubble Sort para ordenar uma lista de números em ordem crescente.
35. **Maior sequência crescente:** Dada uma lista de números, encontre o comprimento da maior subsequência contígua que está em ordem estritamente crescente.
36. **Produto escalar de vetores:** Leia dois vetores de mesmo tamanho e calcule o produto escalar entre eles ($\sum a_i \cdot b_i$).
37. **Soma das diagonais de uma matriz:** Dada uma matriz quadrada $N \times N$, calcule a soma dos elementos da diagonal principal e da diagonal secundária.
38. **Matriz transposta:** Leia uma matriz de dimensões $M \times N$ e construa sua matriz transposta ($N \times M$).
39. **Verificador de quadrado mágico:** Dada uma matriz quadrada, verifique se a soma de cada linha, cada coluna e ambas as diagonais é exatamente a mesma.
40. **Caminhos em um campo minado (contagem de vizinhos):** Dada uma matriz contendo `0` (vazio) e `1` (bomba), gere uma nova matriz onde cada célula vazia indica quantas bombas existem ao seu redor (nas 8 posições vizinhas).

---

## Bloco 5: Desafios de Lógica Avançada e Algoritmos

**Conceitos necessários:**

* Quebra de problemas complexos em subproblemas (funções)
* Lógica de simulação e máquinas de estado
* Validação de regras e restrições combinadas
* Recursividade (conceito de caso base e passo recursivo)

41. **Torre de Hanói:** Escreva uma função recursiva que receba o número de discos e imprima a sequência exata de movimentos necessários para resolver a Torre de Hanói.
42. **Subconjuntos e soma alvo (Two Sum):** Dada uma lista de inteiros e um valor alvo, encontre os índices de dois números na lista cuja soma seja igual ao valor alvo.
43. **Validador de CPF:** Implemente o algoritmo oficial de validação de CPF, calculando os dois dígitos verificadores e comparando com os dígitos informados.
44. **Compactação de string (Run-Length Encoding):** Dada uma string como `"aaabbbccdaa"`, comprima-a contando caracteres consecutivos para gerar `"a3b3c2d1a2"`.
45. **Análise de anagramas:** Escreva um algoritmo que receba duas palavras ou frases e determine se elas são anagramas uma da outra, sem usar funções de ordenação prontas.
46. **Algoritmo do Troco Guloso vs. Exceções:** Dado um conjunto de moedas `[1, 3, 4]` e um valor alvo (ex: `6`), demonstre logicamente a diferença entre o menor número de moedas usando a abordagem gulosa e a solução ótima.
47. **Simulador do Jogo da Vida (Conway):** Implemente uma geração do autômato celular *Jogo da Vida* em uma matriz $M \times N$ aplicando as regras de nascimento, sobrevivência e morte das células.
48. **Verificador de parênteses/colchetes/chaves:** Dada uma string contendo `()`, `[]` e `{}`, verifique se todos os símbolos estão corretamente balanceados e aninhados usando lógica de pilha.
49. **Conversor de números romanos:** Leia um número romano válido (ex: `"MCMXCIV"`) e converta-o para seu valor inteiro correspondente aplicando as regras de adição e subtração.
50. **Encontrar a maior ilha em uma matriz:** Dada uma matriz binária onde `1` representa terra e `0` representa água, calcule o tamanho da maior ilha (grupo de `1`s conectados horizontalmente ou verticalmente).