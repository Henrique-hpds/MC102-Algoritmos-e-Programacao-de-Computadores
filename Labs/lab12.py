from dataclasses import dataclass
from recipes_decimal import pi
from decimal import Decimal

PI = pi()
ERRO = Decimal(1e-32)

@dataclass
class Planeta:
    nome: str
    distancia: Decimal # y do enunciado

def busca_binaria(dist,a,b,c,d):

    esq = Decimal(0)
    dir = Decimal(50)
    
    while abs(esq - dir) >= ERRO:
        x_chute = Decimal((esq + dir) / 2)
        
        y = formula_medonha(a,b,c,d,x_chute)
        
        if abs(y - dist) <= ERRO:
            return x_chute
        
        if  y < dist:
            esq = x_chute
        else:
            dir = x_chute
            
    return x_chute
    

def zeta(b,x):
    somatorio = 0
    for i in range(1,101):
        somatorio += 1/(i**(b*x + PI))
    return somatorio

def formula_medonha(a,b,c,d,x) -> Decimal:
    # Ela é medonha mesmo, cudado!!!
    return (PI + a*Decimal.exp(x) - zeta(b,x)) / (Decimal.exp(-Decimal.sqrt(c * x)) + d*(2 * PI**3 - x))


n_rotas = int(input())

while n_rotas != 0:
    lista_planetas = list()

    for i in range(n_rotas):
        lista_planetas.append(Planeta(input(),Decimal(input())))

    a = Decimal(input())
    b = Decimal(input())
    c = Decimal(input())
    d = Decimal(input())
    n_rotas = int(input())

    maxima_distancia_possivel = formula_medonha(a,b,c,d,Decimal(50))

    maior_planeta = ''
    maior_distancia = Decimal(0)
    grau = True
    for i in lista_planetas:
        if i.distancia <= maxima_distancia_possivel:
            grau = False
        else:
            continue
        
        if maior_distancia < i.distancia:
            maior_planeta = i.nome
            maior_distancia = i.distancia
            
    
    resposta = busca_binaria(maior_distancia,a,b,c,d)

    if grau == True:
        if n_rotas != 0:
            print("GRAU~~")
        else:
            print("GRAU~~", end = '')
        continue
    
    if n_rotas != 0:
        print(maior_planeta, f'{resposta:.28f}', sep = '\n')
    else:
        print(maior_planeta, f'{resposta:.28f}', sep = '\n', end = '')