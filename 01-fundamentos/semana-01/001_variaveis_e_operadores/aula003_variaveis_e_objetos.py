"""
Tudo em python é um objeto. Objeto é tipo uma "coisinha" que tem duas partes: O que ela é (O valor dela) e o que ela sabe fazer (ações);
Variável é o nome que se dá para um objeto, como uma etiqueta. Ao contrário de outras linguagens, a variável em Python não guarda o valor na memória, ela aponta para o objeto, quem ocupa espaço na memória e guarda o valor é o objeto;
Por isso que quando falamos de "tipos de variável" estamos falando do tipo do objeto.

Uma variável só passa a existir quando recebe um valor, i.e. quando declaramos ela;
para declarar uma variável escrevemos seu nome, de forma clara e descritiva, seguido do sinal de atribuição (=) e o valor;
O nome deve começar com uma letra ou underline, nunca com numeros, os demais caracteres do nome devem ser letras, números e/ou underline. Palavras reservadas são proibidas como nome de variaveis. O Python diferencia maiúsculas de minúsculas, logo idade e Idade são duas variáveis diferentes. Como convenção usamos no Python o snake_case
"""

nome = "Maria"
idade = 25
altura = 1.68

x, y, z = 1, 2, 3 # Várias etiquetas em uma linha
a = b = 0 # Mesmo valor para duas variáveis

print(nome, idade, altura)
print(x, y, z, a, b)