def calcula_det(matriz: list) -> int:

    if len(matriz) == 2:
        return matriz[0][0] * matriz[1][1] - matriz[0][1] * matriz[1][0]
    
    det_parcial = 0
    
    for excluir in range(len(matriz[0])):
    
        submatriz = list()
        
        for j in range(1,len(matriz)):
            
            linha = list()
            
            for l in range(len(matriz[j])):
                if excluir == l:
                    continue
                linha.append(matriz[j][l])
            
            submatriz.append(linha)
        det_parcial += matriz[0][excluir] * (-1)**excluir * calcula_det(submatriz)
        
    return det_parcial

def main():
        
    q_matrizes = int(input())
    tam = int(input())

    det_final = 1

    for _ in range(q_matrizes):
        det_final *= calcula_det([list(map(int,input().split(maxsplit=tam))) for _ in range(tam)])
        
    if q_matrizes == 0:
        det_final = 0

    print("Após as ",q_matrizes, " transformações, o objeto ",tam,"-dimensional teve o volume multiplicado no valor ",det_final, ".", sep='')
    
    
if __name__ == '__main__':
    main()