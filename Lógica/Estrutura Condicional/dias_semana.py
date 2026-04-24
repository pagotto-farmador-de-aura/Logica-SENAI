# Exercício 5 - Dias da semana

dia = int(input("Digite o dia da semana (1 a 7) "))

dias_semana = ["Domingo", "Segunda-Feira", "Terça-Feira", "Quarta-Feira", "Quinta-Feira", "Sexta-Feira", "Sábado"]

if dia == 1:
    print(f"{dias_semana[0]}")
elif dia == 2:
    print(f"{dias_semana[1]}")
elif dia == 3:
    print(f"{dias_semana[2]}")
elif dia == 4:
    print(f"{dias_semana[3]}")
elif dia == 5:
    print(f"{dias_semana[4]}")
elif dia == 6:
    print(f"{dias_semana[5]}")
elif dia == 7:
    print(f"{dias_semana[6]}")
else:
    print("A semana só tem 7 dias, panaca")