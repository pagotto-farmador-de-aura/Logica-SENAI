# Exercício 2 - Média de duas notas

notas = [float(input("Digite a primeira nota ")), float(input("Digite a segunda nota "))]

media = sum(notas)/len(notas)

if media >= 70:
    print("Aprovado")
else:
    print("Reprovado")