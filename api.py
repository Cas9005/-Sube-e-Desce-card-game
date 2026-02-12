# api.py
# Resposta 2a: Integração da biblioteca requests para acessar serviços web.
import requests

def buscar_placar(url):
    """
    Busca o placar atualizado em formato JSON a partir do URL fornecido.
    """
    try:
        resposta = requests.get(url)
        resposta.raise_for_status()  # Lança exceção para status HTTP de erro
        return resposta.json()  # Retorna os dados do placar em formato JSON
    except requests.RequestException as e:
        print("Erro ao buscar placar:", e)
        return None