# Exercício 4 - Maior ou Menor

numeros = [float(input("Digite o primeiro número ")), float(input("Digite o segundo número "))]

if numeros[0] > numeros[1]:
    print(f"{numeros[0]} e maior que {numeros[1]}")
elif numeros[0] < numeros[1]:
    print(f"{numeros[1]} é maior que {numeros[0]}")
else:
    print(f"{numeros[0]} e {numeros[1]} são iguais")