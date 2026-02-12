import os
from carta import Carta
import random

class Baralho:
    def __init__(self):
        self.cartas = self.criar_baralho()

    def criar_baralho(self):
        """
        Gera automaticamente um baralho completo de cartas com imagens associadas.
        """
        # Diretório das imagens
        pasta_imagens = os.path.join(os.path.dirname(__file__), "imagens")

        naipes = ["Copas", "Espadas", "Ouros", "Paus"]
        valores = ["2", "3", "4", "5", "6", "valete", "dama", "rei" , "7","as"]
        cartas = []

        for naipe in naipes:
            for valor in valores:
                # Cria o caminho completo para cada imagem
                imagem_path = os.path.join(pasta_imagens, f"{naipe.lower()}_{valor.lower()}.png")
                if not os.path.exists(imagem_path):
                    raise FileNotFoundError(f"Imagem não encontrada: {imagem_path}")

                # Adiciona a carta ao baralho
                cartas.append(Carta(naipe, valor, imagem_path))

        return cartas

    def embaralhar(self):
        random.shuffle(self.cartas)

    def puxar_carta(self):
        return self.cartas.pop() if self.cartas else None
