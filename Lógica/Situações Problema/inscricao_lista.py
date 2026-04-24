# Inscrições Evento Escola

inscritos = []

class OpcaoForaDeAlcance(Exception):
    pass

def Cadastrar_Nome():
    nome = input("Digite o nome a ser cadastrado: ")
    print()
    if nome in inscritos:
        print("Este nome já está presente na lista")
        print()
    else:
        inscritos.append(nome)
        print(f"O nome {nome}, foi inscrito com sucesso")
        print()
        return True

def Exibir_Quantidade_Inscritos():
    print(f"Os total de inscritos é: {len(inscritos)}")
    print()

def Exibir_Inscritos_Crescente():
    print("Os nomes inscritos (em ordem alfabética) são:")
    print()
    inscritos_crescente = []
    for nome in inscritos:
        inscritos_crescente.append(nome)
    inscritos_crescente.sort()
    for nome in inscritos_crescente:
        print(nome)
    print()

def Consultar_Nome():
    nome_consultar = input("Digite o nome a ser consultado: ")
    print()
    if nome_consultar in inscritos:
        removendo = True
        while removendo:
            remover = int(input(f"O nome {nome_consultar} está na lista, deseja removê-lo? (1 para sim, 2 para não) "))
            print()
            try:
                if remover < 1 or remover > 2:
                    raise OpcaoForaDeAlcance
                if remover == 1:
                    inscritos.remove(nome_consultar)
                    print("Nome removido com sucesso")
                    print()
                else:
                    print("O nome não será removido")
                    print()
                break
            except ValueError:
                print("Digite apenas o número relativo à opção desejada")
                print()
            except OpcaoForaDeAlcance:
                print("A Opção Digitada Não Existe")
                print()
    else:
        adicionando = True
        while adicionando:
            adicionar = int(input(f"O nome {nome_consultar} não está na lista, deseja adicioná-lo? (1 para sim, 2 para não) "))
            print()
            try:
                if adicionar < 1 or adicionar > 2:
                    raise OpcaoForaDeAlcance
                if adicionar == 1:
                    inscritos.append(nome_consultar)
                    print("Nome adicionado com sucesso")
                    print()
                else:
                    print("O nome não será adicionado")
                    print()
                break
            except ValueError:
                print("Digite apenas o número relativo à opção desejada")
                print()
            except OpcaoForaDeAlcance:
                print("A Opção Digitada Não Existe")
                print()

while True:
    print("""
Menu de Opções:
1. Cadastrar Nome
2. Exibir Total de Inscritos
3. Exibir Inscritos (Ordem Alfabética)
4. Consultar Nome
0. Sair
    """)
    
    try:
        opcao = int(input("Qual opção deseja escolher? "))
        print()
        if opcao < 0 or opcao > 5:
            raise OpcaoForaDeAlcance
    except ValueError:
        print("Digite Apenas o Número Relativo à Opção Desejada")
        print()
    except OpcaoForaDeAlcance:
        print("A Opção Digitada Não Existe")
        print()
        
    if opcao == 1:
        cadastrando = True
        while cadastrando:
            cadastrado = Cadastrar_Nome()
            if cadastrado == True:
                break

    elif opcao == 2:
        exibindo = True
        while exibindo:
            Exibir_Quantidade_Inscritos()
            break

    elif opcao == 3:
        exibindo_crescente = True
        while exibindo_crescente:
            Exibir_Inscritos_Crescente()
            break

    elif opcao == 4:
        consultando = True
        while consultando:
            Consultar_Nome()
            break
    else:
        break