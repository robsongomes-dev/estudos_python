"""
Operadores são símbolos especiais que realizam operações sobre um ou mais valores - fazendo contas, comparandos dados ou combinando testes lógicos.

Operadores matemáticos realizam contas - soma (+), subtração (-), multiplicação (*), divisão (/), divisão inteira (//), Módulo (%) e potenciação (**);
A divisão (/) sempre retorna um float. A divisão inteira (//) realiza a divisão e descarta a parte decimal - arredondando sempre para baixo. O Módulo (%) retorna o resto da divisão. E a potenciação (**) eleva o primeiro operando à potencia do segundo.
"""
quatro = 4
dois = 2

soma = quatro + dois
print(soma)  # Resultado: 6

subtracao = quatro - dois
print(subtracao)  # Resultado: 2

multiplicacao = quatro * dois
print(multiplicacao)  # Resultado: 8

divisao = quatro / dois
print(divisao)  # Resultado: 2.0

divisao_interna = quatro // dois
print(divisao_interna)  # Resultado: 2

modulo = quatro % dois
print(modulo)  # Resultado: 0

exponenciacao = quatro ** dois
print(exponenciacao)  # Resultado: 16