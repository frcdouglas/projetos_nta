import requests

URL_BASE = "https://uselessfacts.jsph.pl/api/v2/facts/random"


def obter_fato(idioma: str = "en") -> str:
    """Consulta a API pública de fatos aleatórios e retorna o texto do fato."""
    resposta = requests.get(f"{URL_BASE}?language={idioma}")
    dados = resposta.json()
    return dados["text"]
