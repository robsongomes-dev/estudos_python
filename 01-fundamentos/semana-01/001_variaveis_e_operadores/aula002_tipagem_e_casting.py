"""
Python é uma linguagem dinâmica, isso significa que não é necessário declarar o tipo de uma variável ao criá-la, pois o tipo é associado ao objeto em tempo  de execução e pode mudar ao reatribuir outro valor;
Tipos incompatíveis em Python geram TypeError, ou seja "10" + 10 dá erro (visto que "10" é uma str) ao invés de virar "1010" ou 20, sendo uma solução efetuar uma conversão explícita(casting);
Para converter (casting) utilizamos: int(), float(), str() ou bool().
"""

valor = 10 # int em tempo de execução
print(type(valor))

valor = "Dez" # agora aponta para str
print(type(valor))

valor = [1, 2, 3] # agora aponta para list
print(type(valor))


preco = "50"
desconto = 10
# Sem casting: TypeError
# total = preco - desconto
# Com casting
total = int(preco) - desconto

print(total)