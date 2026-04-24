"""
Configuração básica do código até a configuração da biblioteca colorama
"""

# Importação das bibliotecas
from colorama import Fore as fr
from colorama import init

# Configura o colorama para resetar as cores após o uso
init(autoreset = True)

""" ################################################## """
"""
Definição das funções, classes, e lista do código
"""

""" Lista """

# Declara a lista de notas vazia
notas = []

"""-----//-----"""

""" Classes """

# Define as exceções personalizadas usando 'class'
# Contém a repetição excessiva da exceção genérica "Exception"
# Define classes e dá a herança da exceção genérica

# Define uma classe para caso o usuário queira exibir notas mesmo sem possuir notas cadastradas
class SemNotasCadastradasError(Exception):
    pass

# Define uma classe para caso o usuário tente cadastrar uma nota fora do alcance de 0 a 100
class NotaForaDoAlcanceError(Exception):
    pass

# Define uma classe para caso o usuário tente selecionar uma opção que não existe
class OpcaoInexistenteError(Exception):
    pass

"""-----//-----"""

""" Funções """

# Cria uma função para melhorar a estética no terminal ao mesmo tempo que evita uso desnecessário de linhas de código
def separar_texto_linha():
    print()
    print(fr.LIGHTWHITE_EX + "-----//-----")
    print()

# Cria a primeira função principal do código
# Dá o usuário a capacidade de escolher entre cadastro e exbição de notas
def solicitar_opcao():
    # Variável 'solicitando' como verdadeira para alimentar o loop while e manter o código mais legível
    solicitando = True
    while solicitando:
        # Menu de opções
        print(fr.LIGHTWHITE_EX + "Menu de Opções:")
        print(fr.WHITE + "Cadastrar (1) \nExibir Notas (2) \nSair (0)")
        print()
        
        # Armazena a opção do usuário em uma váriavel
        # Usa Try Except para verificar se a opção escolhida é válida
        try:
            opcao = int(input(fr.LIGHTYELLOW_EX + "Qual opção deseja escolher? "))
            separar_texto_linha()
        
            if opcao != 0 and opcao != 1 and opcao != 2:
                raise OpcaoInexistenteError
        
        # ValueError para erro na conversão da resposta do usuário para número
        except ValueError:
            separar_texto_linha()
            print(fr.RED + "Digite Apenas O Número Referente À Opção Desejada")
            separar_texto_linha()
        
        # OpcaoInexistente para divergência entre a resposta convertida do usuário e os valores aceitos pelo código
        except OpcaoInexistenteError:
            print(fr.RED + "Opção Inválida! Digite Uma Opção de 0 a 2")
            separar_texto_linha()
        
        # É executado caso nenhuma exceção tenha ocorrido
        else:
            # Retorna o valor escolhido pelo usuário e interrompe o loop while
            return opcao

# Cria a segunda função principal do código
# Realiza o cadastro das notas na lista de notas
def cadastrar():
    # Variável 'verificacao' para alimentar o loop while e manter o código mais legível
    verificacao = True
    while verificacao:
        
        # Armazena a nota que o usuário deseja cadastrar em uma variável
        # Usa Try Except para verificar se a nota digitada é válida
        try:
            nota_cadastrar = int(input(fr.LIGHTYELLOW_EX + "Qual nota deseja cadastrar? "))
        
            if nota_cadastrar < 0 or nota_cadastrar > 100:
                raise NotaForaDoAlcanceError
        
        # ValueError para erro na conversão de texto para número inteiro
        except ValueError:
            separar_texto_linha()
            print(fr.RED + "Digite Apenas Números Inteiros. Ex.: 100")
            separar_texto_linha()
        
        # NotaForaDoAlcanceError para divergência entre a nota dada pelo usuário, a nota máxima e a nota mínima
        except NotaForaDoAlcanceError:
            separar_texto_linha()
            print(fr.RED + "Nota Inválida! Digite Apenas Notas de 0 a 100")
            separar_texto_linha()
        
        # É executado caso nenhuma exceção tenha ocorrido
        else:
            # Adiciona a nota à lista de notas e encerra o loop while
            notas.append(nota_cadastrar)
            separar_texto_linha()
            print(fr.LIGHTGREEN_EX + "Nota Cadastrada Com Sucesso!")
            separar_texto_linha()
            break

