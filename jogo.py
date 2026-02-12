import json
import os
import random
import pygame
import tkinter as tk
from tkinter import Toplevel, Label, Button, Frame

from baralho import Baralho
from carta import Carta
from jogador import Jogador

# Inicialize o mixer de som do pygame
pygame.mixer.init()

# Carregue os sons
som_carta = pygame.mixer.Sound("mouse-click-290204.mp3")
som_butao = pygame.mixer.Sound("butao.mp3")
som_baralhar = pygame.mixer.Sound("baralhar.mp3")

def tocar_som_carta():
    som_carta.play()

def tocar_som_butao():
    som_butao.play()

def tocar_som_baralhar():
    som_baralhar.play()


def selecionar_carta_interface(jogador, naipe_dominante, container=None):
    # Resposta 1a
    # - Para o jogador humano, a função selecionar_carta_interface é utilizada para exibir uma interface gráfica.
    # - Para os bots, o método jogar_carta é executado automaticamente.

    if container is None:
        container = Toplevel()
        container.title("Escolher Carta")

    resultado = {"carta": None}
    var_espera = tk.StringVar()

    frame_carta = Frame(container, borderwidth=2, relief="groove")
    frame_carta.pack(pady=10)

    Label(frame_carta, text="Escolha uma carta para jogar:").pack(pady=10)

    # Exibe todas as cartas do jogador.
    todas_cartas = jogador.cartas

    # Verifica se há alguma carta com o naipe dominante (ou seja, válida para jogar).
    valid_exists = any(carta.naipe == naipe_dominante for carta in jogador.cartas)

    def selecionar_carta(carta):
        resultado["carta"] = carta
        tocar_som_carta()  # Toca o som de carta
        frame_carta.destroy()
        var_espera.set("fechar")

    # Cria um botão para cada carta:
    for carta in todas_cartas:
        imagem = carta.carregar_imagem(scale_factor=8)
        # Se existem cartas válidas e esta não é válida, desabilita o botão.
        if valid_exists and (carta.naipe != naipe_dominante):
            btn = Button(frame_carta, image=imagem, state="disabled")
        else:
            btn = Button(frame_carta, image=imagem, command=lambda c=carta: selecionar_carta(c))
        btn.image = imagem  # Mantém referência à imagem
        btn.pack(side="left", padx=5)

    container.wait_variable(var_espera)
    return resultado["carta"]



    for carta in cartas_validas:
        imagem = carta.carregar_imagem(scale_factor=8)
        btn = Button(frame_carta, image=imagem, command=lambda c=carta: selecionar_carta(c))
        btn.image = imagem  # Mantém referência à imagem
        btn.pack(side="left", padx=5)

    container.wait_variable(var_espera)
    return resultado["carta"]

