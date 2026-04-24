opcao = 1
valor = 0
despesas = 0
while opcao != 0:
    print("Escolha uma Opção")
    print()
    print("{0} Sair \n{1} Adicionar Despesa \n{2} Mostrar Despesas \n{3} Dividir Despesas")
    print()
    
    opcao = int(input("Digite a Opção "))
    print("-----//-----")
    print()
    
    if opcao != 0 and opcao != 1 and opcao != 2 and opcao != 3:
        print("Opção Inválida")
        print("-----//-----")
        print()
    elif opcao == 1:
        despesas += 1
        valor += float(input("Digite o Valor da Despesa "))
        print("Valor Adicionado")
        print("-----//-----")
        print()
    elif opcao == 2:
        print(f"Estas São as Suas Despesas: {despesas}")
        print(f"Este é o Valor das Suas Despesas: {valor}")
        print("-----//-----")
        print()
    elif opcao == 3:
        pessoas = float(input("Digite com Quantas Pessoas Dividir "))
        valor_individual = valor / pessoas
        print(f"O Valor Total é {valor} e o Valor Indivual é {valor_individual}")
        print("-----//-----")
        print()