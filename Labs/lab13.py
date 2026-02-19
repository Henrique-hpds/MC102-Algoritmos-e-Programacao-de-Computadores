def arruma_nomes(atual: str , dict_entradas: dict, raiz: str):
    atual_2 = atual
    if atual == raiz:
        return raiz
    while '¨' in atual_2:
        # tira a diferenciação do dicionário
        atual_2 = atual_2[0:-1]
    return arruma_nomes(dict_entradas[atual], dict_entradas, raiz) + '_' + atual_2

def main():
    entrada = input().split()
    pasta_raiz = entrada[0]
    n_nomes = int(entrada[1])
    
    dict_entradas = dict()
    
    n_repetições = 0
    
    for _ in range(n_nomes):
        entrada = input().split()
        if entrada[0] in dict_entradas:
            # faz o dicionario distinguir arquivos iguais
            n_repetições += 1
            dict_entradas[entrada[0] + '¨'*n_repetições] = entrada[1]          
        else:
            dict_entradas[entrada[0]] = entrada[1]
    
    for i in dict_entradas:
        print(arruma_nomes(i, dict_entradas, pasta_raiz))
    
    
if __name__ == '__main__':
    main()