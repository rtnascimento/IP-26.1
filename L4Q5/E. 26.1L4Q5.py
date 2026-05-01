# Sobreviventes do DBCIn:
# - Kate, Dwight, Ada, Vee
# Assassinos do DBIp:
# - Spirit, Singularidade, Huntress

def percurso():

    ##################
    ##### INICIO #####
    ##################

    # Input
    # - o nome do assassino
    # - o nome do mapa
    # - as coordenadas iniciais
    # - o nome do sobrevivente
    # - percurso (exemplo: d,e,d1,d3,e,e)

    ##########################
    ##### ANTES DA CHASE #####
    ##########################

    print('DBCin x DBIp, que a melhor equipe vença!')

    assassino = ''

    # verificar se o assassino é válido ou não
    assassino_valido = False

    assassinos_validos = ['Spirit', 'Singularidade', 'Huntress']

    while not assassino_valido:
        assassino = input()

        if assassino in assassinos_validos:
            assassino_valido = True

        # Caso seja válido:
        if assassino_valido:
            print('Killer de acordo com o previsto! Boa partida!')
        # Caso não seja:
        else:
            print('Killer não previsto! Jogo será atrasado, até que a outra equipe escolha um válido!') 

    mapa_nome = input()
    sobreviventes_coordenadas = input()

    sobreviventes_coordenadas_list = sobreviventes_coordenadas.split(',')
    linha_inicial = int(sobreviventes_coordenadas_list[0])
    coluna_inicial = int(sobreviventes_coordenadas_list[1])

    # verificar o print de qual assassino vai jogar contra e onde ele deu spawn
    # seguido da vantagem de distância que conseguiu (os espaços de distância)

    # Definir as coordenadas iniciais do assassino
    linha_killer, coluna_killer = definir_coordenadas_iniciais_assassino(linha_inicial, coluna_inicial)
    print(f'O(A) {assassino} nasceu na posição {linha_killer}, {coluna_killer}.')
    # Calcular distancia inicial entre o assassino e o sobrevivente, usando as coordenadas iniciais
    distancia = calcular_distancia(linha_inicial, coluna_inicial, linha_killer, coluna_killer)
    print(f'A vossa vantagem inicial de distância é de {distancia} espaços!')

    #################
    ##### CHASE #####
    #################

    geradores = 0
    ganchos = 0
    tempo_total = 60
    usou_shack = False
    usou_jungle = False

    sobreviventes_posicoes = [
        [linha_inicial, coluna_inicial], # Kate
        [linha_inicial, coluna_inicial], # Dwight
        [linha_inicial, coluna_inicial], # Ada
        [linha_inicial, coluna_inicial]  # Vee
    ]
    sobreviventes_ganchos = [ 0, 0, 0, 0 ] # lista de ganchos dos sobreviventes, na ordem: Kate, Dwight, Ada, Vee
    sobreviventes_chegaram_limite_ganchos = False

    while ganchos < 12 and geradores < 5 and not sobreviventes_chegaram_limite_ganchos:

        personagem = input()
        direcao = input()

        # status atual
        print(f'--- STATUS: {geradores}/5 Geradores | {ganchos}/12 Ganchos ---')

        sobrevivente_i = indice_sobrevivente(personagem)

        if sobrevivente_i == -1:
            print('⚠ Personagem não pertence à equipe!')
            print('Esse personagem não está previsto na sua equipe ou já tem 2 ganchos.')
        elif sobreviventes_ganchos[sobrevivente_i] >= 2:
            print(f'⚠ O/A {personagem} já tem 2 ganchos! Esse personagem não está previsto na sua equipe ou já tem 2 ganchos.')
        else:
            linha = sobreviventes_posicoes[sobrevivente_i][0]
            coluna = sobreviventes_posicoes[sobrevivente_i][1]
            linha, coluna = calcular_nova_posicao_percurso(linha, coluna, direcao)
            estrutura = estruturas(linha, coluna, mapa_nome, usou_shack, usou_jungle)

            # percurso do sobrevivente
            if estrutura == 'Shack':      
                # Caso tenha usado a Shack:
                print('🏃 Usou a Shack!')
                usou_shack = True
            elif estrutura == 'Jungle':
                # Caso tenha usado a Jungle:
                print('🏃 Usou a Jungle!')
                usou_jungle = True
            elif estrutura == 'LT':
                # Caso tenha usado a LT:
                print('🏃 Usou a LT!')
            elif estrutura == 'M':
                # Caso não tenha usado nenhuma estrutura:
                print('🌿 Correu pelo mapa.')
            elif estrutura == 'Parede':
                # Caso tenha batido no limite:
                print('❌ Travou na parede! Deixou fácil pro killer!')

            tempo_ganho = tempo_ganho_por_estrutura(estrutura)
            tempo_total += tempo_ganho
            # print(f'⏱️ Tempo ganho: {tempo_ganho} segundos. Tempo total: {tempo_total} segundos.')
            geradores = atualizar_geradores(tempo_total)

            ganchos += 1
            sobreviventes_ganchos[sobrevivente_i] += 1
            sobreviventes_chegaram_limite_ganchos = True
            for gancho in sobreviventes_ganchos:
                if gancho < 2:
                    sobreviventes_chegaram_limite_ganchos = False            

            # final da chase
            print(f'Fim da Chase! O/A {personagem} ganhou {tempo_ganho} segundos.')
            print(f'O {assassino} alcançou o/a {personagem} e colocou-o no gancho.')

    ##################
    ###### FINAL #####
    ##################

    print('=============================================')
    if geradores == 5:
        # Caso os 5 geradores tenham sido feitos:
        print('🎉 VITÓRIA DA EQUIPE! Fizeram os 5 geradores antes de um de vcs morrer!')
    else:
        total_ganchos = ganchos
        # Caso contrário:
        print(f'💀 DERROTA! O assassino conseguiu {total_ganchos} ganchos antes dos geradores terminarem!')
    return

