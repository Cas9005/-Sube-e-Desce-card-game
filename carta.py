from tkinter import PhotoImage

class Carta:
    def __init__(self, naipe, valor, imagem_path=None):
        """
        Inicializa uma carta com seu naipe, valor e, opcionalmente, o caminho da imagem correspondente.
        """
        self.naipe = naipe
        self.valor = valor
        self.imagem_path = imagem_path  # Recebe diretamente o caminho passado no método criar_baralho
        self.imagem = None  # Será carregada apenas quando necessário

    def carregar_imagem(self, scale_factor=2):
        """
        Carrega a imagem da carta em um formato compatível com Tkinter.
        :param scale_factor: Fator de escala para redimensionar a imagem. Maior fator significa imagens menores.
        """
        if self.imagem_path and not self.imagem:
            # Carrega a imagem original e aplica subsample
            self.imagem = PhotoImage(file=self.imagem_path).subsample(scale_factor, scale_factor)
        return self.imagem

    def __repr__(self):
        return f"{self.valor} de {self.naipe}"

    def __eq__(self, other):
        if isinstance(other, Carta):
            return self.naipe == other.naipe and self.valor == other.valor
        return False