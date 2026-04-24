notas = []

quantidade_notas = int(input("Quantas notas possui sua média? "))

for l in range(0, quantidade_notas):
    notas.append(float(input("Digite uma nota ")))

somatoria = sum(notas)

media = somatoria / len(notas)

print(f"Sua média é {media}")