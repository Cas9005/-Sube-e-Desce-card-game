import random
from carta import Carta

class Baralho:
    def __init__(self):
        naipes = ['Ouros', 'Copas', 'Espadas', 'Paus']
        valores = ['Ás', '2', '3', '4', '5', '6', '7', 'Dama', 'Valete', 'Rei']
        self.cartas = [Carta(naipe, valor) for naipe in naipes for valor in valores]

    def embaralhar(self):
        random.shuffle(self.cartas)

    def puxar_carta(self):
        return self.cartas.pop() if self.cartas else None
