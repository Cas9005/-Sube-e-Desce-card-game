# Sube e Desce — Card Game (Tkinter)

Jogo de cartas “Sube e Desce” desenvolvido em **Python**, inicialmente em **terminal** e evoluído para uma versão com **interface gráfica (Tkinter)**, com cartas em imagem e efeitos sonoros.

## Regras (resumo)
- Existem **3 jogadores**, cada um começa com **21 pontos**.
- O objetivo é chegar a **1 ponto**.
- Em cada ronda:
  - cada jogador recebe **3 cartas**
  - um jogador escolhe o **trunfo**
  - cada jogador recebe **+2 cartas**
  - cada jogador pode trocar até **5 cartas**
- Por cada turno ganho, o jogador **perde 1 ponto**.
- Se um jogador **não ganhar nenhum turno** numa ronda, **ganha 5 pontos**.
- As jogadas seguem regras estilo **Sueca** (naipe dominante e trunfo).

> As regras completas estão no ficheiro `regras do jogo.txt`.

## Funcionalidades
- Interface gráfica com Tkinter
- Cartas com imagens (assets)
- Efeitos sonoros (cliques/baralhar)
- Bots (jogadores virtuais)
- Estrutura modular (baralho, cartas, jogador, lógica do jogo, GUI)

## Estrutura do projeto
- `jogo_tkinker.py` — interface gráfica / menu inicial
- `jogo.py` — lógica principal do jogo
- `baralho.py` — criação e gestão do baralho + imagens
- `carta.py` — classe Carta + carregamento da imagem para Tkinter
- `jogador.py` — classe Jogador (humano/bot)

## Requisitos
- Python 3.x
- Tkinter (normalmente já vem com Python)
- pygame

## Como correr
1) Instalar dependências:
```bash
pip install pygame
