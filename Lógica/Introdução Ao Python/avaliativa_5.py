#Atividade 5

distancia_total = 800
distancia_percorrida = 90
distancia_restante = distancia_total - distancia_percorrida

km_litro = 7
litros_restantes = 10
km_restantes = km_litro * litros_restantes

distancia_faltante = distancia_restante - km_restantes
litros_faltantes = distancia_faltante / km_litro

preco_litro = 6.9
preco_total = litros_faltantes * preco_litro

print(f"O carro vai precisar abastecer mais {litros_faltantes} litros, custando um total de R${preco_total} em gasolina")