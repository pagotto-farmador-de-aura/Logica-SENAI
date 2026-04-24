from time import sleep as slp
from colorama import Fore as fr
from colorama import init

init(autoreset = True)

notas = []

while True:
    print(fr.LIGHTWHITE_EX + "Menu de Opções:")
    print(fr.WHITE + "Cadastrar (1) \nExibir Notas (2) \nSair (0)")
    print()
    
    opcao = int(input(fr.LIGHTYELLOW_EX + "Qual opção deseja escolher? "))
    print()
    print(fr.LIGHTWHITE_EX + "-----//-----")
    print()
    
    if opcao != 0 and opcao != 1 and opcao != 2:
        print(fr.RED + "Opção Inválida")
        print()
        print(fr.LIGHTWHITE_EX + "-----//-----")
        print()
    
    elif opcao == 1:
        verificacao = False
        while verificacao == False:
            nota_cadastrar = int(input(fr.LIGHTYELLOW_EX + "Qual nota deseja cadastrar? "))
            if nota_cadastrar > 100 or nota_cadastrar < 0:
                print()
                print(fr.RED + "Nota Inválida!")
                print()
            
            else:
                verificacao = True
            
        notas.append(nota_cadastrar)
        print()
        print(fr.LIGHTGREEN_EX + "Nota Cadastrada Com Sucesso!")
        print()
        print(fr.LIGHTWHITE_EX + "-----//-----")
        print()
    
    elif opcao == 2:
        exibindo = False
        while exibindo == False:
            print(fr.LIGHTWHITE_EX + "Menu de Opções:")
            print(fr.WHITE + "Notas em Ordem Crescente (1) \nQuantidade de Notas (2) \nMédia das Notas (3) \nMaior e Menor Notas (4) \nVoltar (0)")
            print()
            
            opcao_exibir = int(input(fr.LIGHTYELLOW_EX + "Qual opção deseja escolher? "))
            print()
            print(fr.LIGHTWHITE_EX + "-----//-----")
            print()
            
            if opcao_exibir != 0 and opcao_exibir != 1 and opcao_exibir != 2 and opcao_exibir != 3 and opcao_exibir != 4:
                print(fr.RED + "Opção Inválida")
                print()
                print(fr.LIGHTWHITE_EX + "-----//-----")
                print()
                
            elif opcao_exibir == 1:
                notas.sort()
                notas_crescente = " ".join(map(str, notas))
                print(fr.LIGHTGREEN_EX + f"Estas são suas notas: \n" + fr.LIGHTCYAN_EX + f"\n{notas_crescente}")
                print()
                print(fr.LIGHTWHITE_EX + "-----//-----")
                print()
                exibindo = True
                
            elif opcao_exibir == 2:
                quantidade = len(notas)
                media = sum(notas) / quantidade
                acima_media = 0
                abaixo_media = 0
                for nota in notas:
                    if nota >= media:
                        acima_media += 1
                    else:
                        abaixo_media += 1
                print(fr.LIGHTGREEN_EX + "Total: " + fr.LIGHTCYAN_EX + f"{quantidade}" + fr.LIGHTGREEN_EX + " | Abaixo Da Média: " + fr.LIGHTCYAN_EX + f"{abaixo_media}" + fr.LIGHTGREEN_EX + " | Acima Da Média: " + fr.LIGHTCYAN_EX + f"{acima_media}")
                print()
                print(fr.LIGHTWHITE_EX + "-----//-----")
                print()
                exibindo = True
                
            elif opcao_exibir == 3:
                media = sum(notas) / len(notas)
                print(fr.LIGHTGREEN_EX + "Sua média é " + fr.LIGHTCYAN_EX + f"{media:.2f}")
                print()
                print(fr.LIGHTWHITE_EX + "-----//-----")
                print()
                exibindo = True
                
            elif opcao_exibir == 4:
                maior = max(notas)
                menor = min(notas)
                print(fr.LIGHTGREEN_EX + "Sua maior nota é " + fr.LIGHTCYAN_EX + f"{maior}" + fr.LIGHTGREEN_EX + "| Sua menor nota é " + fr.LIGHTCYAN_EX + f"{menor}")
                print()
                print(fr.LIGHTWHITE_EX + "-----//-----")
                print()
                exibindo = True
            else:
                exibindo = True
    else:
        break