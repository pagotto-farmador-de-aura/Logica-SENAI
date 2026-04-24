# Criar um dicionário
# Chave: Valor
# Chave sempre entre aspas e em minúsculo
aluno = {
    "nome": "Pagotto",
    "idade": 15,
    "serie": "Segundo Médio",
    "altura": 1.7
    }

print(aluno)

# Adicionar um campo/característica

aluno["genero"] = "Masculino"
aluno["cidade"] = "Guararapes"

print(aluno)

# Exibir um dicionário

for chave, valor in aluno.items():
    print(f"{chave.capitalize()}:", valor)

# Exibir uma característica

print(aluno["nome"])

# Input dicionário

nome = input("Digite seu nome: ")

aluno["nome"] = nome

print(aluno["nome"])