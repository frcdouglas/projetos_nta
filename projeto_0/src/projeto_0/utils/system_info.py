import os
import sys
from datetime import datetime


def obter_info_sistema() -> dict:
    """Coleta metadados sobre o ambiente de execução e data/hora atual."""
    return {
        "sistema": sys.platform,
        "diretorio": os.getcwd(),
        "data": datetime.now().isoformat(),
    }
