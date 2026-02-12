import os
import time
from tkinter import Tk, Label, Frame, StringVar, Button, DISABLED

from jogo import Jogo


class JogoGUI:
    def __init__(self, root, continuar=False):
        self.continuar = continuar
        self.root = root
        self.root.title("Sube e Desce")

        # Cria a lista de logs para evitar erros
        self.logs = []

        # Cria a instância do jogo, passando os callbacks necessários
        self.jogo = Jogo(
            log_callback=self.adicionar_log,
            mostrar_trunfo_callback=self.exibir_trunfo,
            ocultar_trunfo_callback=self.ocultar_trunfo,
            mostrar_cartas_jogadas_callback=self.mostrar_cartas_jogadas
        )

        # Criação dos frames da interface
        self.frame_principal = Frame(root)
        self.frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

        self.frame_left = Frame(self.frame_principal)
        self.frame_left.pack(side="left", fill="y", padx=10)

        self.frame_right = Frame(self.frame_principal)
        self.frame_right.pack(side="right", fill="y", padx=10)

        self.frame_bottom = Frame(self.frame_principal)
        self.frame_bottom.pack(side="bottom", fill="x", pady=10)

        # Este frame será usado como container para os diálogos (ex: seleção de carta, trunfo, etc.)
        self.frame_center = Frame(self.frame_principal)
        self.frame_center.pack(side="top", fill="both", expand=True)

        self.label_info = Label(self.frame_center, text="Bem-vindo ao Sube e Desce", font=("Arial", 14))
        self.label_info.pack(pady=10)

        self.logs_text = StringVar()
        self.logs_label = Label(self.frame_center, textvariable=self.logs_text, justify="left", anchor="w")
        self.logs_label.pack()

        # Labels do placar
        self.label_bot2 = Label(self.frame_left, text="Bot 2:\nPontos: 0\nTurnos ganhos: 0", font=("Arial", 10),
                                anchor="w", justify="left")
        self.label_bot2.pack()

        self.label_bot1 = Label(self.frame_right, text="Bot 1:\nPontos: 0\nTurnos ganhos: 0", font=("Arial", 10),
                                anchor="e", justify="right")
        self.label_bot1.pack()

        self.label_utilizador = Label(self.frame_center, text="Utilizador:\nPontos: 0\nTurnos ganhos: 0",
                                      font=("Arial", 10))
        self.label_utilizador.pack()

        # Label do trunfo (será criado dinamicamente)
        self.label_trunfo = None

        # Labels para exibir as cartas jogadas
        self.label_carta_bot2 = Label(self.frame_left)
        self.label_carta_bot2.pack(pady=10)

        self.label_carta_bot1 = Label(self.frame_right)
        self.label_carta_bot1.pack(pady=10)

        self.label_carta_utilizador = Label(self.frame_center)
        self.label_carta_utilizador.pack(pady=10)

        # Referências para as imagens (para evitar que o Python descarte as imagens)
        self.img_carta_bot2 = None
        self.img_carta_bot1 = None
        self.img_carta_utilizador = None

        self.root.protocol("WM_DELETE_WINDOW", self.fechar_janela)

        # Inicia o jogo automaticamente:
        # Se continuar=True e o estado existir, o jogo já será carregado;
        # caso contrário, inicia-se uma nova rodada.
        self.iniciar_jogo()

    # Quando clicar em Novo Jogo
    def novo_jogo(start_window=None):
        start_window.destroy()
        main_root = Tk()
        app = JogoGUI(main_root, continuar=False)
        main_root.mainloop()

    # Quando clicar em Continuar Jogo
    def continuar_jogo(start_window):
        start_window.destroy()
        main_root = Tk()
        app = JogoGUI(main_root, continuar=True)
        main_root.mainloop()

    def fechar_janela(self):
        # Guarda o estado do jogo antes de sair
        self.jogo.guardar_estado()
        self.root.destroy()

    def adicionar_log(self, mensagem):
        self.logs.append(mensagem)
        # Você pode atualizar o label de logs, se desejar:
        # self.logs_text.set("\n".join(self.logs))

    def iniciar_jogo(self):
        # Passa self.frame_center como container para que os diálogos sejam exibidos na parte interna da janela
        self.jogo.iniciar_runda(self.frame_center, self.continuar_rodada)

    def continuar_rodada(self, jogadores_a_jogo):
        # Após a decisão dos jogadores, distribui cartas.
        self.jogo.distribuir_cartas(jogadores_a_jogo, self.executar_turnos, self.frame_center)

    def executar_turnos(self, jogadores_a_jogo):
        if not jogadores_a_jogo:
            return
        ultimo_vencedor = jogadores_a_jogo[0]
        for turno in range(1, 6):
            self.limpar_cartas_jogadas()
            self.label_info.config(text=f"Turno {turno}")
            # Para a seleção de carta, usamos self.frame_bottom
            ultimo_vencedor = self.jogo.executar_turno(jogadores_a_jogo, ultimo_vencedor, self.frame_bottom)
            self.atualizar_scoreboard()
        self.calcular_resultados()

    def calcular_resultados(self):
        self.jogo.calcular_resultados()
        self.atualizar_scoreboard()
        vencedor = self.jogo.verificar_vencedor()
        if vencedor:
            self.label_info.config(text=f"{vencedor.nome} é o vencedor do jogo!")
        else:
            self.iniciar_jogo()

    def exibir_trunfo(self, trunfo):
        if self.label_trunfo:
            self.label_trunfo.destroy()
        self.label_trunfo = Label(self.frame_center, text=f"Trunfo: {trunfo}", font=("Arial", 14))
        self.label_trunfo.pack(side="top", pady=10)

    def ocultar_trunfo(self):
        if self.label_trunfo:
            self.label_trunfo.destroy()
            self.label_trunfo = None

    def atualizar_scoreboard(self):
        utilizador = self.jogo.jogadores[0]
        bot1 = self.jogo.jogadores[1]
        bot2 = self.jogo.jogadores[2]
        self.label_utilizador.config(
            text=f"Utilizador:\nPontos: {utilizador.pontos}\nTurnos ganhos: {utilizador.turnos_ganhos}"
        )
        self.label_bot1.config(
            text=f"Bot 1:\nPontos: {bot1.pontos}\nTurnos ganhos: {bot1.turnos_ganhos}"
        )
        self.label_bot2.config(
            text=f"Bot 2:\nPontos: {bot2.pontos}\nTurnos ganhos: {bot2.turnos_ganhos}"
        )

    def mostrar_cartas_jogadas(self, jogadas):
        self.limpar_cartas_jogadas()
        utilizador = self.jogo.jogadores[0]
        bot1 = self.jogo.jogadores[1]
        bot2 = self.jogo.jogadores[2]
        # Exibe a carta do Bot 2 (lado esquerdo)
        if bot2 in jogadas:
            self.img_carta_bot2 = jogadas[bot2].carregar_imagem(scale_factor=8)
            self.label_carta_bot2.config(image=self.img_carta_bot2)
        # Exibe a carta do Bot 1 (lado direito)
        if bot1 in jogadas:
            self.img_carta_bot1 = jogadas[bot1].carregar_imagem(scale_factor=8)
            self.label_carta_bot1.config(image=self.img_carta_bot1)
        # Exibe a carta do Utilizador (integrada na janela principal)
        if utilizador in jogadas:
            self.img_carta_utilizador = jogadas[utilizador].carregar_imagem(scale_factor=8)
            self.label_carta_utilizador.config(image=self.img_carta_utilizador)
        self.root.update()
        time.sleep(0.5)

    def limpar_cartas_jogadas(self):
        self.label_carta_bot2.config(image='')
        self.label_carta_bot1.config(image='')
        self.label_carta_utilizador.config(image='')
        self.img_carta_bot2 = None
        self.img_carta_bot1 = None
        self.img_carta_utilizador = None

    def destroy(self):
        pass


