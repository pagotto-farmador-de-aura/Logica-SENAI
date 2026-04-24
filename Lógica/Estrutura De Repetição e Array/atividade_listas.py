# Etapa 1 - Crie uma lista com o nome de 5 objetos
objetos = ["Lápis", "Garrafa", "Caneta", "Borracha", "Estojo"]
print("Lista com 5 objetos foi criada")
print(f"Foi criada uma lista com os objetos {objetos}")
print()


# Etapa 2 - Adicione mais um objeto ao final da lista
objetos.append("Cadeira")# objetos -> ["Lápis", "Garrafa", "Caneta", "Borracha", "Estojo", "Cadeira"]
print("Um novo objeto foi adicionado")
print(f"Os objetos agora são {objetos}")
print()

# Etapa 3 - Acesse o objeto que está na 2ª posição e exiba-o
print(objetos[1])# Garrafa
print("Este é o segundo objeto da lista de objetos")
print()

# Etapa 4 - Remova um objeto da lista e exiba-o
removido = objetos.pop(0)# removido -> "Lápis"
print("Um objeto foi removido da lista")
print(f"O objeto {removido} foi removido da lista")# Lápis
print()

# Etapa 5 - Exiba o tamanho da lista
print(len(objetos))# 5
print("Este é o tamanho da lista")
print()

# Etapa 6 - Mostre todos os itens com o 'for'
for objeto in objetos:
    print(objeto)# Garrafa/Caneta/Borracha/Estojo/Cadeira
print("Estes são todos os objetos da lista de objetos")
print()

# Etapa 7 - Verifique se 'cadeira' está na lista. Se sim remova-a, senão adicione
if "cadeira" in objetos:# Retorna False -> "cadeira" != "Cadeira"
    objetos.remove("cadeira")# Não é executado
    print("O objeto 'cadeira' já está na lista")
    print("O objeto 'cadeira' foi removido da lista")
else:# É executado
    objetos.append("cadeira")# objetos -> ["Garrafa", "Caneta", "Borracha", "Estojo", "Cadeira", "cadeira"]
    print("O objeto 'cadeira' não está na lista")
    print("O objeto 'cadeira' foi adicionado à lista")
print()

# Etapa 8 - Ordene a lista em ordem alfabética, exiba o antes e depois
print(f"Esta é a lista de objetos antes de ser organizada")
print(objetos)# ['Garrafa', 'Caneta', 'Borracha', 'Estojo', 'Cadeira', 'cadeira']
objetos.sort()# objetos -> ["Borracha", "Cadeira", "Caneta", "Estojo", "Garrafa", "cadeira"] -> As letras minúsculas têm uma posição maior na tabela ASCII, por isso a cadeira minúscula ficou posicionada depois das palavras em maiúsculo
print(f"Esta é a lista de objetos depois de ser organizada")
print(objetos)# ['Borracha', 'Cadeira', 'Caneta', 'Estojo', 'Garrafa', 'cadeira']
print()

# Etapa 9 - Acesse o primeiro e o último objeto e exiba eles
print("Este é o primeiro objeto da lista:")
print(objetos[0])# Borracha
print("Este é o último objeto da lista:")
print(objetos[-1])# cadeira
print()

# Etapa 10 - Limpe toda a lista
objetos.clear()# objetos -> []
print("A lista foi limpa")
print(f"Não há mais objetos na lista: {objetos}")