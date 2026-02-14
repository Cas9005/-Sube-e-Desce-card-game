from jogo import Jogo

def main():
    jogo = Jogo()
    vencedor = None
    max_rondas = 50  # Limite de rodadas para evitar loop infinito
    rodada_atual = 0

    while not vencedor and rodada_atual < max_rondas:
        rodada_atual += 1
        print(f"\nNova Ronda {rodada_atual}!")
        jogo.iniciar_runda()

        # Após a rodada, verifica se há um vencedor
        vencedor = jogo.verificar_vencedor()

        # Mostrar estado atual do jogo
        for jogador in jogo.jogadores:
            print(f"{jogador.nome} - Pontos: {jogador.pontos}")

    # Finaliza o jogo com um vencedor ou empate
    if vencedor:
        print(f"O vencedor é {vencedor.nome} com {vencedor.pontos} ponto(s)!")
    else:
        print("Limite de rodadas atingido. Jogo empatado.")

if __name__ == "__main__":
    main()
