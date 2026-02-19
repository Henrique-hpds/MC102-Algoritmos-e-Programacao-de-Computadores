# Homem Aranha Arquivos

def md_leitores() -> str:
    media = 0
    for i in dict_arquivos:
        media += int(dict_arquivos[i]['qtdLeitores'])
    return str(int(media/n_arquivos))

def noticia_mais_leitores() -> str:
    leitores = list()
    for i in dict_arquivos:
        leitores.append(int(dict_arquivos[i]['qtdLeitores'])) 
    
    maior = max(leitores)
    
    for i in dict_arquivos:
        if maior == int(dict_arquivos[i]['qtdLeitores']):
            return '"%s"' % dict_arquivos[i]['titulo'] + ' ' + str(maior)
    
def titulo_mais_leitores_finais() -> str:
    leitores = list()
    for i in dict_arquivos:
        leitores.append(int(dict_arquivos[i]['qtdLeitoresFinal'])) 
    
    maior = max(leitores)
    
    for i in dict_arquivos:
        if maior == int(dict_arquivos[i]['qtdLeitoresFinal']):
            return '"%s"' % dict_arquivos[i]['titulo'] + ' ' + str(maior)

def md_qtd_cliques() -> str:
    media = 0
    for i in dict_arquivos:
        media += int(dict_arquivos[i]['qtdCliques'])
    return str(int(media/n_arquivos))

def maior_tempo_medio() -> str:
    tempos = list()
    for i in dict_arquivos:
        tempos.append(int(dict_arquivos[i]['tempo'])) 
        
    return str(max(tempos))

def md_qtd_paragrafos() -> str:
    quebras_linha = list()
    for i in dict_arquivos:
        n_quebras = 0
        for j in dict_arquivos[i]['noticia']:
            n_quebras += j.count('\n')
        quebras_linha.append(n_quebras)
 
    return str(int(sum(quebras_linha)/len(quebras_linha)))


def leitura():
    for _ in range(n_arquivos):
        with open(input(),'r') as arq:
            dict_arquivos[arq.name] = dict()
            
            for l in arq:
                # leitura
                entrada = l.split(': ',maxsplit=1)
                entrada[1] = entrada[1][:-1]
                
                if entrada[0] == 'noticia':
                    resto = arq.read()
                    entrada[1] += '\n' + resto
                    dict_arquivos[arq.name][entrada[0]] = entrada[1]
                    break
                else:
                    dict_arquivos[arq.name][entrada[0]] = entrada[1]

            relatorio_individual(arq)

            arq.close()
        
def relatorio_individual(arq):
    with open('relatorio_' + dict_arquivos[arq.name]['nId'] + '.txt','w') as rel:
        
        rel.write('nId: ' + dict_arquivos[arq.name]['nId'] + '\n')
        rel.write('qtdLeitores: ' + dict_arquivos[arq.name]['qtdLeitores'] + '\n')
        rel.write('qtdLeitoresFinal: ' + dict_arquivos[arq.name]['qtdLeitoresFinal'] + '\n')
        rel.write('qtdCliques: ' + dict_arquivos[arq.name]['qtdCliques'] + '\n')
        rel.write('tempo: ' + dict_arquivos[arq.name]['tempo'])
            
        rel.close()
        
def relatorio_final():
    with open('relatorio_final.txt','w') as final:
    
        final.write(md_leitores() + '\n')
        final.write(noticia_mais_leitores() + '\n')
        final.write(titulo_mais_leitores_finais() + '\n')
        final.write(md_qtd_cliques() + '\n')
        final.write(maior_tempo_medio()+ '\n')
        final.write(md_qtd_paragrafos())
        
        final.close()


n_arquivos = int(input())
dict_arquivos = dict()

leitura()
relatorio_final()