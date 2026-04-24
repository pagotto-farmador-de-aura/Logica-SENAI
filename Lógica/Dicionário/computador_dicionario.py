computadores = []
nomes = []

class OpcaoForaDeAlcanceError(Exception):
    pass

def adicionar_computador():
    computador = {}
    computador["nome"] = input("Digite o nome (para identificação) do seu computador. Digite o modelo se for um notebook: ")
    computador["processador"] = input("Digite o processador do seu computador: ")
    while True:
        try:
            computador["armazenamento"] = int(input("Digite o armazenamento (em GB) no seu computador: "))
        except ValueError:
            print("Digite Apenas A Quantidade em GB")
        else:
            break
    while True:
        try:
            computador["ram"] = int(input("Digite a memória RAM (em GB) no seu computador: "))
        except ValueError:
            print("Digite Apenas A Quantidade em GB")
        else:
            break
    computador["video"] = input("Digite a placa de vídeo do seu computador: ")
    while True:
        try:
            computador["vram"] = int(input("Digite a memória RAM dedicada (em GB) da sua placa de vídeo: "))
        except ValueError:
            print("Digite Apenas A Quantidade em GB")
        else:
            break
    computadores.append(computador)
    nomes.append(computador["nome"])
    print()

def listar_computadores():
    print("Estes São Os Computadores Adicionados: ")
    print()
    for indice, computador in enumerate(computadores):
        print(f"{indice + 1}. {nomes[indice]}")
    print()

def mostrar_quantidade_total():
    print("Esta É A Quantidade Total De Características Adicionadas Ao Seu Computador:")
    print()
    print(len(computadores))
    print()

def mostrar_caracteristicas():
    while True:
        print("Menu de Computadores:")
        for indice, computador in enumerate(nomes):
            print(f"{indice + 1}. {computador}")
        print()
        try:
            opcao = int(input("Digite O Número Correspondente Ao Computador Desejado: "))
            if opcao <= 0 or opcao > len(nomes):
                raise OpcaoForaDeAlcanceError
        except ValueError:
            print("Digite Apenas O Número Correspondente Ao Computador Desejado")
        except OpcaoForaDeAlcanceError:
            print(f"Digite Apenas Números de 1 a {len(nomes)}")
        else:
            print(f"As Características Do {computadores[opcao - 1].get('nome')} são:")
            for chave, valor in computadores[opcao - 1].items():
                print(f"{chave.capitalize()}:", valor)
            print()
            break

while True:
    print("Menu de Opções")
    print()
    print("1. Adicionar Computador \n2. Listar Todos Os Computadores \n3. Mostrar Quantidade Total De Computadores \n4. Mostrar Características Do Computador \n0. Sair")
    print()
    
    try:
        opcao = int(input("Digite a opção desejada: "))
        print()
        
        if opcao < 0 or opcao > 4:
            raise OpcaoForaDeAlcanceError
    except ValueError:
        print("Digite apenas o número referente à opção desejada")
        print()
    except OpcaoForaDeAlcanceError:
        print("Digite Apenas Um Número De 0 a 4")
        print()
    else:
        if opcao == 1:
            adicionar_computador()
        elif opcao == 2:
            listar_computadores()
        elif opcao == 3:
            mostrar_quantidade_total()
        elif opcao == 4:
            mostrar_caracteristicas()
        else:
            break