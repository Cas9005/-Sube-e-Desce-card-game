from baralho import Baralho
from jogador import Jogador


class Jogo:
    def __init__(self):
        self.baralho = Baralho()
        self.jogadores = [
            Jogador("Utilizador"),
            Jogador("Bot 1", virtual=True),
            Jogador("Bot 2", virtual=True)
        ]
        self.trunfo = None
        self.escolhedor_trunfo_index = 0  # Índice do jogador que escolhe o trunfo
    def iniciar_runda(self):
        # Reinicia o baralho e embaralha
        self.baralho = Baralho()
        self.baralho.embaralhar()

        print("\nNova Ronda!")
        # Distribui 3 cartas para cada jogador
        for jogador in self.jogadores:
            jogador.cartas = [self.baralho.puxar_carta() for _ in range(3)]
            if jogador.nome == "Utilizador":
                print(f"{jogador.nome} recebeu as cartas: {jogador.cartas}")

        # Usuário escolhe o trunfo
        self.definir_trunfo()

        # Pergunta aos bots se desejam continuar na rodada
        jogadores_a_jogo = [self.jogadores[0]]  # Usuário é automaticamente adicionado
        for jogador in self.jogadores[1:]:
            if jogador.quer_continuar():
                jogadores_a_jogo.append(jogador)

        # Todos os jogadores que vão a jogo recebem 2 cartas adicionais
        for jogador in jogadores_a_jogo:
            novas_cartas = [self.baralho.puxar_carta() for _ in range(2)]
            jogador.receber_cartas(novas_cartas)
            if jogador.nome == "Utilizador":
                print(f"{jogador.nome} continuou no jogo e recebeu: {novas_cartas}")
            else:
                print(f"{jogador.nome} continuou no jogo e recebeu novas cartas.")

        # Fase de troca de cartas
        for jogador in jogadores_a_jogo:
            self.realizar_troca_cartas(jogador)

        # Executa 5 turnos
        ultimo_vencedor = self.jogadores[0]  # O usuário começa o primeiro turno
        for turno in range(1, 6):
            print(f"\nTurno {turno}")
            ultimo_vencedor = self.executar_turno(jogadores_a_jogo, ultimo_vencedor)

        # Calcula resultados após os turnos
        self.calcular_resultados()

    def definir_trunfo(self):
        jogador_atual = self.jogadores[self.escolhedor_trunfo_index]

        if jogador_atual.nome == "Utilizador":
            if not jogador_atual.cartas:
                print("Você não possui cartas para escolher o trunfo. O trunfo será definido automaticamente.")
                self.trunfo = self.baralho.puxar_carta().naipe
                print(f"O trunfo foi definido automaticamente como: {self.trunfo}")
            else:
                naipes_disponiveis = list(set(carta.naipe for carta in jogador_atual.cartas))
                print(f"{jogador_atual.nome}, escolha o trunfo entre os naipes das suas cartas.")
                for i, naipe in enumerate(naipes_disponiveis):
                    print(f"{i}: {naipe}")
                while True:
                    try:
                        escolha = int(
                            input(f"Digite o número do naipe que será o trunfo (0-{len(naipes_disponiveis) - 1}): "))
                        if 0 <= escolha < len(naipes_disponiveis):
                            self.trunfo = naipes_disponiveis[escolha]
                            print(f"Você escolheu o trunfo: {self.trunfo}")
                            break
                        else:
                            print("Escolha inválida. Tente novamente.")
                    except ValueError:
                        print("Entrada inválida. Por favor, insira um número válido.")
        else:
            # Bots escolhem o naipe com mais cartas
            naipe_counts = {}
            for carta in jogador_atual.cartas:
                naipe_counts[carta.naipe] = naipe_counts.get(carta.naipe, 0) + 1
            self.trunfo = max(naipe_counts, key=naipe_counts.get)
            print(f"{jogador_atual.nome} escolheu o trunfo: {self.trunfo}")

        # Atualiza o índice do próximo jogador a escolher o trunfo
        self.escolhedor_trunfo_index = (self.escolhedor_trunfo_index + 1) % len(self.jogadores)

    def realizar_troca_cartas(self, jogador):
        if jogador.nome == "Utilizador":
            print(f"\n{jogador.nome}, você pode trocar até 5 cartas do seu baralho.")
            print(f"Suas cartas atuais: {jogador.cartas}")

            cartas_para_trocar = []
            while True:
                print(f"Suas cartas: {[f'{i}: {carta}' for i, carta in enumerate(jogador.cartas)]}")
                try:
                    escolha = input(
                        "Digite os índices das cartas que deseja trocar separados por espaço (ou pressione Enter para não trocar): ").strip()
                    if not escolha:
                        break  # Sem troca
                    indices = list(map(int, escolha.split()))
                    if all(0 <= i < len(jogador.cartas) for i in indices):
                        cartas_para_trocar = [jogador.cartas[i] for i in indices]
                        break
                    else:
                        print("Algum índice está fora do intervalo. Tente novamente.")
                except ValueError:
                    print("Entrada inválida. Por favor, insira números separados por espaço.")

            for carta in cartas_para_trocar:
                jogador.cartas.remove(carta)
                jogador.cartas.append(self.baralho.puxar_carta())

            print(f"Você trocou as seguintes cartas: {cartas_para_trocar}")
            print(f"Suas novas cartas: {jogador.cartas}")

        else:
            # Lógica para bots
            cartas_para_trocar = []
            for carta in jogador.cartas:
                if carta.naipe != self.trunfo and carta.valor != "Ás":
                    cartas_para_trocar.append(carta)

            # Bots só trocam até 5 cartas
            cartas_para_trocar = cartas_para_trocar[:5]
            for carta in cartas_para_trocar:
                jogador.cartas.remove(carta)
                jogador.cartas.append(self.baralho.puxar_carta())

            print(f"{jogador.nome} trocou {len(cartas_para_trocar)} cartas automaticamente.")

    def executar_turno(self, jogadores_a_jogo, ultimo_vencedor):
        if ultimo_vencedor is None or ultimo_vencedor not in jogadores_a_jogo:
            # Caso não haja um vencedor válido, o primeiro jogador da lista inicia o turno
            ultimo_vencedor = jogadores_a_jogo[0]

        # Reorganiza a lista para que o vencedor anterior jogue primeiro
        jogadores_a_jogo = jogadores_a_jogo[jogadores_a_jogo.index(ultimo_vencedor):] + \
                           jogadores_a_jogo[:jogadores_a_jogo.index(ultimo_vencedor)]

        jogadas = {}
        naipe_dominante = None

        for i, jogador in enumerate(jogadores_a_jogo):
            if jogador.nome == "Utilizador":
                print(f"Suas cartas: {jogador.cartas}")
                while True:
                    try:
                        indice = int(
                            input(f"{jogador.nome}, escolha a carta para jogar (0-{len(jogador.cartas) - 1}): "))
                        if 0 <= indice < len(jogador.cartas):
                            carta_jogada = jogador.cartas[indice]

                            # Verifica se a carta escolhida é válida
                            if i > 0:  # Se não é o primeiro jogador do turno
                                if carta_jogada.naipe == naipe_dominante or \
                                        not any(c.naipe == naipe_dominante for c in jogador.cartas):
                                    break  # Jogada válida
                                else:
                                    print("Você tem que assistir ao naipe dominante. Tente novamente.")
                            else:
                                # Se for o primeiro jogador, qualquer carta é válida
                                break
                        else:
                            print("Escolha inválida. Tente novamente.")
                    except ValueError:
                        print("Entrada inválida. Por favor, insira um número válido.")
                jogador.cartas.pop(indice)
            else:
                # Bot joga automaticamente
                carta_jogada = jogador.jogar_carta(naipe_dominante)

            jogadas[jogador] = carta_jogada
            print(f"{jogador.nome} jogou: {carta_jogada}")

            if i == 0:
                naipe_dominante = carta_jogada.naipe

        #

        # Determina o vencedor do turno
        vencedor = self.determinar_vencedor_turno(jogadas.items(), naipe_dominante, self.trunfo)
        print(f"{vencedor.nome} venceu o turno!")
        return vencedor

        # Determina o vencedor do turno
        def determinar_vencedor_turno(self, jogadas, naipe_inicial, trunfo):
            melhor_jogada = None
            vencedor = None

            for jogador, carta in jogadas:
                if not melhor_jogada:
                    melhor_jogada = carta
                    vencedor = jogador
                else:
                    if carta.naipe == trunfo:
                        if melhor_jogada.naipe != trunfo or carta.valor > melhor_jogada.valor:
                            melhor_jogada = carta
                            vencedor = jogador
                    elif carta.naipe == naipe_inicial:
                        if melhor_jogada.naipe != trunfo and (
                                melhor_jogada.naipe != naipe_inicial or carta.valor > melhor_jogada.valor
                        ):
                            melhor_jogada = carta
                            vencedor = jogador

            if vencedor is None:
                raise RuntimeError("Nenhum vencedor foi determinado no turno.")

            # Incrementa o contador de turnos ganhos para o vencedor
            vencedor.turnos_ganhos += 1

            return vencedor

    def calcular_resultados(self):
        for jogador in self.jogadores:
            if jogador.turnos_ganhos == 0:
                jogador.pontos += 5  # Penalidade para quem não venceu nenhum turno
                print(f"{jogador.nome} não venceu nenhum turno e ganhou 5 pontos de penalidade!")
            else:
                jogador.pontos -= jogador.turnos_ganhos  # Reduz pontos pelos turnos ganhos
                print(
                    f"{jogador.nome} venceu {jogador.turnos_ganhos} turno(s) e perdeu {jogador.turnos_ganhos} ponto(s)!")

            # Exibir pontos atualizados
            print(f"{jogador.nome} agora tem {jogador.pontos} pontos.")

        # Reseta o contador de turnos ganhos para a próxima rodada
        for jogador in self.jogadores:
            jogador.turnos_ganhos = 0

    def determinar_vencedor_turno(self, jogadas, naipe_inicial, trunfo):
        melhor_jogada = None
        vencedor = None

        for jogador, carta in jogadas:
            if not melhor_jogada:
                melhor_jogada = carta
                vencedor = jogador
            else:
                # Se a carta atual for do trunfo e a melhor não for, ela vence
                if carta.naipe == trunfo and melhor_jogada.naipe != trunfo:
                    melhor_jogada = carta
                    vencedor = jogador
                # Se ambas forem do trunfo ou do naipe inicial, compara os valores
                elif carta.naipe == melhor_jogada.naipe and carta.valor > melhor_jogada.valor:
                    melhor_jogada = carta
                    vencedor = jogador
                # Se a carta atual for do naipe inicial e a melhor não for, ela vence
                elif carta.naipe == naipe_inicial and melhor_jogada.naipe != naipe_inicial:
                    melhor_jogada = carta
                    vencedor = jogador

        # Incrementa o contador de turnos ganhos para o vencedor
        if vencedor:
            vencedor.turnos_ganhos += 1

        return vencedor
    def verificar_vencedor(self):
        for jogador in self.jogadores:
            if jogador.pontos <= 1:  # Condição para vencer
                return jogador
        return None