class Jogo:
    def __init__(self, log_callback=None, mostrar_trunfo_callback=None, ocultar_trunfo_callback=None,
                 mostrar_cartas_jogadas_callback=None, continuar=False):
        self.baralho = Baralho()
        self.jogadores = [
            Jogador("Utilizador"),
            Jogador("Bot 1", virtual=True),
            Jogador("Bot 2", virtual=True)
        ]
        self.trunfo = None
        self.ultimo_vencedor = self.jogadores[0]
        self.log_callback = log_callback
        self.mostrar_trunfo_callback = mostrar_trunfo_callback
        self.ocultar_trunfo_callback = ocultar_trunfo_callback
        self.mostrar_cartas_jogadas_callback = mostrar_cartas_jogadas_callback

        if continuar:
            self.carregar_estado()

    def log(self, mensagem):
        if self.log_callback:
            self.log_callback(mensagem)
        else:
            print(mensagem)

    def guardar_estado(self):
        """Guarda o estado atual do jogo num ficheiro JSON."""
        estado = {}
        with open("estado_jogo.json", "w", encoding="utf-8") as f:
            json.dump(estado, f, ensure_ascii=False, indent=4)

    def carregar_estado(self):
        """Carrega o estado do jogo a partir de um ficheiro JSON, se existir."""
        if not os.path.exists("estado_jogo.json"):
            return
        with open("estado_jogo.json", "r", encoding="utf-8") as f:
            estado = json.load(f)
        self.trunfo = estado.get("trunfo", None)
        nome_ultimo = estado.get("ultimo_vencedor", None)
        self.ultimo_vencedor = next((j for j in self.jogadores if j.nome == nome_ultimo), self.jogadores[0])
        self.baralho.cartas = [Carta(naipe, valor) for (naipe, valor) in estado.get("baralho", [])]
        for j, dados_jogador in zip(self.jogadores, estado.get("jogadores", [])):
            j.pontos = dados_jogador.get("pontos", 0)
            j.turnos_ganhos = dados_jogador.get("turnos_ganhos", 0)
            j.cartas = [Carta(n, v) for (n, v) in dados_jogador.get("cartas", [])]
        self.log("Estado do jogo carregado com sucesso.")

    def iniciar_runda(self, container, callback):
        """
        Inicia uma nova rodada, distribuindo cartas e definindo o trunfo.
        O parâmetro 'container' é usado para exibir os diálogos na janela principal.
        """
        self.baralho = Baralho()
        self.baralho.embaralhar()
        self.log("Nova Ronda Iniciada!")
        for jogador in self.jogadores:
            jogador.cartas = [self.baralho.puxar_carta() for _ in range(3)]
            if jogador.nome == "Utilizador":
                self.log(f"{jogador.nome} recebeu as cartas: {jogador.cartas}")
        self.definir_trunfo(container, lambda: self.decidir_continuar(container, callback))

    def definir_trunfo(self, container, callback):
        jogador_atual = self.ultimo_vencedor
        self.log(f"{jogador_atual.nome} está a escolher o trunfo.")
        if jogador_atual.nome == "Utilizador":
            naipes_disponiveis = list(set(carta.naipe for carta in jogador_atual.cartas))
            self.escolher_trunfo_interface(container, naipes_disponiveis, callback)
        else:
            naipe_counts = {}
            for carta in jogador_atual.cartas:
                naipe_counts[carta.naipe] = naipe_counts.get(carta.naipe, 0) + 1
            self.trunfo = max(naipe_counts, key=naipe_counts.get)
            self.log(f"{jogador_atual.nome} escolheu o trunfo: {self.trunfo}")
            self.mostrar_trunfo()
            callback()

    def escolher_trunfo_interface(self, container, naipes_disponiveis, callback):
        """
        Interface para o jogador humano escolher o trunfo, exibindo suas cartas iniciais.
        Se 'container' for informado, a interface é criada dentro dele.
        # Resposta 1a: Exemplo de polimorfismo – o método se comporta diferente
        # se o container for fornecido (janela embutida) ou não (janela separada).
        """
        if container is None:
            janela_trunfo = Toplevel()
            # Define o tamanho da janela em pixels: largura 500 e altura 400
            janela_trunfo.geometry("500x400")
            # Impede o redimensionamento (opcional)
            janela_trunfo.resizable(False, False)
            # Você também pode definir uma cor de fundo, se desejar:
            janela_trunfo.configure(bg="#228B22")
            janela_trunfo.title("Escolher Trunfo")
            parent = janela_trunfo
        else:
            parent = Frame(container, borderwidth=1, relief="groove")
            parent.pack(pady=10)

        Label(parent, text="Escolha o trunfo entre suas cartas:", font=("Arial", 12)).pack(pady=10)

        frame_cartas = Frame(parent)
        frame_cartas.pack(pady=10)

        for carta in self.ultimo_vencedor.cartas:
            imagem = carta.carregar_imagem(scale_factor=8)
            label_carta = Label(frame_cartas, image=imagem)
            label_carta.image = imagem  # Mantém referência à imagem
            label_carta.pack(side="left", padx=5)

        Label(parent, text="Naipes disponíveis:", font=("Arial", 10)).pack(pady=5)
        for naipe in naipes_disponiveis:
            Button(
                parent,
                text=naipe,
                font=("Arial", 8),
                width=10,
                height=1,
                command=lambda n=naipe: (tocar_som_butao(), self.definir_trunfo_escolhido(n, parent, callback))
            ).pack(pady=5)

    def definir_trunfo_escolhido(self, naipe_escolhido, parent, callback):
        self.trunfo = naipe_escolhido
        self.log(f"Você escolheu o trunfo: {self.trunfo}")
        parent.destroy()
        self.mostrar_trunfo()
        callback()

    def mostrar_trunfo(self):
        if self.mostrar_trunfo_callback:
            self.mostrar_trunfo_callback(self.trunfo)

    def decidir_continuar(self, container, callback):
        """
        Pergunta aos jogadores se desejam continuar na rodada.
        Quando o Utilizador escolhe NÃO sair (continuar jogando), o programa escolhe aleatoriamente entre duas opções:
         - Opção A: Bot 1 perde 3 pontos e Bot 2 perde 2 pontos.
         - Opção B: Bot 1 perde 2 pontos e Bot 2 perde 3 pontos.
        Em ambos os casos, acrescenta 1 ao número de turnos de cada jogador e inicia um novo turno.
        O diálogo é exibido no container fornecido.
        """
        # Aqui, assume-se que os bots continuam automaticamente.
        # E que o Utilizador escolheu continuar (por exemplo, por meio de sua implementação de quer_continuar).
        # Portanto, a função é chamada apenas quando o Utilizador decide não sair.
        import random
        # Escolhe aleatoriamente entre as duas opções:
        outcome = random.choice(["A", "B"])
        if outcome == "A":
            for jogador in self.jogadores:
                if jogador.nome == "Bot 1":
                    jogador.pontos -= 3
                elif jogador.nome == "Bot 2":
                    jogador.pontos -= 2
                jogador.turnos_ganhos += 1
        else:  # outcome == "B"
            for jogador in self.jogadores:
                if jogador.nome == "Bot 1":
                    jogador.pontos -= 2
                elif jogador.nome == "Bot 2":
                    jogador.pontos -= 3
                jogador.turnos_ganhos += 1
        callback(self.jogadores)

    def distribuir_cartas(self, jogadores_a_jogo, callback, container=None):
        """
        Distribui 2 cartas extras a cada jogador e permite a troca de até 5 cartas.
        O parâmetro 'container', se fornecido, é passado para o diálogo de troca de cartas,
        fazendo com que este seja exibido na janela principal.
        """
        for jogador in jogadores_a_jogo:
            novas_cartas = [self.baralho.puxar_carta() for _ in range(2)]
            jogador.receber_cartas(novas_cartas)
            tocar_som_baralhar()  # Toca o som de baralhar ao receber cartas
            self.log(f"{jogador.nome} recebeu 2 cartas adicionais.")
        def processar_troca(jogador):
            if jogador.nome == "Utilizador":
                self.trocar_cartas_interface(jogador, container)
            else:
                cartas_para_trocar = [carta for carta in jogador.cartas if carta.naipe != self.trunfo][:5]
                for carta in cartas_para_trocar:
                    jogador.cartas.remove(carta)
                    jogador.cartas.append(self.baralho.puxar_carta())
                self.log(f"{jogador.nome} trocou {len(cartas_para_trocar)} cartas automaticamente.")
        for jogador in jogadores_a_jogo:
            processar_troca(jogador)
            if jogador.nome == "Utilizador":
                self.log(f"Suas cartas agora são: {jogador.cartas}")
            else:
                self.log(f"{jogador.nome} terminou a troca de cartas.")
        callback(jogadores_a_jogo)

    def trocar_cartas_interface(self, jogador, container):
        """
        Interface para o jogador humano selecionar até 5 cartas para trocar.
        Se 'container' for informado, a interface é incorporada nele; caso contrário,
        é criada uma nova janela (Toplevel).

        A função aguarda (via wait_window) até que o usuário finalize a troca,
        garantindo que a interface de selecionar carta para jogar só apareça depois que a troca for concluída.
        Além disso, o som do botão é tocado para botões e o som de carta para os cliques nas cartas.
        """
        if container is None:
            parent = Toplevel()
            parent.title("Trocar Cartas")
        else:
            parent = Frame(container, borderwidth=2, relief="groove")
            parent.pack(pady=10)
        Label(parent, text="Selecione até 5 cartas para trocar:").pack(pady=10)
        cartas_selecionadas = []
        def alternar_selecao(carta):
            if carta in cartas_selecionadas:
                cartas_selecionadas.remove(carta)
            else:
                if len(cartas_selecionadas) < 5:
                    cartas_selecionadas.append(carta)
        def on_card_click(carta):
            alternar_selecao(carta)
            tocar_som_carta()  # Som de carta para cliques em cartas
        for carta in jogador.cartas:
            imagem = carta.carregar_imagem(scale_factor=8)
            btn = Button(parent, image=imagem, command=lambda c=carta: on_card_click(c))
            btn.image = imagem  # Mantém a referência para evitar o descarte
            btn.pack(side="left", padx=5)
        def confirmar_troca():
            for carta in cartas_selecionadas:
                jogador.cartas.remove(carta)
                jogador.cartas.append(self.baralho.puxar_carta())
            parent.destroy()
            self.log(f"Você trocou {len(cartas_selecionadas)} carta(s).")
        Button(parent, text="Confirmar", command=lambda: (tocar_som_butao(), confirmar_troca())).pack(pady=10)
        if container is None:
            parent.wait_window()
        else:
            container.wait_window(parent)

    def executar_turno(self, jogadores_a_jogo, ultimo_vencedor, container):
        if ultimo_vencedor not in jogadores_a_jogo and len(jogadores_a_jogo) > 0:
            ultimo_vencedor = jogadores_a_jogo[0]
        jogadores_a_jogo = jogadores_a_jogo[jogadores_a_jogo.index(ultimo_vencedor):] + \
                           jogadores_a_jogo[:jogadores_a_jogo.index(ultimo_vencedor)]
        jogadas = {}
        naipe_dominante = None
        for i, jogador in enumerate(jogadores_a_jogo):
            if jogador.nome == "Utilizador":
                carta_jogada = selecionar_carta_interface(jogador, naipe_dominante, container)
            else:
                carta_jogada = jogador.jogar_carta(naipe_dominante)
            carta_encontrada = None
            for c in jogador.cartas:
                if c.naipe == carta_jogada.naipe and c.valor == carta_jogada.valor:
                    carta_encontrada = c
                    break
            if carta_encontrada is None:
                print("Erro: Não foi encontrada a carta no baralho do jogador.")
                print("Carta jogada:", carta_jogada)
                print("Cartas do jogador:", jogador.cartas)
            else:
                jogador.cartas.remove(carta_encontrada)
            jogadas[jogador] = carta_jogada
            if self.mostrar_cartas_jogadas_callback:
                self.mostrar_cartas_jogadas_callback(jogadas)
            if i == 0:
                naipe_dominante = carta_jogada.naipe
        vencedor = self.determinar_vencedor_turno(jogadas.items(), naipe_dominante, self.trunfo)
        self.ultimo_vencedor = vencedor
        return vencedor

    def calcular_resultados(self):
        for jogador in self.jogadores:
            if jogador.turnos_ganhos == 0:
                jogador.pontos += 5
            else:
                jogador.pontos -= jogador.turnos_ganhos
            jogador.turnos_ganhos = 0

    def determinar_vencedor_turno(self, jogadas, naipe_dominante, trunfo):
        melhor_carta = None
        vencedor = None
        for jogador, carta in jogadas:
            if not melhor_carta or (carta.naipe == trunfo and melhor_carta.naipe != trunfo) or \
               (carta.naipe == melhor_carta.naipe and carta.valor > melhor_carta.valor):
                melhor_carta = carta
                vencedor = jogador
        vencedor.turnos_ganhos += 1
        return vencedor

    def verificar_vencedor(self):
        """Verifica se há um vencedor e exibe o botão de reinício do jogo."""
        for jogador in self.jogadores:
            if jogador.pontos <= 1:  # Se o jogador tem 1 ou menos pontos, ele venceu
                self.log(f"{jogador.nome} é o vencedor do jogo!")
                return jogador
        return None

