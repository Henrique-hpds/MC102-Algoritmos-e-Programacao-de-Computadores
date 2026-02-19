q = int(input())  # Quantidade de frascos com as soluções
T = float(input())  # Taxa de Vibranium
C = int(input())  # Constante do solvente
n = int(input())  # Constante da progressão aritmética

V = [T+T*C]  # quantidade de Vib por frasco
Vp = 0

for i in range(1, q+1):  # calcula a qunat de Vib / frasco (V[i])
    V.append(T*i + T*C)  # e a soma parcial desses valores (Vp)
    Vp += V[i]
    print(i, "%.2f" % V[i], "%.2f" % Vp)

Vt = Vp
print("%.2f" % Vt)

m = 0
soma = 0
while 1:
    soma += n
    if soma > Vt:
        break
    m += 1
    print(soma)

print(m)
print("BATERIA DE TESTES TERMINADA")
