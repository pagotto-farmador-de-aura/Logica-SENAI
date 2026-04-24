from funcoes_aula5 import conversor_fahrenheit as cf
from funcoes_aula5 import conversor_kelvin as ck

temperatura = float(input("Favor informar a temperatura em C° "))
print(f"A temperatura em F° é {cf(temperatura)}")
print(f"A temperatura em K° e {ck(temperatura)}")