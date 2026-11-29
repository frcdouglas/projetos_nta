# Projeto 0 🚀

Bem-vindo à documentação oficial do **Projeto 0**.

Este projeto é uma aplicação em Python modularizada desenvolvida para consultar a API pública de fatos aleatórios (*Useless Facts API*) e enriquecer os dados recebidos com metadados do ambiente de execução local.

---

## 📂 Nova Estrutura de Pacotes

A estrutura do projeto foi organizada em subpacotes temáticos:

```text
src/projeto_0/
├── __init__.py
├── main.py                     <- Ponto de entrada (apenas def main)
├── services/                   <- Serviços e integrações externas
│   ├── __init__.py
│   ├── api.py                  <- Cliente HTTP da API de fatos
│   └── fato_service.py         <- Regra de negócio (orquestração do fato)
└── utils/                      <- Funções utilitárias e do sistema
    ├── __init__.py
    └── system_info.py          <- Informações do sistema operacional e runtime
```

---

## 📌 Responsabilidades dos Módulos

### 1. `services/`
- **`api.py` (`obter_fato`):** Realiza a requisição HTTP para a API pública de fatos e extrai o texto do fato.
- **`fato_service.py` (`buscar_fato_aleatorio`):** Coordena a chamada à API e a injeção das informações do sistema em um único dicionário de retorno.

### 2. `utils/`
- **`system_info.py` (`obter_info_sistema`):** Utilitário para coletar métricas do ambiente (`sys.platform`, `os.getcwd()` e data/hora atual formatada).

### 3. `main.py`
- Contém apenas a função executável `main()` e o gatilho `if __name__ == "__main__":`.

---

## 🛠️ Instalação e Execução

### Instalar dependências
```bash
poetry install
```

### Executar a aplicação
```bash
poetry run python -m projeto_0.main
```

---

## ⚙️ Automações (Taskipy)

| Comando | Descrição |
| :--- | :--- |
| `poetry run task test` | Executa todos os testes com relatório de cobertura (`pytest`) |
| `poetry run task format` | Formata o código e organiza imports (`ruff`) |
| `poetry run task lint` | Validação estática de qualidade de código (`ruff`) |
| `poetry run task doc` | Servidor local com documentação MkDocs Material |
