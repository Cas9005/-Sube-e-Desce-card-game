class Jogador:
    def __init__(self, nome, virtual=False):
        self.nome = nome
        self.pontos = 21
        self.cartas = []
        self.virtual = virtual
        self.turnos_ganhos = 0

    def receber_cartas(self, cartas):
        self.cartas.extend(cartas)

    def trocar_cartas(self, baralho, num_trocas):
        trocadas = []
        for _ in range(num_trocas):
            if self.cartas:
                trocadas.append(self.cartas.pop(0))
            self.cartas.append(baralho.puxar_carta())
        return trocadas

    def jogar_carta(self, naipe_dominante=None):
        """
        Decide qual carta jogar considerando o naipe dominante.
        """
        if naipe_dominante:
            cartas_dominantes = [carta for carta in self.cartas if carta.naipe == naipe_dominante]
            if cartas_dominantes:
                # Jogar a menor carta do naipe dominante (ou ajuste conforme estratégia desejada)
                carta_escolhida = min(cartas_dominantes, key=lambda c: c.valor)
            else:
                # Não tem cartas do naipe dominante: joga qualquer carta
                carta_escolhida = self.cartas[0]
        else:
            # Sem naipe dominante (primeiro jogador): joga qualquer carta
            carta_escolhida = self.cartas[0]

        self.cartas.remove(carta_escolhida)
        return carta_escolhida

    def quer_continuar(self):
        if not self.virtual:
            while True:
                resposta = input(f"{self.nome}, deseja continuar nesta rodada? (s/n): ").strip().lower()
                if resposta in ["s", "sim"]:
                    return True
                elif resposta in ["n", "não", "nao"]:
                    return False
                print("Resposta inválida. Digite 's' para sim ou 'n' para não.")
        else:
            # Para os jogadores virtuais (bots), eles sempre continuam.
            print(f"{self.nome} decidiu continuar na rodada automaticamente.")
            return True

    def __repr__(self):
        return f"{self.nome} - Pontos: {self.pontos}"