def janela_inicial():
    # Cria a janela inicial
    start_window = Tk()
    start_window.title("Menu Inicial")
    Label(start_window, text="Bem-vindo ao Sube e Desce!", font=("Arial", 14)).pack(pady=20)
    estado_existe = os.path.exists("estado_jogo.json")

    def novo_jogo():
        start_window.destroy()
        main_root = Tk()
        JogoGUI(main_root, continuar=False)
        main_root.mainloop()

    def continuar_jogo():
        start_window.destroy()
        main_root = Tk()
        JogoGUI(main_root, continuar=True)
        main_root.mainloop()

    def abrir_tutorial():
        try:
            with open("regras do jogo.txt", "r", encoding="utf-8") as file:
                conteudo = file.read()
        except FileNotFoundError:
            conteudo = "O arquivo 'tutorial.txt' não foi encontrado."
        tutorial_label.config(text=conteudo)

    btn_novo = Button(start_window, text="Novo Jogo", command=novo_jogo)
    btn_novo.pack(pady=10)
    btn_continuar = Button(start_window, text="Continuar Jogo", command=continuar_jogo)
    if not estado_existe:
        btn_continuar.config(state=DISABLED)
    btn_continuar.pack(pady=10)
    btn_tutorial = Button(start_window, text="regras do jogo", command=abrir_tutorial)
    btn_tutorial.pack(pady=10)
    tutorial_label = Label(start_window, text="", wraplength=400, justify="left", font=("Arial", 10))
    tutorial_label.pack(pady=5)
    start_window.mainloop()


if __name__ == "__main__":
    import time  # Importa o módulo time para o atraso
    janela_inicial()
