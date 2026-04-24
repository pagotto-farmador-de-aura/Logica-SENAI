from datetime import datetime as dt

def mensagem(nome):
    hora_atual = dt.now().hour
    minutos_atual = dt.now().minute
    hora = hora_atual + (minutos_atual / 100)
    if hora < 5.01:
        msg = f"Boa madrugada, {nome}"
    elif hora >= 5.01 and hora < 12.01:
        msg = f"Bom dia, {nome}"
    elif hora >= 12.01 and hora < 19.01:
        msg = f"Boa tarde, {nome}"
    else:
        msg = f"Boa noite, {nome}"
    return msg

def conversor_fahrenheit(temp_celsius):
    temp_fahrenheit = temp_celsius * 1.8 + 32
    return temp_fahrenheit

def conversor_kelvin(temp_celsius):
    temp_kelvin = temp_celsius + 273
    return temp_kelvin

def indice_massa_corporal():
    altura = float(input("Qual é a sua altura? (em m) "))
    massa = float(input("Qual o seu peso? (em kg) "))
    imc = massa / (altura * altura)
    if imc < 18.5:
        return "Magreza"
    elif imc >= 18.5 and imc <= 24.9:
        return "Normal"
    elif imc >= 25 and imc <= 29.9:
        return "Sobrepeso"
    else:
        return "Obesidade"