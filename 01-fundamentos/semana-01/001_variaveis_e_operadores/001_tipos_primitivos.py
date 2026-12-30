"""
Tipos de dados definem que tipo de valor uma variável guarda e quais operações fazem sentido sobre ele, i.e. somar números ou juntar textos.

Tipos primitivos são os blocos fundamentais de tipos de dados da maioria das linguagens. Em Python os tipos primitivos são: int, float, str e bool.

int (inteiro): são números sem parte decimal, positivos, negativos ou zero;
float (ponto flutuante): números com casas decimais, usando ponto como separador;
str (string/texto): sequência de caracteres entre aspas simples ou duplas (O mercado, por convenção comercial, dá preferencia as aspas duplas);
bool (booleano): valores lógicos True ou False (é um subtipo do int no Python). 

Para descobrir o valor de uma variável utilizamos a função type()
"""

idade = 26 #int
altura = 1.76 #float
nome = "Carlos" # str
aluno = True #bool

print(type(idade))
print(type(altura))
print(type(nome))
print(type(aluno))
