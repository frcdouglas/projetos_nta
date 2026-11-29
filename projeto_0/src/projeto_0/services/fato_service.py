from projeto_0.services.api import obter_fato
from projeto_0.utils.system_info import obter_info_sistema


def buscar_fato_aleatorio(idioma: str = "en") -> dict:
    """Combina o fato obtido da API com as informações do sistema."""
    fato = obter_fato(idioma=idioma)
    info_sistema = obter_info_sistema()

    return {
        "fato": fato,
        **info_sistema,
    }
