def ler_especies(quantidade_especies: int):
    for _ in range(quantidade_especies):
        entrada = input().split(maxsplit=4)
        alienigena[int(entrada[0])] = {'nome_especie':entrada[1], 'nome_cientifico': entrada[2], 'caracteristicas':entrada[4].split()}

def comparar_fitas(quantidade_caracteristicas: int):
    
    global lista_caract
    
    for i in range(quantidade_caracteristicas-1):
        caracteristicas.append({'caracteristica': input().split('\r')[0],'fita1': input().split('\r')[0],'fita2': input().split('\r')[0],'mutações': 0})

        for j in range(len(mais_antiga['fita1'])):
        
            comparar_antiga = mais_antiga['fita1'][j] + mais_antiga['fita2'][j]
            comparar_nova = caracteristicas[i]['fita1'][j] + caracteristicas[i]['fita2'][j]
            
            if comparar_nova > comparar_antiga:
                caracteristicas[i]['mutações'] += 1 
        
        lista_caract.append([caracteristicas[i]['mutações'],caracteristicas[i]['caracteristica']])

    lista_caract.append([0,mais_antiga['caracteristica']])
    lista_caract = sorted(lista_caract)
    
    for i in range(len(lista_caract)):
        lista_caract[i][1] = lista_caract[i][1].split("\r")[0]   
    
    
def printar_saida():
    for i in alienigena:
        maior = -1
        for j in alienigena[i]['caracteristicas']:
            
            for k in lista_caract:
                if maior < k[0] and j == k[1]:
                    maior = k[0]
                    
        for l in lista_caract:
            if maior == l[0] :
                dict_printar[i] = l[1]


    for i in lista_caract:

        lista_printar = list()
        
        for j in dict_printar:
            if i[1] == dict_printar[j]:
                lista_printar.append(j)
            
        lista_printar = sorted(lista_printar)

        
        if lista_printar != []:
            print("CARACTERÍSTICA:", i[1])
        
        for i in lista_printar:
            print(i, alienigena[i]['nome_especie'], alienigena[i]['nome_cientifico'])


    
    
quantidade_especies = int(input())
alienigena = dict()

ler_especies(quantidade_especies)

quantidade_caracteristicas = int(input())

mais_antiga = dict()
mais_antiga['caracteristica'] = input().split('\r')[0]
mais_antiga['fita1'] = input().split('\r')[0]
mais_antiga['fita2'] = input().split('\r')[0]

caracteristicas = list()
lista_caract = list()

comparar_fitas(quantidade_caracteristicas)

dict_printar = dict()

printar_saida()