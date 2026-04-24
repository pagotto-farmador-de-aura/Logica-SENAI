#Exercício 2 - Meia Entrada

nascimento = float(input("Qual sua data de nascimento "))

ano_atual = 2026

idade = ano_atual - nascimento

estudante = int(input("Você é estudante? (1 para sim, 2 para não) "))

if idade >= 60 or estudante == 1:
    print("Você paga somente meia entrada")
else:
    print("Você paga inteira")