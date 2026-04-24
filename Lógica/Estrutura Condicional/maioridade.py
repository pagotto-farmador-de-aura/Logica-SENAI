# Exercício 3 - Maioridade

nascimento = int(input("Digite o ano em que nasceu "))

ano_atual = 2026

idade = ano_atual - nascimento

maioridade = 18

if idade >= maioridade:
    print("Maior de Idade")
else:
    print("Menor de Idade")