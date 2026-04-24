opcao = 1
while opcao != 0:
    print("Escolha uma Opção")
    print()
    print("{0} Sair \n{1} Fatorial \n{2} Raíz Quadrada \n{3} Potenciação \n{4} Tabuada")
    print()
    
    opcao = int(input("Digite a Opção "))
    print("-----//-----")
    print()
    
    if opcao != 0 and opcao != 1 and opcao != 2 and opcao != 3:
        print("Opção Inválida")
        print("-----//-----")
        print()
    elif opcao != 0:
        numero = float(input("Digite o Número "))
        if opcao == 1:
            resultado = numero
            num = numero
            while num > 1:
                resultado *= num - 1
                num -= 1
            print(f"O Fatorial de {numero} é {resultado}")
            print("-----//-----")
            print()
        elif opcao == 2:
            resultado = numero ** 0.5
            print(f"A Raíz Quadrade de {numero} é {resultado}")
            print("-----//-----")
            print()
        elif opcao == 3:
            expoente = float(input("Digite o Expoente "))
            resultado = numero ** expoente
            print(f"{numero} elevado a {expoente} é {resultado}")
            print("-----//-----")
            print()
        elif opcao == 4:
            tabuada = [numero * 1, numero * 2, numero * 3, numero * 4, numero * 5, numero * 6, numero * 7, numero * 8, numero * 9, numero * 10]
            print(f"{numero} vezes 1 é {tabuada[0]}")
            print(f"{numero} vezes 2 é {tabuada[1]}")
            print(f"{numero} vezes 3 é {tabuada[2]}")
            print(f"{numero} vezes 4 é {tabuada[3]}")
            print(f"{numero} vezes 5 é {tabuada[4]}")
            print(f"{numero} vezes 6 é {tabuada[5]}")
            print(f"{numero} vezes 7 é {tabuada[6]}")
            print(f"{numero} vezes 8 é {tabuada[7]}")
            print(f"{numero} vezes 9 é {tabuada[8]}")
            print(f"{numero} vezes 10 é {tabuada[9]}")
            print("-----//-----")
            print()