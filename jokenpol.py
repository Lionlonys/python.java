import random 


def pedra ():
    print("bem-vindo ao jogo pol")
    print("vc jogara contra o pol ce perde passa controle \n")
    opcoes = ["pedra", "papel", "tesoura"]
    pontos_jogador = 0    
    pontos_robo = 0
    rodadas = 4
    for rodada in range(1,rodadas + 1):
        print(f"rodada {rodada} de {rodadas}")
        while True:
            print("escolha uma opção: pedra, papel ou tesoura")
            escolha_jogador = input("sua escolha: ").lower()
            if escolha_jogador in opcoes:
                break 
            else:
                print("vc morreu ta devendo mil pila kakakakaka")
            
        escolha_computador = random.choice(opcoes)
        print(f"escolha do computador {escolha_computador}")

        if escolha_jogador == escolha_computador:
            print("empate!\n")
        elif (escolha_jogador ==  "pedra" and escolha_computador =="tesoura") or \
             (escolha_jogador ==  "papel" and escolha_computador =="pedra") or \
             (escolha_jogador ==  "tesoura" and escolha_computador =="papel"):
            print("voce ganhou aaaaaa")
            pontos_jogador += 1 
        else:
            print("o computador ganhou este round")
            pontos_jogador += 1



    print("Seu destino encerra aqui")
    print(f"placar final: voce {escolha_computador} x {pontos_jogador}")

    if escolha_computador > pontos_jogador:
        print("a meta IA ganhou ")
    elif pontos_jogador < escolha_computador: 
        print(" voce venceu a meta IA ela nao vai dominar o mundo")
    else:
        print("empeteeeee")

pedra()