# Cria a terceira função principal do código
# Exibe as notas já cadastradas
def exibir():
    # Variável 'exibindo' para alimentar o loop while e manter o código mais legível
    exibindo = True
    while exibindo:
        # Menu de opções
        # Como o usuário deseja visualizar suas notas armazenadas
        print(fr.LIGHTWHITE_EX + "Menu de Opções:")
        print(fr.WHITE + "Notas em Ordem Crescente (1) \nQuantidade de Notas (2) \nMédia das Notas (3) \nMaior e Menor Notas (4) \nVoltar (0)")
        print()
        
        # Armazena a opção do usuário em uma variável
        # Usa Try Except para verificar se a opção é válida
        try:
            opcao_exibir = int(input(fr.LIGHTYELLOW_EX + "Qual opção deseja escolher? "))
            separar_texto_linha()
            
            if opcao_exibir != 0 and opcao_exibir != 1 and opcao_exibir != 2 and opcao_exibir != 3 and opcao_exibir != 4:
                raise OpcaoInexistenteError

        # ValueError para erro na conversão da resposta do usuário para número
        except ValueError:
            separar_texto_linha()
            print(fr.RED + "Digite Apenas O Número Referente À Opção Desejada")
            separar_texto_linha()
        
        # OpcaoInexistenteError para divergência entre a opção escolhida pelo usuário e a quantidade de opções
        except OpcaoInexistenteError:
            print(fr.RED + "Opção Inválida! Digite Uma Opção de 0 a 4")
            separar_texto_linha()
        
        # É executado caso nenhuma exceção tenha ocorrido
        else:
            # Chama a função para exibir em ordem crescente
            if opcao_exibir == 1:
                exibir_crescente()
            
            # Chama a função para exibir a quantidade de notas totais, abaixo e acima da média
            elif opcao_exibir == 2:
                exibir_abaixo_acima()

            # Chama a função para exibir a média do usuário
            elif opcao_exibir == 3:
                exibir_media()
            
            # Chama a função para exibir a maior nota e a menor nota do usuário
            elif opcao_exibir == 4:
                exibir_maior_menor()
            
            # Quebra o loop while caso o usuário tenha escolhido a opção "Voltar"
            else:
                break


# Cria subfunções para a função principal "exibir"
# 1. Exibe as notas em ordem crescente
def exibir_crescente():
    # Organiza a lista de notas em ordem crescente
    notas.sort()
    
    # Cria uma string equivalente a junção de todas as notas dentro da lista de notas, excluindo caracteres desnecessários
    notas_crescente = " ".join(map(str, notas))
    
    # Imprime as notas em ordem crescente
    print(fr.LIGHTGREEN_EX + f"Estas são suas notas: \n" + fr.LIGHTCYAN_EX + f"\n{notas_crescente}")
    separar_texto_linha()



# 2. Exibe as quantidade total de notas, as que estão acima da média e as que estão abaixo da média
def exibir_abaixo_acima():
    # Cria uma variável com a quantidade de notas na lista de notas, mantendo o código legível
    quantidade = len(notas)
    
    # Calcula a média da nota dos usuários
    media = sum(notas) / quantidade
    
    # Cria as variáveis das quantidades de notas abaixo e acima da média
    acima_media = 0
    abaixo_media = 0
    
    # Utiliza um loop for para verificar quantas notas estão acima e quantas estão abaixo da média
    for nota in notas:
        if nota >= media:
            acima_media += 1
        else:
            abaixo_media += 1
    
    # Mostra a quantidade total de notas, a quantidade de notas abaixo da média e a quantidade de notas acima da média
    print(fr.LIGHTGREEN_EX + "Total: " + fr.LIGHTCYAN_EX + f"{quantidade}" + fr.LIGHTGREEN_EX + " | Abaixo Da Média: " + fr.LIGHTCYAN_EX + f"{abaixo_media}" + fr.LIGHTGREEN_EX + " | Acima Da Média: " + fr.LIGHTCYAN_EX + f"{acima_media}")
    separar_texto_linha()



# 3. Exibe a média das notas
def exibir_media():
    # Calcula a média das notas do usuário
    media = sum(notas) / len(notas)
    
    # Mostra a média do usuário
    print(fr.LIGHTGREEN_EX + "Sua média é " + fr.LIGHTCYAN_EX + f"{media:.2f}")
    separar_texto_linha()



# 4. Exibe a maior e a menor nota
def exibir_maior_menor():
    # Armazena a maior e a menor nota em variáveis para deixar o código mais legível
    maior = max(notas)
    menor = min(notas)
    
    # Mostra a maior e a menor nota
    print(fr.LIGHTGREEN_EX + "Sua maior nota é " + fr.LIGHTCYAN_EX + f"{maior}" + fr.LIGHTGREEN_EX + "| Sua menor nota é " + fr.LIGHTCYAN_EX + f"{menor}")

""" ################################################## """
"""
Loop Principal do Código
"""

while True:
    opcao = solicitar_opcao()
    if opcao == 1:
        cadastrar()
    elif opcao == 2:
        try:
            if len(notas) == 0:
                raise SemNotasCadastradasError
        except SemNotasCadastradasError:
            print(fr.RED + "Você Não Possui Notas Cadastradas Para Exibir!")
            separar_texto_linha()
        else:
            exibir()
    else:
        break