import random

print("Bem Vindo Ao Jogo da Adivinhação")

while True:
    print("Deseja Começar Uma Partida?")
    print("{0} Sair \n{1} Continuar")
    print()

    opcao = int(input("Digite a Sua Opção "))
    print("-----//-----")
    print()

    if opcao != 0 and opcao != 1:
        print("Opção Inválida")
                
        print("-----//-----")
        print()
    elif opcao == 1:
        l = True
        numero = random.randint(0, 100)
        while l == True:
            adivinhacao = int(input("Digite Um Palpite De 0 a 100 "))
            
            if adivinhacao > 100 or adivinhacao < 0:
                print("Palpite Inválido")
                
                print("-----//-----")
                print()
            else:
                if adivinhacao == numero:
                    print()
                    print("Parabéns!! \nVocê Adivinhou O Número Aleatório")
                    
                    print("-----//-----")
                    print()
                    l = False
                elif adivinhacao > numero:
                    print("Menos")
                    print()
                
                elif adivinhacao < numero:
                    print("Mais")
                    print()
    else:
        print("Desligando")
        print("-----//-----")
        print()
        break