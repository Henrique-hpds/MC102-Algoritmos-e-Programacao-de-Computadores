# Fotos Homem Aranha


def formata_entrada(fotos: list) -> str:
    '''remove o "/" da entrada e separa as duas últimas e retorna o que será removido'''
    separado = fotos[-1].split("/ ")
    del fotos[-1]
    fotos.append(separado[0])
    return separado[1]


def verifica_proximo(fotos: list, i: int) -> int:
    '''
    utiliza recursão para ver quantas vezes uma palavra aparece em seguida na lista
    
    chamada pela função 'aparece_mais_consecultivo'
    '''
     # i + 1 estoura o limite da lista no final
    if i == len(fotos) - 1:
        return 1
    
    retorno = 1
    
    if fotos[i] == fotos [i+1]:
        retorno += verifica_proximo(fotos, i+1)
    else:
        return 1
    return retorno


def aparece_mais_consecultivo(fotos: list) -> str:
    '''Retorna qual elemento aparece mais vezes de forma consecutiva na lista, além do número de ocorrências'''
    n_mais_aparece = 0 # número de vezes que o resultado parcial apareceu em sequência
    consecutivo = 1 # número de vezes que o caso testado apareceu em sequência
    
    for i in range(len(fotos)):
        consecutivo = verifica_proximo(fotos, i)
        
        if consecutivo > n_mais_aparece:
            mais_aparece = fotos[i]
            n_mais_aparece = consecutivo
            consecutivo = 1
    
    return mais_aparece + ' ' + str(n_mais_aparece)


def n_elementos_unicos(fotos: list) -> int:
    '''Conta quantos elementos únicos existem na lista'''
    ja_foi = list()
    n_unicos = 0
    for i in fotos:
        n_testado = 0
        # n de vezes que o elemento testado aparece
        for j in fotos:
            if i == j and (i not in ja_foi):
                n_testado += 1
                ja_foi.append(i)
            if n_testado > 1:
                break

        if n_testado == 1:
            n_unicos += 1

    return n_unicos


def remove_ocorrencias(remover: str, fotos: list):
    '''Remove todas as ocorrências de determinado elemento da lista'''
    for _ in range(len(fotos)):
        try:
            fotos.remove(remover)
        except ValueError:
            continue


def excluir_repetidos(fotos: list) -> list:
    '''Excluir todos os elementos que se repetem na lista, deixando somente um elemento de cada item'''
    nova_lista = list()
    for i in fotos:
        if i not in nova_lista:
            nova_lista.append(i)
                
    return nova_lista
        


def troca_espacos(fotos: list):
    '''troca os espaços de cada elemento da lista por "-" '''
    for i in range(len(fotos)):
        fotos[i] = fotos[i].split()
        fotos[i] = '-'.join(fotos[i])


def minuscula(fotos: list):
    '''deixa todos os caracteres a partir do 3º da lista minúsculos'''
    for i in range(len(fotos)):
        fotos[i] = fotos[i].split('_')
        fotos[i][1] = fotos[i][1].lower()
        fotos[i] = '_'.join(fotos[i])


def categorizar(fotos: list):
    '''Categoriza as fotos em "HOMEM-ARANHA", "CRIMINOSO" ou "CENA DO CRIME" de acordo com os prefixos, printando as 3 listas no final'''
    HOMEM_ARANHA = list()
    CRIMINOSO = list()
    CENA_DO_CRIME = list()
    for i in fotos:
        prefixo = i.split("_")[0]
        if prefixo == 'HA':
            HOMEM_ARANHA.append(i)
        elif prefixo == 'CR':
            CRIMINOSO.append(i)
        elif prefixo == 'CC':
            CENA_DO_CRIME.append(i)
    print(HOMEM_ARANHA, CRIMINOSO, CENA_DO_CRIME, sep='\n')


def main():
    fotos = list()
    fotos = input().split(', ')

    remover = formata_entrada(fotos)

    print(aparece_mais_consecultivo(fotos))
    print(n_elementos_unicos(fotos))
    
    remove_ocorrencias(remover, fotos)
    fotos = excluir_repetidos(fotos)

    troca_espacos(fotos)
    minuscula(fotos)
    categorizar(fotos)
    
if __name__ == "__main__":
    main()