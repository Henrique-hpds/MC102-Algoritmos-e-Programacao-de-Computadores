# Sarah x Clone 2.0
from dataclasses import dataclass


@dataclass
class Sala:
    '''
    gera as salas que o bot pode percorrer
    
    cada sala tem 4 outras salas vizinhas
    '''
    numero: int
    item: str
    vizinhas: list


@dataclass
class Personagem:
    '''
    gera as personagens do jogo
    
    nesse jogo em especial, não houve necessidade de criar um clone com essa classe, pois só foi necessário ver a sua sala inicial
    '''
    sala_atual: Sala
    iventario: list
    movimentos: list


class leitura:
    ''' auxilia na leitura de algumas entradas para não poluir o código principal '''
    
    def ler_salas(n_salas: int):
        ''' 
        -> auxilia na leitura das salas
        
        -> insere as novas salas no final da lista 'sala'
        
        -> formato Sala(numero, item, vizinhas)
        
        -> cada nova sala tem como item padrão a string '-', que significa que a sala não tem item
        '''
        for _ in range(n_salas):
            entrada = input().split()
            sala.append(Sala(int(entrada[0]), "-", [int(entrada[1]), int(entrada[2]), int(entrada[3]), int(entrada[4])]))

    def ler_itens(n_itens: int):
        '''
        -> auxilia na leitura dos itens de cada sala
        
        -> altera o elemento item de cada sala de acordo com o número da sala 
        '''
        for _ in range(n_itens):
            entrada = input().split()
            sala[int(entrada[0])].item = entrada[1]

    def ler_mov_bot() -> list:
        '''
        -> auxilia na leitura da rota do bot pelas salas
        
        -> retorna a lista de movimentos com cada elemento convertido em int
        '''
        entrada = input().split()
        for i in range(len(entrada)):
            entrada[i] = int(entrada[i])
        return entrada


class imprimir:
    ''' imprime algumas saídas padrões do jogo, principalmente as que têm mais de uma linha, para não poluir o código principal '''

    def init_msg():
        '''imprime a mensagem inicial do jogo'''
        
        print("Bem-vindo as Aventuras de Sarah 2.0",
              "Sarah acorda no saguão do antigo castelo de sua família,ela tem a oportunidade única de derrotar o seu clone maligno que se apoderou do reino.",
              "Para isso ela deve encontrar o baú da sua família que contém a espada mágica que apenas a verdadeira herdeira pode utilizar.",
              "Na sala onde está Sarah vê várias portas. Qual é a sua próxima ação?", sep='\n')

    def sala_com_item_msg(sala: int, item: str, lista_de_salas: list):
        '''imprime uma mensagem informando a sala atual do bot, o item contido nela e as salas para onde o bot pode ir'''
        
        print("Você está na sala de número", sala, "ela contém um baú com", item,
              "e dela você pode ir para as salas", lista_de_salas)

    def sala_sem_item_msg(sala: int, lista_de_salas: list):
        '''imprime uma mensagem informando a sala atual do bot e as salas para onde o bot pode ir'''
        
        print("Você está na sala de número", sala,
              "e dela você pode ir para as salas", lista_de_salas)

    def vict_msg():
        '''imprime a mensagem de vitória quando o bot chega à sala do clone com a espada'''
        
        print("Você derrotou o clone maligno com a espada mágica! Com a Sarah no reino o mundo pode voltar ao equilíbrio.",
              "PARABÉNS!", sep='\n')

    def lose_potion_msg():
        '''imprime uma mensagem de derrota quando o bot pega a poção'''
        
        print("Você pegou a poção da morte e virou pó instantaneamente. Tente novamente...")

    def lose_sword_msg():
        '''imprime uma mensagem de derrota quando o bot chega à sala do clone sem a espada'''
        
        print("Infelizmente você encontrou o clone sem a espada das fadas e foi derrotado. Tente novamente...")


def fim_jogo() -> bool:
    '''
    -> verifica se o jogo acabou, acabando com o looping (while not fim_jogo())
    
    -> retorna False se o jogo não acabou
    
    -> retorna True se o jogo acabou, atribuindo a var. global 'resultado' win ou lose , além da causa da derrota
        >win-espada
        >lose-sem espada
        
    -> lose-poção é verificado dentro do laço
    '''
    global resultado

    if bot.sala_atual.numero == inicial_clone:
        for i in range(len(bot.iventario)):
            
            # resultado no formato resultado - causa
            if bot.iventario[i] == 'espada':
                resultado = 'win-espada'
                return True
            elif i == len(bot.iventario) - 1:
                resultado = 'lose-sem espada'
                return True
            
    return False


sala = []  # lista de salas; utiliza-se uma lista por haver um número baixo de salas

n_salas = int(input())
leitura.ler_salas(n_salas)

n_itens = int(input())
leitura.ler_itens(n_itens)

inicial_clone = int(input())
inicial_bot = int(input())

max_inventario = int(input())

bot = Personagem(sala[inicial_bot], [], leitura.ler_mov_bot())

imprimir.init_msg()
print("DEBUG - O clone está na sala:", inicial_clone)

cont_sala = 0  # Serve para contar quantos movimentos o bot já fez

resultado = ''
sala[inicial_clone].item = '-' # o clone "pega" o item da sala

while not fim_jogo():
    # Informar sala atual, o item dela e pra onde o bot pode andar
    if bot.sala_atual.item == '-':
        imprimir.sala_sem_item_msg(bot.sala_atual.numero, bot.sala_atual.vizinhas)
    else:
        imprimir.sala_com_item_msg(bot.sala_atual.numero, bot.sala_atual.item, bot.sala_atual.vizinhas)
        print("Pegar", bot.sala_atual.item)

        # Verificar se o iventário está cheio
        if len(bot.iventario) < max_inventario:
            bot.iventario.append(bot.sala_atual.item)
            print(bot.sala_atual.item, "adicionado ao inventário")

            # Verifica se o item pego foi poção
            if bot.sala_atual.item == 'poção':
                resultado = "lose-poção"
                break

            bot.sala_atual.item = '-'
        else:
            print("Inventário cheio!")

    # Move o bot e troca a sua sala
    if cont_sala != len(bot.movimentos):
        print("Mover para sala", bot.movimentos[cont_sala])
        bot.sala_atual = sala[bot.movimentos[cont_sala]]

    cont_sala += 1

if resultado == 'win-espada':
    imprimir.vict_msg()
elif resultado == "lose-poção":
    imprimir.lose_potion_msg()
elif resultado == 'lose-sem espada':
    imprimir.lose_sword_msg()
