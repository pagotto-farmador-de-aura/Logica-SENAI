import random

print("Bem Vindo Ao Jogo da Adivinhação")

class OpcaoInvalida(Exception):
    pass

class PalpiteInvalido(Exception):
    pass

def separar_linha_texto():
    print()
    print("-----//-----")
    print()

def comparar_palpite_numero_alvo(palpite):
    if palpite == numero:
        separar_linha_texto()
        print("Parabéns!! \nVocê Adivinhou O Número Aleatório")
        separar_linha_texto()
        return True
                    
    elif palpite > numero:
        separar_linha_texto()
        print("Menos")
        separar_linha_texto()
        return False
                    
    elif palpite < numero:
        separar_linha_texto()
        print("Mais")
        separar_linha_texto()
        return False

while True:
    print("Deseja Começar Uma Partida?")
    print("{0} Sair \n{1} Continuar")
    print()

    try:
        opcao = int(input("Digite a Sua Opção "))
        separar_linha_texto()

        if opcao != 0 and opcao != 1:
            raise OpcaoInvalida
        
    except ValueError:
        separar_linha_texto()
        print("Digite apenas o número correspondente à opção desejada")
        separar_linha_texto()
        
    except OpcaoInvalida:
        separar_linha_texto()
        print("Opção Inválida! Digite uma opção entre 0 ou 1")
        separar_linha_texto()

    else:
        if opcao == 1:
            adivinhando = True
            numero = random.randint(0, 100)
            while adivinhando:
                try:
                    palpite = int(input("Digite Um Palpite De 0 a 100 "))
                
                    if palpite > 100 or palpite < 0:
                        raise PalpiteInvalido
                    
                except ValueError:
                    separar_linha_texto()
                    print("Palpite Inválido! Digite apenas números inteiros")
                    separar_linha_texto()
                    
                except PalpiteInvalido:
                    separar_linha_texto()
                    print("Palpite Inválido! Digite apenas números de 0 a 100")
                    separar_linha_texto()
                    
                else:
                    adivinhou = comparar_palpite_numero_alvo(palpite)
                    if adivinhou:
                        break
        else:
            print("Desligando")
            separar_linha_texto()
            break