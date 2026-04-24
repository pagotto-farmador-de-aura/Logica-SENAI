#Atividade 3

#Aramzena os valores das notas em uma lista
notas = [float(input("Fala a nota que você tirou na primeira prova do SENAI ")), float(input("E a segunda? ")), float(input("Terceira? ")), float(input("Quarta "))]

#Soma todas as notas e divide pela quantidade de notas
media = sum(notas[:4])/len(notas)

#Mostra o valor da média
print(f"Sua média é {media}, dá pra melhorar hein")