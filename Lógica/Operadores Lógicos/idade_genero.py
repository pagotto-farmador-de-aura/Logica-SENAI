# Exercício 1 - Idade e Gênero

nascimento = float(input("Em que ano você nasceu? "))

genero = int(input("Você nasceu mulher ou homem? (1 para mulher, 2 para homem) "))

ano_atual = 2026

idade = ano_atual - nascimento

idade_aposentadoria =[62, 65] #Homem, Mulher

if genero == 1 and idade >= idade_aposentadoria[0]:
    print("Você pode se aposentar")
elif genero == 2 and idade >= idade_aposentadoria[1]:
    print("Você pode se aposentar")
else:
    print("Você não pode se aposentar")