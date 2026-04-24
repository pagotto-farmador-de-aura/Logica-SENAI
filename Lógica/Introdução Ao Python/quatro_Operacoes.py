#Atividade 1

#Lista que armazena os números
numeros = [float(input("Fala um número aí ")) ,float(input("Fala outro "))]

#Realiza as quatro operações
soma = numeros[0] + numeros[1]
subtracao = numeros[0] - numeros[1]
multiplicacao = numeros[0] * numeros[1]
divisao = numeros[0] / numeros[1]

#Armazena os valores das quatro operações em uma lista
calcular = [soma, subtracao, multiplicacao, divisao]

#Mostra os valores das quatro operações
print(f"{numeros[0]} mais {numeros[1]} é {calcular[0]}")
print(f"{numeros[0]} menos {numeros[1]} é {calcular[1]}")
print(f"{numeros[0]} vezes {numeros[1]} é {calcular[2]}")
print(f"{numeros[0]} dividido por {numeros[1]} é {calcular[3]}")