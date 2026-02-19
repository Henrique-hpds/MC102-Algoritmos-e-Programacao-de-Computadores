# Padaria do seu Zeferino

from datetime import datetime, timedelta


class operação:
    ''' realiza as operações chamadas pelo usuário '''

    def estoque(n_produtos: int):
        ''' insere ou remove um produto'''
        
        entrada = input().split()
        modo_operação = int(entrada[0])  # 0-inserção 1-remoção
        nome = entrada[1]
        quantidade = int(entrada[2])

        if modo_operação == 0:
            # inserção
            produto = {'quantidade': 0, 'categoria': '', 'preço': 0.0, 'vencimento': 0}

            produto['quantidade'] = quantidade
            produto['categoria'] = entrada[3]
            produto['preço'] = float(entrada[4])
            produto['vencimento'] = datetime.strptime(entrada[5],'%d%m%Y')

            estoque[nome] = produto

        elif modo_operação == 1:
            # remoção
            try:
                if estoque[nome]['quantidade'] >= quantidade:
                    estoque[nome]['quantidade'] -= quantidade
                    print("SUCCESS")
                else:
                    print("ERROR")
            except KeyError:
                print("ERROR")
            

    def caixa():
        '''retira a quantidade de produtos vendidos do estoque'''
        entrada = input().split()
        nome = entrada[0]
        quantidade = int(entrada[1])
        
        estoque[nome]['quantidade'] -= quantidade
        return estoque[nome]['preço'] * quantidade # parcela a ser somada no saldo total

    def relatorio_fim():
        '''printa o estoque, o saldo, os produtos que precisam de reposição e os que em breve vencerão(promoção)'''
        data_operação = datetime.strptime(input(),'%d%m%Y')
        
        print("* ESTOQUE")
        
        lista_categorias = list()
        
        for i in estoque:
            if estoque[i]['categoria'] not in lista_categorias and estoque[i]['quantidade'] > 0:
                lista_categorias.append(estoque[i]['categoria'])
                
        lista_categorias = sorted(lista_categorias)
        
        for i in lista_categorias:
            print("-", i)
            lista_produtos = list()
            for j in estoque:
                if i == estoque[j]['categoria'] and j not in lista_produtos:
                    lista_produtos.append(j)
            lista_produtos = sorted(lista_produtos)
            for j in lista_produtos:
                if estoque[j]['quantidade'] > 0:
                    print(j, estoque[j]['quantidade'])
                
        print("* SALDO %.2f" %saldo)
        
        reposição = list()
        vencerão = list()
        
        for i in estoque:
            if estoque[i]['quantidade'] == 0:
                reposição.append(i)
            if estoque[i]['vencimento'] < data_operação + timedelta(days= 7) and estoque[i]['quantidade'] > 0:
                vencerão.append(i)
                
                
        if len(reposição) > 0:
            print("* REPOSICAO", *reposição, sep = '\n')
        if len(vencerão) > 0:
            print("* PROMOCAO", *vencerão, sep = '\n')
            
        

saldo = 0
estoque = dict()
modo = 3  # nenhum modo
while modo != 0:
    # 1-estoque 2-caixa 0-relatório/fim
    modo = int(input())

    if modo == 1:
        n_produtos = int(input())
        for _ in range(n_produtos):
            operação.estoque(n_produtos)
    elif modo == 2:
        n_produtos = int(input())
        for _ in range(n_produtos):
            saldo += operação.caixa()
    elif modo == 0:
        operação.relatorio_fim()
