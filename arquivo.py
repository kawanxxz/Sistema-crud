"""Leitura e gravação do arquivo de dados do acervo (acervo.json)."""

import json
import os

CAMINHO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "dados", "acervo.json"
)

# BUG (corrigido): carregar_acervo tratava apenas FileNotFoundError. Uma
# vírgula faltando em acervo.json gerava json.JSONDecodeError (linha 22) e o
# programa encerrava com traceback. Correção: tratar também JSONDecodeError,
# devolvendo None para que os dados não sejam sobrescritos.


def carregar_acervo():
    """Lê os livros do arquivo JSON
    
    Retorna None se o arquivo estiver corrompido.
    """
    try:
        with open(CAMINHO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        print("Arquivo de dados não encontrado. Iniciando com acervo vazio.")
        return []
    except json.JSONDecodeError as erro:
        print(f"Erro ao ler {CAMINHO}: {erro}")
        return None


def salvar_acervo(livros):
    """Grava a lista de livros no arquivo JSON."""
    os.makedirs(os.path.dirname(CAMINHO), exist_ok=True)
    # Grava em arquivo temporário e só depois substitui o original, para que
    # uma falha no meio da gravação não apague os dados.
    temporario = CAMINHO + ".tmp"
    with open(temporario, "w", encoding="utf-8") as arquivo:
        json.dump(livros, arquivo, ensure_ascii=False, indent=4)
    # Só depois de gravar o arquivo inteiro, ele substitui o original.
    os.replace(temporario, CAMINHO)