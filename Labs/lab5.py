# Jogo Sarah x Clone
from sys import exit


def ler_stats() -> dict:
    '''lê os dados dos personagens'''
    # hp = pontos de vida // atk = ataque // dfs = defesa
    personagem = {'hp': 0, 'atk': 0, 'dfs': 0, 'turno': True}
    entrada = input().split()
    personagem['hp'] = int(entrada[0])
    personagem['atk'] = int(entrada[1])
    personagem['dfs'] = int(entrada[2])
    return personagem


def foi_derrotado(sarah: dict, clone: dict) -> str:
    '''verifica se Sarah ou clone foram derrotados, encerrando o laço quando houver perdedor

    -> Se alguém foi derrotado, retorna seu nome

    '''
    if clone['hp'] <= 0:
        return 'clone'
    elif sarah['hp'] <= 0:
        return 'sarah'


def aleatorio() -> int:
    '''devolve um número pseudorandômico de acordo com a fórmula Xn = (7*Xn-1 +111) % 1024'''
    global seed  # seed é colocada como global para poder gardar o valor de n quando terminar a função
    n = (7*seed + 111) % 1024
    seed = n
    print('MENSAGEM DEBUG - número gerado:', n)
    return n


def soco(atacante: dict, defensor: dict) -> int:
    dano = atacante['atk'] - defensor['dfs']
    dano *= aleatorio() % 3
    if dano <= 0:
        return 0
    else:
        defensor['hp'] -= dano
        return dano


def arremesso_de_facas(atacante: dict, defensor: dict) -> int:
    n = aleatorio() % 6
    dano = 0
    for i in range(1, n+1):
        dano += atacante['atk'] // (3 ** i)
    defensor['hp'] -= dano
    return dano


def invocacao_de_fada(atacante: dict, Turno_Sarah: bool) -> list:
    p = aleatorio() % 100  # pontos de vida a serem ganhos
    q = aleatorio() % 1024  # efeito secundário

    atacante['hp'] += p

    if q >= 1019:
        if Turno_Sarah:
            print("Sarah ganhou", p, "pontos de vida!")
            print("O quê? A fada trouxe um monstro gigante com ela!")
            print("O Clone e o castelo foram destruídos,")
            print("e Sarah agora tem um novo pet.")
            print("FINAL SECRETO - PARABENS???")

        else:
            print("O clone ganhou", p, "pontos de vida!")
            print("O quê? A fada trouxe um monstro gigante com ela!")
            print("Sarah foi derrotada...")
        exit()

    elif q % 2 == 1 and q < 100:
        atacante['atk'] += q
        return [p, q, 'ataque']

    elif q % 2 == 0 and q < 100 and q != 0:
        atacante['dfs'] += q
        return [p, q, 'defesa']

    return [p, 0, 0]


sarah = ler_stats()
clone = ler_stats()

seed = int(input())  # semente para gerar os números pseudoaleatórios
derrotado = clone['turno'] = False

while not derrotado:

    habilidade = input()
    
    # o lab especifica que os prints têm que ser dados fora das funções
    if sarah['turno']:

        if habilidade == 'soco':
            # envia_função -> formato habil., atacante, defensor
            print("O clone sofreu", soco(sarah, clone), "pontos de dano!")
        
        elif habilidade == 'facas':
            print("O clone sofreu", arremesso_de_facas(sarah, clone), "pontos de dano!")

        elif habilidade == 'fada':
            # invocacao_de_fada -> formato atacante, turno Sarah
            output = invocacao_de_fada(sarah, True)
            p = output[0]
            q = output[1]
            power = output[2]

            print("Sarah ganhou", p, "pontos de vida!")

            if q != 0:
                print("Sarah ganhou ", q, " pontos de ", power, "!", sep='')

    else:
        if habilidade == 'soco':
            print("Sarah sofreu", soco(clone, sarah), "pontos de dano!")

        elif habilidade == 'facas':
            print("Sarah sofreu", arremesso_de_facas(clone, sarah), "pontos de dano!")

        elif habilidade == 'fada':
            output = invocacao_de_fada(clone, False)
            p = output[0]
            q = output[1]
            power = output[2]

            print("O clone ganhou", p, "pontos de vida!")

            if q != 0:
                print("O clone ganhou ", q, " pontos de ", power, "!", sep='')

    derrotado = foi_derrotado(sarah, clone)

    # troca turno
    sarah['turno'] = not sarah['turno']
    clone['turno'] = not clone['turno']


if derrotado == "sarah":
    print("Sarah foi derrotada...")
elif derrotado == 'clone':
    print("O clone foi derrotado! Sarah venceu!")
    print("FIM - PARABENS")