def calcular_nova_posicao_percurso(linha_atual, coluna_atual, direcao):
    # d = direita
    # e = esquerda
    # c = cima
    # b = baixo
    # d1 = diagonal superior esquerda
    # d2 = diagonal superior direita
    # d3 = diagonal inferior esquerda
    # d4 = diagonal inferior direita

    linha_nova = linha_atual
    coluna_nova = coluna_atual

    if direcao == 'd':
        coluna_nova += 1
    elif direcao == 'e':
        coluna_nova -= 1
    elif direcao == 'c':
        linha_nova -= 1
    elif direcao == 'b':
        linha_nova += 1
    elif direcao == 'd1':
        linha_nova += 1
        coluna_nova -= 1
    elif direcao == 'd2':
        linha_nova += 1
        coluna_nova += 1
    elif direcao == 'd3':
        linha_nova -= 1
        coluna_nova -= 1
    elif direcao == 'd4':
        linha_nova -= 1
        coluna_nova += 1

    return linha_nova, coluna_nova

def atualizar_geradores(tempo_total):
    return (tempo_total // 100) + 1

def tempo_ganho_por_estrutura(estrutura):
    if estrutura == 'Shack':
        return 40
    elif estrutura == 'Jungle':
        return 25
    elif estrutura == 'LT':
        return 20
    elif estrutura == 'M':
        return 5
    else:
        return 0

def estruturas(linha, coluna, mapa, usou_shack, usou_jungle):
    # 1. Shack (Cabana do Assassino): +40s
    # 2. Jungle: +25s
    # 3. LT: +20s
    # 4. M: +5s

    if linha == 0 or linha == 8 or coluna == 0 or coluna == 8:
        return 'Parede'

    # Se for MacMillan:
    # Shack(C): (5, 1)
    # Jungle(J): (3, 7)
    # LT: (1, 5)
    elif mapa == 'MacMillan':
        if coluna == 5 and linha == 1 and not usou_shack:
            return 'Shack'
        elif coluna == 3 and linha == 7 and not usou_jungle:
            return 'Jungle'
        elif coluna == 1 and linha == 5:
            return 'LT'
        else:
            return 'M'

    # Se for Autohaven:
    # Shack(C): (1, 6)
    # Jungle(J): (2, 2)
    # LT: (6, 3)
    elif mapa == 'Autohaven':
        if coluna == 1 and linha == 6 and not usou_shack:
            return 'Shack'
        elif coluna == 2 and linha == 2 and not usou_jungle:
            return 'Jungle'
        elif coluna == 6 and linha == 3:
            return 'LT'
        else:
            return 'M'

    # Para qualquer outro mapa as coordenadas são:
    # Shack(S): (6, 7)
    # Jungle(J): (2, 2)
    # LT: (7, 1)
    else:
        if coluna == 6 and linha == 7 and not usou_shack:
            return 'Shack'
        elif coluna == 2 and linha == 2 and not usou_jungle:
            return 'Jungle'
        elif coluna == 7 and linha == 1:
            return 'LT'
        else:
            return 'M'

def calcular_distancia(linha_1, coluna_1, linha_2, coluna_2):
    return abs(linha_1 - linha_2) + abs(coluna_1 - coluna_2)

def definir_coordenadas_iniciais_assassino(linha_inicial, coluna_inicial):
    # posicao 0,0
    distancia_posicao_0_0 = calcular_distancia(linha_inicial, coluna_inicial, 0, 0)
    # posicao 0,8
    distancia_posicao_0_8 = calcular_distancia(linha_inicial, coluna_inicial, 0, 8)
    # posicao 8,0
    distancia_posicao_8_0 = calcular_distancia(linha_inicial, coluna_inicial, 8, 0)
    # posicao 8,8
    distancia_posicao_8_8 = calcular_distancia(linha_inicial, coluna_inicial, 8, 8)

    if distancia_posicao_0_0 >= distancia_posicao_0_8 and distancia_posicao_0_0 >= distancia_posicao_8_0 and distancia_posicao_0_0 >= distancia_posicao_8_8:
        return 0, 0
    elif distancia_posicao_0_8 >= distancia_posicao_0_0 and distancia_posicao_0_8 >= distancia_posicao_8_0 and distancia_posicao_0_8 >= distancia_posicao_8_8:
        return 0, 8
    elif distancia_posicao_8_0 >= distancia_posicao_0_0 and distancia_posicao_8_0 >= distancia_posicao_0_8 and distancia_posicao_8_0 >= distancia_posicao_8_8:
        return 8, 0
    else:
        return 8, 8
    
def indice_sobrevivente(sobrevivente):
    if sobrevivente == 'Kate':
        return 0
    elif sobrevivente == 'Dwight':
        return 1
    elif sobrevivente == 'Ada':
        return 2
    elif sobrevivente == 'Vee':
        return 3
    else:
        return -1
    




# Inicia o percurso
percurso()