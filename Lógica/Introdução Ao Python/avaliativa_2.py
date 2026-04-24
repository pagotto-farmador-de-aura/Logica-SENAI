#Atividade 2

produto = [input("Qual o nome do produto? "), float(input("E o preço dele? "))]

desconto_5_percent = produto[1] * (1/20)

preco_final = produto[1] - desconto_5_percent

print(f"O produto {produto[0]} recebeu um desconto de R${desconto_5_percent}, o preço final dele é de R${preco_final}")