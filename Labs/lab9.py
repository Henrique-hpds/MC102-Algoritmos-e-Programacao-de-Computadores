# lab 9.2 # agora vai
    
def imprime_mtrx(mtrx: list):
    '''printa a matriz'''
    for i in range(len(mtrx)):
        for j in range(len(mtrx[0])):
            if j != len(mtrx[0]) - 1:
                print(mtrx[i][j],end=' ')
            else:
                print(mtrx[i][j])
                
                
def mtrxcpy(origem: list):
    '''copia a matriz de entrada elemento a elemento'''
    return [[origem[i][j] for j in range(len(origem[i]))] for i in range(len(origem))] 


def sobreescreve_matriz(origem: dict):
    '''põe uma matriz dentro da matriz principal'''
    
    k = 0
    for i in range(origem['coord_supesq'][1], origem['coord_supesq'][1] + origem['altura']):
        l = 0
        for j in range(origem['coord_supesq'][0], origem['coord_supesq'][0] + origem['largura']):

            matriz[i][j] = origem['mtrx'][k][l]
            l+=1
        k+=1
        
def atualiza_selecionada():
    
    k = 0
    for i in range(selecionada['coord_supesq'][1], selecionada['coord_supesq'][1] + selecionada['altura']):
        l = 0
        for j in range(selecionada['coord_supesq'][0], selecionada['coord_supesq'][0] + selecionada['largura']):

            selecionada['mtrx'][k][l] = matriz[i][j]
            l+=1
        k+=1
        
    # if operação == 'recorte':
    #     pass
                
def espelhamento(orientação: str):
    '''espelha a imagem na vertical(v) ou na horizontal(h)'''
    if orientação == 'v':
        for i in range(selecionada['altura'] // 2):
            selecionada['mtrx'][-i-1] , selecionada['mtrx'][i] = selecionada['mtrx'][i], selecionada['mtrx'][-i-1]
           
    elif orientação == 'h':
        for i in range(selecionada['altura']):
            nova_linha = []
            for j in range(selecionada['largura']-1,-1,-1):
                nova_linha.append(selecionada['mtrx'][i][j])
            selecionada['mtrx'][i] = nova_linha
            
    sobreescreve_matriz(selecionada)
    
            
            
def seleção(coord_supesq: list, larg_seleção: int, alt_seleção: int):
    '''seleciona uma submatriz da matriz'''
    selecionada['coord_supesq'] = coord_supesq
    selecionada['largura'] = larg_seleção
    selecionada['altura'] = alt_seleção

    nova = []
    k = 0
    for i in range(selecionada['coord_supesq'][1], selecionada['coord_supesq'][1] + selecionada['altura']):
        nova.append([])
        for j in range(selecionada['coord_supesq'][0], selecionada['coord_supesq'][0] + selecionada['largura']):
            nova[k].append(matriz[i][j])
        k += 1

    selecionada['mtrx'] = mtrxcpy(nova)
    
    
def rotação():
    '''rotaciona a área selecionada em 90° no sentido horario'''

    rotacionada = {'mtrx':[[0 for i in range(selecionada['altura'])] for j in range(selecionada['largura'])], 'coord_supesq': selecionada['coord_supesq'], 'largura': selecionada['altura'] , 'altura': selecionada['largura']} # dimensões invertidas em relação à original
    zerada = {'mtrx':[['000' for i in range(selecionada['largura'])] for j in range(selecionada['altura'])],'coord_supesq': selecionada['coord_supesq'], 'largura': selecionada['largura'] , 'altura': selecionada['altura'] }
    
    for i in range(selecionada['altura']):
        for j in range(selecionada['largura']):
            rotacionada['mtrx'][j][len(selecionada['mtrx'])-1-i] = selecionada['mtrx'][i][j]

    # põe zeros
    if selecionada['altura'] > selecionada['largura']:
        for i in selecionada['mtrx'][-1]:
            i = '000'
        sobreescreve_matriz(zerada)       
        
    elif selecionada['altura'] < selecionada['largura']:
        for i in selecionada['mtrx']:
            i[-1] = '000'
        sobreescreve_matriz(zerada)       
    
    sobreescreve_matriz(rotacionada)
      
    
def cópia(coluna_inicial: int, linha_inicial: int):
    k = 0
    for i in range(linha_inicial,linha_inicial + selecionada['altura']):
        l = 0
        for j in range(coluna_inicial,coluna_inicial + selecionada['largura']):
            matriz[i][j] = selecionada['mtrx'][k][l]
            l += 1
        k += 1
        
def apaga_antiga():

    zerada = {'mtrx':[['000' for i in range(selecionada['largura'])] for j in range(selecionada['altura'])],'coord_supesq': selecionada['coord_supesq'], 'largura': selecionada['largura'] , 'altura': selecionada['altura'] }
    sobreescreve_matriz(zerada)
    


largura, altura = [int(i) for i in input().split()]
n_operações = int(input())
matriz = [list(input().split()) for _ in range(altura)]
selecionada = {'mtrx': matriz,'coord_supesq':[0,0],'largura': len(matriz[0]), 'altura': len(matriz) }

for _ in range(n_operações):
    
    entrada = input().split()
    
    if entrada[0] == 'espelhamento': # ok
        espelhamento(entrada[1])

    elif entrada[0] == 'rotacao':
        rotação()
    
    elif entrada[0] == 'selecao': # ok
        seleção([int(entrada[1]), int(entrada[2])], int(entrada[3]), int(entrada[4]))

    elif entrada[0] == 'recorte': # ok
        apaga_antiga()
        cópia(int(entrada[1]), int(entrada[2]))
    
    elif entrada[0] == 'copia': # ok
        cópia(int(entrada[1]), int(entrada[2]))
    
    atualiza_selecionada()

imprime_mtrx(matriz)
