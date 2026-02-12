from tkinter import Toplevel, Label, Button


# Resposta 1c: Exemplo novo de polimorfismo com subclasses para exibir o status do jogador
# (neste arquivo, além de exibir o status, definimos os métodos que serão utilizados
# pelo jogo, como jogar_carta, receber_cartas, etc.)

class Jogador:
    def __init__(self, nome, virtual=False, log_callback=None):
        self.nome = nome
        self.virtual = virtual
        self.pontos = 21
        self.cartas = []  # Lista para armazenar as cartas do jogador
        self.turnos_ganhos = 0
        self.log_callback = log_callback

    def receber_cartas(self, cartas):
            self.cartas.extend(cartas)

    def jogar_carta(self, naipe_dominante=None):
        """
        Decide qual carta jogar.
        Se houver um naipe dominante, tenta jogar a primeira carta com esse naipe;
        caso contrário, retorna a primeira carta disponível.
        Esse método é utilizado, por exemplo, quando um bot (jogador virtual) joga automaticamente.

        # Resposta 1a: Este método demonstra polimorfismo, pois pode ser sobrescrito
        # em subclasses para implementar estratégias diferentes de escolha de carta.
        """
        if naipe_dominante:
            cartas_validas = [c for c in self.cartas if c.naipe == naipe_dominante]
            if cartas_validas:
                return cartas_validas[0]
        return self.cartas[0] if self.cartas else None

    def quer_continuar(self, root, callback):
        """
        Exibe uma interface para o jogador humano decidir se deseja continuar na rodada.
        Para jogadores virtuais, a decisão é tomada automaticamente.
        """
        if self.virtual:
            callback(True)
            return

        janela = Toplevel(root)
        janela.title(f"{self.nome} - Decisão de Jogo")
        Label(janela, text="Deseja continuar na rodada?", font=("Arial", 12)).pack(pady=5)

        Button(
            janela,
            text="Sim, quero continuar",
            command=lambda: self._decisao_continuar(janela, callback, True)
        ).pack(side="left", padx=10, pady=10)

        Button(
            janela,
            text="Não, quero sair",
            command=lambda: self._decisao_continuar(janela, callback, False)
        ).pack(side="right", padx=10, pady=10)

    def _decisao_continuar(self, janela, callback, continuar):
        janela.destroy()
        callback(continuar)

    def exibir_status(self):
        """
        Método base para exibir o status do jogador.
        Deve ser sobrescrito nas subclasses.
        """
        return f"{self.nome}: {self.pontos} pontos, {self.turnos_ganhos} turnos ganhos"

    def __repr__(self):
        return f"{self.nome} - Pontos: {self.pontos}"


# Exemplo de subclasses para demonstrar polimorfismo:

class JogadorHumano(Jogador):
    def exibir_status(self):
        """
        Exibe o status do jogador humano em uma caixa de diálogo.
        Toca o som do botão ao fechar.
        # Resposta 1c: Nesta implementação, o método exibir_status para jogadores humanos
        # exibe uma janela com o status e, ao clicar no botão "Fechar", toca o som do botão.
        """
        status = (f"Nome: {self.nome}\n"
                  f"Pontos: {self.pontos}\n"
                  f"Turnos Ganhos: {self.turnos_ganhos}\n"
                  f"Cartas: {self.cartas}")
        info_window = Toplevel()
        info_window.title("Status do Jogador Humano")
        Label(info_window, text=status, font=("Arial", 12)).pack(padx=20, pady=20)
        Button(info_window, text="Fechar", command=lambda: (print("Som do botão"), info_window.destroy())).pack(pady=10)
        return status


class JogadorBot(Jogador):
    def exibir_status(self):
        """
        Exibe o status do bot de forma resumida no console.
        # Resposta 1c: Para o bot, o status é impresso no console.
        """
        status = f"[Bot] {self.nome}: {self.pontos} pontos, {self.turnos_ganhos} turnos ganhos"
        print(status)
        return status