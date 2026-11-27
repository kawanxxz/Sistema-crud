"""Funções de leitura e gravação do arquivo de dados."""

import json

CAMINHO_ARQUIVO = "dados/acervo.json"


def carregar_acervo():
    """Lê o acervo do arquivo e devolve a lista de livros."""
    try:
        with open(CAMINHO_ARQUIVO, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Arquivo de acervo não encontrado.")
        return []


def salvar_acervo(acervo):
    """Grava a lista de livros no arquivo."""
    # abra em modo de escrita e grave a lista
    with open(CAMINHO_ARQUIVO, "w") as f:
        json.dump(acervo, f, ensure_ascii=False, indent=4)