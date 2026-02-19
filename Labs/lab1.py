# programa que calcula o desconto do cliente

# dia_mes % 7 == 0 --> 50%
# else if sexta --> 25%
# else p -= dia_mes

from os import sep

dia_mes = int(input())
dia_semana = str(input())
valor_compra = float(input())

if dia_mes % 7 == 0:
    valor_compra /= 2 # 50%
elif dia_semana == 'sexta-feira':
    valor_compra *= 0.75 # 1 - 25%
else:
    valor_compra -= dia_mes
    if valor_compra < 0:
        valor_compra = 0
    
print("%.2f" % valor_compra)

if dia_semana == 'segunda-feira':
    print("É um dia terrível, você não devia ter saído da cama.")
elif dia_semana == "sábado" or dia_semana == 'domingo':
    print("Agradecemos a preferência, tenha um ótimo fim de semana!")
else:
    print("Agradecemos a preferência, tenha uma ótima ", dia_semana,"!", sep = '' )